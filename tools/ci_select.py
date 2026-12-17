#!/usr/bin/env python3
"""Selects the tagged Verilator checks that a CI job runs.

Usage:
    python3 tools/ci_select.py --base REV --output FILE [--limit N]
    python3 tools/ci_select.py --shard INDEX/COUNT [--all] [--directories DIRS] --output FILE
    python3 tools/ci_select.py --plan [--all] [--directories DIRS] --output FILE

The tagged checks are those that tools/run_verilator.py runs by default (the
`:oracle:` lists verilator@5.054). FILE receives one test path per line.

--base selects, for the quick Check workflow, the tagged checks whose recorded
inputs (suite_results.input_files: the design, declared helpers, literal
includes and every referenced expectation) differ between REV and HEAD, plus a
fixed canary. The quick check also considers the separately named Accellera
compatibility checks on input changes. They stay out of the IEEE inventory
and shards.
When REV is unavailable, when a file that affects every result
changed (the runner, its normalization, the library lock or fetcher), or when
more than N checks are affected, only the canary is selected and a warning
says that the full Regression workflow is required. A quick pass therefore
never stands in for the full selection.

--shard writes one disjoint, deterministic partition of the whole selection
for the Regression workflow; the shards of a COUNT together cover it exactly.
With --all, the selection of --shard and --plan is every two-state test, as
`tools/run_verilator.py --all` selects: the tagged checks and the spec-only
tests, which the runner reports as known when they differ and which do not
fail the run. A full Regression run uses it, so that its records hold every
test that Verilator runs.

--directories (names under tests/, such as "u17 uG") narrows a Regression run
to the tagged checks that collect a file from one of those directories: their
own tests and every test elsewhere that uses one of their helpers. --plan
appends, for the Regression workflow, key=value lines to FILE (normally
$GITHUB_OUTPUT): the shard indices as a JSON list and their count (20 for the
whole selection, otherwise one shard for every SHARD_SIZE checks, at most 20),
and whether the command-line and regex-DPI jobs run, with the fixtures they
take when the run is narrowed (empty for their whole lists).

This file is not part of the runner fingerprint (suite_results.runner_digest),
so changing it does not invalidate stored execution evidence.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

import run_verilator
import suite_results

ROOT = suite_results.ROOT
CANARY = ("tests/u09/test_common_phases_run_in_order.sv",)
COMPAT = (ROOT / "tests/compat/accellera_profile.sv", ROOT / "tests/compat/static_root.sv")
# Every result depends on these, so only the full selection checks a change.
GLOBAL = ("tools/run_verilator.py", "tools/suite_results.py", "tools/uvm_common.py",
          "tools/fetch_uvm.py", "third_party/uvm.lock", "coverage/uvm_reports.json",
          ".github/actions/setup-verilator/action.yml")
# The separate DPI conditions, which Check does not run: their runners and back
# ends. A change of one of these, or of an input of a test with :uvm_dpi: yes,
# is covered by Regression (command-line and regex-DPI) or by a local run of
# the HDL runner, which no workflow runs.
SEPARATE = ("tools/run_verilator_hdl.py", "tools/run_verilator_cmdline.py",
            "tools/run_verilator_regex.py", "tools/uvm_hdl_vpi.cpp",
            "coverage/regex_dpi_variants.txt")
SEPARATE_DIRECTORIES = ("tools/cmdline_backend/",)
LIMIT = 30
SHARDS = 20
SHARD_SIZE = 115


def selection(everything: bool = False) -> list[Path]:
    """The tagged checks, or with everything every two-state test."""
    return sorted(run_verilator.selected(suite_results.find_tests(), everything))


def tagged() -> list[Path]:
    return selection(False)


def changed_paths(base: str) -> set[str] | None:
    """Repository paths that differ between base and HEAD, or None if unknown."""
    if not base or set(base) == {"0"}:
        return None
    try:
        out = subprocess.run(["git", "diff", "--name-only", "--no-renames", base, "HEAD", "--"],
                             cwd=ROOT, check=True, capture_output=True, text=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return {line for line in out.splitlines() if line}


def relative(path: Path) -> str | None:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return None


def affected(tests: list[Path], changed: set[str]) -> list[Path]:
    """The tests that have at least one changed recorded input."""
    return [t for t in tests
            if any(relative(p) in changed for p in suite_results.input_files(t))]


def plan(tests: list[Path], changed: set[str] | None,
         limit: int = LIMIT) -> tuple[list[Path], str | None]:
    """The tests to run and, when the selection is reduced to the canary, why."""
    canary = [ROOT / name for name in CANARY]
    if changed is None:
        return canary, "the base revision is unavailable"
    hit = sorted(changed.intersection(GLOBAL))
    if hit:
        return canary, "files that affect every result changed: " + ", ".join(hit)
    chosen = affected(tests, changed)
    if len(chosen) > limit:
        return canary, f"{len(chosen)} tagged checks are affected, more than {limit}"
    return sorted({t.resolve() for t in canary + chosen}), None


def outside_check(changed: set[str] | None) -> list[str]:
    """The changed files that only a separate DPI condition exercises."""
    if not changed:
        return []
    found = {name for name in changed
             if name in SEPARATE or name.startswith(SEPARATE_DIRECTORIES)}
    for test in suite_results.find_tests():
        if suite_results.header(test).get("uvm_dpi") != "yes":
            continue
        found.update(name for name in (relative(p) for p in suite_results.input_files(test))
                     if name in changed and name != "third_party/uvm.lock")
    return sorted(found)


def in_directories(tests: list[Path], directories: list[str]) -> list[Path]:
    """The tests that collect a file from one of the named directories under tests/."""
    roots = []
    for name in directories:
        root = (ROOT / "tests" / name).resolve()
        if name in ("", ".", "..") or "/" in name or not root.is_dir():
            raise ValueError(f"no test directory {name!r}")
        roots.append(root)
    return [t for t in tests
            if any(p.resolve().is_relative_to(r) for p in suite_results.input_files(t) for r in roots)]


def shard_count(selected: int, narrowed: bool) -> int:
    if not narrowed:
        return SHARDS
    return min(SHARDS, -(-selected // SHARD_SIZE))


def regression_plan(directories: list[str], everything: bool = False) -> dict[str, str]:
    """The GitHub outputs that shape one Regression run."""
    import run_verilator_cmdline
    import run_verilator_regex
    narrowed = bool(directories)
    tests = selection(everything)
    cmdline = run_verilator_cmdline.selected(suite_results.find_tests())
    regex = [ROOT / "tests" / (name + ".sv")
             for name, is_tagged in run_verilator_regex.variants().items() if is_tagged]
    if narrowed:
        tests, cmdline, regex = (in_directories(group, directories)
                                 for group in (tests, cmdline, regex))
    count = shard_count(len(tests), narrowed)
    return {"shards": "[" + ",".join(str(i) for i in range(count)) + "]", "count": str(count),
            "checks": str(len(tests)),
            "full": "false" if narrowed else "true",
            "cmdline": "true" if cmdline else "false",
            "cmdline_tests": " ".join(relative(t) for t in cmdline) if narrowed else "",
            "regex": "true" if regex else "false",
            "regex_tests": " ".join(relative(t) for t in regex) if narrowed else ""}


def shard(tests: list[Path], index: int, count: int) -> list[Path]:
    if not 0 <= index < count:
        raise ValueError(f"shard {index}/{count} is out of range")
    selected = tests[index::count]
    if not selected:
        raise ValueError(f"shard {index}/{count} is empty")
    return selected


def summary(text: str) -> None:
    print(text)
    name = os.environ.get("GITHUB_STEP_SUMMARY")
    if name:
        with open(name, "a", encoding="utf-8") as f:
            f.write(text + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--base", help="select the checks whose inputs changed since this revision")
    mode.add_argument("--shard", help="select partition INDEX of COUNT, written INDEX/COUNT")
    mode.add_argument("--plan", action="store_true", help="append the Regression plan to FILE")
    ap.add_argument("--directories", default="",
                    help="narrow --shard or --plan to tests that use these directories")
    ap.add_argument("--all", action="store_true",
                    help="--shard or --plan every two-state test, not only the tagged checks")
    ap.add_argument("--limit", type=int, default=LIMIT,
                    help=f"most affected checks run before falling back (default {LIMIT})")
    ap.add_argument("--output", type=Path, required=True, help="file that receives the paths")
    ap.add_argument("--status-output", type=Path,
                    help="append complete=true when --base selected all affected checks")
    args = ap.parse_args()
    directories = args.directories.split()
    if directories and args.base is not None:
        ap.error("--directories is for --shard or --plan")
    if args.all and args.base is not None:
        ap.error("--all is for --shard or --plan")
    kind = "two-state tests" if args.all else "tagged checks"
    if args.status_output is not None and args.base is None:
        ap.error("--status-output is for --base")
    if args.plan:
        try:
            outputs = regression_plan(directories, args.all)
        except ValueError as e:
            ap.error(str(e))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("a", encoding="utf-8") as f:
            f.write("".join(f"{k}={v}\n" for k, v in outputs.items()))
        summary(f"Regression plan for {' '.join(directories) or 'every directory'}: "
                f"{outputs['checks']} {kind} in {outputs['count']} shards; command-line "
                f"job {outputs['cmdline']}, regex-DPI job {outputs['regex']}")
        return 0
    tests = selection(args.all)
    if args.shard is not None:
        try:
            if directories:
                tests = in_directories(tests, directories)
            index, count = (int(n) for n in args.shard.split("/"))
            selected = shard(tests, index, count)
        except ValueError as e:
            ap.error(str(e))
        summary(f"Shard {index}/{count}: {len(selected)} of {len(tests)} {kind}"
                + (f" that use {' '.join(directories)}" if directories else ""))
    else:
        changed = changed_paths(args.base)
        # This command writes a transient Check list, never a Nightly record.
        selected, reason = plan([*tests, *COMPAT], changed, args.limit)
        separate = outside_check(changed)
        if separate:
            print(f"::warning::{len(separate)} changed files belong to a DPI condition that "
                  f"Check does not run ({', '.join(separate[:3])}"
                  + (", ..." if len(separate) > 3 else "") + "); run Regression for the "
                  "command-line and regex-DPI conditions and the HDL runner locally.")
        if reason:
            print(f"::warning::Only the canary runs ({reason}); "
                  "run the Regression workflow for the full selection.")
        extra = len(set(COMPAT).intersection(selected))
        summary(f"Changed inputs since {args.base or '(none)'}: "
                f"{len(selected) - extra} of {len(tests)} tagged checks selected"
                + (f" plus {extra} compatibility check(s)" if extra else "")
                + (f"; canary only, because {reason}" if reason else ""))
        if args.status_output is not None:
            with args.status_output.open("a", encoding="utf-8") as output:
                output.write("complete=" + ("true" if reason is None else "false") + "\n")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("".join(f"{relative(t) or t}\n" for t in selected), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
