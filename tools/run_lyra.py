#!/usr/bin/env python3
"""Runs the tests with Lyra and compares the observed lines of each test with
its expected output.

Usage:
    python3 tools/run_lyra.py [--lyra PATH] [--cxx PATH] [-j N] [--timeout SECONDS]
                              [--json FILE] [TEST ...]

This runner has not yet run against a Lyra build. Its commands, messages and
exit codes come from Lyra's documentation and command-line source at commit
3bdf49ae (Apache-2.0 WITH LLVM-exception); check them with one test before a
measurement (HANDOFF.md, "Issue #1").

With no TEST arguments, runs every test. Lyra builds a design into a native
program with a host C++ compiler and runs it on x86-64 Linux. Each test is
built in its own temporary directory as `lyra build --cxx <cxx> --cache-dir
<tmp>/cache -o <tmp>/sim --timescale 1ns/1ps -I<uvm>/src -D<macro>...
[--top <top>] <uvm>/src/uvm_pkg.sv <sources> <test>.sv`, with the pinned UVM
library and its macros (see tools/uvm_common.py), and the program is run as
`<tmp>/sim <args>`. The C++ compiler is named with --cxx, so that the one the
record names is the one that built the program, and the cache directory is
the test's own, so that no program of an earlier run is reused. The default
time scale is the one that tools/run_verilator.py passes: the library's
package declares no time unit, and 1800-2023 3.14.2.3 makes it an error when
only some design elements specify one. Only the lines that begin with "UT: "
are compared (docs/testing.md, "What is observed"), with the generic
:expected_stdout: of the test: a field written for another simulator is never
a substitute.

Lyra reads the sources through slang. A test that coverage/slang_frontend.json
lists with the reason single-unit also gets `--single-unit`, as in
tools/run_kirimasim.py; the other tests keep one unit for each file.

A test with `:uvm_dpi: yes` is not run and is reported as unsupported: it
needs the library's DPI-C and VPI code, and this runner passes no DPI back
end. Lyra reports a construct it does not carry out yet as "error: ... is not
yet supported"; a test whose first error has that form, before the design
printed observed lines, is reported as unsupported. Lyra ends a build with
exit code 2 when the compiler itself failed, which fails the test. A test
with `:should_fail_because:` matches when the build rejects it with an error
at the place `:expected_stderr_regex:` names. The exit code and standard error
of a run are checked against `:expected_exit:` and `:expected_stderr_regex:`
(see tools/suite_results.py); without `:expected_exit:`, the run must end with
exit code 0. A default-server line that begins with `UVM_ERROR ` or
`UVM_FATAL ` fails the test unless coverage/uvm_reports.json declares that
severity for it.

Lyra documents no option that sets the root random seed of a run, so this
runner has no --seed and every run uses Lyra's own.

With --json, the result of every test is also written to FILE in the form
that tools/suite_results.py describes. The record identifies Lyra and the C++
compiler by SHA-256 and version, the machine, the locked UVM and the runner's
configuration, including the per-test timeout, which covers the build and the
run together. A change to them during the run yields exit code 2 and no new
record. Exits with 1 if a test does not match or is unsupported.
"""

import argparse
import concurrent.futures
import hashlib
import json
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import fetch_uvm
import suite_results
import uvm_common

TIMESCALE = "1ns/1ps"
DEFAULT_TIMEOUT = 600
COMPILER_FAILURE = 2
NO_DPI = "this runner passes no DPI back end"
UNSUPPORTED = re.compile(r"\berror: (.* is not yet supported)")
ANY_ERROR = re.compile(r"\berror: ")
FRONTEND = suite_results.ROOT / "coverage" / "slang_frontend.json"
DECLARATIONS = suite_results.ROOT / "coverage" / "uvm_reports.json"
REPORT = re.compile(r"^(UVM_ERROR|UVM_FATAL)(?! :) ")


def single_unit_tests() -> set[str]:
    """The tests that need every file in one compilation unit."""
    if not FRONTEND.is_file():
        return set()
    tests = json.loads(FRONTEND.read_text(encoding="utf-8")).get("tests", {})
    return {name for name, entry in tests.items() if entry.get("reason") == "single-unit"}


def load_declarations() -> dict:
    """The tests that may print a default-server error or fatal, or {}."""
    if not DECLARATIONS.is_file():
        return {}
    return json.loads(DECLARATIONS.read_text(encoding="utf-8")).get("tests", {})


def digest_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "missing"


