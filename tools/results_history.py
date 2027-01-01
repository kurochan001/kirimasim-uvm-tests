#!/usr/bin/env python3
"""Keeps the history of the Nightly results and draws it as charts.

Usage:
    python3 tools/results_history.py update --history DIR [--suite-commit SHA]
                                            [--run-url URL] [--time ISO]
                                            [--source nightly|local|manual] [--suite CHECKOUT]
                                            [--build SIMULATOR=COMMIT ...] RESULT.json ...
    python3 tools/results_history.py render --history DIR

update reads the --json files of the run_*.py scripts (one per simulator, in
the form that tools/suite_results.py describes; the seed records of one build
merged first by tools/merge_seeds.py), compares each simulator's results with
those of its previous run, adds the run to DIR/history.json, keeps the results
as DIR/latest/<simulator>.json, renders, and prints a short Markdown summary of
the run (the Nightly workflow adds it to its job summary). --build names the
source commit of a simulator that was built for the run; the report links it.

A result is kept under its simulator id, except that the two Icarus Verilog
builds of tools/run_iverilog.py are kept apart under their variants,
iverilog-uvm and icarus, so that the fork is never reported as the official
build. A result made with another UVM release than the pinned one
(tools/run_with_uvm.py; its configuration names the release) is kept under
<simulator>@<release>, such as kirimasim@2020.3.2. Its differences are not
split by cause, as the cause record is that of the pinned release; a run that
has both releases of a simulator records which tests match on each
("releases"), and the report compares them. The fix mode of each Kirima UVM
release (third_party/kirima-uvm-fix.lock) is kept under its own id as well,
such as kirimasim@2020.3.2-kirima-1-fix, but the report shows one Kirima track
per simulator: a simulator not yet measured with the locked release shows its
latest result with an earlier release, marked with that release's tag. The runs of DIR/history.json are kept in the order of their times, so
the latest run, and each simulator's latest result, are the ones with the
newest time. A run added with a --time before a simulator's latest recorded
run goes to its place in the history; its results for that simulator are not
compared with any run and do not replace DIR/latest/<simulator>.json. A --time
without a UTC offset is read as UTC. A rerun of a workflow publishes the same
--run-url again: its record replaces the earlier one (keeping the simulators
only the earlier attempt had), and each simulator is compared with the run
before the first attempt, which DIR/latest/previous/<simulator>.json keeps.

Besides the counts by status, a run records for each simulator the matches
that are expected compiler rejections (tests with :should_fail_because:), the
tests skipped because the runner provides no DPI backend, the
breakdown of failures by cause, its results by test directory (the
clause or annex of IEEE 1800.2-2020) and by kirimasim bring-up stage
(coverage/kirimasim_stages.json), and the most frequent reasons of the other
tests that do not match.

For the pinned release, split fail using the measured suite's cause record.
Keep library_fails as the historical sum of library and interpretation for
compatibility. New records also store the interpretation subset. The rest
of the failures can include unclassified tests and runner conditions.

render writes DIR/charts/*.svg (English) and *.ja.svg (Japanese) and
DIR/README.md / DIR/README.ja.md from DIR/history.json alone.
charts/summary.svg and charts/summary.ja.svg are the pictures of the latest
results that the README of main shows. A simulator without a runner
(tools/run_<simulator>.py) is dropped from DIR/history.json and DIR/latest/.

In the Nightly workflow (.github/workflows/nightly.yml), DIR is a checkout of
the results branch, and the tests are counted in the checkout of the suite
commit that was run. A local run of an earlier suite commit is counted in a
checkout of that commit, which --suite names (a git worktree, for example):
its tests, coverage/kirimasim_stages.json and coverage/known_causes.json are
read there, while this checkout's tools draw the charts. --suite-commit then
defaults to the HEAD of that checkout and, when given, must be it. This file is adapted from tools/results_history.py of
kirimasim-tests; docs/provenance.md names the commit and lists the changes.
"""

import argparse
import datetime as dt
import html
import json
import math
import os
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import suite_results

ROOT = Path(__file__).resolve().parent.parent
REPOSITORY = os.environ.get("GITHUB_REPOSITORY", "kurochan001/kirimasim-uvm-tests")
SERVER = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
STAGE_RECORD = ROOT / "coverage" / "kirimasim_stages.json"
PINNED_LOCK = ROOT / "third_party" / "uvm.lock"
KIRIMA_LOCK = json.loads((ROOT / "third_party" / "kirima-uvm-fix.lock").read_text(encoding="utf-8"))
KIRIMA_SUFFIX = "@" + KIRIMA_LOCK["version"]
# The fix mode of a Kirima UVM release, such as 2020.3.2-kirima-1-fix for the
# tag v2020.3.2-1.
KIRIMA_RELEASE = re.compile(r"(?P<uvm>.+)-kirima-(?P<number>[0-9]+)-fix")
FIX_LABEL = " + Kirima fix"
CAUSE_RECORD = ROOT / "coverage" / "known_causes.json"
# Keep these labels separate in the report and combined for older readers.
LIBRARY_CAUSES = ("library", "interpretation")
MAX_LISTED = 100       # tests listed per change in history.json
RECENT_RUNS = 30       # rows of the table of recent runs in the report
TOP_REASONS = 10       # reasons listed per simulator and status
REASON_LENGTH = 160    # characters of a reason kept for the list of reasons
# Shared reason for runners that skip tests marked :uvm_dpi: yes.
NO_DPI = "this runner passes no DPI back end"

# Simulators in the order they are shown, with their colors in the light and
# the dark color scheme. Others follow in the order of their ids.
SIMULATORS = {
    "kirimasim": ("#1a7f37", "#3fb950"),
    "kirimasim" + KIRIMA_SUFFIX: ("#008477", "#42e2cc"),
    "kirimasim@2020.3.2": ("#4ac26b", "#7ee787"),
    "iverilog-uvm": ("#0969da", "#4493f8"),
    "iverilog-uvm" + KIRIMA_SUFFIX: ("#0e7490", "#67e8f9"),
    "iverilog-uvm@2020.3.2": ("#54aeff", "#a5d6ff"),
    "xezim": ("#7d4e00", "#d4a72c"),
    "xezim" + KIRIMA_SUFFIX: ("#bc4c00", "#ffa657"),
    "verilator": ("#8250df", "#ab7df8"),
    "verilator" + KIRIMA_SUFFIX: ("#a441a3", "#e4aaff"),
    "lyra": ("#bf3989", "#db61a2"),
    "lyra" + KIRIMA_SUFFIX: ("#b42318", "#ff8182"),
    "icarus": ("#1b7c83", "#39c5cf"),
}
OTHER_COLORS = [("#953800", "#db6d28"), ("#6e7781", "#8c959f")]
# The runner of a history id that is not its own name.
RUNNERS = {"iverilog-uvm": "iverilog", "icarus": "iverilog"}
# Where the source of a built simulator is, for the commit of --build.
SOURCES = {
    "kirimasim": "https://github.com/kurochan001/kirimasim",
    "iverilog-uvm": "https://github.com/dsellerbrock/iverilog-uvm",
    "icarus": "https://github.com/steveicarus/iverilog",
    "verilator": "https://github.com/verilator/verilator",
    "lyra": "https://github.com/hankhsu1996/lyra",
    "xezim": "https://github.com/aionhw/xezim",
}
# Simulators the Nightly ran before and no longer does, whose results stay in
# the history. None yet.
RETIRED: tuple[str, ...] = ()
# The shape of each simulator's markers in the line charts. They are drawn as
# outlines, so that markers of equal or close values stay visible together.
MARKERS = {"kirimasim": "diamond", "iverilog-uvm": "circle", "verilator": "square",
           "lyra": "triangle-down", "xezim": "triangle"}
OTHER_MARKERS = ["square", "circle", "triangle", "diamond"]
STATUSES = ("pass", "fail", "known", "unsupported")
STATUS_COLORS = {
    "pass": ("#1a7f37", "#3fb950"),
    "fail": ("#cf222e", "#f85149"),
    "known": ("#8c959f", "#6e7681"),
    "unsupported": ("#bf8700", "#d29922"),
    # The parts of the summary chart.
    "rejection": ("#4ac26b", "#196c2e"),
    "library": ("#0969da", "#58a6ff"),
    "interpretation": ("#8250df", "#bc8cff"),
    "combined": ("#7e91ae", "#647c9a"),
    "dpi": ("#eac54f", "#845306"),
}
STATUS_LABELS = {
    "pass": "match",
    "fail": "differ",
    "known": "known difference",
    "unsupported": "unsupported",
}
STATUS_LABELS_JA = {
    "pass": "一致 (pass)",
    "fail": "不一致 (fail)",
    "known": "既知の差異 (known)",
    "unsupported": "未対応 (unsupported)",
}
# Split matches by runtime/rejection, failures by cause, and unsupported
# tests by DPI requirement. "combined" is only used for older records.
PARTS = ("runtime", "rejection", "library", "interpretation", "combined", "fail",
         "known", "other", "dpi")
PART_CLASSES = {"runtime": "pass", "rejection": "rejection", "fail": "fail",
                "interpretation": "interpretation", "combined": "combined",
                "library": "library", "known": "known", "other": "unsupported", "dpi": "dpi"}
PART_LABELS = {
    "en": {"runtime": "runtime match", "rejection": "expected rejection", "fail": "other failures",
           "library": "Accellera UVM implementation", "interpretation": "spec interpretation",
           "combined": "UVM + interpretation (legacy)",
           "known": "known difference", "other": "unsupported",
           "dpi": "unsupported: needs DPI"},
    "ja": {"runtime": "実行して一致", "rejection": "期待どおりの拒否", "fail": "その他の不一致",
           "library": "Accellera UVM 実装", "interpretation": "規格解釈",
           "combined": "UVM実装＋規格解釈（旧集計）",
           "known": "既知の差異", "other": "未対応", "dpi": "未対応（DPIが必要）"},
}
NOTES = {
    "iverilog-uvm": "iverilog-uvm is a separate fork of Icarus Verilog that adds UVM "
                    "support. A test matches only when it matches on both seeds 1 and 73.",
    "xezim": "A test of Xezim matches only when it matches on both seeds 1 and 73.",
    "verilator": "Tests that matched Verilator 5.054 carry its oracle tag, so its matches serve "
                 "as a baseline. The weekly Regression and manual full runs test two-state cases "
                 "with seeds 1 and 73. The row shows the latest full run imported into the history. "
                 "If Nightly imports no new result, the previous row keeps its original date and "
                 "suite commit. A spec-only test that differs is a known difference. The eight "
                 "four-state tests are excluded.",
    "lyra": "Lyra runs separately on x86-64 Linux. Each library uses the default seed once per "
            "test. The table distinguishes manual comparisons from earlier local measurements.",
}
NOTES_JA = {
    "iverilog-uvm": "iverilog-uvm は、Icarus Verilog に UVM 対応を加えた別のフォークです。"
                    "seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。",
    "xezim": "Xezim も、seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。",
    "verilator": "Verilator 5.054 で一致したテストにタグを付けているため、一致数は比較の基準です。"
                 "週次または手動の Regression の全体実行で、2 値のテストをシード 1 と 73 で実行します。"
                 "表には履歴に取り込んだ最新の全体実行を表示します。新たな取り込みがない日は、"
                 "前回の行が元の測定日とスイートのコミットで残ります。"
                 "一致しない spec のみのテストは既知の差異とし、4 値のテスト 8 件は実行しません。",
    "lyra": "Lyra は x86-64 Linux で別に測定します。各ライブラリで既定シードを使って各テストを"
            "1回実行します。手動の比較は manual、過去のローカル実行は local と表示します。",
}


