#!/usr/bin/env python3
"""Run UVM tests with an unreleased simulator under the public alias Ghost.

The private JSON profile supplies arguments (a list), environment (a mapping)
and uvm_mode (pinned or bundled). Bundled mode also declares uvm_library_dir
or uvm_embedded: true. Pinned mode compiles the locked package;
bundled mode leaves loading UVM to the profile and the simulator. Results
explicitly distinguish these modes: a bundled run is not evidence for the
locked library. Profiles, versions, paths and diagnostics stay private.
"""

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import fetch_uvm
import suite_results
import uvm_common

ANSI = re.compile(r"\x1b\[[0-9;]*m")
LIBRARY_LIST_OPTIONS = {"--lib", "--library"}
LIBRARY_OPTIONS = LIBRARY_LIST_OPTIONS | {"-sv_lib", "-loadvpi"}


def parse_profile(data: bytes) -> dict:
    profile = json.loads(data)
    if not isinstance(profile, dict) or profile.get("uvm_mode") not in ("pinned", "bundled"):
        raise ValueError("invalid UVM mode")
    arguments, environment = profile.get("arguments"), profile.get("environment")
    if not isinstance(arguments, list) or not all(isinstance(a, str) for a in arguments):
        raise ValueError("invalid arguments")
    if not isinstance(environment, dict) or not all(
            isinstance(k, str) and isinstance(v, str) for k, v in environment.items()):
        raise ValueError("invalid environment")
    dependencies = profile.get("dependency_files", {})
    if not isinstance(dependencies, dict) or not all(
            isinstance(name, str) and name and isinstance(path, str) and Path(path).is_absolute()
            for name, path in dependencies.items()):
        raise ValueError("dependency_files must map names to absolute file paths")
    if profile["uvm_mode"] == "bundled":
        directory = profile.get("uvm_library_dir")
        embedded = profile.get("uvm_embedded", False)
        if not isinstance(embedded, bool) or (directory is not None and
                                             (not isinstance(directory, str) or not directory)):
            raise ValueError("invalid bundled library identity")
        if (directory is not None) == embedded:
            raise ValueError("declare a library directory or an embedded library")
    elif "uvm_library_dir" in profile or "uvm_embedded" in profile:
        raise ValueError("pinned mode uses the locked library")
    return profile


def evidence_profile(profile: dict) -> tuple[dict, list[Path]]:
    """Use explicit files for library arguments and collect private dependencies."""
    declared = profile.get("dependency_files", {})
    files = set(declared.values())
    arguments = list(profile["arguments"])

    def resolve(option, value):
        if option == "-loadvpi":
            name, colon, startup = value.partition(":")
        else:
            name, colon, startup = value, "", ""
        selected = declared.get(name, name)
        if not Path(selected).is_absolute():
            raise ValueError("use an absolute library path or declare it in dependency_files")
        files.add(selected)
        return selected + colon + startup

    index = 0
    while index < len(arguments):
        argument = arguments[index]
        option, separator, value = argument.partition("=")
        index += 1
        if option == "--":
            break
        if option not in LIBRARY_OPTIONS:
            continue
        if separator:
            arguments[index - 1] = f"{option}={resolve(option, value)}"
        else:
            if index == len(arguments) or arguments[index].startswith(("-", "+")):
                raise ValueError("missing library argument")
            arguments[index] = resolve(option, arguments[index])
            index += 1
        # The native options accept more than one library per occurrence.
        if option in LIBRARY_LIST_OPTIONS:
            while index < len(arguments) and not arguments[index].startswith(("-", "+")):
                arguments[index] = resolve(option, arguments[index])
                index += 1
    return {**profile, "arguments": arguments}, [Path(name) for name in sorted(files)]


def dependency_state(files: list[Path]) -> list[str]:
    return [hashlib.sha256(path.read_bytes()).hexdigest() for path in files]


def uvm_home_arguments(arguments: list[str]):
    """Directories whose headers can take precedence over the pinned source."""
    words = iter(arguments)
    for word in words:
        if word == "--":
            break
        if word in ("--uvmhome", "-uvmhome"):
            yield Path(next(words, ""))
        elif word.startswith("--uvmhome="):
            yield Path(word.partition("=")[2])


def library_state(profile: dict) -> dict:
    """Hash the library tree using the lock's canonical path/content format.

    Paths stay private. A truly embedded library is covered by the executable
    fingerprint instead. Directory-backed bundled libraries need their own
    fingerprint even when the executable is unchanged.
    """
    pinned = profile["uvm_mode"] == "pinned"
    if not pinned and profile.get("uvm_embedded") is True:
        return {"uvm_library": "embedded"}
    directory = uvm_common.library_dir() if pinned else Path(profile["uvm_library_dir"])
    if not directory.is_dir() or not any((directory / name).is_file()
                                         for name in ("uvm_pkg.sv", "src/uvm_pkg.sv")):
        raise ValueError("cannot identify the library tree")
    value, count = fetch_uvm.digest(directory)
    if pinned:
        lock = uvm_common.lock()
        if (value, count) != (lock["content_sha256"], lock["files"]):
            raise ValueError("the library differs from the lock")
        for home in uvm_home_arguments(profile.get("arguments", [])):
            if not home.is_absolute() or not home.is_dir():
                raise ValueError("the UVM home must be an absolute directory")
            home = home.resolve()
            if home.name == "src" and (home / "uvm_pkg.sv").is_file():
                home = home.parent
            if home != directory.resolve() and fetch_uvm.digest(home) != (value, count):
                raise ValueError("the UVM home differs from the lock")
    return {"uvm_library": "pinned" if pinned else "directory",
            "uvm_content_sha256": value, "uvm_files": count}