def evidence_configuration(lyra: Path, cxx: Path) -> dict:
    """The build and settings shared by all tests in a result record."""
    lock = uvm_common.lock()
    library_sha256, files = fetch_uvm.digest(uvm_common.library_dir())
    if (library_sha256, files) != (lock["content_sha256"], lock["files"]):
        raise ValueError("the UVM library differs from the lock")
    return {
        "binary_sha256": digest_of(lyra),
        "cxx_sha256": digest_of(cxx),
        "cxx_version": suite_results.tool_version([str(cxx), "--version"]),
        "machine": f"{platform.system()} {platform.machine()}",
        "timescale": TIMESCALE,
        "uvm": lock["version"],
        "uvm_commit": lock["commit"],
        "uvm_content_sha256": library_sha256,
        "uvm_reports": digest_of(DECLARATIONS),
        "slang_frontend_sha256": digest_of(FRONTEND),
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


def first_error(messages: str) -> str:
    return next((l.strip() for l in messages.splitlines() if ANY_ERROR.search(l)), "")


def short(line: str) -> str:
    """A diagnostic without the absolute path of the checkout."""
    return line.replace(str(suite_results.ROOT) + "/", "")


def run(test: Path, lyra: str, cxx: str, declarations: dict | None = None,
        single_unit: bool = False, *,
        timeout_seconds: int = DEFAULT_TIMEOUT) -> tuple[str, str]:
    """The status of the test (pass, fail or unsupported) and the reason."""
    problem = uvm_common.version_problem(test)
    if problem:
        return "fail", problem
    fields = suite_results.header(test)
    if fields.get("uvm_dpi") == "yes":
        return "unsupported", NO_DPI
    sources, include_dirs = suite_results.files(test)
    top = suite_results.top_module(test)
    deadline = time.monotonic() + timeout_seconds
    with tempfile.TemporaryDirectory() as tmp:
        program = Path(tmp) / "sim"
        try:
            b = subprocess.run(
                [lyra, "build", "--cxx", cxx, "--cache-dir", str(Path(tmp) / "cache"),
                 "-o", str(program), "--timescale", TIMESCALE,
                 *(["--single-unit"] if single_unit else []),
                 *[f"-I{d}" for d in [*uvm_common.include_dirs(), *include_dirs]],
                 *[f"-D{d}" for d in [*uvm_common.defines(test), *suite_results.defines(test)]],
                 *(["--top", top] if top else []), *map(str, uvm_common.sources()),
                 *map(str, sources), str(test.resolve())],
                capture_output=True, text=True, errors="replace", cwd=tmp,
                stdin=subprocess.DEVNULL, timeout=timeout_seconds)
        except subprocess.TimeoutExpired:
            return "fail", "timed out"
        messages = b.stdout + "\n" + b.stderr
        first = first_error(messages)
        if b.returncode < 0:
            return "fail", f"compiler crashed (signal {-b.returncode})"
        if b.returncode == COMPILER_FAILURE:
            return "fail", "compiler failed" + (f": {short(first)}" if first else "")
        if b.returncode != 0 or not program.is_file():
            unsupported = UNSUPPORTED.search(first)
            if unsupported:
                return "unsupported", short(unsupported.group(1))
            if "should_fail_because" in fields:
                ok, why = suite_results.judge_illegal(test, False, messages)
                return ("pass" if ok else "fail"), short(why)
            return "fail", "compilation failed" + (f": {short(first)}" if first else "")
        if "should_fail_because" in fields:
            ok, why = suite_results.judge_illegal(test, True, messages)
            return ("pass" if ok else "fail"), why
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return "fail", "timed out"
        try:
            r = subprocess.run(
                [str(program), *suite_results.run_args(test)],
                capture_output=True, text=True, errors="replace", cwd=tmp,
                stdin=subprocess.DEVNULL, timeout=remaining)
        except subprocess.TimeoutExpired:
            return "fail", "timed out"
    ran = bool(uvm_common.observed(r.stdout))
    first = first_error(r.stderr)
    unsupported = UNSUPPORTED.search(first)
    if unsupported and not ran and r.returncode != 0:
        return "unsupported", short(unsupported.group(1))
    if r.returncode < 0:
        return "fail", f"crashed (signal {-r.returncode})"
    want = suite_results.expected_output(test)
    if want is None:
        return "fail", "no :expected_stdout:"
    got = uvm_common.observed(r.stdout)
    if got != want:
        return "fail", "output differs" + (f" (exit {r.returncode})" if r.returncode else "") + (
            f": {short(first)}" if first and not ran else ": " + suite_results.first_difference(got, want))
    if "expected_exit" not in fields and r.returncode != 0:
        return "fail", "unexpected nonzero exit code"
    why = suite_results.judge_run(test, r.returncode, r.stdout + r.stderr)
    if not why:
        why = undeclared_report(test, r.stdout, declarations or {})
    return ("fail" if why else "pass"), why


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lyra", default="lyra", help="Lyra executable")
    ap.add_argument("--cxx", default="clang++",
                    help="host C++ compiler Lyra builds programs with (default: clang++)")
    ap.add_argument("-j", "--jobs", type=int, default=1, help="number of tests run at once")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                    help=("wall-clock limit in seconds per test, build and run together "
                          f"(default: {DEFAULT_TIMEOUT})"))
    ap.add_argument("--json", type=Path, default=None, help="also write the results to this file")
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()
    if args.timeout < 1:
        ap.error("--timeout must be a positive number of seconds")

    found = {}
    for name, given in (("lyra", args.lyra), ("cxx", args.cxx)):
        path = shutil.which(given)
        if path is None:
            ap.error(f"cannot find {given}")
        found[name] = Path(path).resolve()   # the tests run in other directories
    exe, cxx = found["lyra"], found["cxx"]

    tests = args.tests or suite_results.find_tests()
    if args.json:
        try:
            configuration = evidence_configuration(exe, cxx)
        except (OSError, ValueError) as problem:
            ap.error(f"cannot verify result configuration: {problem}")
        version = suite_results.tool_version([str(exe), "--version"])
    declarations = load_declarations()
    one_unit = single_unit_tests()
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("lyra") if args.json else None
    failed = unsupported = 0
    statuses = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(t, str(exe), str(cxx), declarations,
                                         suite_results.test_id(t) in one_unit,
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
          + (f"; {unsupported} use what Lyra does not support yet" if unsupported else ""))
    if args.json:
        try:
            changed = evidence_configuration(exe, cxx) != configuration
        except (OSError, ValueError):
            changed = True
        if changed:
            print("Lyra, the C++ compiler, the UVM library or the runner configuration changed. "
                  "No result record was written.", file=sys.stderr)
            return 2
        configuration["timeout_seconds"] = args.timeout
        suite_results.write(args.json, "lyra", "lyra", version, statuses,
                            inputs=inputs, runner_sha256=runner_hash, configuration=configuration)
    return 1 if failed or unsupported else 0


if __name__ == "__main__":
    sys.exit(main())
