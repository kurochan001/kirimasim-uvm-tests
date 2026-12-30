#!/usr/bin/env python3
"""Runs the tests with Verilator and compares the observed lines of each test
with its expected output.

Usage:
    python3 tools/run_verilator.py [--verilator PATH] [--seed N | --seeds N ...] [--all] [-j N]
                                   [--build-jobs N] [--json FILE] [--any-release] [TEST ...]

With no TEST arguments, runs the tests whose `:oracle:` lists verilator@5.054;
with --all, every test that does not depend on x or z values
(`:fourstate: no`), as Verilator is a two-state simulator. Each test is built
with the pinned UVM library (see tools/uvm_common.py) by `verilator --binary
--timing`, and run with random initial values and the given seed, so a test
that depended on uninitialized values shows up as a difference. --build-jobs
is passed to Verilator as -j (0, the default, lets it use every hardware
thread for the C++ build of a model).
With --seeds, each model is built once and run in a fresh process for each
seed. Every seed must match for the test to pass.

The model of a UVM test is large, so Verilator builds it with a precompiled
header, which records the absolute path of the build directory. ccache would
return such a header built in another directory and break the build, so the
runner removes OBJCACHE from the environment of the build.

Only the lines that begin with "UT: " are compared (README.md, "What is
observed"). The exit code and messages are checked against `:expected_exit:`
and `:expected_stderr_regex:`; a test with `:should_fail_because:` matches
when Verilator rejects it with an error at the place that
`:expected_stderr_regex:` names.

Every model is built with `--timescale 1ns/1ps`. A default-server line that
begins with `UVM_ERROR ` or `UVM_FATAL ` fails the test unless
coverage/uvm_reports.json declares that severity for it. A replacement report
server or a catcher that suppresses the line is not seen. The declarations
file is not an input fingerprint; its SHA-256 is recorded in the result
configuration.

The runner stops unless `verilator --version` reports release 5.054, the
release that the tags name. --any-release measures with another release for a
survey; its results record that release and are not evidence for a tag.

A test whose `:oracle:` does not list verilator@5.054 is reported as a known
difference when it does not match, and does not make the run fail. With
--json, the result of every test is also written to FILE in the form that
tools/suite_results.py describes. Exits with 1 if a test recorded with
Verilator does not match.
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

ROOT = Path(__file__).resolve().parent.parent
RELEASE = "5.054"
ORACLE = f"verilator@{RELEASE}"
TIMESCALE = "1ns/1ps"
DECLARATIONS = ROOT / "coverage" / "uvm_reports.json"
REPORT = re.compile(r"^(UVM_ERROR|UVM_FATAL)(?! :) ")
# Verilator stops the run at the first $error unless told to allow more; the
# standard has $error report the error and the run go on (1800-2023 20.10).
ERROR_LIMIT = 1000000

def without_checkout(reason: str) -> str:
    """The reason without the path of this checkout, which Verilator prints
    for an error in an included file, so that a local record holds no
    home directory."""
    for root in dict.fromkeys((str(uvm_common.ROOT), str(uvm_common.ROOT.resolve()))):
        reason = reason.replace(root + os.sep, "")
    return reason



def load_declarations() -> dict:
    """The tests that may print a default-server error or fatal, or {}."""
    if not DECLARATIONS.is_file():
        return {}
    return json.loads(DECLARATIONS.read_text(encoding="utf-8")).get("tests", {})


def declarations_digest() -> str:
    """The evidence link for the declarations, which are not an input."""
    return (hashlib.sha256(DECLARATIONS.read_bytes()).hexdigest()
            if DECLARATIONS.is_file() else "missing")


def evidence_configuration(verilator: str) -> dict:
    """Identify the installed driver, compiler and checked UVM tree for a pair."""
    driver = shutil.which(verilator)
    if driver is None:
        raise ValueError(f"cannot find {verilator}")
    driver = Path(driver).resolve()
    compiler = driver.with_name("verilator_bin")
    digest = hashlib.sha256(driver.read_bytes())
    if compiler.is_file():
        digest.update(hashlib.sha256(compiler.read_bytes()).digest())
    lock = uvm_common.lock()
    library_sha256, files = fetch_uvm.digest(uvm_common.library_dir())
    if (library_sha256, files) != (lock["content_sha256"], lock["files"]):
        raise ValueError("the UVM library differs from the lock")
    return {"binary_sha256": digest.hexdigest(), "uvm": lock["version"],
            "uvm_commit": lock["commit"], "uvm_content_sha256": library_sha256,
            "uvm_reports": declarations_digest()}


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


def selected(tests: list[Path], everything: bool) -> list[Path]:
    two_state = [t for t in tests if suite_results.header(t).get("fourstate") == "no"]
    if everything:
        return two_state
    return [t for t in two_state if ORACLE in suite_results.header(t).get("oracle", "").split()]


def run(test: Path, verilator: str, seed: int, build_jobs: int, *,
        seeds: tuple[int, ...] | None = None,
        declarations: dict | None = None) -> tuple[bool, str]:
    problem = uvm_common.version_problem(test)
    if problem:
        return False, problem
    fields = suite_results.header(test)
    sources, include_dirs = suite_results.files(test)
    top = suite_results.top_module(test)
    with tempfile.TemporaryDirectory() as tmp:
        obj = Path(tmp) / "obj"
        b = subprocess.run(
            [verilator, "--binary", "--timing", "-j", str(build_jobs),
             "-Wno-fatal", "-Wno-lint", "-Wno-style",
             "--x-assign", "unique", "--x-initial", "unique",
             "--timescale", TIMESCALE,
             *[f"-I{d}" for d in [*uvm_common.include_dirs(), *include_dirs]],
             *[f"-D{d}" for d in [*uvm_common.defines(test), *suite_results.defines(test)]],
             *(["--top-module", top] if top else []), "-Mdir", str(obj), "--prefix", "Vt",
             *map(str, uvm_common.sources()), *map(str, sources), str(test)],
            capture_output=True, text=True, errors="replace",
            env={k: v for k, v in os.environ.items() if k != "OBJCACHE"})
        if "should_fail_because" in fields:
            return suite_results.judge_compile_rejection(test, b.returncode, b.stdout + b.stderr)
        if b.returncode != 0:
            err = [l for l in b.stderr.splitlines() if l.startswith("%Error")]
            compiler = [l for l in (b.stdout + b.stderr).splitlines() if ": error: " in l]
            return False, "build failed: " + (compiler[0] if compiler else err[0] if err else "")
        want = suite_results.expected_output(test, "verilator")
        if want is None:
            return False, "no :expected_stdout:"
        for current_seed in seeds if seeds is not None else (seed,):
            try:
                r = subprocess.run([str(obj / "Vt"), "+verilator+rand+reset+2",
                                    f"+verilator+seed+{current_seed}",
                                    f"+verilator+error+limit+{ERROR_LIMIT}",
                                    *suite_results.run_args(test)],
                                   capture_output=True, text=True, errors="replace", cwd=tmp,
                                   timeout=300)
            except subprocess.TimeoutExpired:
                return False, f"seed {current_seed}: timed out"
            if r.returncode < 0:
                return False, f"seed {current_seed}: crashed (signal {-r.returncode})"
            got = uvm_common.observed(r.stdout)
            if got != want:
                return False, f"seed {current_seed}: output differs: " + (
                    suite_results.first_difference(got, want))
            if "expected_exit" not in fields and r.returncode != 0:
                return False, f"seed {current_seed}: unexpected nonzero exit code"
            why = suite_results.judge_run(test, r.returncode, r.stdout + r.stderr)
            if why:
                return False, f"seed {current_seed}: {why}"
            why = undeclared_report(test, r.stdout, declarations or {})
            if why:
                return False, f"seed {current_seed}: {why}"
    return True, ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--verilator", default="verilator", help="verilator executable")
    seed_options = ap.add_mutually_exclusive_group()
    seed_options.add_argument("--seed", type=int, default=1, help="seed for random initial values")
    seed_options.add_argument("--seeds", type=int, nargs="+", help="build once, run each seed")
    ap.add_argument("--all", action="store_true",
                    help="run every two-state test, not only those recorded with Verilator")
    ap.add_argument("-j", "--jobs", type=int, default=1, help="number of tests run at once")
    ap.add_argument("--build-jobs", type=int, default=0,
                    help="parallel jobs of the C++ build of a model (0: every hardware thread)")
    ap.add_argument("--json", type=Path, default=None, help="also write the results to this file")
    ap.add_argument("--any-release", action="store_true",
                    help=f"measure with a release other than {RELEASE}, for a survey")
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()
    if args.jobs < 1 or args.build_jobs < 0:
        ap.error("--jobs must be positive and --build-jobs must be nonnegative")
    version = suite_results.tool_version([args.verilator, "--version"])
    if not args.any_release and not version.startswith(f"Verilator {RELEASE} "):
        ap.error(f"the tags name Verilator {RELEASE}, and {args.verilator} is {version!r}; "
                 "use --any-release for a survey")

    tests = args.tests or selected(suite_results.find_tests(), args.all)
    declarations = load_declarations()
    if args.json:
        try:
            configuration = evidence_configuration(args.verilator)
        except (OSError, ValueError) as problem:
            ap.error(str(problem))
    failed = known = 0
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("verilator") if args.json else None
    statuses = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(t, args.verilator, args.seed, args.build_jobs,
                                        seeds=tuple(args.seeds) if args.seeds else None,
                                        declarations=declarations), tests)
        for t, (ok, why) in zip(tests, results):
            why = without_checkout(why)
            name = suite_results.test_id(t)
            recorded = ORACLE in suite_results.header(t).get("oracle", "").split()
            if not recorded:
                known += 1
                if not ok:
                    print(f"KNOWN {name}: the expected output is not from Verilator {RELEASE}",
                          flush=True)
            elif not ok:
                failed += 1
                print(f"FAIL {name}: {why}", flush=True)
            statuses[name] = ("pass" if ok else "fail" if recorded else "known", why)
    print(f"{len(tests) - known - failed}/{len(tests) - known} tests match"
          + (f"; {known} other tests not counted" if known else ""))
    if args.json:
        try:
            if evidence_configuration(args.verilator) != configuration:
                ap.error("the Verilator build, UVM library or declarations changed")
        except (OSError, ValueError) as problem:
            ap.error(str(problem))
        suite_results.write(args.json, "verilator", "Verilator",
                            version, statuses,
                            inputs=inputs, runner_sha256=runner_hash,
                            configuration={**({"seeds": args.seeds} if args.seeds
                                              else {"seed": args.seed}),
                                           **configuration})
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
