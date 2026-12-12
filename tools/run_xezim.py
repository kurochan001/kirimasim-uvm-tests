#!/usr/bin/env python3
"""Runs the tests with Xezim and compares the observed lines of each test with
its expected output.

Usage:
    python3 tools/run_xezim.py [--xezim PATH] [--revision COMMIT] [-j N]
                               [--seed N] [--timeout SECONDS] [--json FILE] [TEST ...]

Xezim (https://github.com/aionhw/xezim, Apache-2.0) preprocesses, elaborates
and simulates a design in one command. Its options come from its README, user
guide, UVM guide and `xezim --help`; its messages and exit codes were checked
against a build of commit d79a26a4 (0.11.7) on 2026-12-11, which ran every test
once on ubuntu-24.04 (docs/testing.md, "Xezim").

With no TEST arguments, runs every test. Each test is run in its own
temporary directory as `xezim --no-cache --timescale 1ns/1ps --max-time 1000000000s
-I <dir>... -D <macro>... [-s <top>] <uvm>/src/uvm_pkg.sv <sources> <test>.sv
[+seed=N] <args>`, with the pinned UVM library and its macros (see tools/uvm_common.py),
UVM_NO_DPI among them. Xezim's own -uvm option, which adds the library that
the environment variable XEZIM_UVM_DIR names, is not used, so that the library
is the pinned one. Xezim's design cache is off by default; --no-cache keeps it
off even where XEZIM_ENABLE_CACHE is set, so that no run reuses a design that
an earlier run stored. --timescale gives
the design elements without a time scale of their own the default that
tools/run_verilator.py passes. Xezim stops a simulation at 100 ms unless
--max-time names another limit; the limit of 10^9 seconds lets a run end with
its own $finish, as it does with the other simulators, and the per-test
timeout still bounds the wall-clock time. Only the lines that begin with
"UT: " are compared (docs/testing.md, "What is observed"), with the generic
:expected_stdout: of the test: a field written for another simulator is never
a substitute.

A test with `:uvm_dpi: yes` is not run and is reported as unsupported: it
needs the library's DPI-C and VPI code, which this runner leaves out with
UVM_NO_DPI like the other runners. Xezim ends a run that it could not parse
or elaborate with exit code 1 and without the closing line "Simulation
finished at time N"; the checked build wrote such an error as "<file>:<line>:
<column>: error: ..." or "Simulation error: ...", the latter with a place
before the message, a place after it or none. A place after the message, as in
"Simulation error: <message> at <file>:<line>:<column> (...)", is the place of
the offending code, as one before it is; before the messages are checked or
quoted, the runner moves such a place to the front, giving "Simulation error:
<file>:<line>:<column>: <message> (...)", and changes nothing else. Xezim documents no form for a construct it does not support yet, and
the checked build printed none, so every such error fails the test: only the
tests that need DPI are unsupported. A test with `:should_fail_because:`
matches when Xezim stops before the simulation with an error at the place
`:expected_stderr_regex:` names. The exit code and standard error of a run are
checked against `:expected_exit:` and `:expected_stderr_regex:` (see
tools/suite_results.py); without `:expected_exit:`, the run must end with exit
code 0. A default-server line that begins with `UVM_ERROR ` or `UVM_FATAL `
fails the test unless coverage/uvm_reports.json declares that severity for it.

--seed passes `+seed=N`, the plusarg that Xezim documents for the seed of a
run. Without it, a run uses Xezim's default seed, which its help gives as 1.

With --json, the result of every test is also written to FILE in the form that
tools/suite_results.py describes. The record identifies Xezim by the SHA-256 of
its executable and by the first line of `xezim -V`, together with the
machine, the locked UVM and the runner's configuration, including the seed and
the per-test timeout. A change to any of these during the run yields exit code
2 and no new record. --revision records the commit the executable was built
from, as the person who built it gives it: the runner cannot check it.
Exits with 1 if a test does not match or is unsupported.
"""

import argparse
import concurrent.futures
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import fetch_uvm
import suite_results
import uvm_common

TIMESCALE = "1ns/1ps"
MAX_TIME = "1000000000s"
DEFAULT_TIMEOUT = 900
NO_DPI = "this runner passes no DPI back end"
SIMULATED = re.compile(r"^Simulation finished at time ", re.MULTILINE)
LOCATED_ERROR = re.compile(r"^\S+:\d+:\d+: error: ", re.MULTILINE)
TRAILING_PLACE = re.compile(r"^(Simulation error: )(.+?) at (\S+:\d+:\d+)(?=[\s(]|$)(.*)$",
                            re.MULTILINE)
