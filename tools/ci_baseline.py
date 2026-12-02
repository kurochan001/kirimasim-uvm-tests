#!/usr/bin/env python3
"""Find the newest verified ancestor of HEAD for a push Check."""

import argparse
import json
import re
import subprocess
import sys

MARKER = "Mark verified Verilator baseline"


def github(repo, *args):
    result = subprocess.run(["gh", "run", *args, "--repo", repo], check=True,
                            capture_output=True, text=True, timeout=20)
    return json.loads(result.stdout)


def is_ancestor(revision):
    return (re.fullmatch(r"[0-9a-f]{40}", revision) is not None
            and subprocess.run(["git", "merge-base", "--is-ancestor", revision, "HEAD"],
                               capture_output=True, timeout=10).returncode == 0)


def verified_base(repo):
    runs = []
    for workflow, options in (("check.yml", ["--event", "push"]), ("regression.yml", [])):
        runs.extend(github(repo, "list", "--workflow", workflow, "--branch", "main",
                           "--status", "success", "--limit", "12",
                           "--json", "databaseId,headSha,createdAt", *options))
    for candidate in sorted(runs, key=lambda run: run["createdAt"], reverse=True):
        revision = candidate["headSha"]
        if not is_ancestor(revision):
            continue
        jobs = github(repo, "view", str(candidate["databaseId"]), "--json", "jobs")["jobs"]
        if any(step["name"] == MARKER and step["conclusion"] == "success"
               for job in jobs if job["name"] == "verilator" and job["conclusion"] == "success"
               for step in job["steps"]):
            return revision
    return ""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    args = parser.parse_args()
    try:
        print(verified_base(args.repo))
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError):
        print("::warning::Could not read verified Verilator baselines.", file=sys.stderr)


if __name__ == "__main__":
    main()