def kirima_link(tag: str) -> str:
    return f"[Kirima UVM {tag}]({KIRIMA_LOCK['repository']}/releases/tag/{tag})"


def note(sim: str, language: str = "en", earlier: tuple[str, ...] = ()) -> str:
    """The note under the table of latest results for a simulator, or "".
    earlier: the tags of older Kirima UVM releases that rows of the table show."""
    if sim.endswith(KIRIMA_SUFFIX):
        link = kirima_link(KIRIMA_LOCK["tag"])
        older = ", ".join(kirima_link(tag) for tag in earlier)
        return localized(language,
            f"Rows marked **+ Kirima fix** use {link} with `KIRIMA_UVM_FIX_ALL`. Each pair shares "
            "the simulator build, seeds, inputs and expectations. Only the Accellera rows use the "
            "cause record. [Compare the libraries](#kirima-uvm-fix-vs-accellera-uvm)." +
            (f" A row that names an earlier release ({older}) has not run with "
             f"{KIRIMA_LOCK['tag']} yet." if earlier else ""),
            f"**+ Kirima fix** の行は {link} の `KIRIMA_UVM_FIX_ALL` を有効にした結果です。"
            "各組でシミュレータのビルド、シード、入力、期待値は共通です。原因台帳は固定版だけに適用します。"
            "[ライブラリ別の比較](#kirima-uvm-修正版と-accellera-uvm-の比較)" +
            (f"。前の配布版（{older}）を名前に付けた行は、まだ {KIRIMA_LOCK['tag']} で実行していません。"
             if earlier else ""))
    if "@" in sim:
        release = sim.split("@", 1)[1]
        return localized(language,
            f"The rows marked (UVM {release}) run the same tests with UVM {release} instead of the pinned "
            f"{pinned_uvm()} (tools/run_with_uvm.py). The expectations and the cause record are those "
            f"of the pinned release, so its differences are not split by cause; "
            f"[the comparison below](#{'uvm-' + release.replace('.', '') + '-compared-with-the-pinned-release'}) "
            f"shows which results the release changes.",
            f"（UVM {release}）と付いた行は、同じテストを固定版の{pinned_uvm()}ではなくUVM {release}で実行した結果です"
            f"（tools/run_with_uvm.py）。期待値と原因の記録は固定版のものなので、不一致を原因で分けていません。"
            f"版による違いは[下の比較](#{'uvm-' + release.replace('.', '') + 'と固定版の比較'})にあります。")
    return (NOTES_JA if language == "ja" else NOTES).get(base_of(sim), "") if sim in NOTES else ""


def localized(language: str, english: str, japanese: str) -> str:
    if language not in ("en", "ja"):
        raise ValueError(f"unsupported report language: {language}")
    return japanese if language == "ja" else english


# ---------------------------------------------------------------- the suite


def pinned_uvm() -> str:
    """The version of the pinned UVM release (third_party/uvm.lock)."""
    return json.loads(PINNED_LOCK.read_text(encoding="utf-8"))["version"]


def release_of(result: dict) -> str | None:
    """The UVM release of a runner JSON when it is not the pinned one."""
    uvm = result.get("configuration", {}).get("uvm")
    return uvm if uvm and uvm != pinned_uvm() else None


def track(result: dict) -> str:
    """The id a runner JSON is kept under in the history."""
    if result["simulator"] == "iverilog":
        base = result.get("configuration", {}).get("variant") or result["name"]
    else:
        base = result["simulator"]
    release = release_of(result)
    return f"{base}@{release}" if release else base


def base_of(sim: str) -> str:
    """"kirimasim" for kirimasim@2020.3.2."""
    return sim.split("@", 1)[0]


def has_runner(sim: str) -> bool:
    """Whether the suite has a runner for the simulator, tools/run_<sim>.py,
    or for iverilog-uvm and icarus tools/run_iverilog.py."""
    base = base_of(sim)
    # Old local checkouts may still have a copy of the discontinued runner.
    if base.casefold() == "ghost":
        return False
    return (ROOT / "tools" / f"run_{RUNNERS.get(base, base)}.py").is_file()


def superseded(sim: str) -> bool:
    """Whether sim is kept for a release that has since become the pinned one,
    such as kirimasim@2020.3.2 once 2020.3.2 is pinned: the results of that
    release are then kept under the simulator's own id."""
    return "@" in sim and sim.split("@", 1)[1] == pinned_uvm()


def kirima_tag(release: str | None) -> str | None:
    """"v2020.3.2-1" for the fix mode of Kirima UVM 2020.3.2-kirima-1-fix, or
    None for any other release."""
    found = KIRIMA_RELEASE.fullmatch(release or "")
    return f"v{found['uvm']}-{found['number']}" if found else None


def tag_order(tag: str) -> tuple[str, int]:
    """Sorts v2020.3.2-10 after v2020.3.2-9."""
    uvm, _, number = tag.rpartition("-")
    return uvm, int(number)


def kirima_track(sim: str) -> str:
    """The id the report shows sim under: <simulator>@<locked release> for the
    fix mode of any Kirima UVM release, so that a simulator keeps one Kirima
    track when the lock moves to a newer release; sim itself otherwise."""
    if "@" in sim and kirima_tag(sim.split("@", 1)[1]):
        return base_of(sim) + KIRIMA_SUFFIX
    return sim


def one_kirima_track(run: dict) -> dict:
    """run with the results of an earlier Kirima UVM release kept under the
    id of the locked release (kirima_track), unless the run also has results
    with the locked release for that simulator."""
    simulators, releases = {}, {}
    for sim, info in run["simulators"].items():
        track_id = kirima_track(sim)
        if track_id != sim and track_id in run["simulators"]:
            continue
        simulators[track_id] = info
        if sim in run.get("releases", {}):
            releases[track_id] = run["releases"][sim]
    return {**run, "simulators": simulators, **({"releases": releases} if "releases" in run else {})}


def shown_name(info: dict) -> dict:
    """info, with the release in its name when it was measured with a UVM
    release other than the pinned one and its name does not say so. A Kirima
    UVM release other than the locked one is named by its tag."""
    uvm = info.get("uvm")
    tag = kirima_tag(uvm)
    if tag:
        name = info["name"].removesuffix(f" ({tag})").removesuffix(FIX_LABEL)
        earlier = "" if uvm == KIRIMA_LOCK["version"] else f" ({tag})"
        return {**info, "name": name + FIX_LABEL + earlier}
    if uvm and uvm != pinned_uvm() and "(UVM " not in info["name"]:
        return {**info, "name": f"{info['name']} (UVM {uvm})"}
    return info


def pinned_since(runs: list[dict]) -> tuple[dict, str] | None:
    """The first run that recorded the pinned release for a simulator of its
    own id after an earlier run had recorded another release, with that
    release, or None."""
    pinned, before = pinned_uvm(), None
    for run in runs:
        releases = {info.get("uvm") for sim, info in run["simulators"].items()
                    if "@" not in sim and info.get("uvm")}
        if pinned in releases and before:
            return run, before
        other = sorted(releases - {pinned})
        if other:
            before = other[-1]
    return None


def kept(sim: str) -> bool:
    """Whether the history keeps the results of the simulator: one the suite
    has a runner for, or one of RETIRED."""
    return has_runner(sim) or sim in RETIRED


def chapter_of(test: str) -> str:
    """"u05" for "u05/test_x": the directory, named after a clause or annex."""
    return test.split("/", 1)[0]


def chapter_order(chapter: str) -> tuple[int, int, str]:
    """Clauses by number, then annexes by letter."""
    tail = chapter[1:]
    return (0, int(tail), "") if tail.isdigit() else (1, 0, tail)


def chapter_title(chapter: str, language: str = "en") -> str:
    """"Clause 5" for u05 and "Annex B" for uB."""
    tail = chapter[1:]
    if tail.isdigit():
        return localized(language, f"Clause {int(tail)}", f"第{int(tail)}章")
    return localized(language, f"Annex {tail}", f"附属書{tail}")


def stage_record(path: Path | None = None) -> dict:
    """coverage/kirimasim_stages.json (or the record at path), or {} when it
    is missing."""
    path = path or STAGE_RECORD
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def stage_title(stage: str, record: dict, language: str = "en") -> str:
    names = {str(s["stage"]): s["name"] for s in record.get("stages", [])}
    name = names.get(str(stage), {}).get(language, "")
    return f"{localized(language, 'Stage', '段階')} {stage}" + (f": {name}" if name else "")


def library_causes(record: Path = CAUSE_RECORD) -> dict[str, str]:
    """Keep the two distinct labels from the pinned suite's cause record."""
    if not record.is_file():
        return {}
    causes = json.loads(record.read_text(encoding="utf-8"))["causes"]
    return {c["test"]: c["cause"] for c in causes if c.get("cause") in LIBRARY_CAUSES}


def suite_facts(root: Path = ROOT) -> dict:
    """The tests of the checkout: their number, the directories and stages they
    fall in, the tests that expect a compiler rejection, and the recorded
    implementation and interpretation differences. Another checkout of the suite
    is read with its own stage and cause records."""
    root = root.resolve()
    own = root == ROOT
    tests = suite_results.find_tests(root)
    ids = [t.resolve().relative_to(root / "tests").with_suffix("").as_posix() for t in tests]
    stages = stage_record(None if own else root / "coverage" / "kirimasim_stages.json") \
        .get("tests", {})
    causes = library_causes(CAUSE_RECORD if own else root / "coverage" / "known_causes.json")
    return {
        "tests": len(ids),
        "chapters": dict(sorted(Counter(chapter_of(t) for t in ids).items(),
                                key=lambda kv: chapter_order(kv[0]))),
        "stages": {str(s): n for s, n in sorted(Counter(stages[t] for t in ids if t in stages).items())},
        "stage_of": {t: stages[t] for t in ids if t in stages},
        "illegal": {t for t, path in zip(ids, tests)
                    if "should_fail_because" in suite_results.header(path)},
        "library": {t: causes[t] for t in ids if t in causes},
    }


# ---------------------------------------------------------------- history


def load_history(directory: Path) -> list[dict]:
    """The runs of DIR/history.json, with only the simulators that kept()
    accepts."""
    path = directory / "history.json"
    if not path.is_file():
        return []
    runs = json.loads(path.read_text(encoding="utf-8"))["runs"]
    kept_runs = []
    for run in runs:
        simulators = {s: v for s, v in run["simulators"].items() if kept(s)}
        if not simulators:
            continue
        run["simulators"] = simulators
        if "releases" in run:
            comparisons = {s: v for s, v in run.pop("releases").items() if s in simulators}
            if comparisons:
                run["releases"] = comparisons
        kept_runs.append(run)
    return in_time_order(kept_runs)


