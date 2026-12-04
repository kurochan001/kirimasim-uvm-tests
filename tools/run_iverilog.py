#!/usr/bin/env python3
"""Runs the tests with an Icarus Verilog build (the official upstream or the
iverilog-uvm fork) and compares the observed lines of each test with its
expected output.

Usage:
    python3 tools/run_iverilog.py --variant {icarus,iverilog-uvm} [--iverilog PATH]
                                [--generation G] [-j N] [--seed N] [--timeout SECONDS]
                                [--json FILE] [TEST ...]

With no TEST arguments, runs every test. --variant names the build: icarus is
the official Icarus Verilog, iverilog-uvm is the separate fork that adds UVM
support. The runner checks the name against the build (only the fork offers
--uvm-home) and records it, so that the two are never reported under one name.
vvp is taken from the directory of iverilog, so that a compiler and a runtime
of different builds are not mixed.

Each test is compiled in its own temporary directory as
`iverilog -g<G> -o sim.vvp -I<uvm>/src -D<macro>... [-s <top>] timescale.sv
<uvm>/src/uvm_pkg.sv <sources> <test>.sv` and run as `vvp -n sim.vvp <args>`,
with the pinned UVM library and its macros (see tools/uvm_common.py). Both
variants get the same command: the fork's own UVM options (-uvm, --uvm-home,
--uvm-no-dpi) are not used, so that the library is the pinned one, compiled
with UVM_NO_DPI like in the other runners. iverilog has no option for a
default time scale; timescale.sv holds only `timescale 1ns/1ps, the default
time scale that tools/run_verilator.py passes, and comes first so that the
directive is in effect for the files after it, none of which declares one.
The generation is 2012 unless --generation names another one that the build
accepts. Without -u, which this runner does not pass, iverilog puts all the
files in one compilation unit, as `--single-unit` does for kirimasim. vvp -n
makes $stop end the run instead of waiting for input. Only the lines that begin with "UT: " are compared
(docs/testing.md, "What is observed"), with the generic :expected_stdout: of
the test: a field written for another simulator is never a substitute.

A test with `:uvm_dpi: yes` is not run and is reported as unsupported: it
needs the library's DPI-C and VPI code, and this runner passes no DPI back
end. A test whose first diagnostic is a "sorry:" message, the form in which
Icarus Verilog reports a construct it does not implement, is reported as
unsupported, unless the design printed observed lines first. A test with
`:should_fail_because:` matches when the compiler rejects it with an error at
the place `:expected_stderr_regex:` names; a compiler error elsewhere, such as
in the library, does not count. The exit code and standard error of a run are
checked against `:expected_exit:` and `:expected_stderr_regex:` (see
tools/suite_results.py); without `:expected_exit:`, the run must end with exit
code 0. A default-server line that begins with `UVM_ERROR ` or `UVM_FATAL `
fails the test unless coverage/uvm_reports.json declares that severity for it.

--seed passes `+ntb_random_seed=N` to vvp, the plusarg the iverilog-uvm fork
documents for its root random seed. The official build documents no seed
option, so --seed is refused with --variant icarus and its runs use the
default seed.

With --json, the result of every test is also written to FILE in the form
that tools/suite_results.py describes. The record identifies the build by
the SHA-256 of iverilog, vvp and every file of its lib/ivl directory, the
locked UVM and the runner's configuration, including the per-test timeout,
which covers the compilation and the run together. A change to the build,
library or configuration during the run yields exit code 2 and no new record.
Exits with 1 if a test does not match or is unsupported.
"""

import argparse
import concurrent.futures
import hashlib
import json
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

VARIANTS = ("icarus", "iverilog-uvm")
TIMESCALE = "1ns/1ps"
GENERATION = "2012"
DEFAULT_TIMEOUT = 300
NO_DPI = "this runner passes no DPI back end"
# iverilog prints "file:line: error: ...", "file:line: Error: ...",
# "file:line: syntax error" and "file:line: sorry: ..."; vvp prints
# "... sorry: ..." and "VVP error: ...". A warning that only mentions an
# error is not one.
DIAGNOSTIC = re.compile(r"\b(?:sorry|error):|\bsyntax error\b", re.IGNORECASE)
SORRY = re.compile(r"\bsorry: (.*)")
DECLARATIONS = suite_results.ROOT / "coverage" / "uvm_reports.json"
REPORT = re.compile(r"^(UVM_ERROR|UVM_FATAL)(?! :) ")


