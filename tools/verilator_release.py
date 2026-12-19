#!/usr/bin/env python3
"""Warns when Verilator has a newer release than the one the suite pins.

The pinned release is RELEASE of tools/run_verilator.py. The releases are the
tags vMAJOR.MINOR of the Verilator repository. The weekly Regression prints the
result as an annotation of the run. A newer release changes nothing by itself:
a tag verilator@RELEASE says that a test matched on that release, so a move
measures every two-state test first. The exit code is 0 in every case,
including when the tags cannot be read, so the Regression still runs.

Usage:
    python3 tools/verilator_release.py [--url URL]
"""

import argparse
import os
import re
import subprocess
import sys

import run_verilator

URL = "https://github.com/verilator/verilator.git"


def number(release):
    """The release as numbers, so that 5.100 is newer than 5.054."""
    return tuple(int(part) for part in release.split("."))


def newest(listing):
    """The newest release in the output of `git ls-remote --tags`, or None."""
    return max(re.findall(r"refs/tags/v(\d+\.\d+)$", listing, re.MULTILINE),
               key=number, default=None)


def remote_tags(url):
    return subprocess.run(["git", "ls-remote", "--tags", url], check=True, capture_output=True,
                          text=True, timeout=60,
                          env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}).stdout


def report(pinned, listing):
    latest = newest(listing)
    if latest is None:
        return "::warning title=Verilator release::No release tag was found."
    if number(latest) > number(pinned):
        return (f"::warning title=Newer Verilator release::Verilator {latest} is available;"
                f" the suite pins {pinned}. Measure every two-state test before moving the pin.")
    return f"Verilator {pinned} is the newest release."


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--url", default=URL, help="repository whose release tags are read")
    args = parser.parse_args()
    try:
        listing = remote_tags(args.url)
    except (OSError, subprocess.SubprocessError):
        print("::warning title=Verilator release::Could not read the release tags of Verilator.")
        return 0
    print(report(run_verilator.RELEASE, listing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