def in_time_order(runs: list[dict]) -> list[dict]:
    """The runs by their times; runs of the same time keep their order."""
    return sorted(runs, key=lambda r: parse_time(r["time"]))


def prune(directory: Path) -> list[dict]:
    """Drops the results of other simulators from DIR/history.json and
    DIR/latest/, and returns the runs."""
    runs = load_history(directory)
    if (directory / "history.json").is_file():
        save_json(directory / "history.json", {"runs": runs})
    for path in sorted([*(directory / "latest").glob("*.json"),
                        *(directory / "latest" / "previous").glob("*.json")]):
        if not kept(path.stem):
            path.unlink()
    return runs


def same_release_base(directory: Path, sim: str, base: dict | None) -> dict | None:
    """The results to compare sim with: base, or, in the first run after the
    pinned release moved, the results of the newly pinned release that the
    run of base kept under sim@<release> at the same time, so that a change of
    the release is not reported as a change of the simulator."""
    if base is None or "@" in sim or not base.get("run_url"):
        return base
    same = directory / "latest" / f"{sim}@{pinned_uvm()}.json"
    if same.is_file():
        kept_release = json.loads(same.read_text(encoding="utf-8"))
        if kept_release.get("run_url") == base["run_url"]:
            return kept_release
    return base


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def compare(now: dict[str, dict], before: dict[str, str] | None) -> dict | None:
    """The tests whose result changed since the previous run, or None for a
    simulator's first run. Tests added to or removed from the suite since
    then are only counted."""
    if before is None:
        return None
    passing = sorted(t for t, r in now.items() if r["status"] == "pass"
                     and t in before and before[t] != "pass")
    failing = sorted(t for t, r in now.items() if r["status"] != "pass"
                     and before.get(t) == "pass")
    added = [t for t in now if t not in before]
    return {
        "passing": len(passing),
        "failing": len(failing),
        "passing_tests": passing[:MAX_LISTED],
        "failing_tests": [[t, now[t]["status"], now[t].get("reason", "")]
                          for t in failing[:MAX_LISTED]],
        "added": len(added),
        "added_passing": sum(now[t]["status"] == "pass" for t in added),
        "removed": sum(t not in now for t in before),
    }


def top_reasons(tests: dict[str, dict], status: str,
                excluded: set[str] = frozenset()) -> list[list]:
    """The most frequent reasons of the tests with the status, with their
    numbers: those that at least two tests share, most frequent first. The
    reason that a test needs DPI is counted on its own and left out."""
    counts = Counter(r.get("reason", "")[:REASON_LENGTH] for t, r in tests.items()
                     if r["status"] == status and r.get("reason") and r.get("reason") != NO_DPI
                     and t not in excluded)
    return [[reason, n] for reason, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
            if n >= 2][:TOP_REASONS]


def seeds_of(result: dict) -> list[int]:
    configuration = result.get("configuration", {})
    if isinstance(configuration.get("seeds"), list):
        return configuration["seeds"]
    return [configuration["seed"]] if isinstance(configuration.get("seed"), int) else []


def summarize(result: dict, before: dict[str, str] | None, illegal: set[str] = frozenset(),
              stage_of: dict[str, int] | None = None,
              library: dict[str, str] | None = None) -> dict:
    tests = result["tests"]
    counts = {s: 0 for s in STATUSES}
    chapters: dict[str, list[int]] = {}
    stages: dict[str, list[int]] = {}
    rejections = dpi = 0
    library = library or {}
    fail_causes = Counter()
    for test, r in tests.items():
        status = r["status"]
        counts[status] += 1
        passed = status == "pass"
        row = chapters.setdefault(chapter_of(test), [0, 0])
        row[0] += passed
        row[1] += 1
        if stage_of and test in stage_of:
            row = stages.setdefault(str(stage_of[test]), [0, 0])
            row[0] += passed
            row[1] += 1
        rejections += passed and test in illegal
        dpi += status == "unsupported" and r.get("reason") == NO_DPI
        if status == "fail" and test in library:
            fail_causes[library[test]] += 1
    seeds = seeds_of(result)
    # Both categories already have explanations in coverage/known_causes.json.
    reasons = {s: top_reasons(tests, s, set(library) if s == "fail" else frozenset())
               for s in ("fail", "unsupported")}
    return shown_name({
        "name": result["name"],
        "version": result["version"],
        **({"uvm": uvm} if (uvm := result.get("configuration", {}).get("uvm")
                              or result.get("configuration", {}).get("test_uvm")) else {}),
        "counts": counts,
        "rejections": rejections,
        "unsupported_dpi": dpi,
        "library_fails": sum(fail_causes.values()),
        **({"interpretation_fails": fail_causes["interpretation"]} if library else {}),
        **({"seeds": seeds} if seeds else {}),
        "chapters": dict(sorted(chapters.items(), key=lambda kv: chapter_order(kv[0]))),
        "stages": dict(sorted(stages.items(), key=lambda kv: int(kv[0]))),
        **({"reasons": {s: v for s, v in reasons.items() if v}} if any(reasons.values()) else {}),
        "changes": compare(tests, before),
    })


def suite_commit(root: Path = ROOT, revision: str = "HEAD") -> str:
    """The full commit that revision names in the checkout root, or ""."""
    r = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet",
                        f"{revision}^{{commit}}"], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def compare_releases(pinned: dict[str, str], other: dict[str, str],
                     library: set[str] = frozenset()) -> dict:
    """Which tests match with the pinned release and with another one, for one
    simulator in one run. The library set includes both implementation and
    interpretation differences. library_total counts those that differ with the
    pinned release, and library_matched those of them that match with the
    other one."""
    common = sorted(set(pinned) & set(other))
    on_pinned = {t for t in common if pinned[t] == "pass"}
    on_other = {t for t in common if other[t] == "pass"}
    blocked = [t for t in common if t in library and pinned[t] == "fail"]
    only_other = sorted(on_other - on_pinned)
    only_pinned = sorted(on_pinned - on_other)
    return {
        "tests": len(common),
        "both": len(on_pinned & on_other),
        "only_release": len(only_other),
        "only_pinned": len(only_pinned),
        "neither": len(common) - len(on_pinned | on_other),
        "library_total": len(blocked),
        "library_matched": sum(t in on_other for t in blocked),
        "only_release_tests": only_other[:MAX_LISTED],
        "only_pinned_tests": only_pinned[:MAX_LISTED],
    }


def update(directory: Path, results: list[Path], commit: str, run_url: str, time: str,
           source: str = "nightly", builds: dict[str, str] | None = None,
           suite: Path | None = None) -> dict:
    facts = suite_facts(suite) if suite else suite_facts()
    builds = builds or {}
    run = {
        "time": time,
        "suite_commit": commit,
        "run_url": run_url,
        "tests": facts["tests"],
        "chapters": facts["chapters"],
        "stages": facts["stages"],
        "simulators": {},
        **({"source": source} if source != "nightly" else {}),
    }
    statuses: dict[str, dict[str, str]] = {}
    for path in results:
        result = json.loads(path.read_text(encoding="utf-8"))
        sim = track(result)
        if not kept(sim):
            print(f"results_history: {path.name}: no runner for this simulator; left out",
                  file=sys.stderr)
            continue
        statuses[sim] = {t: r["status"] for t, r in result["tests"].items()}
        # The cause record is that of the pinned release.
        library = None if release_of(result) else facts["library"]
        built = {"source_commit": builds[sim]} if sim in builds else {}
        latest = directory / "latest" / f"{sim}.json"
        previous = directory / "latest" / "previous" / f"{sim}.json"
        newest = json.loads(latest.read_text(encoding="utf-8")) if latest.is_file() else None
        # An earlier attempt of this run already replaced latest/; compare with
        # the run before it, which that attempt kept in latest/previous/.
        again = bool(run_url) and newest is not None and newest.get("run_url") == run_url
        base = newest
        if again:
            base = json.loads(previous.read_text(encoding="utf-8")) if previous.is_file() else None
        base = same_release_base(directory, sim, base)
        if newest and not again and newest.get("time") and \
                parse_time(time) < parse_time(newest["time"]):
            # An earlier run than the latest recorded one. The results of the
            # run before it are not kept, so it is compared with none, and
            # latest/ stays that of the newest run.
            print(f"results_history: {path.name}: {time} is before the latest recorded run "
                  f"of {sim} ({newest['time']}); added in the order of time, not compared, "
                  f"and latest/{sim}.json is kept", file=sys.stderr)
            run["simulators"][sim] = {**summarize(result, None, facts["illegal"],
                                                  facts["stage_of"], library),
                                      **built, "earlier_than_latest": True}
            continue
        run["simulators"][sim] = {**summarize(result, base["tests"] if base else None,
                                              facts["illegal"], facts["stage_of"],
                                              library), **built}
        if newest and not again:
            save_json(previous, newest)
        save_json(latest, {"name": result["name"], "version": result["version"], "time": time,
                           "suite_commit": commit,
                           **({"run_url": run_url} if run_url else {}),
                           **({"source": source} if source != "nightly" else {}),
                           **built,
                           "tests": {t: r["status"] for t, r in result["tests"].items()}})
    releases = {sim: compare_releases(statuses[base_of(sim)], tests, set(facts["library"]))
                for sim, tests in statuses.items() if "@" in sim and base_of(sim) in statuses}
    if releases:
        run["releases"] = releases
    runs = prune(directory)
    if not run["simulators"]:
        # An excluded local import must not replace a run or advance the date.
        render(directory, runs)
        return run
    earlier = [r for r in runs if run_url and r.get("run_url") == run_url]
    if earlier:
        print(f"results_history: {run_url} was recorded before; its record is replaced",
              file=sys.stderr)
        merged = {}
        for r in earlier:
            merged.update(r["simulators"])
        run["simulators"] = {**merged, **run["simulators"]}
        runs = [r for r in runs if r.get("run_url") != run_url]
    run["simulators"] = dict(sorted(run["simulators"].items(), key=lambda kv: sim_order(kv[0])))
    runs = in_time_order(runs + [run])
    save_json(directory / "history.json", {"runs": runs})
    render(directory, runs)
    return run


# ---------------------------------------------------------------- labels


def sim_order(sim: str) -> tuple[int, str]:
    order = list(SIMULATORS)
    return (order.index(sim) if sim in order else len(order), sim)


def sim_colors(sim: str, all_sims: list[str]) -> tuple[str, str]:
    if sim in SIMULATORS:
        return SIMULATORS[sim]
    others = [s for s in all_sims if s not in SIMULATORS]
    return OTHER_COLORS[others.index(sim) % len(OTHER_COLORS)]


