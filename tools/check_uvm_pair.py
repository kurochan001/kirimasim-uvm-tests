#!/usr/bin/env python3
"""Check that two full runs of a simulator differ only in UVM."""

import argparse
import json
from pathlib import Path

import suite_results

THIRD_PARTY = Path(__file__).resolve().parent.parent / "third_party"


def check(pinned: dict, fixed: dict, tests: set[str]) -> None:
    settings = []
    for run, filename in ((pinned, "uvm.lock"), (fixed, "kirima-uvm-fix.lock")):
        lock = json.loads((THIRD_PARTY / filename).read_text(encoding="utf-8"))
        config = run["configuration"].copy()
        if (config.pop("uvm") != lock["version"] or config.pop("uvm_commit") != lock["commit"]
                or config.pop("uvm_content_sha256") != lock["content_sha256"]):
            raise ValueError(f"library does not match {filename}")
        sim = run["simulator"]
        if sim not in ("kirimasim", "iverilog", "xezim", "lyra", "verilator"):
            raise ValueError(f"unsupported simulator {sim}")
        digest = "build_sha256" if sim == "iverilog" else "binary_sha256"
        if (config.get(digest) in (None, "", "missing")
                or not run.get("runner_sha256") or run["runner_changed"]):
            raise ValueError(f"missing or changed {sim} runner for {filename}")
        if sim == "lyra":
            for entry in run["tests"].values():
                reason = entry.get("reason", "")
                if "cannot locate the Lyra runtime" in reason or "cannot access what Lyra ships" in reason:
                    raise ValueError(f"Lyra runtime missing for {filename}")
        if sim == "iverilog" and config.get("variant") != "iverilog-uvm":
            raise ValueError("the comparison requires the iverilog-uvm build")
        if sim in ("iverilog", "xezim", "verilator"):
            if config.get("seeds") != [1, 73] or "seed" in config:
                raise ValueError(f"{sim} requires merged seeds 1 and 73")
        elif "seed" in config or "seeds" in config:
            raise ValueError(f"{sim} requires the default seed")
        settings.append((sim, run["version"], run["runner_sha256"], config))
        if not tests or run["tests"].keys() != tests:
            raise ValueError(f"incomplete suite for {filename}")
    if settings[0] != settings[1]:
        raise ValueError("the simulator builds, runners or options differ")
    for test in sorted(tests):
        a, b = pinned["tests"][test], fixed["tests"][test]
        if (a.get("inputs_changed") or b.get("inputs_changed") or not a.get("inputs_sha256")
                or a["inputs_sha256"] != b.get("inputs_sha256")):
            raise ValueError(f"missing or changed inputs for {test}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pinned", type=Path)
    ap.add_argument("fixed", type=Path)
    ap.add_argument("--suite", type=Path, default=suite_results.ROOT,
                    help="directory of the suite that produced the records")
    args = ap.parse_args()
    try:
        pinned = json.loads(args.pinned.read_text(encoding="utf-8"))
        paths = suite_results.find_tests(args.suite)
        if pinned["simulator"] == "verilator":
            paths = [t for t in paths if suite_results.header(t).get("fourstate") == "no"]
        tests = {t.relative_to(args.suite / "tests").with_suffix("").as_posix() for t in paths}
        check(pinned, json.loads(args.fixed.read_text(encoding="utf-8")), tests)
    except (OSError, ValueError, KeyError) as problem:
        ap.error(str(problem))
    print(f"Same {pinned['simulator']} build, settings and inputs for {len(tests)} tests")


if __name__ == "__main__":
    main()