def load_declarations() -> dict:
    """The tests that may print a default-server error or fatal, or {}."""
    if not DECLARATIONS.is_file():
        return {}
    return json.loads(DECLARATIONS.read_text(encoding="utf-8")).get("tests", {})


def declarations_digest() -> str:
    """The evidence link for the declarations, which are not an input."""
    return (hashlib.sha256(DECLARATIONS.read_bytes()).hexdigest()
            if DECLARATIONS.is_file() else "missing")


def build_files(iverilog: Path) -> list[Path]:
    """The files of a build that decide what it does: the driver, the runtime
    and everything they load from lib/ivl (preprocessor, compiler, targets,
    VPI modules)."""
    prefix = iverilog.parent.parent
    library = prefix / "lib" / "ivl"
    return [iverilog, iverilog.parent / "vvp",
            *sorted(p for p in library.rglob("*") if p.is_file())]


def build_digest(iverilog: Path) -> str:
    digest = hashlib.sha256()
    prefix = iverilog.parent.parent
    for path in build_files(iverilog):
        digest.update(str(path.relative_to(prefix)).encode() + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def variant_of(iverilog: Path) -> str:
    """Which build an iverilog is: only the fork documents --uvm-home."""
    r = subprocess.run([str(iverilog), "-h"], capture_output=True, text=True,
                       errors="replace", timeout=60)
    return "iverilog-uvm" if "--uvm-home" in r.stdout + r.stderr else "icarus"


def evidence_configuration(iverilog: Path, variant: str, generation: str) -> dict:
    """The build and settings shared by all tests in a result record."""
    lock = uvm_common.lock()
    library_sha256, files = fetch_uvm.digest(uvm_common.library_dir())
    if (library_sha256, files) != (lock["content_sha256"], lock["files"]):
        raise ValueError("the UVM library differs from the lock")
    return {
        "variant": variant,
        "build_sha256": build_digest(iverilog),
        "generation": generation,
        "timescale": TIMESCALE,
        "uvm": lock["version"],
        "uvm_commit": lock["commit"],
        "uvm_content_sha256": library_sha256,
        "uvm_reports": declarations_digest(),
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


def first_diagnostic(messages: str) -> str:
    return next((l.strip() for l in messages.splitlines() if DIAGNOSTIC.search(l)), "")


def short(line: str) -> str:
    """A diagnostic without the absolute path of the checkout."""
    return line.replace(str(suite_results.ROOT) + "/", "")


def run(test: Path, iverilog: str, declarations: dict | None = None, *,
        generation: str = GENERATION, timeout_seconds: int = DEFAULT_TIMEOUT,
        seed: int | None = None) -> tuple[str, str]:
    """The status of the test (pass, fail or unsupported) and the reason."""
    problem = uvm_common.version_problem(test)
    if problem:
        return "fail", problem
    fields = suite_results.header(test)
    if fields.get("uvm_dpi") == "yes":
        return "unsupported", NO_DPI
    sources, include_dirs = suite_results.files(test)
    top = suite_results.top_module(test)
    vvp = str(Path(iverilog).parent / "vvp")
    deadline = time.monotonic() + timeout_seconds
    with tempfile.TemporaryDirectory() as tmp:
        scale = Path(tmp) / "timescale.sv"
        scale.write_text(f"`timescale {TIMESCALE}\n", encoding="utf-8")
        program = Path(tmp) / "sim.vvp"
        try:
            c = subprocess.run(
                [iverilog, f"-g{generation}", "-o", str(program),
                 *[f"-I{d}" for d in [*uvm_common.include_dirs(), *include_dirs]],
                 *[f"-D{d}" for d in [*uvm_common.defines(test), *suite_results.defines(test)]],
                 *(["-s", top] if top else []), str(scale), *map(str, uvm_common.sources()),
                 *map(str, sources), str(test.resolve())],
                capture_output=True, text=True, errors="replace", cwd=tmp,
                stdin=subprocess.DEVNULL, timeout=timeout_seconds)
        except subprocess.TimeoutExpired:
            return "fail", "timed out"
        compiled = c.returncode == 0 and program.is_file()
        first = first_diagnostic(c.stdout + "\n" + c.stderr)
        if not compiled:
            if c.returncode < 0:
                return "fail", f"compiler crashed (signal {-c.returncode})"
            sorry = SORRY.search(first)
            if sorry:
                return "unsupported", short(sorry.group(1).strip())
            if "should_fail_because" in fields:
                ok, why = suite_results.judge_illegal(test, False, c.stdout + "\n" + c.stderr)
                return ("pass" if ok else "fail"), short(why)
            return "fail", "compilation failed" + (f": {short(first)}" if first else "")
        if "should_fail_because" in fields:
            ok, why = suite_results.judge_illegal(test, True, c.stdout + "\n" + c.stderr)
            return ("pass" if ok else "fail"), why
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return "fail", "timed out"
        try:
            r = subprocess.run(
                [vvp, "-n", str(program), *suite_results.run_args(test),
                 *([f"+ntb_random_seed={seed}"] if seed is not None else [])],
                capture_output=True, text=True, errors="replace", cwd=tmp,
                stdin=subprocess.DEVNULL, timeout=remaining)
        except subprocess.TimeoutExpired:
            return "fail", "timed out"
    ran = bool(uvm_common.observed(r.stdout))
    first = first_diagnostic(r.stdout + "\n" + r.stderr)
    sorry = SORRY.search(first)
    if sorry and not ran and r.returncode != 0:
        return "unsupported", short(sorry.group(1).strip())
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
    ap.add_argument("--variant", required=True, choices=VARIANTS,
                    help="icarus (official Icarus Verilog) or iverilog-uvm (the UVM fork)")
    ap.add_argument("--iverilog", default="iverilog", help="iverilog executable of the build")
    ap.add_argument("--generation", default=GENERATION,
                    help=f"language generation passed as -g (default: {GENERATION})")
    ap.add_argument("-j", "--jobs", type=int, default=1, help="number of tests run at once")
    ap.add_argument("--seed", type=int,
                    help="root random seed, passed as +ntb_random_seed (iverilog-uvm only)")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                    help=("wall-clock limit in seconds per test, compilation and run together "
                          f"(default: {DEFAULT_TIMEOUT})"))
    ap.add_argument("--json", type=Path, default=None, help="also write the results to this file")
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()
    if args.timeout < 1:
        ap.error("--timeout must be a positive number of seconds")
    if args.seed is not None and args.variant != "iverilog-uvm":
        ap.error("--seed needs --variant iverilog-uvm: the official build documents no seed option")

    found = shutil.which(args.iverilog)
    if found is None:
        ap.error(f"cannot find {args.iverilog}")
    exe = Path(found).resolve()   # the tests run in other directories
    if not (exe.parent / "vvp").is_file():
        ap.error(f"no vvp beside {exe}")
    actual = variant_of(exe)
    if actual != args.variant:
        ap.error(f"{exe} is a build of {actual}, not {args.variant}")

    tests = args.tests or suite_results.find_tests()
    if args.json:
        try:
            configuration = evidence_configuration(exe, args.variant, args.generation)
        except (OSError, ValueError) as problem:
            ap.error(f"cannot verify result configuration: {problem}")
        version = suite_results.tool_version([str(exe), "-V"])
    declarations = load_declarations()
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("iverilog") if args.json else None
    failed = unsupported = 0
    statuses = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(t, str(exe), declarations, generation=args.generation,
                                         timeout_seconds=args.timeout, seed=args.seed), tests)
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
          + (f"; {unsupported} use what {args.variant} does not support yet" if unsupported else ""))
    if args.json:
        try:
            changed = evidence_configuration(exe, args.variant, args.generation) != configuration
        except (OSError, ValueError):
            changed = True
        if changed:
            print("The build, UVM library or runner configuration changed. "
                  "No result record was written.", file=sys.stderr)
            return 2
        configuration["timeout_seconds"] = args.timeout
        if args.seed is not None:
            configuration["seed"] = args.seed
        suite_results.write(args.json, "iverilog", args.variant, version, statuses,
                            inputs=inputs, runner_sha256=runner_hash, configuration=configuration)
    return 1 if failed or unsupported else 0


if __name__ == "__main__":
    sys.exit(main())
