#!/usr/bin/env python3
"""Run UVM tests with an unreleased simulator under the public alias Ghost.

The private JSON profile supplies arguments (a list), environment (a mapping)
and uvm_mode (pinned or bundled). Bundled mode also declares uvm_library_dir
or uvm_embedded: true. Pinned mode compiles the locked package;
bundled mode leaves loading UVM to the profile and the simulator. Results
explicitly distinguish these modes: a bundled run is not evidence for the
locked library. Profiles, versions, paths and diagnostics stay private.

Pinned profiles may select a stricter compiler for illegal inputs, a library
for the HDL counter imports, and a prefix for dash arguments passed to VPI.
The optional report-exit policy checks the exact reports and their total.
"""

import argparse
from collections import Counter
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
import uvm_reports

ANSI = re.compile(r"\x1b\[[0-9;]*m")
LIBRARY_LIST_OPTIONS = {"--lib", "--library"}
LIBRARY_OPTIONS = LIBRARY_LIST_OPTIONS | {"-sv_lib", "-loadvpi"}
REPORT_EXITS = Path(__file__).resolve().parents[1] / "coverage" / "ghost_report_exits.json"
PINNED_OPTIONS = {"negative_test_flag", "cmdline_dash_prefix", "hdl_counter_library",
                  "counted_report_exit", "report_count_pattern"}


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
        if PINNED_OPTIONS.intersection(profile):
            raise ValueError("per-test options require the pinned library")
        directory = profile.get("uvm_library_dir")
        embedded = profile.get("uvm_embedded", False)
        if not isinstance(embedded, bool) or (directory is not None and
                                             (not isinstance(directory, str) or not directory)):
            raise ValueError("invalid bundled library identity")
        if (directory is not None) == embedded:
            raise ValueError("declare a library directory or an embedded library")
    elif "uvm_library_dir" in profile or "uvm_embedded" in profile:
        raise ValueError("pinned mode uses the locked library")
    for key in ("negative_test_flag", "cmdline_dash_prefix"):
        if key in profile and (not isinstance(profile[key], str) or
                               not re.fullmatch(r"--?[A-Za-z][\w-]*", profile[key]) or
                               profile[key] in LIBRARY_OPTIONS | {"--uvmhome", "-uvmhome"}):
            raise ValueError("expected a single option")
    if "hdl_counter_library" in profile:
        library = profile["hdl_counter_library"]
        if not isinstance(library, str) or not Path(library).is_absolute():
            raise ValueError("expected an absolute path for the HDL counter library")
    if "counted_report_exit" in profile or "report_count_pattern" in profile:
        pattern = profile.get("report_count_pattern")
        try:
            valid_pattern = isinstance(pattern, str) and re.compile(pattern).groups == 1
        except re.error:
            valid_pattern = False
        if (type(profile.get("counted_report_exit")) is not int or
                profile["counted_report_exit"] != 2 or not valid_pattern):
            raise ValueError("expected the report exit code and one capture for its total")
    return profile


def evidence_profile(profile: dict) -> tuple[dict, list[Path]]:
    """Use explicit files for library arguments and collect private dependencies."""
    declared = profile.get("dependency_files", {})
    files = set(declared.values())
    arguments = list(profile["arguments"])
    libraries = []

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
        if option in LIBRARY_LIST_OPTIONS:
            libraries.append(index - 1 if separator else index)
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
                libraries.append(index)
                arguments[index] = resolve(option, arguments[index])
                index += 1
    if "hdl_counter_library" in profile:
        if len(libraries) != 1:
            raise ValueError("the counter library replaces exactly one --lib or --library")
        files.add(profile["hdl_counter_library"])
        profile = {**profile, "_library_index": libraries[0]}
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