ANY_ERROR = re.compile(r"\berror\b", re.IGNORECASE)
REVISION = re.compile(r"[0-9a-f]{7,40}")
DECLARATIONS = suite_results.ROOT / "coverage" / "uvm_reports.json"
REPORT = re.compile(r"^(UVM_ERROR|UVM_FATAL)(?! :) ")


def load_declarations() -> dict:
    """The tests that may print a default-server error or fatal, or {}."""
    if not DECLARATIONS.is_file():
        return {}
    return json.loads(DECLARATIONS.read_text(encoding="utf-8")).get("tests", {})


def digest_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "missing"


def evidence_configuration(xezim: Path) -> dict:
    """The build and settings shared by all tests in a result record."""
    lock = uvm_common.lock()
    library_sha256, files = fetch_uvm.digest(uvm_common.library_dir())
    if (library_sha256, files) != (lock["content_sha256"], lock["files"]):
        raise ValueError("the UVM library differs from the lock")
    return {
        "binary_sha256": digest_of(xezim),
        "machine": f"{platform.system()} {platform.machine()}",
        "timescale": TIMESCALE,
        "max_time": MAX_TIME,
        "uvm": lock["version"],
        "uvm_commit": lock["commit"],
        "uvm_content_sha256": library_sha256,
        "uvm_reports": digest_of(DECLARATIONS),
    }


def undeclared_report(test: Path, output: str, declarations: dict) -> str:
    """Why an output prints a severity the test does not declare, or ""."""
    try:
        entry = declarations.get(suite_results.test_id(test), {})
    except ValueError:
        entry = {}
    for severity, key in (("UVM_ERROR", "error"), ("UVM_FATAL", "fatal")):
        if entry.get(key):
            continue
        line = next((l for l in output.splitlines()
                     if l.startswith(severity + " ") and REPORT.match(l)), None)
        if line:
            match = re.match(r"^(UVM_ERROR|UVM_FATAL).*?\[([^\]]*)\]\s*(.*)$", line)
            text = (f"{match.group(1)} [{match.group(2)}] {match.group(3)}"
                    if match else line[:160])
            return f"undeclared {severity}: {text}"
    return ""


def short(line: str) -> str:
    """A diagnostic without the path of the checkout."""
    return line.replace(str(suite_results.ROOT) + "/", "")


def place_first(messages: str) -> str:
    """The messages with the place of each "Simulation error: <message> at
    <file>:<line>:<column><rest>" moved to the front, as "Simulation error:
    <file>:<line>:<column>: <message><rest>", the form of Xezim's other
    elaboration errors that name a place. The words are kept as Xezim wrote
    them; a line in another form is left as it is."""
    return TRAILING_PLACE.sub(r"\1\3: \2\4", messages)


def first_error(messages: str) -> str:
    located = LOCATED_ERROR.search(messages)
    if located:
        return messages[located.start():].splitlines()[0].strip()
    return next((l.strip() for l in messages.splitlines() if ANY_ERROR.search(l)), "")