def sim_marker(sim: str, all_sims: list[str]) -> str:
    if sim.endswith(KIRIMA_SUFFIX):
        return "diamond" if base_of(sim) == "xezim" else "triangle"
    if base_of(sim) in MARKERS:
        return MARKERS[base_of(sim)]
    others = [s for s in all_sims if s not in MARKERS]
    return OTHER_MARKERS[others.index(sim) % len(OTHER_MARKERS)]


def short_version(version: str) -> str:
    """"13.0" from "Icarus Verilog version 13.0 (stable) (v13_0)", "5.055 devel
    1a2b3c4" from "Verilator 5.055 devel rev v5.054-12-g1a2b3c4", the commit
    from "kirimasim 0.6.1 (commit 2fc029a533d9), built with GNU 13.3.0"."""
    words = version.replace("(", " ").replace(")", " ").replace(",", " ").split()
    if "commit" in words and words.index("commit") + 1 < len(words):
        return words[words.index("commit") + 1][:9]
    for w in words:
        if w[:1].isdigit() and "." in w:
            commit = re.search(r"-g([0-9a-f]{7,})", version)
            return f"{w} devel {commit.group(1)[:7]}" if "devel" in words and commit else w
    return version


def build_label(info: dict) -> str:
    """The commit that was built, or the short form of the version."""
    commit = info.get("source_commit")
    return commit[:9] if commit else short_version(info["version"])


def label(info: dict) -> str:
    return f"{info['name']} {build_label(info)}".strip()


def parse_time(text: str) -> dt.datetime:
    """The time of a run; one without a UTC offset is in UTC."""
    time = dt.datetime.fromisoformat(text.replace("Z", "+00:00"))
    return time if time.tzinfo else time.replace(tzinfo=dt.timezone.utc)


def matched(info: dict) -> int:
    return info["counts"]["pass"]


def ran(info: dict) -> int:
    return sum(info["counts"].values())


def percent(part: int, whole: int) -> str:
    return f"{100 * part / whole:.1f}%" if whole else "—"


def has_failure_breakdown(info: dict) -> bool:
    """Without separate counts, only a zero failure total implies two zeros."""
    return "interpretation_fails" in info or not info["counts"]["fail"]


def parts(info: dict) -> dict[str, int]:
    """The counts of PARTS for one result."""
    c = info["counts"]
    rejections = info.get("rejections", 0)
    dpi = info.get("unsupported_dpi", 0)
    total = info.get("library_fails", 0)
    interpretation = info.get("interpretation_fails", 0)
    split = has_failure_breakdown(info)
    return {"runtime": c["pass"] - rejections, "rejection": rejections,
            "fail": c["fail"] - total, "library": total - interpretation if split else 0,
            "interpretation": interpretation, "combined": 0 if split else total,
            "known": c["known"], "other": c["unsupported"] - dpi, "dpi": dpi}


def seeds_text(info: dict, language: str = "en") -> str:
    seeds = info.get("seeds")
    if not seeds:
        return localized(language, "default", "既定")
    return ", ".join(map(str, seeds))


# ---------------------------------------------------------------- SVG

FONT = ('-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans","Noto Sans CJK JP",'
        'Helvetica,Arial,sans-serif')


def svg_document(width: int, height: int, colors: dict[str, tuple[str, str]], body: list[str],
                 description: str) -> str:
    """An SVG image whose colors follow the viewer's color scheme. colors maps a
    class name to its light and dark color, used as stroke and fill. Lines
    and shapes of class mk are not filled."""
    light = "".join(f".c-{k}{{stroke:{v[0]};fill:{v[0]}}}" for k, v in colors.items())
    dark = "".join(f".c-{k}{{stroke:{v[1]};fill:{v[1]}}}" for k, v in colors.items())
    # After the colors, which would fill lines and markers otherwise.
    unfilled = ".line{fill:none}.mk{fill:none;stroke-width:1.6}"
    style = (
        f"text{{font-family:{FONT};font-size:12px;fill:#1f2328;stroke:none}}"
        ".bg{fill:#ffffff}.muted{fill:#59636e}.title{font-size:15px;font-weight:600}"
        ".strong{font-weight:600}.small{font-size:11px}"
        ".grid{stroke:#d1d9e0;stroke-width:1}.axis{stroke:#818b98;stroke-width:1}"
        ".track{fill:#eff2f5;stroke:none}"
        ".line{fill:none;stroke-width:2}.dashed{stroke-dasharray:5 4}"
        + light + unfilled +
        "@media (prefers-color-scheme:dark){text{fill:#f0f6fc}.bg{fill:#0d1117}"
        ".muted{fill:#9198a1}.grid{stroke:#3d444d}.axis{stroke:#656c76}"
        ".track{fill:#21262d}" + dark + unfilled + "}"
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img">\n'
            f"<title>{html.escape(description)}</title>\n<style>{style}</style>\n"
            f'<rect class="bg" width="{width}" height="{height}" rx="6"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def text(x: float, y: float, content: str, cls: str = "", anchor: str = "start",
         extra: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}"{c} text-anchor="{anchor}"{extra}>'
            f"{html.escape(content)}</text>")


def text_units(content: str) -> int:
    """The width of a text in half-width characters."""
    return sum(2 if unicodedata.east_asian_width(c) in ("W", "F") else 1 for c in content)