def test_arguments(test: Path, fields: dict, profile: dict) -> tuple[list[str], list[str]]:
    """Keep the shared profile immutable across concurrent tests."""
    if "hdl_counter_library" in profile and "_library_index" not in profile:
        profile, _ = evidence_profile(profile)
    args = list(profile["arguments"])
    extra = suite_results.run_args(test)
    if profile["uvm_mode"] != "pinned":
        return args, extra
    if "should_fail_because" in fields and "negative_test_flag" in profile:
        args.append(profile["negative_test_flag"])
    if fields.get("uvm_cmdline_backend") == "vpi" and "cmdline_dash_prefix" in profile:
        forwarded = []
        for arg in extra:
            if arg.startswith("-"):
                forwarded.append(profile["cmdline_dash_prefix"])
            forwarded.append(arg)
        extra = forwarded
    if ("hdl_counter_library" in profile and fields.get("uvm_hdl_backend") == "vpi" and
            re.search(r'^\s*import\s+"DPI-C"\s+function\s+void\s+uvm_test_hdl_reset_counts\s*\(',
                      test.read_text(encoding="utf-8"), re.MULTILINE)):
        # Replacing every VPI library would also change ordinary force/release tests.
        i = profile["_library_index"]
        option, sep, _ = args[i].partition("=")
        prefix = option + sep if option in LIBRARY_LIST_OPTIONS else ""
        args[i] = prefix + profile["hdl_counter_library"]
    return args, extra


def report_exits() -> dict[str, dict[str, int]]:
    """Read the version-specific exceptions to an expected zero exit."""
    data = uvm_reports.load(REPORT_EXITS)
    if (not isinstance(data, dict) or data.get("schema") != 1 or
            data.get("uvm") != uvm_common.lock()["version"] or
            not isinstance(data.get("tests"), dict)):
        raise ValueError("invalid report expectations for the pinned library")
    for entry in data["tests"].values():
        if not isinstance(entry, dict) or not entry or ("count_only" in entry and len(entry) != 1):
            raise ValueError("empty report expectation")
        for prefix, n in entry.items():
            if (type(n) is not int or n <= 0 or
                    not (prefix == "count_only" or re.match(r"^UVM_(ERROR|FATAL) \[[^]]+\]", prefix))):
                raise ValueError("invalid report expectation")
    return data["tests"]


def counted_reports_match(messages: str, pattern: str, expected: dict[str, int]) -> bool:
    """Check the simulator's total independently of the UVM report lines.

    Ignore the report server's summary lines. The count-only test checks
    its own error and quit counts in the required UT output.
    """
    totals = []
    found = Counter()
    for line in messages.splitlines():
        match = re.fullmatch(pattern, line)
        if match:
            totals.append(match.group(1))
            continue
        line = line.lstrip()
        summary = re.fullmatch(r"(UVM_ERROR|UVM_FATAL)\s*:\s*(\d+)\s*", line)
        if summary:
            maximum = sum(n for prefix, n in expected.items() if prefix.startswith(summary[1]))
            if summary[1] == "UVM_ERROR":
                maximum += expected.get("count_only", 0)
            if int(summary[2]) > maximum:
                return False
            continue
        if re.match(r"error:", line, re.I):
            # A missing HDL object may also be diagnosed by the native VPI
            # lookup. Require the very same path in the declared UVM report.
            lookup = re.search(r"\bvpi_handle_by_name\b.*?\b(\w+(?:\.\w+)+)(?=\s|$)", line)
            if not lookup or not any(prefix.startswith("UVM_ERROR [UVM/DPI/HDL_") and
                                     prefix.endswith(f"({lookup[1]})") for prefix in expected):
                return False
            continue
        if re.match(r"(?:\[(?:ERROR|FATAL)\]|\$(?:error|fatal)\b|fatal:)", line, re.I):
            return False
        if not re.match(r"^UVM_(ERROR|FATAL)\b", line):
            continue
        report = re.match(r"^(UVM_ERROR|UVM_FATAL) .*?(\[[^]]+\].*)$", line)
        if not report:
            return False
        text = f"{report[1]} {report[2]}"
        matches = [prefix for prefix in expected if text.startswith(prefix)]
        if len(matches) != 1:
            return False
        found[matches[0]] += 1
    visible = {prefix: n for prefix, n in expected.items() if prefix != "count_only"}
    return bool(expected) and found == visible and totals == [str(sum(expected.values()))]