def xezim_version(xezim: Path, binary_sha256: str) -> str:
    """What a record calls the build: the first line of `xezim -V` with the
    commit that its "git" line names, or the start of its SHA-256 when the
    build prints no version."""
    try:
        r = subprocess.run([str(xezim), "-V"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return f"build {binary_sha256[:12]}"
    lines = [l.strip() for l in (r.stdout or r.stderr).strip().splitlines()] if r.returncode == 0 else []
    if not lines or not lines[0]:
        return f"build {binary_sha256[:12]}"
    commit = next((l.split(" (")[0] for l in lines[1:] if l.startswith("git ")), "")
    return lines[0] + (f" ({commit})" if commit else "")


def command(test: Path, xezim: str, seed: int | None) -> list[str]:
    sources, include_dirs = suite_results.files(test)
    top = suite_results.top_module(test)
    return [xezim, "--no-cache", "--timescale", TIMESCALE, "--max-time", MAX_TIME,
            *(a for d in [*uvm_common.include_dirs(), *include_dirs] for a in ("-I", str(d))),
            *(a for d in [*uvm_common.defines(test), *suite_results.defines(test)]
              for a in ("-D", d)),
            *(["-s", top] if top else []), *map(str, uvm_common.sources()),
            *map(str, sources), str(test.resolve()),
            *([f"+seed={seed}"] if seed is not None else []), *suite_results.run_args(test)]


def run(test: Path, xezim: str, declarations: dict | None = None, *,
        seed: int | None = None, timeout_seconds: int = DEFAULT_TIMEOUT) -> tuple[str, str]:
    """The status of the test (pass, fail or unsupported) and the reason."""
    problem = uvm_common.version_problem(test)
    if problem:
        return "fail", problem
    fields = suite_results.header(test)
    if fields.get("uvm_dpi") == "yes":
        return "unsupported", NO_DPI
    with tempfile.TemporaryDirectory() as tmp:
        try:
            r = subprocess.run(command(test, xezim, seed), capture_output=True, text=True,
                               errors="replace", cwd=tmp, stdin=subprocess.DEVNULL,
                               timeout=timeout_seconds)
        except subprocess.TimeoutExpired:
            return "fail", "timed out"
    messages = place_first(r.stdout + "\n" + r.stderr)
    if r.returncode < 0:
        return "fail", f"crashed (signal {-r.returncode})"
    got = uvm_common.observed(r.stdout)
    simulated = bool(SIMULATED.search(messages)) or bool(got)
    first = first_error(messages)
    if not simulated and r.returncode != 0:
        if "should_fail_because" in fields:
            ok, why = suite_results.judge_illegal(test, False, messages)
            return ("pass" if ok else "fail"), short(why)
        return "fail", "elaboration failed" + (f": {short(first)}" if first else "")
    if "should_fail_because" in fields:
        ok, why = suite_results.judge_illegal(test, True, messages)
        return ("pass" if ok else "fail"), why
    want = suite_results.expected_output(test)
    if want is None:
        return "fail", "no :expected_stdout:"
    if got != want:
        return "fail", "output differs" + (f" (exit {r.returncode})" if r.returncode else "") + (
            f": {short(first)}" if first and not got else ": " + suite_results.first_difference(got, want))
    if "expected_exit" not in fields and r.returncode != 0:
        return "fail", "unexpected nonzero exit code" + (f": {short(first)}" if first else "")
    why = suite_results.judge_run(test, r.returncode, messages)
    if not why:
        why = undeclared_report(test, r.stdout, declarations or {})
    return ("fail" if why else "pass"), why


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--xezim", default="xezim", help="Xezim executable")
    ap.add_argument("--revision", default=None, metavar="COMMIT",
                    help=("commit the Xezim executable was built from, recorded as given: "
                          "the executable does not prove it"))
    ap.add_argument("-j", "--jobs", type=int, default=1, help="number of tests run at once")
    ap.add_argument("--seed", type=int, default=None,
                    help="root random seed, passed as +seed=N (default: Xezim's own)")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                    help=f"wall-clock limit in seconds per test (default: {DEFAULT_TIMEOUT})")
    ap.add_argument("--json", type=Path, default=None, help="also write the results to this file")
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()
    if args.timeout < 1:
        ap.error("--timeout must be a positive number of seconds")
    if args.revision is not None and not REVISION.fullmatch(args.revision):
        ap.error("--revision must be a commit hash of 7 to 40 lowercase hexadecimal digits")
    found = shutil.which(args.xezim)
    if found is None:
        ap.error(f"cannot find {args.xezim}")
    exe = Path(os.path.abspath(found))

    tests = args.tests or suite_results.find_tests()
    if args.json:
        try:
            configuration = evidence_configuration(exe)
        except (OSError, ValueError) as problem:
            ap.error(f"cannot verify result configuration: {problem}")
        version = xezim_version(exe, configuration["binary_sha256"])
    declarations = load_declarations()
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("xezim") if args.json else None
    failed = unsupported = 0
    statuses = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(t, str(exe), declarations, seed=args.seed,
                                         timeout_seconds=args.timeout), tests)
        for t, (status, why) in zip(tests, results):
            name = suite_results.test_id(t)
            if status == "unsupported":
                unsupported += 1
                print(f"UNSUPPORTED {name}: {why}", flush=True)
            elif status == "fail":
                failed += 1
                print(f"FAIL {name}: {why}", flush=True)
            statuses[name] = (status, why)
    print(f"{len(tests) - failed - unsupported}/{len(tests)} tests match"
          + (f"; {unsupported} need DPI, which this runner does not pass" if unsupported else ""))
    if args.json:
        try:
            changed = evidence_configuration(exe) != configuration
        except (OSError, ValueError):
            changed = True
        if changed:
            print("Xezim, the UVM library or the runner configuration changed. "
                  "No result record was written.", file=sys.stderr)
            return 2
        configuration["timeout_seconds"] = args.timeout
        if args.seed is not None:
            configuration["seed"] = args.seed
        if args.revision:
            configuration["revision"] = args.revision
        suite_results.write(args.json, "xezim", "xezim", version, statuses,
                            inputs=inputs, runner_sha256=runner_hash, configuration=configuration)
    return 1 if failed or unsupported else 0


if __name__ == "__main__":
    sys.exit(main())
