#!/usr/bin/env python3
"""Runs a runner of this suite with another locked UVM release.

Usage:
    python3 tools/run_with_uvm.py --lock third_party/uvm-2020.3.1.lock \\
        tools/run_kirimasim.py [arguments of the runner ...]

The tests are written for the pinned release (third_party/uvm.lock), and
their :uvm: header names it. This script makes tools/uvm_common.py use the
release that --lock names instead (tools/fetch_uvm.py --lock fetches it into
third_party/uvm/<version>/), accepts the tests written for the pinned
release, and then runs the runner unchanged, with the arguments that follow
it. The runner's record names the release it used in its configuration (uvm,
uvm_commit and uvm_content_sha256), which is how a record of another release
is told apart; its runner fingerprint and the input fingerprints of its tests
are those of an ordinary run, which the files they cover are.

Until December 13, 2026, the Nightly workflow ran kirimasim and
iverilog-uvm this way with UVM 2020.3.2 beside the pinned 2020.3.1, and the
WSL2 machine ran Verilator this way before 2020.3.2 became the pinned
release. third_party/uvm-2020.3.1.lock keeps the earlier release for a local
comparison. The expectations and the cause record (coverage/known_causes.json)
stay those of the pinned release.

tools/run_verilator.py is accepted too, for the measurement before a move of
the pinned release: its record names the release in "uvm", and it is not
evidence for an oracle tag, which names the pinned release. tools/run_lyra.py
and tools/run_ghost.py are not accepted: Ghost checks the :uvm: of a test
against the lock itself, and both are measured with the pinned release.
"""

import argparse
import runpy
import sys
from pathlib import Path

import suite_results
import uvm_common

RUNNERS = ("run_kirimasim.py", "run_iverilog.py", "run_verilator.py")


def use_lock(path: Path) -> dict:
    """Make tools/uvm_common.py use the release of the lock at path, and
    return that lock."""
    pinned = uvm_common.lock()["version"]
    uvm_common.LOCK = path.resolve()
    alternate = uvm_common.lock()

    def version_problem(test: Path) -> str:
        want = suite_results.header(test).get("uvm")
        if want not in (pinned, alternate["version"]):
            return (f"the test asks for UVM {want}; the pinned library is {pinned} "
                    f"and this run uses {alternate['version']}")
        if not (uvm_common.library_dir() / "src" / "uvm_pkg.sv").is_file():
            return (f"UVM {alternate['version']} is not fetched "
                    f"(run python3 tools/fetch_uvm.py --lock {path})")
        return ""

    uvm_common.version_problem = version_problem
    return alternate


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lock", type=Path, required=True, help="the lock of the release to use")
    ap.add_argument("runner", type=Path, help=", ".join(f"tools/{r}" for r in RUNNERS))
    ap.add_argument("arguments", nargs=argparse.REMAINDER, help="the arguments of the runner")
    args = ap.parse_args()
    if args.runner.name not in RUNNERS:
        ap.error(f"the runner must be one of {', '.join(RUNNERS)}")
    runner = uvm_common.ROOT / "tools" / args.runner.name
    try:
        lock = use_lock(args.lock)
    except (OSError, ValueError, KeyError) as problem:
        ap.error(f"cannot read the lock {args.lock}: {problem}")
    print(f"run_with_uvm: {args.runner.name} with UVM {lock['version']}", file=sys.stderr)
    sys.argv = [str(runner), *args.arguments]
    try:
        runpy.run_path(str(runner), run_name="__main__")
    except SystemExit as stop:
        return stop.code if isinstance(stop.code, int) else (0 if stop.code is None else 1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