def run(test: Path, simulator: str, profile: dict) -> tuple[str, str]:
    fields = suite_results.header(test)
    if fields.get("uvm") != uvm_common.lock()["version"]:
        return "fail", "the test does not name the locked UVM release"
    pinned = profile["uvm_mode"] == "pinned"
    if pinned:
        problem = uvm_common.version_problem(test)
        if problem:
            return "fail", problem
    sources, includes = suite_results.files(test)
    if pinned:
        sources = [*uvm_common.sources(), *sources]
        includes = [*uvm_common.include_dirs(), *includes]
    top = suite_results.top_module(test)
    with tempfile.TemporaryDirectory() as tmp:
        try:
            result = subprocess.run(
                [simulator, *profile["arguments"],
                 *[f"+incdir+{d}" for d in includes],
                 *[f"+define+{d}" for d in [*uvm_common.defines(test),
                                            *suite_results.defines(test)]],
                 *(["-top", top] if top else []), *map(str, sources),
                 str(test.resolve()), *suite_results.run_args(test)],
                capture_output=True, text=True, errors="replace", cwd=tmp,
                env={**os.environ, **profile["environment"]}, timeout=300)
        except subprocess.TimeoutExpired:
            return "fail", "timed out"
        except (OSError, ValueError):
            return "fail", "could not start the simulator"
    if result.returncode < 0:
        return "fail", f"crashed (signal {-result.returncode})"
    messages = ANSI.sub("", result.stdout + result.stderr)
    if "should_fail_because" in fields:
        ok, why = suite_results.judge_illegal(test, result.returncode == 0, messages)
        return ("pass" if ok else "fail"), why.split("; the first is:", 1)[0]
    want = suite_results.expected_output(test)
    if want is None:
        return "fail", "no :expected_stdout:"
    if uvm_common.observed(ANSI.sub("", result.stdout)) != want:
        return "fail", "output differs"
    # A complete observation followed by an error must not silently pass.
    if "expected_exit" not in fields and result.returncode != 0:
        return "fail", "unexpected nonzero exit code"
    why = suite_results.judge_run(test, result.returncode, messages)
    return ("fail" if why else "pass"), why


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--simulator", required=True, help="private simulator executable")
    ap.add_argument("--profile", required=True, type=Path, help="private JSON profile")
    ap.add_argument("-j", "--jobs", type=int, default=1)
    ap.add_argument("--json", type=Path)
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()
    if args.jobs < 1:
        ap.error("--jobs must be at least 1")
    exe = shutil.which(args.simulator)
    if exe is None:
        ap.error("cannot find the private simulator executable")
    exe = str(Path(exe).resolve())
    try:
        profile_bytes = args.profile.read_bytes()
        profile = parse_profile(profile_bytes)
        binary_hash = hashlib.sha256(Path(exe).read_bytes()).hexdigest()
        library = library_state(profile)
        if args.json or profile.get("dependency_files"):
            profile, dependencies = evidence_profile(profile)
            dependency_hashes = dependency_state(dependencies)
    except (OSError, ValueError, TypeError):
        ap.error("cannot verify the private executable, profile or libraries; "
                 "use the locked UVM for pinned mode, including any --uvmhome; "
                 "use absolute library paths or declare dependency_files for result records")
    profile_hash = hashlib.sha256(profile_bytes).hexdigest()
    tests = args.tests or suite_results.find_tests()
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("ghost") if args.json else None
    failed, statuses = 0, {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(t, exe, profile), tests)
        for test, (status, why) in zip(tests, results):
            if status == "fail":
                failed += 1
                print(f"FAIL {suite_results.test_id(test)}: {why}", flush=True)
            statuses[suite_results.test_id(test)] = (status, why)
    print(f"{len(tests) - failed}/{len(tests)} tests match", flush=True)
    if args.json:
        try:
            changed = (hashlib.sha256(Path(exe).read_bytes()).hexdigest() != binary_hash
                       or hashlib.sha256(args.profile.read_bytes()).hexdigest() != profile_hash
                       or library_state(profile) != library
                       or dependency_state(dependencies) != dependency_hashes)
        except (OSError, ValueError):
            changed = True
        if changed:
            print("Private executable, profile, UVM library or dependency changed; results discarded.",
                  file=sys.stderr)
            return 2
        pinned = profile["uvm_mode"] == "pinned"
        configuration = {"test_uvm": uvm_common.lock()["version"],
                         "uvm_source": profile["uvm_mode"], "uvm_pinned": pinned,
                         "binary_sha256": binary_hash, "profile_sha256": profile_hash,
                         "dependency_sha256": dependency_hashes,
                         **library}
        suite_results.write(args.json, "ghost", "Ghost", f"private build {binary_hash[:12]}",
                            statuses, inputs=inputs, runner_sha256=runner_hash,
                            configuration=configuration)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