def test_count_y_max(runs: list[dict]) -> int:
    """The upper limit of the test-count charts: the next 500 above the most
    tests of a run, in the suite or in the results of one simulator, so that
    the charts follow the suite as it grows."""
    most = max([r.get("tests", 0) for r in runs]
               + [ran(info) for r in runs for info in r["simulators"].values()], default=0)
    return (int(most) // 500 + 1) * 500


def nice_ceiling(value: float) -> float:
    if value <= 0:
        return 1
    power = 10 ** math.floor(math.log10(value))
    for m in (1, 2, 2.5, 5, 10):
        if value <= m * power:
            return m * power
    return 10 * power


class TimeAxis:
    """Maps run times to x positions, and chooses the dates to label."""

    def __init__(self, times: list[dt.datetime], left: float, right: float):
        self.left, self.right = left, right
        self.start, self.end = min(times), max(times)
        if self.end - self.start < dt.timedelta(hours=12):
            self.start -= dt.timedelta(days=1)
            self.end += dt.timedelta(days=1)

    def x(self, t: dt.datetime) -> float:
        span = (self.end - self.start).total_seconds()
        return self.left + (self.right - self.left) * (t - self.start).total_seconds() / span

    def ticks(self) -> list[tuple[dt.datetime, str]]:
        """Dates at noon (UTC), the middle of the day they name."""
        days = (self.end - self.start).days + 1
        step = next((s for s in (1, 2, 7, 14, 28, 56, 91, 182, 364) if days / s <= 8), 728)
        fmt = "%Y-%m" if days > 330 else "%m-%d"
        day = dt.datetime.combine(self.start.date(), dt.time(12), dt.timezone.utc)
        if day < self.start:
            day += dt.timedelta(days=1)
        out = []
        while day <= self.end:
            out.append((day, day.strftime(fmt)))
            day += dt.timedelta(days=step)
        return out


def plot_frame(axis: TimeAxis, top: float, bottom: float, y_max: float, y_suffix: str,
               pad: float = 0) -> list[str]:
    """Grid lines, y labels and date ticks. pad widens the plot area beyond the
    first and the last run on each side."""
    body = []
    left, right = axis.left - pad, axis.right + pad
    for i in range(6):
        value = y_max * i / 5
        y = bottom - (bottom - top) * i / 5
        body.append(f'<line class="grid" x1="{left}" x2="{right}" y1="{y:.1f}" y2="{y:.1f}"/>')
        shown = f"{value:g}" if value != int(value) else f"{int(value)}"
        body.append(text(left - 8, y + 4, shown + y_suffix, "muted", "end"))
    body.append(f'<line class="axis" x1="{left}" x2="{right}" y1="{bottom}" y2="{bottom}"/>')
    for t, name in axis.ticks():
        x = axis.x(t)
        body.append(f'<line class="axis" x1="{x:.1f}" x2="{x:.1f}" y1="{bottom}" '
                    f'y2="{bottom + 4}"/>')
        body.append(text(x, bottom + 18, name, "muted", "middle"))
    return body


def marker(shape: str, cls: str, x: float, y: float) -> str:
    """The outline of a marker of the given shape centered at (x, y); "dot" is a
    small filled circle."""
    if shape == "dot":
        return f'<circle class="c-{cls}" cx="{x:.1f}" cy="{y:.1f}" r="2.5"/>'
    if shape == "square":
        return (f'<rect class="mk c-{cls}" x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" '
                f'height="9"/>')
    if shape == "diamond":
        points = [(x, y - 3.5), (x + 3.5, y), (x, y + 3.5), (x - 3.5, y)]
    elif shape == "triangle":
        points = [(x, y - 3.5), (x + 3.2, y + 2.5), (x - 3.2, y + 2.5)]
    elif shape == "triangle-down":
        points = [(x, y + 3.5), (x + 3.2, y - 2.5), (x - 3.2, y - 2.5)]
    else:
        return f'<circle class="mk c-{cls}" cx="{x:.1f}" cy="{y:.1f}" r="7.5"/>'
    shown = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
    return f'<polygon class="mk c-{cls}" points="{shown}"/>'


def legend(entries: list[tuple[str, str, bool, str]], x: float, y: float,
           right: float) -> tuple[list[str], float]:
    """entries: class name, text, whether the line is dashed, and the shape of
    its markers. Entries go on as many rows as needed before right; returns the
    elements and the baseline of the last row."""
    body = []
    start = x
    for cls, content, dashed, shape in entries:
        width = 36 + 7 * text_units(content)
        if x > start and x + width - 10 > right:
            x, y = start, y + 20
        dash = " dashed" if dashed else ""
        body.append(f'<line class="line{dash} c-{cls}" x1="{x}" x2="{x + 18}" '
                    f'y1="{y - 4}" y2="{y - 4}"/>')
        body.append(marker(shape, cls, x + 9, y - 4))
        body.append(text(x + 24, y, content))
        x += width
    return body, y


def swatches(entries: list[tuple[str, str]], x: float, y: float,
             right: float) -> tuple[list[str], float]:
    """Color boxes with their names (class name, text), on as many rows as
    needed before right; returns the elements and the baseline of the last
    row."""
    body = []
    start = x
    for cls, content in entries:
        width = 30 + 6.8 * text_units(content)
        if x > start and x + width - 10 > right:
            x, y = start, y + 20
        body.append(f'<rect class="c-{cls}" x="{x}" y="{y - 10}" width="12" height="12" rx="2"/>')
        body.append(text(x + 18, y, content))
        x += width
    return body, y


def line_chart(title: str, subtitle: str, runs: list[dict],
               series: list[tuple[str, str, bool, str, list[float | None]]],
               colors: dict[str, tuple[str, str]], y_max: float | None = None,
               y_suffix: str = "", shown=lambda v: f"{v:g}") -> str:
    """series: class name, legend text, dashed, marker shape, and one value per
    run (None where the run has none). colors maps the class names to their
    colors. The legend gives each series' latest value, written by shown."""
    width = 880
    times = [parse_time(r["time"]) for r in runs]
    axis = TimeAxis(times, 64, width - 28)
    values = [v for *_, vs in series for v in vs if v is not None]
    y_max = y_max or nice_ceiling(max(values, default=1) * 1.05)
    body = [text(20, 28, title, "title"), text(20, 48, subtitle, "muted")]
    entries = []
    for cls, name, dashed, shape, vs in series:
        latest = next((v for v in reversed(vs) if v is not None), None)
        entries.append((cls, name if latest is None else f"{name}: {shown(latest)}",
                        dashed, shape))
    rows, last_row = legend(entries, 20, 74, width - 20)
    body += rows
    top = last_row + 18
    bottom = top + 248
    height = int(bottom + 40)
    body += plot_frame(axis, top, bottom, y_max, y_suffix)

    def y(v: float) -> float:
        return bottom - (bottom - top) * v / y_max

    for cls, _, dashed, _, vs in series:
        segment: list[str] = []
        segments = [segment]
        for t, v in zip(times, vs):
            if v is None:
                segment = []
                segments.append(segment)
            else:
                segment.append(f"{axis.x(t):.1f},{y(v):.1f}")
        dash = " dashed" if dashed else ""
        for seg in segments:
            if len(seg) > 1:
                body.append(f'<polyline class="line{dash} c-{cls}" points="{" ".join(seg)}"/>')
    # Markers after all the lines, so that no line covers them. A dashed series
    # has them only while it has a single point, which a line cannot show.
    for cls, _, dashed, shape, vs in series:
        points = [(t, v) for t, v in zip(times, vs) if v is not None]
        if len(runs) <= 60 and (not dashed or len(points) == 1):
            for t, v in points:
                body.append(marker(shape, cls, axis.x(t), y(v)))
    return svg_document(width, height, colors, body, f"{title}: {subtitle}")


def stacked_chart(title: str, subtitle: str, runs: list[dict], sim: str,
                  language: str = "en") -> str:
    """Columns of the results of one simulator by status, one per run."""
    width, height = 880, 340
    top, bottom = 92, height - 40
    times = [parse_time(r["time"]) for r in runs]
    axis = TimeAxis(times, 64 + 16, width - 40)   # room for half a column at each end
    infos = [r["simulators"].get(sim) for r in runs]
    y_max = test_count_y_max(runs)
    body = [text(20, 28, title, "title"), text(20, 48, subtitle, "muted")]
    used = [s for s in STATUSES if any(i and i["counts"][s] for i in infos)]
    labels = STATUS_LABELS_JA if language == "ja" else STATUS_LABELS
    rows, _ = swatches([(s, labels[s]) for s in used], 20, 74, width - 20)
    body += rows
    body += plot_frame(axis, top, bottom, y_max, "", 16)
    gaps = [b - a for a, b in zip(times, times[1:])]
    spacing = min((axis.x(times[0] + g) - axis.left for g in gaps), default=40)
    bar = max(2.0, min(28.0, spacing * 0.7))
    for t, info in zip(times, infos):
        if not info:
            continue
        base = bottom
        for s in used:
            h = (bottom - top) * info["counts"][s] / y_max
            if h > 0:
                body.append(f'<rect class="c-{s}" x="{axis.x(t) - bar / 2:.1f}" '
                            f'y="{base - h:.1f}" width="{bar:.1f}" height="{h:.1f}"/>')
            base -= h
    return svg_document(width, height, STATUS_COLORS, body, f"{title}: {subtitle}")


def latest_snapshots(runs: list[dict]) -> dict[str, tuple[dict, dict]]:
    """Each simulator's latest real run and result, retaining its provenance."""
    latest = {}
    for run in runs:
        for sim, info in run["simulators"].items():
            if not info.get("earlier_than_latest") or sim not in latest:
                latest[sim] = (run, info)
    return dict(sorted(latest.items(), key=lambda item: sim_order(item[0])))


def earlier_kirima_tags(runs: list[dict]) -> tuple[str, ...]:
    """The tags of the Kirima UVM releases before the locked one that the
    latest results still show, newest first."""
    tags = {kirima_tag(info.get("uvm")) for _, info in latest_snapshots(runs).values()}
    return tuple(sorted(tags - {None, KIRIMA_LOCK["tag"]}, key=tag_order, reverse=True))


def change_numbers(info: dict) -> tuple[int, int] | None:
    """Tests that newly match (new tests that match included) and tests that
    no longer match since the simulator's previous run, or None."""
    ch = info.get("changes")
    if not ch:
        return None
    return ch["passing"] + ch["added_passing"], ch["failing"]


def summary_chart(runs: list[dict], language: str = "en") -> str:
    """One bar per simulator: its latest result, split into PARTS, out of the
    tests it ran, with the change since its previous run. The README of main
    shows this picture."""
    tr = lambda en, ja: localized(language, en, ja)
    latest = latest_snapshots(runs)
    newest = runs[-1]
    width = 1000
    name_x, bar_x, bar_right = 20, 222, 515
    row_height = 70
    used = [p for p in PARTS
            if any(parts(info)[p] for _, info in latest.values())] or ["runtime"]
    title = tr("Nightly results of the UVM suite", "UVMスイートの夜間実行結果")
    others = sorted({sim.split("@", 1)[1] for sim in latest if "@" in sim and not sim.endswith(KIRIMA_SUFFIX)})
    releases = tr(f"pinned UVM {pinned_uvm()}", f"固定版UVM {pinned_uvm()}") + (tr(
        f", UVM {', '.join(others)} where marked", f"（行に版のあるものはUVM {'、'.join(others)}）")
        if others else "")
    tags = {kirima_tag(info.get("uvm")) for sim, (_, info) in latest.items()
            if sim.endswith(KIRIMA_SUFFIX)} - {None}
    if tags:
        releases += f" / Kirima UVM {', '.join(sorted(tags, key=tag_order, reverse=True))} (fix)"
    subtitle = tr(
        f"Latest run {parse_time(newest['time']):%Y-%m-%d %H:%M} UTC · suite "
        f"{newest['suite_commit'][:7]} · {newest['tests']} tests · {releases}",
        f"最新の実行 {parse_time(newest['time']):%Y-%m-%d %H:%M} UTC・スイート "
        f"{newest['suite_commit'][:7]}・テスト{newest['tests']}件・{releases}")
    body = [text(20, 28, title, "title"), text(20, 48, subtitle, "muted")]
    rows, last = swatches([(PART_CLASSES[p], PART_LABELS[language][p]) for p in used],
                          20, 76, width - 20)
    body += rows
    # Keep small counts visible even when the bar segment is less than a pixel.
    columns = [(559, tr("Fail total", "Fail 合計")),
               (656, tr("Accellera UVM", "Accellera UVM 実装")),
               (760, tr("Interpretation", "規格解釈")),
               (832, tr("Other", "その他")),
               (883, tr("Known", "既知")),
               (952, tr("Unsupported", "未対応"))]
    top = last + 46
    body.append(text(name_x, top - 16, tr("Simulator", "シミュレータ"), "muted strong"))
    body.append(text(bar_x, top - 16, tr("Matches / total and change", "一致数／対象件数と前回比"), "muted strong"))
    for x, heading in columns:
        body.append(text(x, top - 16, heading, "small strong", "middle"))
    scale = max([ran(info) for _, info in latest.values()] + [newest.get("tests", 0), 1])
    for i, (sim, (run, info)) in enumerate(latest.items()):
        y = top + row_height * i
        body.append(f'<line class="grid" x1="20" y1="{y - 5}" x2="{width - 20}" y2="{y - 5}"/>')
        body.append(text(name_x, y + 14, info["name"], "strong"))
        detail = build_label(info)
        if info.get("seeds"):
            seeds = tr(f"seeds {seeds_text(info)}", f"seed {seeds_text(info)}")
            if text_units(detail + seeds) > 29:
                body.append(text(name_x, y + 59, seeds, "muted small"))
            else:
                detail += tr(" · ", "・") + seeds
        body.append(text(name_x, y + 30, detail, "muted small"))
        source = run.get("source")
        if source or run is not newest:
            source_ja = "ローカル" if source == "local" else source
            body.append(text(name_x, y + 45, tr(
                f"recorded {parse_time(run['time']):%Y-%m-%d}" + (f" ({source})" if source else ""),
                f"{parse_time(run['time']):%Y-%m-%d}の記録" + (f"（{source_ja}）" if source else "")),
                "muted small"))
        body.append(f'<rect class="track" x="{bar_x}" y="{y + 22}" '
                    f'width="{bar_right - bar_x}" height="14" rx="3"/>')
        x = bar_x
        counts = parts(info)
        for p in used:
            w = (bar_right - bar_x) * counts[p] / scale
            if w > 0:
                body.append(f'<rect class="c-{PART_CLASSES[p]}" x="{x:.1f}" y="{y + 22}" '
                            f'width="{w:.1f}" height="14" style="stroke:none"/>')
            x += w
        c = info["counts"]
        # A carried-forward row or a two-state run can cover a different suite size.
        total = ran(info)
        body.append(text(bar_x, y + 14,
                         f"{c['pass']} / {total} ({percent(c['pass'], total)})", "strong"))
        body.append(f'<rect class="track" x="598" y="{y + 8}" width="257" height="42" rx="5"/>')
        values = [c["fail"], counts["library"], counts["interpretation"], counts["fail"],
                  c["known"], c["unsupported"]]
        split = has_failure_breakdown(info)
        for j, ((x, _), value) in enumerate(zip(columns, values)):
            if j in (1, 2) and not split:
                continue
            body.append(text(x, y + 33, str(value), "strong" if j == 0 else "", "middle"))
        if not split:
            n = counts["combined"]
            label = tr(f"UVM + spec (legacy) {n}", f"旧集計・実装＋解釈 {n}") if n else "—"
            body.append(text(710, y + 33, label, "muted small", "middle"))
        numbers = change_numbers(info)
        if numbers is None:
            change = tr("first run", "初回の実行") if not info.get("earlier_than_latest") else ""
        else:
            change = tr(f"since the previous run: +{numbers[0]} −{numbers[1]}",
                        f"前回の実行から: +{numbers[0]} −{numbers[1]}")
        breakdown = tr(
            f"{counts['runtime']} runtime + {counts['rejection']} rejections",
            f"実行 {counts['runtime']} + 拒否 {counts['rejection']}")
        body.append(text(bar_right, y + 14, breakdown, "muted small", "end"))
        body.append(text(bar_x, y + 53, change, "muted small"))
    height = int(top + row_height * max(len(latest), 1) + 6)
    return svg_document(width, height, STATUS_COLORS, body, f"{title}: {subtitle}")


def heatmap(runs: list[dict], key: str, title: str, row_title, language: str = "en") -> str:
    """The latest results by the groups of key ("chapters" or "stages"), with
    the actual date and suite of each column."""
    latest = latest_snapshots(runs)
    sims = list(latest)
    order = chapter_order if key == "chapters" else (lambda k: int(k))
    groups = sorted({g for _, info in latest.values() for g in info.get(key, {})}, key=order)
    col, row, head = 190, 22, 134
    left = 20 + max([7 * text_units(row_title(g)) + 24 for g in groups] + [120])
    width = int(left + col * max(len(sims), 1) + 20)
    height = head + row * len(groups) + 20
    body = [text(20, 28, title, "title"),
            text(20, 48, localized(language,
                "Latest recorded result for each simulator; dates and suite commits can differ",
                "各シミュレータの最新記録（日付・スイートのコミットは列ごとに異なる場合があります）"), "muted")]
    for i, sim in enumerate(sims):
        run, info = latest[sim]
        cx = left + col * i + col / 2
        body.append(text(cx, head - 64, info["name"], "", "middle", ' font-weight="600"'))
        body.append(text(cx, head - 48, build_label(info), "muted", "middle"))
        body.append(text(cx, head - 32, f"{parse_time(run['time']):%Y-%m-%d %H:%M} UTC",
                         "muted", "middle"))
        body.append(text(cx, head - 16,
                         localized(language, "Suite", "スイート") +
                         f" {run['suite_commit'][:7]} / {run.get('source', 'nightly')}",
                         "muted", "middle"))
    for j, group in enumerate(groups):
        y = head + row * j
        body.append(text(20, y + 15, row_title(group)))
        for i, sim in enumerate(sims):
            passed, total = latest[sim][1].get(key, {}).get(group, [0, 0])
            x = left + col * i
            if total:
                rate = passed / total
                hue = round(120 * rate)
                body.append(f'<rect x="{x + 2}" y="{y + 2}" width="{col - 4}" height="{row - 4}" '
                            f'rx="3" style="fill:hsl({hue},70%,45%);fill-opacity:0.35"/>')
                content = f"{passed}/{total}  {100 * rate:.0f}%"
            else:
                content = "—"
            body.append(text(x + col / 2, y + 15, content, "", "middle"))
    return svg_document(width, height, {}, body, title)


def render(directory: Path, runs: list[dict]) -> None:
    runs = [one_kirima_track({**r, "simulators": {s: shown_name(v) for s, v in r["simulators"].items()
                                                  if has_runner(s) and not superseded(s)}})
            for r in runs]
    if not runs:
        # A local archive may contain only measurements that were dropped.
        # Clear only the generated reports in such a results directory.
        if (directory / "history.json").is_file():
            for name in ("README.md", "README.ja.md"):
                path = directory / name
                if path.is_file() and "charts/summary" in path.read_text(encoding="utf-8"):
                    path.unlink()
            for chart in (directory / "charts").glob("*.svg"):
                if (chart.stem.removesuffix(".ja") in {"summary", "overview", "rate", "stages", "chapters"}
                        or chart.name.startswith("status-")):
                    chart.unlink()
        return
    sims = sorted({s for r in runs for s in r["simulators"]}, key=sim_order)
    colors = {"total": ("#59636e", "#9198a1"), **{sim: sim_colors(sim, sims) for sim in sims}}
    last = {sim: next(r["simulators"][sim] for r in reversed(runs) if sim in r["simulators"])
            for sim in sims}
    record = stage_record()
    charts = directory / "charts"
    charts.mkdir(parents=True, exist_ok=True)

    counts = [(sim, label(last[sim]), False, sim_marker(sim, sims),
               [matched(r["simulators"][sim]) if sim in r["simulators"] else None for r in runs])
              for sim in sims]
    rates = [(sim, label(last[sim]), False, sim_marker(sim, sims),
              [100 * matched(r["simulators"][sim]) / ran(r["simulators"][sim])
               if sim in r["simulators"] and ran(r["simulators"][sim]) else None for r in runs])
             for sim in sims]
    for language in ("en", "ja"):
        suffix = ".ja" if language == "ja" else ""
        total = ("total", localized(language, "tests in the suite", "スイートのテスト数"),
                 True, "dot", [r["tests"] for r in runs])
        (charts / f"summary{suffix}.svg").write_text(summary_chart(runs, language),
                                                     encoding="utf-8")
        (charts / f"overview{suffix}.svg").write_text(line_chart(
            localized(language, "Tests that match their expected results", "期待結果に一致するテスト数"),
            localized(language,
                "Recorded runs of the suite; local imports are identified in the report",
                "スイートの実行記録（ローカル取り込みはレポートに明記）"),
            runs, counts + [total], colors, y_max=test_count_y_max(runs),
            shown=lambda v: f"{v:.0f}"), encoding="utf-8")
        (charts / f"rate{suffix}.svg").write_text(line_chart(
            localized(language, "Share of the tests that match", "一致したテストの割合"),
            localized(language, "Matching tests out of the tests run, in percent",
                      "実行したテストに占める一致したテストの割合（%）"),
            runs, rates, colors, y_max=100, y_suffix="%", shown=lambda v: f"{v:.1f}%"),
            encoding="utf-8")
        (charts / f"stages{suffix}.svg").write_text(heatmap(
            runs, "stages",
            localized(language, "Matching tests by kirimasim bring-up stage",
                      "kirimasimの立ち上げ段階別の一致テスト数"),
            lambda s: stage_title(s, record, language), language), encoding="utf-8")
        (charts / f"chapters{suffix}.svg").write_text(heatmap(
            runs, "chapters",
            localized(language, "Matching tests by clause and annex", "章・附属書別の一致テスト数"),
            lambda c: f"{c}  {chapter_title(c, language)}", language), encoding="utf-8")
        for sim in sims:
            (charts / f"status-{sim}{suffix}.svg").write_text(stacked_chart(
                localized(language, f"{last[sim]['name']}: results by status",
                          f"{last[sim]['name']}：ステータス別の結果"),
                localized(language,
                    "Tests that match, differ, are known differences, or use what the simulator does not support",
                    "一致・不一致・既知の差異・未対応のテスト数"),
                runs, sim, language), encoding="utf-8")
        readme = "README.ja.md" if language == "ja" else "README.md"
        (directory / readme).write_text(report(runs, sims, language), encoding="utf-8")
    current_status = {f"status-{sim}{suffix}.svg" for sim in sims for suffix in ("", ".ja")}
    for old in charts.glob("status-*.svg"):
        if old.name not in current_status:
            old.unlink()


# ---------------------------------------------------------------- report


def commit_link(commit: str) -> str:
    return f"[`{commit[:7]}`]({SERVER}/{REPOSITORY}/commit/{commit})" if commit else "—"


def build_cell(sim: str, info: dict) -> str:
    """The version, and the built commit linked to its source."""
    commit = info.get("source_commit")
    if not commit:
        return info["version"]
    source = SOURCES.get(base_of(sim))
    shown = f"[`{commit[:9]}`]({source}/commit/{commit})" if source else f"`{commit[:9]}`"
    return f"{info['version']}, {shown}"


def cell(value: str) -> str:
    """Text for a Markdown table cell."""
    return value.replace("|", "\\|").replace("\n", " ")


def change_text(changes: dict | None, language: str = "en", earlier: bool = False) -> str:
    if earlier:
        return localized(language, "not compared (earlier than the latest recorded run)",
                         "比較なし（記録済みの最新実行より前の実行）")
    if changes is None:
        return localized(language, "first run", "初回の実行")
    parts_ = []
    if changes["passing"]:
        parts_.append(localized(language, f"{changes['passing']} newly match",
                                f"新たに一致 {changes['passing']}件"))
    if changes["failing"]:
        parts_.append(localized(language, f"{changes['failing']} no longer match",
                                f"一致しなくなったテスト {changes['failing']}件"))
    if changes["added"]:
        parts_.append(localized(language,
            f"{changes['added']} new tests ({changes['added_passing']} match)",
            f"新規テスト {changes['added']}件（一致 {changes['added_passing']}件）"))
    if changes["removed"]:
        parts_.append(localized(language, f"{changes['removed']} tests removed",
                                f"削除されたテスト {changes['removed']}件"))
    return localized(language, ", ", "、").join(parts_) or localized(language, "no change", "変化なし")


def results_table(rows: list[tuple[str, dict, dict]], language: str = "en",
                  with_change: bool = False) -> str:
    """rows: simulator, run and result. Known differences get a column only
    when a row has one."""
    tr = lambda en, ja: localized(language, en, ja)
    known = any(info["counts"]["known"] for _, _, info in rows)
    combined = any(parts(info)["combined"] for _, _, info in rows)
    head = [tr("Simulator", "シミュレータ"), tr("Build", "ビルド"), tr("Run (UTC)", "実行 (UTC)"),
            tr("Suite", "スイート"), tr("Seeds", "seed"), tr("Match", "一致"),
            tr("Runtime / rejection", "実行 / 拒否"),
            tr("Fail total", "Fail 合計"), tr("Accellera UVM implementation", "Accellera UVM 実装"),
            tr("Spec interpretation", "規格解釈"),
            *([tr("UVM + spec (legacy)", "実装＋解釈（旧集計）")] if combined else []),
            tr("Other failures", "その他の不一致"),
            *([tr("Known differences", "既知の差異")] if known else []),
            tr("Unsupported (needs DPI)", "未対応（うちDPIが必要）"),
            *([tr("Since the previous run", "前回実行からの変化")] if with_change else [])]
    align = ["---"] * 5 + ["---:"] * (len(head) - 5)
    if with_change:
        align[-1] = "---"
    lines = ["| " + " | ".join(row) + " |" for row in (head, align)]
    for sim, run, info in rows:
        c, p = info["counts"], parts(info)
        source = run.get("source", "nightly")
        when = f"{parse_time(run['time']):%Y-%m-%d %H:%M}" + (f" ({source})" if source != "nightly" else "")
        split = has_failure_breakdown(info)
        values = [info["name"], cell(build_cell(sim, info)), when, commit_link(run["suite_commit"]),
                  seeds_text(info, language), f"{c['pass']} ({percent(c['pass'], ran(info))})",
                  f"{p['runtime']} / {p['rejection']}", str(c["fail"]),
                  str(p["library"]) if split else "—", str(p["interpretation"]) if split else "—",
                  *([str(p["combined"]) if p["combined"] else "—"] if combined else []),
                  str(p["fail"]),
                  *([str(c["known"])] if known else []),
                  f"{c['unsupported']} ({info.get('unsupported_dpi', 0)})",
                  *([change_text(info["changes"], language, info.get("earlier_than_latest", False))]
                    if with_change else [])]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def latest_results_table(runs: list[dict], language: str = "en") -> str:
    return results_table([(sim, run, info) for sim, (run, info) in latest_snapshots(runs).items()],
                         language)


def changes_section(run: dict, language: str = "en") -> str:
    out = []
    labels = STATUS_LABELS_JA if language == "ja" else STATUS_LABELS
    for sim, info in run["simulators"].items():
        changes = info["changes"]
        if not changes or not (changes["passing"] or changes["failing"]):
            continue
        out.append(f"### {info['name']}")
        out.append("")
        if changes["passing"]:
            listed = ", ".join(f"`{t}`" for t in changes["passing_tests"])
            more = changes["passing"] - len(changes["passing_tests"])
            out.append(localized(language, f"Newly match ({changes['passing']}): {listed}",
                                 f"新たに一致（{changes['passing']}件）: {listed}")
                       + (localized(language, f" and {more} more", f"、ほか{more}件") if more else ""))
            out.append("")
        if changes["failing"]:
            out.append(localized(language, f"No longer match ({changes['failing']}):",
                                 f"一致しなくなったテスト（{changes['failing']}件）:"))
            out.append("")
            for test, status, reason in changes["failing_tests"]:
                why = f" — {reason}" if reason else ""
                out.append(f"- `{test}`: {labels[status]}{why}")
            more = changes["failing"] - len(changes["failing_tests"])
            if more:
                out.append(localized(language, f"- and {more} more", f"- ほか{more}件"))
            out.append("")
    if not out:
        return localized(language, "No test changed its result since the previous run.\n",
                         "前回の実行から結果が変わったテストはありません。\n")
    return "\n".join(out)


def releases_section(runs: list[dict], language: str = "en") -> str:
    """Show the latest paired run per simulator, including less frequent runs."""
    latest = {}
    for run in runs:
        for sim, comparison in run.get("releases", {}).items():
            if sim in run["simulators"] and base_of(sim) in run["simulators"] and not superseded(sim):
                latest[sim] = (run, comparison)
    if not latest:
        return ""
    tr = lambda en, ja: localized(language, en, ja)
    pinned = pinned_uvm()
    out = []
    by_release: dict[str, list[tuple[str, dict]]] = {}
    for sim in sorted(latest, key=sim_order):
        by_release.setdefault(sim.split("@", 1)[1], []).append((sim, latest[sim][1]))
    for release, rows in sorted(by_release.items()):
        kirima = release == KIRIMA_LOCK["version"]
        # The release each row was measured with: an earlier Kirima UVM
        # release for a simulator that has not run with the locked one yet.
        shown = {sim: release for sim, _ in rows}
        if kirima:
            out += [tr("## Kirima UVM fix vs Accellera UVM", "## Kirima UVM 修正版と Accellera UVM の比較"), ""]
            release = f"{KIRIMA_LOCK['tag']} (fix)"
            tags = {sim: kirima_tag(latest[sim][0]["simulators"][sim].get("uvm")) or KIRIMA_LOCK["tag"]
                    for sim, _ in rows}
            shown = {sim: f"{tag} (fix)" for sim, tag in tags.items()}
        else:
            out += [tr(f"## UVM {release} compared with the pinned release",
                       f"## UVM {release}と固定版の比較"), ""]
        out += [tr(f"Each row uses the most recent run with both Accellera UVM {pinned} and "
                   f"{'Kirima ' if kirima else ''}UVM {release}. A test matches on a release when "
                   f"its output matches the expectation, which comes from the standard and does not "
                   f"depend on the release. The last column shows how many failures classified as "
                   f"implementation or interpretation differences on the pinned release match with UVM {release}.",
                   f"各行は Accellera UVM {pinned} と {'Kirima ' if kirima else ''}UVM {release} で"
                   "同じテストを測定した最新の組です。期待値は規格から導いたもので、版によりません。"
                   f"最後の列は、固定版で「Accellera UVM 実装」または「規格解釈」に分類した不一致のうち、"
                   f"UVM {release}では一致したテストの数です。")
                + (tr(f" A simulator that names an earlier release has not run with {release} yet.",
                      f"前の配布版を付けたシミュレータは、まだ {release} で実行していません。")
                   if set(shown.values()) != {release} else ""),
                "",
                ("| " + tr("Run (UTC)", "実行 (UTC)") + " " if kirima else "") +
                tr(f"| Simulator | Tests | Match on both | Only on {release} | Only on {pinned} | "
                   f"On neither | Implementation or interpretation differences matching on {release} |",
                   f"| シミュレータ | テスト数 | 両方で一致 | {release}だけで一致 | {pinned}だけで一致 | "
                   f"どちらでも不一致 | 実装・規格解釈の不一致のうち{release}で一致 |"),
                ("| --- " if kirima else "") + "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for sim, cmp in rows:
            measured = latest[sim][0]
            when = f"{parse_time(measured['time']):%Y-%m-%d %H:%M}"
            if measured.get("run_url"):
                when = f"[{when}]({measured['run_url']})"
            name = base_of(sim) + (f" ({shown[sim].removesuffix(' (fix)')})" if shown[sim] != release else "")
            out.append((f"| {when} " if kirima else "") + f"| {name} | {cmp['tests']} | {cmp['both']} | {cmp['only_release']} | "
                       f"{cmp['only_pinned']} | {cmp['neither']} | "
                       f"{cmp['library_matched']} / {cmp['library_total']} |")
        out.append("")
        for sim, cmp in rows:
            for key, en, ja in (("only_release_tests", f"Only on {shown[sim]}", f"{shown[sim]}だけで一致"),
                                ("only_pinned_tests", f"Only on {pinned}", f"{pinned}だけで一致")):
                tests = cmp[key]
                if not tests:
                    continue
                total = cmp["only_release" if key == "only_release_tests" else "only_pinned"]
                listed = ", ".join(f"`{t}`" for t in tests[:30])
                more = total - min(len(tests), 30)
                out.append(tr(f"{base_of(sim)}, {en.lower()} ({total}): {listed}",
                              f"{base_of(sim)}、{ja}（{total}件）: {listed}")
                           + (tr(f" and {more} more", f"、ほか{more}件") if more > 0 else ""))
                out.append("")
    return "\n".join(out) + "\n"


def reasons_section(runs: list[dict], language: str = "en") -> str:
    """The most frequent reasons of the tests that differ or are unsupported,
    for each simulator's latest result."""
    out = []
    for sim, (run, info) in latest_snapshots(runs).items():
        reasons = info.get("reasons", {})
        if not reasons:
            continue
        out += [f"### {info['name']}", ""]
        for status in ("unsupported", "fail"):
            rows = reasons.get(status)
            if not rows:
                continue
            out += [localized(language,
                              f"| {STATUS_LABELS[status].capitalize()}: reason | Tests |",
                              f"| {STATUS_LABELS_JA[status]}の理由 | テスト数 |"),
                    "| --- | ---: |"]
            out += [f"| `{cell(reason.replace('`', chr(39)))}` | {n} |" for reason, n in rows]
            out.append("")
    if not out:
        return localized(language, "No reason is shared by two or more tests.\n",
                         "2件以上のテストに共通する理由はありません。\n")
    return "\n".join(out)


def doc_link(run: dict, page: str, anchor: str, language: str) -> str:
    """A link to a page of docs/ at the suite commit of the run; page is the
    English name, whose Japanese counterpart ends in .ja.md."""
    name = page.replace(".md", ".ja.md") if language == "ja" else page
    return f"{SERVER}/{REPOSITORY}/blob/{run['suite_commit']}/docs/{name}" + (
        f"#{anchor}" if anchor else "")


def reader_note(run: dict, language: str = "en") -> str:
    """Link explanations beside the numbers, in the report's own language."""
    if language == "ja":
        guide = doc_link(run, "reading-guide.md", "結果を読む", language)
        faq = doc_link(run, "faq.md", "q5-passfailknownunsupportedはどう違いますか", language)
    else:
        guide = doc_link(run, "reading-guide.md", "read-a-result", language)
        faq = doc_link(run, "faq.md", "q5-what-do-pass-fail-known-and-unsupported-mean", language)
    return localized(language,
        f"A green workflow does not mean every test matched, and a match is a check of the "
        f"standard-derived expectation, not proof of conformance. Read [how to read a result]({guide}) "
        f"and [what each status means]({faq}) before comparing totals. Runtime matches ran the "
        f"design and printed the expected lines; rejections are tests of illegal designs that the "
        f"compiler refused with the expected diagnostic. Unsupported counts tests that use features "
        f"the simulator reports as unsupported and tests skipped because the runner provides no DPI backend. "
        f"The number in parentheses counts only those skipped tests.\n\n"
        f"**Fail total** includes all three categories. Each row uses the suite's "
        f"[cause record]({doc_link(run, 'known-differences.md', 'causes-of-the-known-differences', language)}) "
        f"at the time of the run. Accellera UVM implementation (`library`) and spec interpretation "
        f"(`interpretation`) count failing tests with those labels. Other failures include unclassified "
        f"tests and may depend on the runner. These counts alone cannot establish a simulator bug. "
        f"Legacy rows show the combined count where available. A dash means no separate count.",
        f"workflowが緑でも全テストが一致したわけではありません。また一致は、規格から導いた期待値との照合であり、"
        f"規格適合の証明ではありません。件数を比べる前に[結果の読み方]({guide})と"
        f"[各ステータスの意味]({faq})を読んでください。「実行」は設計を実行して期待どおりの行を出力した一致、"
        f"「拒否」は不正な設計をコンパイラが期待どおりの診断で拒否した一致です。"
        f"「未対応」には、シミュレータが未対応と報告した機能を使うテストと、ランナーがDPIバックエンドを"
        f"使えずに実行を見送ったテストを含めます。括弧内は後者の件数です。\n\n"
        f"**Fail 合計**には3区分すべてを含めます。各行の測定時点の"
        f"[原因の記録]({doc_link(run, 'known-differences.md', '既知差分の原因', language)})に従い、"
        f"失敗したテストを「Accellera UVM 実装」（`library`）、「規格解釈」（`interpretation`）、"
        f"「その他の不一致」に分けます。その他には未分類や実行条件に依存するものも含まれ、"
        f"件数だけでシミュレータの不具合とは判断できません。旧集計で実装と規格解釈の合算値だけが"
        f"残る場合はその値を示します。「—」は個別の集計がないことを示します。")


def summary(run: dict, language: str = "en") -> str:
    """The Markdown that the Nightly workflow adds to its job summary."""
    heading = localized(language,
        f"## Nightly results\n\nSuite commit {commit_link(run['suite_commit'])}, {run['tests']} tests.",
        f"## 夜間実行の結果\n\nスイートのコミット {commit_link(run['suite_commit'])}、テスト{run['tests']}件。")
    rows = [(sim, run, info) for sim, info in run["simulators"].items()]
    table = results_table(rows, language, with_change=True) if rows else localized(
        language, "No simulator produced results.", "結果を出したシミュレータはありません。")
    return (f"{heading}\n\n{table}\n\n"
            + localized(language, "## Changes\n\n", "## 変化\n\n")
            + changes_section(run, language))


def report(runs: list[dict], sims: list[str], language: str = "en") -> str:
    run = runs[-1]
    when = parse_time(run["time"])
    workflow = f"{SERVER}/{REPOSITORY}/actions/workflows/nightly.yml"
    tr = lambda english, japanese: localized(language, english, japanese)
    chart = lambda name: f"charts/{name}{'.ja' if language == 'ja' else ''}.svg?v={when:%Y%m%dT%H%M%S}"
    link_label = (tr("local result", "ローカル実行結果") if run.get("source") == "local"
                  else tr("workflow run", "ワークフロー実行"))
    run_link = tr(", ", "、") + f"[{link_label}]({run['run_url']})" if run.get("run_url") else ""
    stages_doc = doc_link(run, "kirimasim-stages.md", "", language)
    lines = [
        tr("# Nightly results of kirimasim-uvm-tests", "# kirimasim-uvm-tests の夜間実行結果"),
        "",
        "[English](README.md) / [日本語](README.ja.md)",
        "",
        tr(f"The [Nightly workflow]({workflow}) of [kirimasim-uvm-tests]({SERVER}/{REPOSITORY}) "
           "writes this branch. Each night it builds the latest kirimasim, the latest "
           f"iverilog-uvm and the latest Xezim from source, runs every test on `main` with the pinned UVM {pinned_uvm()} "
           "library and DPI disabled, adds the results to `history.json` and draws the charts "
           "below. Local runs can also be imported and are marked `local`.",
           f"[kirimasim-uvm-tests]({SERVER}/{REPOSITORY}) の[夜間ワークフロー]({workflow})が"
           "このブランチを更新します。毎晩、最新の kirimasim、iverilog-uvm、Xezim をソースからビルドし、"
           f"`main` の全テストを固定版の UVM {pinned_uvm()} ライブラリで、DPI を使わずに実行して、"
           "結果を `history.json` に追加し、以下の図を描きます。"
           "ローカル実行の結果も取り込むことができ、`local` と表示します。"),
        "",
        *([tr(f"The pinned library has been UVM {pinned_uvm()} since the run of "
              f"{parse_time(since[0]['time']):%Y-%m-%d}; earlier runs used UVM {since[1]}, and a "
              "row measured with another release names it.",
              f"固定版ライブラリは、{parse_time(since[0]['time']):%Y-%m-%d} の実行から UVM "
              f"{pinned_uvm()} です。それより前の実行は UVM {since[1]} を使いました。"
              "固定版と違う版で測った行には、その版を記します。"), ""]
          if (since := pinned_since(runs)) else []),
        tr(f"Latest run: {when:%Y-%m-%d %H:%M} UTC, suite commit {commit_link(run['suite_commit'])}, "
           f"{run['tests']} tests{run_link}.",
           f"最新の実行: {when:%Y-%m-%d %H:%M} UTC、スイートのコミット {commit_link(run['suite_commit'])}、"
           f"テスト{run['tests']}件{run_link}。"),
        "",
        f"![{tr('Latest results of each simulator', '各シミュレータの最新結果')}]({chart('summary')})",
        "",
        tr("## Latest results per simulator", "## シミュレータごとの最新結果"),
        "",
        tr("Each row uses that simulator's most recent recorded run. Dates, suite commits and "
           "test counts can differ; older results keep their own dates.",
           "各行には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、"
           "テスト数は異なる場合があり、古い結果の日時はそのまま保持します。"),
        "",
        reader_note(run, language),
        "",
        latest_results_table(runs, language),
        "",
        *[f"{text_}\n" for text_ in dict.fromkeys(note(sim, language, earlier_kirima_tags(runs))
                                                   for sim in sims) if text_],
        f"![{tr('Tests that match their expected results', '期待結果に一致するテスト数')}]({chart('overview')})",
        "",
        f"![{tr('Share of the tests that match', '一致したテストの割合')}]({chart('rate')})",
        "",
        tr("## Changes in the latest run", "## 最新の実行での変化"),
        "",
        tr("Tests that match now but did not in the previous run of the same simulator, and "
           "tests that matched then but do not now. Tests added to the suite are counted in the "
           "table of recent runs.",
           "同じシミュレータの前回の実行では一致せず今回は一致したテストと、前回は一致したものの今回は"
           "一致しなくなったテストです。スイートに追加されたテストは「最近の実行」の表で数えます。"),
        "",
        changes_section(run, language),
        releases_section(runs, language),
        tr("## By kirimasim bring-up stage", "## kirimasimの立ち上げ段階別"),
        "",
        tr(f"Every test has the [bring-up stage]({stages_doc}) of the parts of UVM it uses, from "
           "0 (uvm_pkg only) to 6 (register layer). Cells show matching tests / recorded results.",
           f"各テストには、使うUVMの部分に応じた[立ち上げ段階]({stages_doc})（0：uvm_pkgだけ〜6：register層）が"
           "あります。各セルは一致数／結果の件数です。"),
        "",
        f"![{tr('Matching tests by kirimasim bring-up stage', 'kirimasimの立ち上げ段階別の一致テスト数')}]({chart('stages')})",
        "",
        tr("## By clause and annex", "## 章・附属書別"),
        "",
        tr("Each test directory holds the tests of one clause or annex of IEEE 1800.2-2020: "
           "u05 for clause 5, uB for annex B. Cells show matching tests / recorded results.",
           "テストのディレクトリは IEEE 1800.2-2020 の章または附属書ごとです（u05 は第5章、uB は附属書B）。"
           "各セルは一致数／結果の件数です。"),
        "",
        f"![{tr('Matching tests by clause and annex', '章・附属書別の一致テスト数')}]({chart('chapters')})",
        "",
        tr("## Most frequent reasons", "## 多い理由"),
        "",
        tr("The reasons that two or more tests share in each simulator's latest result, most "
           "frequent first. Failures classified as implementation or interpretation differences "
           "are covered in the cause record and omitted here. "
           "`latest/<simulator>.json` has the status of every test, and the "
           "job log of the workflow run has every reason.",
           "各シミュレータの最新結果で、2件以上のテストに共通する理由を多い順に示します。"
           "実装と規格解釈の不一致は原因の記録で説明しているため、ここでは除きます。"
           "全テストのステータスは `latest/<simulator>.json` に、全理由はワークフロー実行のジョブログにあります。"),
        "",
        reasons_section(runs, language),
        tr("## Each simulator over time", "## シミュレータごとの推移"),
        "",
    ]
    for sim in sims:
        name = next(r["simulators"][sim]["name"] for r in reversed(runs) if sim in r["simulators"])
        lines += [f"![{tr(f'{name}: results by status', f'{name}：ステータス別の結果')}]({chart(f'status-{sim}')})", ""]
    header = tr("| Run (UTC) | Suite | Tests | ", "| 実行 (UTC) | スイート | テスト数 | ") + " | ".join(
        next(r["simulators"][s]["name"] for r in reversed(runs) if s in r["simulators"])
        for s in sims) + " |"
    lines += [tr("## Recent runs", "## 最近の実行"), "",
              tr("Matching tests of each simulator, with the change since its previous run. "
                 "The build is shown when it changed.",
                 "各シミュレータの一致したテスト数と、その前回の実行からの増減です。ビルドは変わったときに表示します。"), "",
              header, "| --- | --- | ---: |" + " ---: |" * len(sims)]
    previous_build: dict[str, str] = {}
    rows = []
    for r in runs:
        cells = []
        for sim in sims:
            info = r["simulators"].get(sim)
            if info is None:
                cells.append("—")
                continue
            numbers = change_numbers(info)
            delta = f" (+{numbers[0]} −{numbers[1]})" if numbers and any(numbers) else ""
            build = build_label(info)
            shown = f" `{build}`" if previous_build.get(sim) != build else ""
            previous_build[sim] = build
            cells.append(f"{matched(info)}{delta}{shown}")
        link = (f"[{parse_time(r['time']):%Y-%m-%d %H:%M}]({r['run_url']})" if r.get("run_url")
                else f"{parse_time(r['time']):%Y-%m-%d %H:%M}")
        if r.get("source"):
            link += f" ({r['source']})"
        rows.append(f"| {link} | {commit_link(r['suite_commit'])} | {r['tests']} | "
                    + " | ".join(cells) + " |")
    lines += list(reversed(rows))[:RECENT_RUNS]
    lines += [
        "",
        tr("## Files", "## ファイル"),
        "",
        tr("- `history.json`: one entry per run, with the counts of each simulator by status, "
           "by stage and by clause, its most frequent reasons, and the tests whose result changed.",
           "- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・段階別・章別の件数、"
           "多い理由、結果が変わったテストを保存します。"),
        tr("- `latest/<simulator>.json`: the status of every test in the latest run of each "
           "simulator, which the next run is compared with.",
           "- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストのステータス。次回実行の比較元になります。"),
        tr("- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun "
           "of the latest run is compared with.",
           "- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。"),
        tr("- `charts/*.svg`: the charts above; `charts/summary.svg` is also shown in the "
           "README of `main`.",
           "- `charts/*.svg`: 上記の図。日本語版は `.ja.svg` です。`charts/summary.ja.svg` は "
           "`main` の README.ja.md にも表示されます。"),
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------- main


def iso_time(text: str) -> str:
    """The --time argument, refused here when it is not a time."""
    try:
        parse_time(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not an ISO 8601 time: {text}")
    return text


def build_argument(text: str) -> tuple[str, str]:
    """SIMULATOR=COMMIT, with a full hexadecimal commit."""
    sim, _, commit = text.partition("=")
    if not sim or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise argparse.ArgumentTypeError(f"not SIMULATOR=<40-digit commit>: {text}")
    return sim, commit


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)
    up = sub.add_parser("update", help="add a run and render")
    up.add_argument("--history", type=Path, required=True, help="directory of the history")
    up.add_argument("--suite-commit", default=None, help="commit of the suite (default: HEAD)")
    up.add_argument("--run-url", default="", help="URL of the workflow or imported result")
    up.add_argument("--time", default=None, type=iso_time,
                    help="time of the run, ISO 8601, in UTC unless it has an offset "
                         "(default: now)")
    up.add_argument("--source", choices=("nightly", "local", "manual"), default="nightly",
                    help="origin of this run (default: nightly)")
    up.add_argument("--build", action="append", type=build_argument, default=[],
                    metavar="SIMULATOR=COMMIT", help="source commit of a built simulator")
    up.add_argument("--suite", type=Path, default=None, metavar="CHECKOUT",
                    help="checkout of the suite commit whose tests are counted "
                         "(default: this checkout)")
    up.add_argument("results", nargs="+", type=Path, help="--json files of the runners")
    rd = sub.add_parser("render", help="draw the charts and the report again")
    rd.add_argument("--history", type=Path, required=True, help="directory of the history")
    args = ap.parse_args()

    if args.command == "render":
        render(args.history, prune(args.history))
        return 0
    time = args.time or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    commit = args.suite_commit or suite_commit()
    if args.suite:
        if not (args.suite / "tests").is_dir():
            ap.error(f"--suite: {args.suite} is not a checkout of the suite")
        head = suite_commit(args.suite)
        if not head:
            ap.error(f"--suite: {args.suite} is not a git checkout")
        if args.suite_commit and suite_commit(args.suite, args.suite_commit) != head:
            ap.error(f"--suite-commit {args.suite_commit} is not the HEAD of {args.suite}")
        commit = head
    run = update(args.history, args.results, commit, args.run_url, time, args.source,
                 dict(args.build), args.suite)
    sys.stdout.write(summary(run))
    sys.stdout.write("\n<details>\n<summary>日本語</summary>\n\n" + summary(run, "ja")
                     + "\n</details>\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