def run(test: Path, simulator: str, profile: dict, *, timeout: int = 300,
        exits: dict[str, dict[str, int]] | None = None) -> tuple[str, str]:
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
    arguments, extra = test_arguments(test, fields, profile)
    with tempfile.TemporaryDirectory() as tmp:
        try:
            result = subprocess.run(
                [simulator, *arguments,
                 *[f"+incdir+{d}" for d in includes],
                 *[f"+define+{d}" for d in [*uvm_common.defines(test),
                                            *suite_results.defines(test)]],
                 *(["-top", top] if top else []), *map(str, sources),
                 str(test.resolve()), *extra],
                capture_output=True, text=True, errors="replace", cwd=tmp,
                env={**os.environ, **profile["environment"]}, timeout=timeout)
        except subprocess.TimeoutExpired:
            return "fail", "timed out"
        except (OSError, ValueError):
            return "fail", "could not start the simulator"
    if result.returncode < 0:
        return "fail", f"crashed (signal {-result.returncode})"
    messages = ANSI.sub("", result.stdout + "\n" + result.stderr)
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
    code = result.returncode
    if (pinned and exits and fields.get("expected_exit") == "0" and
            code == profile.get("counted_report_exit")):
        try:
            expected = exits.get(suite_results.test_id(test))
        except ValueError:
            expected = None  # An external test cannot use suite-specific exceptions.
        if expected and counted_reports_match(messages, profile["report_count_pattern"], expected):
            code = 0
    why = suite_results.judge_run(test, code, messages)
    return ("fail" if why else "pass"), why


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--simulator", required=True, help="private simulator executable")
    ap.add_argument("--profile", required=True, type=Path, help="private JSON profile")
    ap.add_argument("-j", "--jobs", type=int, default=1)
    ap.add_argument("--seed", type=int, help="explicit seed for a mergeable result record")
    ap.add_argument("--timeout", type=int, default=300, help="seconds per test (default: 300)")
    ap.add_argument("--json", type=Path)
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()
    if args.jobs < 1:
        ap.error("--jobs must be at least 1")
    if args.timeout < 1:
        ap.error("--timeout must be at least 1")
    exe = shutil.which(args.simulator)
    if exe is None:
        ap.error("cannot find the private simulator executable")
    exe = str(Path(exe).resolve())
    try:
        profile_bytes = args.profile.read_bytes()
        profile = parse_profile(profile_bytes)
        if args.seed is not None:
            if any(arg.partition("=")[0] in ("--seed", "-seed", "--")
                   for arg in profile["arguments"]):
                ap.error("use --seed only with a seed-free profile without an option terminator")
            profile["arguments"].extend(["--seed", str(args.seed)])
        binary_hash = hashlib.sha256(Path(exe).read_bytes()).hexdigest()
        library = library_state(profile)
        if args.json or profile.get("dependency_files") or "hdl_counter_library" in profile:
            profile, dependencies = evidence_profile(profile)
            dependency_hashes = dependency_state(dependencies)
        options = {}
        if args.timeout != 300:
            options["timeout"] = args.timeout
        if "counted_report_exit" in profile:
            report_hash = hashlib.sha256(REPORT_EXITS.read_bytes()).hexdigest()
            options["exits"] = report_exits()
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
        results = pool.map(lambda t: run(t, exe, profile, **options), tests)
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
                       or ("exits" in options and
                           hashlib.sha256(REPORT_EXITS.read_bytes()).hexdigest() != report_hash)
                       or dependency_state(dependencies) != dependency_hashes)
        except (OSError, ValueError):
            changed = True
        if changed:
            print("Executable, profile, reports, UVM library or dependency changed; results discarded.",
                  file=sys.stderr)
            return 2
        pinned = profile["uvm_mode"] == "pinned"
        configuration = {"test_uvm": uvm_common.lock()["version"],
                         "uvm_source": profile["uvm_mode"], "uvm_pinned": pinned,
                         "binary_sha256": binary_hash, "profile_sha256": profile_hash,
                         "dependency_sha256": dependency_hashes,
                         "timeout_seconds": args.timeout,
                         **({"seed": args.seed} if args.seed is not None else {}),
                         **({"report_exits_sha256": report_hash} if "exits" in options else {}),
                         **library}
        suite_results.write(args.json, "ghost", "Ghost", f"private build {binary_hash[:12]}",
                            statuses, inputs=inputs, runner_sha256=runner_hash,
                            configuration=configuration)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
