#!/usr/bin/env python3
"""Merges the result records of disjoint parts of one run, such as the shards
of the Regression workflow, into one record.

Usage:
    python3 tools/merge_parts.py --output FILE [--expect N] RESULT.json RESULT.json ...

Each RESULT.json is the --json record of a runner (tools/suite_results.py
describes the form). The records must name the same simulator, build and
version, the same runner fingerprint and the same configuration, and no test
may appear in two of them. --expect N also requires the merged record to hold
N tests, so that a missing part is noticed. Otherwise nothing is written and
the exit code is 2.

The merged record holds every test with its status, reason and input identity
as its part wrote them; runner_changed is true when it is true in any part, and
generated_at is the latest one. tools/merge_seeds.py, by contrast, merges
records of the same tests made with different seeds.

The Regression workflow (.github/workflows/regression.yml) merges the records
of the 20 shards of a full run with this script, so that the results of
Verilator 5.054 can be added to the Nightly history.
"""

import argparse
import json
import sys
from pathlib import Path

SAME = ("simulator", "name", "version", "runner_sha256", "configuration")


class MergeError(ValueError):
    pass


def merge(records: list[dict], expect: int | None = None) -> dict:
    """The merged record, or MergeError when the records cannot be merged."""
    if not records:
        raise MergeError("no records")
    first = records[0]
    tests: dict[str, dict] = {}
    for record in records:
        for key in SAME:
            if record.get(key) != first.get(key):
                raise MergeError(f"the records differ in {key}")
        twice = sorted(set(record["tests"]) & set(tests))
        if twice:
            raise MergeError(f"{len(twice)} tests are in two records, such as {twice[0]}")
        tests.update(record["tests"])
    if expect is not None and len(tests) != expect:
        raise MergeError(f"the records hold {len(tests)} tests, not {expect}")
    out = {key: first[key] for key in ("simulator", "name", "version")}
    out["tests"] = dict(sorted(tests.items()))
    if "runner_sha256" in first:
        out["generated_at"] = max(r.get("generated_at", "") for r in records)
        out["runner_sha256"] = first["runner_sha256"]
        out["runner_changed"] = any(r.get("runner_changed") for r in records)
    if "configuration" in first:
        out["configuration"] = first["configuration"]
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--output", type=Path, required=True, help="the merged record")
    ap.add_argument("--expect", type=int, default=None, metavar="N",
                    help="the number of tests the merged record must hold")
    ap.add_argument("records", nargs="+", type=Path, help="--json records, one per part")
    args = ap.parse_args()
    try:
        records = [json.loads(path.read_text(encoding="utf-8")) for path in args.records]
        merged = merge(records, args.expect)
    except (OSError, ValueError, KeyError) as problem:
        print(f"merge_parts: {problem}", file=sys.stderr)
        return 2
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(merged, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    counts = {}
    for entry in merged["tests"].values():
        counts[entry["status"]] = counts.get(entry["status"], 0) + 1
    print(f"{len(args.records)} records, {len(merged['tests'])} tests: "
          + ", ".join(f"{n} {status}" for status, n in sorted(counts.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
