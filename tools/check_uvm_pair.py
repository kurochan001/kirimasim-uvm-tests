#!/usr/bin/env python3
"""Check that the two full Nightly runs of kirimasim differ only in UVM."""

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
        if (run["simulator"] != "kirimasim" or not config.get("binary_sha256")
                or not run.get("runner_sha256") or run["runner_changed"]):
            raise ValueError(f"missing or changed kirimasim runner for {filename}")
        settings.append((run["version"], run["runner_sha256"], config))
        if not tests or run["tests"].keys() != tests:
            raise ValueError(f"incomplete suite for {filename}")
    if settings[0] != settings[1]:
        raise ValueError("the kirimasim builds, runners or options differ")
    for test in sorted(tests):
        a, b = pinned["tests"][test], fixed["tests"][test]
        if (a.get("inputs_changed") or b.get("inputs_changed") or not a.get("inputs_sha256")
                or a["inputs_sha256"] != b.get("inputs_sha256")):
            raise ValueError(f"missing or changed inputs for {test}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pinned", type=Path)
    ap.add_argument("fixed", type=Path)
    args = ap.parse_args()
    tests = {suite_results.test_id(t) for t in suite_results.find_tests()}
    try:
        check(json.loads(args.pinned.read_text(encoding="utf-8")),
              json.loads(args.fixed.read_text(encoding="utf-8")), tests)
    except (OSError, ValueError, KeyError) as problem:
        ap.error(str(problem))
    print(f"Same kirimasim build, settings and inputs for {len(tests)} tests")


if __name__ == "__main__":
    main()
