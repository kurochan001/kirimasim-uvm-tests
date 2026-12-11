#!/usr/bin/env python3
"""Merges the result records of one build run with different seeds into one
record, in which a test matches only when it matches with every seed.

Usage:
    python3 tools/merge_seeds.py --output FILE RESULT.json RESULT.json ...

Each RESULT.json is the --json record of a runner (tools/suite_results.py
describes the form) made with an explicit --seed. The records must name the
same simulator, build and version, the same runner fingerprint and the same
configuration apart from the seed, and must hold the same tests; the seeds
must differ. Otherwise nothing is written and the exit code is 2.

The status of a test is pass when it is pass with every seed. When every seed
gave the same other status for the same reason, such as a test that needs
DPI, the test keeps that status and reason. Otherwise it is the first of fail,
known and unsupported that a seed gave, and the reason is that of the first
seed, in the order of the arguments, that gave it, prefixed with "seed N: ". A test keeps inputs_sha256 when every record has the same
one; it has inputs_changed when a record has inputs_changed or the records
disagree. The merged configuration has "seeds", the list of seeds in the order
of the arguments, in the place of "seed"; runner_changed is true when it is
true in any record, and generated_at is the latest one.

The Nightly workflow (.github/workflows/nightly.yml) runs iverilog-uvm with
seeds 1 and 73 in two jobs, and Xezim with the same seeds in one job, and
merges each pair with this script, as the full comparison of
docs/results.md counts a match on both seeds.
"""

import argparse
import json
import sys
from pathlib import Path

# The order in which a status that is not pass is taken for the merged test.
PRECEDENCE = ("fail", "known", "unsupported")
SAME = ("simulator", "name", "version", "runner_sha256")


class MergeError(ValueError):
    pass


def merge(records: list[dict]) -> dict:
    """The merged record, or MergeError when the records cannot be merged."""
    if len(records) < 2:
        raise MergeError("at least two records are needed")
    first = records[0]
    seeds = []
    for record in records:
        configuration = record.get("configuration")
        if not isinstance(configuration, dict) or not isinstance(configuration.get("seed"), int):
            raise MergeError("every record needs an explicit seed in its configuration")
        seeds.append(configuration["seed"])
        for key in SAME:
            if record.get(key) != first.get(key):
                raise MergeError(f"the records differ in {key}")
        rest = {k: v for k, v in configuration.items() if k != "seed"}
        if rest != {k: v for k, v in first["configuration"].items() if k != "seed"}:
            raise MergeError("the records differ in their configuration apart from the seed")
        if set(record["tests"]) != set(first["tests"]):
            raise MergeError("the records hold different tests")
    if len(set(seeds)) != len(seeds):
        raise MergeError("the seeds must differ")

    tests = {}
    for test in sorted(first["tests"]):
        entries = [record["tests"][test] for record in records]
        statuses = [entry["status"] for entry in entries]
        reasons = [entry.get("reason", "") for entry in entries]
        if all(status == "pass" for status in statuses):
            merged = {"status": "pass"}
        elif len(set(statuses)) == 1 and len(set(reasons)) == 1:
            # Every seed gave the same verdict for the same reason, such as a
            # test that needs DPI: the reason stays as the runner wrote it.
            merged = {"status": statuses[0], **({"reason": reasons[0]} if reasons[0] else {})}
        else:
            status = next(s for s in PRECEDENCE if s in statuses)
            index = statuses.index(status)
            reason = entries[index].get("reason", "")
            merged = {"status": status,
                      "reason": f"seed {seeds[index]}: {reason}" if reason else f"seed {seeds[index]}"}
        digests = {entry.get("inputs_sha256") for entry in entries}
        if any(entry.get("inputs_changed") for entry in entries) or len(digests) != 1:
            merged["inputs_changed"] = True
        elif None not in digests:
            merged["inputs_sha256"] = digests.pop()
        tests[test] = merged

    out = {key: first[key] for key in ("simulator", "name", "version")}
    out["tests"] = tests
    if "runner_sha256" in first:
        out["generated_at"] = max(r.get("generated_at", "") for r in records)
        out["runner_sha256"] = first["runner_sha256"]
        out["runner_changed"] = any(r.get("runner_changed") for r in records)
    configuration = {k: v for k, v in first["configuration"].items() if k != "seed"}
    configuration["seeds"] = seeds
    out["configuration"] = configuration
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--output", type=Path, required=True, help="the merged record")
    ap.add_argument("records", nargs="+", type=Path, help="--json records, one per seed")
    args = ap.parse_args()
    try:
        records = [json.loads(path.read_text(encoding="utf-8")) for path in args.records]
        merged = merge(records)
    except (OSError, ValueError, KeyError) as problem:
        print(f"merge_seeds: {problem}", file=sys.stderr)
        return 2
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(merged, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    matched = sum(t["status"] == "pass" for t in merged["tests"].values())
    seeds = ", ".join(map(str, merged["configuration"]["seeds"]))
    print(f"{matched}/{len(merged['tests'])} tests match with every seed ({seeds})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
