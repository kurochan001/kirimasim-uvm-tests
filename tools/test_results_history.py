"""The Nightly history: runs are compared with each simulator's previous run,
the two Icarus Verilog builds are kept apart, and the report and charts are
drawn in English and Japanese."""

import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

import results_history as history

NO_DPI = history.NO_DPI
FACTS = {
    "tests": 4,
    "chapters": {"u05": 2, "u18": 1, "uB": 1},
    "stages": {"1": 2, "6": 1, "4": 1},
    "stage_of": {"u05/test_a": 1, "u05/test_b": 1, "u18/test_c": 6, "uB/test_d": 4},
    "illegal": {"uB/test_d"},
    "library": {"u18/test_c": "library"},
}


def result(simulator, name, tests, configuration=None):
    tests = {t: (v if isinstance(v, dict) else {"status": v}) for t, v in tests.items()}
    return {"simulator": simulator, "name": name, "version": f"{name} (commit 0123456789ab)",
            "tests": tests, **({"configuration": configuration} if configuration else {})}


class Helpers(unittest.TestCase):
    def test_the_icarus_builds_are_kept_under_their_variants(self):
        fork = result("iverilog", "iverilog-uvm", {}, {"variant": "iverilog-uvm"})
        official = result("iverilog", "icarus", {}, {"variant": "icarus"})
        self.assertEqual(history.track(fork), "iverilog-uvm")
        self.assertEqual(history.track(official), "icarus")
        self.assertEqual(history.track(result("kirimasim", "kirimasim", {})), "kirimasim")
        self.assertTrue(history.has_runner("iverilog-uvm"))
        self.assertTrue(history.has_runner("kirimasim"))
        self.assertFalse(history.has_runner("other"))

    def test_another_uvm_release_is_kept_apart(self):
        pinned = history.pinned_uvm()
        same = result("kirimasim", "kirimasim", {}, {"uvm": pinned})
        other = result("kirimasim", "kirimasim", {}, {"uvm": "2020.3.1"})
        fork = result("iverilog", "iverilog-uvm", {}, {"variant": "iverilog-uvm", "uvm": "2020.3.1"})
        self.assertEqual(history.track(same), "kirimasim")
        self.assertEqual(history.track(other), "kirimasim@2020.3.1")
        self.assertEqual(history.track(fork), "iverilog-uvm@2020.3.1")
        self.assertEqual(history.base_of("iverilog-uvm@2020.3.1"), "iverilog-uvm")
        self.assertTrue(history.has_runner("kirimasim@2020.3.1"))
        self.assertEqual(history.summarize(other, None)["name"], "kirimasim (UVM 2020.3.1)")
        self.assertEqual(history.summarize(same, None)["name"], "kirimasim")

    def test_releases_are_compared_test_by_test(self):
        pinned = {"a": "pass", "b": "pass", "c": "fail", "d": "fail", "e": "unsupported"}
        other = {"a": "pass", "b": "fail", "c": "pass", "d": "fail", "e": "unsupported"}
        cmp = history.compare_releases(pinned, other, {"c", "d"})
        self.assertEqual((cmp["tests"], cmp["both"], cmp["only_release"], cmp["only_pinned"],
                          cmp["neither"]), (5, 1, 1, 1, 2))
        self.assertEqual((cmp["library_matched"], cmp["library_total"]), (1, 2))
        self.assertEqual((cmp["only_release_tests"], cmp["only_pinned_tests"]), (["c"], ["b"]))

    def test_directories_are_clauses_then_annexes(self):
        chapters = ["uB", "u18", "u05", "uG", "u01"]
        self.assertEqual(sorted(chapters, key=history.chapter_order),
                         ["u01", "u05", "u18", "uB", "uG"])
        self.assertEqual(history.chapter_title("u05"), "Clause 5")
        self.assertEqual(history.chapter_title("uB", "ja"), "附属書B")

    def test_the_stage_names_come_from_the_record(self):
        record = {"stages": [{"stage": 6, "name": {"en": "register layer", "ja": "register層"}}]}
        self.assertEqual(history.stage_title("6", record), "Stage 6: register layer")
        self.assertEqual(history.stage_title("6", record, "ja"), "段階 6: register層")
        self.assertEqual(history.stage_title("3", record), "Stage 3")

    def test_summary_separates_rejections_dpi_stages_and_reasons(self):
        data = result("kirimasim", "kirimasim", {
            "u05/test_a": "pass",
            "u05/test_b": {"status": "unsupported", "reason": NO_DPI},
            "u18/test_c": {"status": "unsupported", "reason": "randc"},
            "uB/test_d": "pass",
        })
        info = history.summarize(data, None, FACTS["illegal"], FACTS["stage_of"])
        self.assertEqual(info["counts"], {"pass": 2, "fail": 0, "known": 0, "unsupported": 2})
        self.assertEqual(info["rejections"], 1)
        self.assertEqual(info["unsupported_dpi"], 1)
        self.assertEqual(info["chapters"], {"u05": [1, 2], "u18": [0, 1], "uB": [1, 1]})
        self.assertEqual(info["stages"], {"1": [1, 2], "4": [1, 1], "6": [0, 1]})
        self.assertEqual(history.parts(info), {"runtime": 1, "rejection": 1, "fail": 0,
                                               "library": 0, "interpretation": 0, "combined": 0,
                                               "known": 0, "other": 1, "dpi": 1})
        self.assertNotIn("reasons", info)   # no reason shared by two tests
        self.assertIsNone(info["changes"])

    def test_only_failures_are_split_by_implementation_and_interpretation(self):
        tests = {"u05/test_a": {"status": "fail", "reason": "output differs"},
                 "u05/test_b": {"status": "fail", "reason": "output differs"},
                 "u18/test_c": {"status": "fail", "reason": "library differs"},
                 "u18/test_e": {"status": "fail", "reason": "library differs"},
                 "u18/test_f": {"status": "pass"},
                 "u18/test_g": {"status": "known"},
                 "u18/test_h": {"status": "unsupported", "reason": NO_DPI}}
        library = {"u18/test_c": "library", "u18/test_e": "interpretation",
                   "u18/test_f": "library", "u18/test_g": "library", "u18/test_h": "interpretation"}
        info = history.summarize(result("kirimasim", "kirimasim", tests), None, library=library)
        self.assertEqual(info["counts"]["fail"], 4)
        self.assertEqual(info["library_fails"], 2)
        self.assertEqual(info["interpretation_fails"], 1)
        self.assertEqual(history.parts(info)["fail"], 2)
        self.assertEqual(history.parts(info)["library"], 1)
        self.assertEqual(history.parts(info)["interpretation"], 1)
        self.assertEqual(history.parts(info)["combined"], 0)
        self.assertEqual(sum(history.parts(info).values()), len(tests))
        # Their reasons are left to the cause record.
        self.assertEqual(info["reasons"], {"fail": [["output differs", 2]]})
        # Older runs only recorded the sum, or no count at all.
        del info["interpretation_fails"]
        self.assertEqual(history.parts(info)["combined"], 2)
        self.assertEqual(history.parts(info)["library"], 0)
        self.assertEqual(history.parts(info)["interpretation"], 0)
        self.assertEqual(history.parts(info)["fail"], 2)
        del info["library_fails"]
        self.assertEqual(history.parts(info)["combined"], 0)
        self.assertEqual(history.parts(info)["fail"], 4)

    def test_the_library_causes_come_from_the_cause_record(self):
        blocked = history.library_causes()
        causes = json.loads(history.CAUSE_RECORD.read_text(encoding="utf-8"))["causes"]
        self.assertEqual(blocked, {c["test"]: c["cause"] for c in causes
                                   if c["cause"] in ("library", "interpretation")})
        self.assertTrue(blocked)
        self.assertFalse(any(c["test"] in blocked for c in causes
                             if c["cause"] in ("simulator", "condition")))
        self.assertEqual(history.library_causes(Path("missing.json")), {})

    def test_reasons_need_two_tests_and_leave_out_dpi(self):
        tests = {f"u05/test_{i}": {"status": "unsupported", "reason": "randc"} for i in range(3)}
        tests.update({f"u06/test_{i}": {"status": "unsupported", "reason": NO_DPI} for i in range(4)})
        tests["u07/test_x"] = {"status": "unsupported", "reason": "only once"}
        tests["u07/test_y"] = {"status": "fail", "reason": "output differs"}
        tests["u07/test_z"] = {"status": "fail", "reason": "output differs"}
        info = history.summarize(result("kirimasim", "kirimasim", tests), None)
        self.assertEqual(info["reasons"], {"unsupported": [["randc", 3]],
                                           "fail": [["output differs", 2]]})

    def test_seeds_come_from_the_configuration(self):
        merged = result("iverilog", "iverilog-uvm", {"u05/test_a": "pass"},
                        {"variant": "iverilog-uvm", "seeds": [1, 73]})
        single = result("kirimasim", "kirimasim", {"u05/test_a": "pass"}, {"seed": 5})
        self.assertEqual(history.summarize(merged, None)["seeds"], [1, 73])
        self.assertEqual(history.summarize(single, None)["seeds"], [5])
        self.assertNotIn("seeds", history.summarize(result("kirimasim", "k", {}), None))

    def test_short_versions(self):
        self.assertEqual(history.short_version(
            "kirimasim 0.6.1 (commit 2fc029a533d9), built with GNU 13.3.0"), "2fc029a53")
        self.assertEqual(history.short_version(
            "Verilator 5.055 devel rev v5.054-588-ga4fe5428"), "5.055 devel a4fe542")
        self.assertEqual(history.build_label({"version": "x 1.0", "source_commit": "a" * 40}),
                         "a" * 9)

    def test_the_facts_of_the_checkout(self):
        facts = history.suite_facts()
        self.assertEqual(facts["tests"], len(history.suite_results.find_tests()))
        self.assertEqual(sum(facts["chapters"].values()), facts["tests"])
        self.assertEqual(sum(facts["stages"].values()), facts["tests"])
        self.assertTrue(facts["illegal"])
        self.assertTrue(all(chapter_id in facts["chapters"] for chapter_id in ("u05", "uB")))

    def test_the_facts_of_another_checkout_come_from_its_records(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name, extra in (("u05/test_a", ""), ("uB/test_d", ":should_fail_because: x\n")):
                path = root / "tests" / f"{name}.sv"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"/*\n:name: {name}\n{extra}*/\n", encoding="utf-8")
            history.save_json(root / "coverage" / "kirimasim_stages.json",
                              {"tests": {"u05/test_a": 2, "uB/test_d": 5}})
            history.save_json(root / "coverage" / "known_causes.json", {"causes": [
                {"test": "u05/test_a", "cause": "interpretation"},
                {"test": "uB/test_d", "cause": "simulator"},
                {"test": "u18/test_gone", "cause": "library"}]})
            facts = history.suite_facts(root)
        self.assertEqual(facts["tests"], 2)
        self.assertEqual(facts["chapters"], {"u05": 1, "uB": 1})
        self.assertEqual(facts["stages"], {"2": 1, "5": 1})
        self.assertEqual(facts["illegal"], {"uB/test_d"})
        self.assertEqual(facts["library"], {"u05/test_a": "interpretation"})

    def test_the_suite_commit_of_a_checkout(self):
        head = history.suite_commit()
        self.assertRegex(head, r"^[0-9a-f]{40}$")
        self.assertEqual(history.suite_commit(history.ROOT, head[:12]), head)
        self.assertEqual(history.suite_commit(history.ROOT, "no-such-revision"), "")

    def test_a_track_of_the_release_now_pinned_is_superseded(self):
        with mock.patch.object(history, "pinned_uvm", return_value="2020.3.2"):
            self.assertTrue(history.superseded("kirimasim@2020.3.2"))
            self.assertFalse(history.superseded("kirimasim@2020.3.1"))
            self.assertFalse(history.superseded("kirimasim"))
            other = history.shown_name({"name": "Lyra", "uvm": "2020.3.1"})
            self.assertEqual(other["name"], "Lyra (UVM 2020.3.1)")
            for info in ({"name": "Lyra", "uvm": "2020.3.2"}, {"name": "Lyra"},
                         {"name": "kirimasim (UVM 2020.3.1)", "uvm": "2020.3.1"}):
                self.assertEqual(history.shown_name(info), info)

    def test_the_run_since_which_the_release_is_pinned(self):
        runs = [{"time": "2026-12-11T17:00:00Z", "simulators": {
                    "kirimasim": {"uvm": "2020.3.1"}, "kirimasim@2020.3.2": {"uvm": "2020.3.2"}}},
                {"time": "2026-12-12T17:00:00Z", "simulators": {"lyra": {}}},
                {"time": "2026-12-13T17:00:00Z", "simulators": {"kirimasim": {"uvm": "2020.3.2"}}}]
        with mock.patch.object(history, "pinned_uvm", return_value="2020.3.2"):
            since = history.pinned_since(runs)
            self.assertEqual((since[0]["time"], since[1]), ("2026-12-13T17:00:00Z", "2020.3.1"))
            self.assertIsNone(history.pinned_since(runs[:2]))
            self.assertIsNone(history.pinned_since(runs[2:]))

    def test_local_simulators_have_notes(self):
        self.assertIn("local", history.note("lyra"))
        self.assertIn("local", history.note("lyra", "ja"))
        self.assertIn("default seed", history.note("lyra"))
        self.assertIn("weekly Regression", history.note("verilator"))
        self.assertIn("Regression", history.note("verilator", "ja"))

    def test_build_arguments_need_a_full_commit(self):
        self.assertEqual(history.build_argument("kirimasim=" + "a" * 40), ("kirimasim", "a" * 40))
        for bad in ("kirimasim=abc", "=" + "a" * 40, "kirimasim"):
            with self.assertRaises(Exception):
                history.build_argument(bad)


class Update(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name) / "history"
        self.sources = Path(temp.name) / "sources"
        patch = mock.patch.object(history, "suite_facts", return_value=FACTS)
        patch.start()
        self.addCleanup(patch.stop)

    def add(self, time, url, *results, builds=None):
        paths = []
        for i, data in enumerate(results):
            path = self.sources / f"{time}-{i}.json"
            history.save_json(path, data)
            paths.append(path)
        return history.update(self.directory, paths, "c" * 40, url, time, builds=builds)

    def kirimasim(self, statuses):
        return result("kirimasim", "kirimasim", dict(zip(
            ["u05/test_a", "u05/test_b", "u18/test_c", "uB/test_d"], statuses)))

    def test_a_run_is_compared_with_the_previous_one(self):
        first = self.add("2026-12-10T17:00:00Z", "https://example.test/runs/1",
                         self.kirimasim(["pass", "fail", "pass", "unsupported"]),
                         builds={"kirimasim": "d" * 40})
        self.assertIsNone(first["simulators"]["kirimasim"]["changes"])
        self.assertEqual(first["simulators"]["kirimasim"]["source_commit"], "d" * 40)
        second = self.add("2026-12-11T17:00:00Z", "https://example.test/runs/2",
                          self.kirimasim(["pass", "pass", "fail", "pass"]))
        changes = second["simulators"]["kirimasim"]["changes"]
        self.assertEqual((changes["passing"], changes["failing"]), (2, 1))
        self.assertEqual(changes["failing_tests"], [["u18/test_c", "fail", ""]])
        latest = json.loads((self.directory / "latest/kirimasim.json").read_text(encoding="utf-8"))
        self.assertEqual(latest["tests"]["u05/test_b"], "pass")
        previous = json.loads((self.directory / "latest/previous/kirimasim.json")
                              .read_text(encoding="utf-8"))
        self.assertEqual(previous["tests"]["u05/test_b"], "fail")
        self.assertEqual(previous["source_commit"], "d" * 40)

    def test_a_rerun_replaces_its_record_and_keeps_the_same_base(self):
        url = "https://example.test/runs/2"
        self.add("2026-12-10T17:00:00Z", "https://example.test/runs/1",
                 self.kirimasim(["fail", "fail", "fail", "fail"]))
        fork = result("iverilog", "iverilog-uvm", {"u05/test_a": "pass"},
                      {"variant": "iverilog-uvm", "seeds": [1, 73]})
        self.add("2026-12-11T17:00:00Z", url, self.kirimasim(["pass", "fail", "fail", "fail"]),
                 fork)
        again = self.add("2026-12-11T18:00:00Z", url,
                         self.kirimasim(["pass", "pass", "fail", "fail"]))
        runs = history.load_history(self.directory)
        self.assertEqual([r["run_url"] for r in runs], ["https://example.test/runs/1", url])
        self.assertEqual(list(again["simulators"]), ["kirimasim", "iverilog-uvm"])
        self.assertEqual(again["simulators"]["kirimasim"]["changes"]["passing"], 2)

    def test_an_earlier_run_is_not_compared_and_keeps_latest(self):
        self.add("2026-12-11T17:00:00Z", "https://example.test/runs/2",
                 self.kirimasim(["pass", "pass", "pass", "pass"]))
        earlier = self.add("2026-12-09T17:00:00Z", "https://example.test/runs/0",
                           self.kirimasim(["fail", "fail", "fail", "fail"]))
        self.assertTrue(earlier["simulators"]["kirimasim"]["earlier_than_latest"])
        latest = json.loads((self.directory / "latest/kirimasim.json").read_text(encoding="utf-8"))
        self.assertEqual(set(latest["tests"].values()), {"pass"})
        runs = history.load_history(self.directory)
        self.assertEqual(runs[0]["run_url"], "https://example.test/runs/0")

    def test_a_simulator_without_a_runner_is_left_out(self):
        run = self.add("2026-12-11T17:00:00Z", "", result("other", "Other", {"u05/test_a": "pass"}))
        self.assertEqual(run["simulators"], {})
        self.assertFalse((self.directory / "latest/other.json").exists())

    def test_discontinued_runner_is_not_imported_or_published(self):
        current = self.add("2026-12-10T17:00:00Z", "", self.kirimasim(["pass"] * 4))
        # A checkout can still contain an obsolete, untracked runner.
        with mock.patch.object(Path, "is_file", return_value=True):
            self.assertFalse(history.has_runner("ghost"))
            self.assertFalse(history.has_runner("Ghost@2020.3.1"))
        stale = {"ghost": {}, "ghost@2020.3.1": {}}
        mixed = {**current, "simulators": {**current["simulators"], **stale},
                 "releases": {"ghost@2020.3.1": {}}}
        old = {**current, "simulators": stale}
        history.save_json(self.directory / "history.json", {"runs": [old, mixed]})
        for sim in stale:
            for subdir in ("latest", "latest/previous"):
                history.save_json(self.directory / subdir / f"{sim}.json", {})
            for suffix in ("", ".ja"):
                (self.directory / "charts" / f"status-{sim}{suffix}.svg").touch()

        history.render(self.directory, history.prune(self.directory))
        self.assertEqual(history.load_history(self.directory), [current])
        self.add("2026-12-11T17:00:00Z", "", result("ghost", "Ghost", {}))
        self.assertEqual(history.load_history(self.directory), [current])
        for path in self.directory.rglob("*"):
            if path.is_file():
                self.assertNotIn("ghost", path.name.lower())
                self.assertNotIn("ghost", path.read_text().lower(), path)

    def test_archive_with_only_discontinued_runs_clears_stale_reports(self):
        history.save_json(self.directory / "history.json", {"runs": [{"simulators": {"ghost": {}}}]})
        charts = self.directory / "charts"
        charts.mkdir()
        for path in (self.directory / "README.md", self.directory / "README.ja.md",
                     charts / "summary.svg", charts / "status-ghost.ja.svg"):
            path.write_text("![Old report](charts/summary.svg)")
        history.render(self.directory, history.prune(self.directory))
        self.assertEqual(history.load_history(self.directory), [])
        self.assertFalse(list(charts.glob("*.svg")))
        self.assertFalse(list(self.directory.glob("README*.md")))

    def test_render_writes_both_languages(self):
        self.add("2026-12-10T17:00:00Z", "https://example.test/runs/1",
                 self.kirimasim(["pass", "fail", "pass", "unsupported"]),
                 result("iverilog", "iverilog-uvm",
                        {"u05/test_a": "pass", "u05/test_b": {"status": "unsupported",
                                                              "reason": NO_DPI}},
                        {"variant": "iverilog-uvm", "seeds": [1, 73]}),
                 builds={"iverilog-uvm": "e" * 40})
        self.add("2026-12-11T17:00:00Z", "https://example.test/runs/2",
                 self.kirimasim(["pass", "pass", "fail", "unsupported"]))
        charts = self.directory / "charts"
        for name in ("summary", "overview", "rate", "stages", "chapters",
                     "status-kirimasim", "status-iverilog-uvm"):
            for suffix in ("", ".ja"):
                ET.parse(charts / f"{name}{suffix}.svg")   # well-formed
        english = (self.directory / "README.md").read_text(encoding="utf-8")
        japanese = (self.directory / "README.ja.md").read_text(encoding="utf-8")
        self.assertIn("# Nightly results of kirimasim-uvm-tests", english)
        self.assertIn("charts/summary.svg?v=20261211T170000", english)
        self.assertIn("charts/summary.ja.svg?v=20261211T170000", japanese)
        self.assertIn(f"https://github.com/dsellerbrock/iverilog-uvm/commit/{'e' * 40}", english)
        # The iverilog-uvm row keeps its own, older date.
        self.assertIn("| iverilog-uvm |", english)
        self.assertIn("2026-12-10 17:00", english)
        summary = (charts / "summary.svg").read_text(encoding="utf-8")
        self.assertIn("recorded 2026-12-10", summary)
        self.assertIn("since the previous run: +1 −1", summary)
        self.assertIn("Accellera UVM implementation", summary)
        self.assertIn("| Fail total | Accellera UVM implementation | Spec interpretation | Other failures |", english)
        self.assertIn("| 1 | 1 | 0 | 0 | 1 (0) |", english)
        self.assertIn("| Fail 合計 | Accellera UVM 実装 | 規格解釈 | その他の不一致 |", japanese)
        summary_ja = (charts / "summary.ja.svg").read_text(encoding="utf-8")
        self.assertIn("Accellera UVM 実装", summary_ja)
        # The older iverilog-uvm row has only two results, including one unsupported.
        for chart in (summary, summary_ja):
            self.assertIn("2 / 4 (50.0%)", chart)
            self.assertIn("1 / 2 (50.0%)", chart)

    def test_summary_identifies_a_local_run_even_when_it_is_the_newest(self):
        run = self.add("2026-12-16T12:59:44Z", "", result("lyra", "Lyra", {"u18/test_c": "fail"}))
        run["source"] = "local"
        self.assertIn("recorded 2026-12-16 (local)", history.summary_chart([run]))
        self.assertIn("2026-12-16の記録（ローカル）", history.summary_chart([run], "ja"))

    def test_a_carried_forward_run_keeps_its_combined_count(self):
        old = self.add("2026-12-10T17:00:00Z", "", result("lyra", "Lyra", {"u18/test_c": "fail"}))
        del old["simulators"]["lyra"]["interpretation_fails"]
        with mock.patch.dict(FACTS["library"], {"u05/test_a": "interpretation"}):
            new = self.add("2026-12-11T17:00:00Z", "", self.kirimasim(["fail", "fail", "fail", "pass"]))
        runs = [old, new]
        table = history.latest_results_table(runs)
        self.assertIn("UVM + spec (legacy)", table)
        self.assertIn("| 1 | — | — | 1 | 0 | 0 (0) |", table)
        self.assertIn("| 3 | 1 | 1 | — | 1 | 0 (0) |", table)
        self.assertIn("| 3 | 1 | 1 | 1 | 0 (0) |", history.summary(new))
        chart = history.summary_chart(runs, "ja")
        self.assertIn("旧集計・実装＋解釈 1", chart)
        for part in ("library", "interpretation", "combined", "fail"):
            self.assertIn(f'<rect class="c-{part}"', chart)

    def test_kirima_fix_shares_the_build_and_has_its_own_history_and_comparison(self):
        pinned = self.kirimasim(["pass", "fail", "fail", "unsupported"])
        fixed = self.kirimasim(["pass", "fail", "pass", "unsupported"])
        fixed["configuration"] = {"uvm": history.KIRIMA_LOCK["version"]}
        track = "kirimasim" + history.KIRIMA_SUFFIX
        run = self.add("2026-12-30T10:00:00Z", "https://example.test/runs/4", fixed, pinned,
                       builds={track: "d" * 40, "kirimasim": "d" * 40})
        self.assertEqual(list(run["simulators"]), ["kirimasim", track])
        self.assertEqual(run["simulators"][track]["source_commit"], "d" * 40)
        self.assertEqual(run["releases"][track]["only_release"], 1)
        self.assertEqual(run["releases"][track]["only_pinned"], 0)
        self.assertTrue((self.directory / "latest" / f"{track}.json").is_file())
        for suffix in ("", ".ja"):
            report = (self.directory / f"README{suffix}.md").read_text(encoding="utf-8")
            self.assertIn("KIRIMA_UVM_FIX_ALL", report)
            chart = ET.parse(self.directory / "charts" / f"summary{suffix}.svg")
            self.assertIn("kirimasim + Kirima fix", list(chart.getroot().itertext()))

    def test_latest_kirima_comparison_is_per_simulator_across_partial_runs(self):
        for day, sim in enumerate(("iverilog-uvm", "xezim", "verilator", "lyra", "kirimasim"), 1):
            a = self.kirimasim(["pass", "fail", "fail", "unsupported"])
            b = self.kirimasim(["pass", "fail", "pass", "unsupported"])
            variant = sim == "iverilog-uvm"
            for record in (a, b):
                record["simulator"] = "iverilog" if variant else sim
                record["name"] = sim
                record["configuration"] = {"variant": sim} if variant else {}
            b["configuration"]["uvm"] = history.KIRIMA_LOCK["version"]
            self.add(f"2026-12-{day:02}T17:00:00Z", f"https://example.test/runs/{day}", a, b)
        for suffix in ("", ".ja"):
            report = (self.directory / f"README{suffix}.md").read_text(encoding="utf-8")
            chart = ET.parse(self.directory / "charts" / f"summary{suffix}.svg")
            names = list(chart.getroot().itertext())
            for day, sim in enumerate(("iverilog-uvm", "xezim", "verilator", "lyra", "kirimasim"), 1):
                self.assertIn(f"runs/{day}) | {sim} | 4 | 1 | 1 |", report)
                self.assertLess(names.index(sim), names.index(sim + history.FIX_LABEL))
            self.assertEqual(report.count("KIRIMA_UVM_FIX_ALL"), 1)

    def test_an_earlier_kirima_release_stays_on_the_track_until_the_locked_one_runs(self):
        found = history.KIRIMA_RELEASE.fullmatch(history.KIRIMA_LOCK["version"])
        earlier = f"{found['uvm']}-kirima-{int(found['number']) - 1}-fix"
        tag = history.kirima_tag(earlier)

        def pair(sim, release):
            a = self.kirimasim(["pass", "fail", "fail", "unsupported"])
            b = self.kirimasim(["pass", "fail", "pass", "unsupported"])
            for record in (a, b):
                record["simulator"] = record["name"] = sim
            b["configuration"] = {"uvm": release}
            return a, b

        def shown():
            report = (self.directory / "README.md").read_text(encoding="utf-8")
            chart = ET.parse(self.directory / "charts" / "summary.svg")
            return report, list(chart.getroot().itertext())

        self.add("2026-12-31T17:00:00Z", "https://example.test/runs/1",
                 *pair("kirimasim", earlier), *pair("verilator", earlier))
        report, names = shown()
        self.assertIn(f"kirimasim + Kirima fix ({tag})", names)
        self.assertNotIn(f"(UVM {earlier})", report)
        self.assertIn(f"| kirimasim ({tag}) | 4 | 1 | 1 |", report)

        run = self.add("2027-01-02T17:00:00Z", "https://example.test/runs/2",
                       *pair("kirimasim", history.KIRIMA_LOCK["version"]))
        self.assertIn("kirimasim" + history.KIRIMA_SUFFIX, run["simulators"])
        runs = json.loads((self.directory / "history.json").read_text(encoding="utf-8"))["runs"]
        self.assertIn(f"kirimasim@{earlier}", runs[0]["simulators"])
        charts = self.directory / "charts"
        for suffix in ("", ".ja"):
            report = (self.directory / f"README{suffix}.md").read_text(encoding="utf-8")
            chart = ET.parse(charts / f"summary{suffix}.svg")
            names = list(chart.getroot().itertext())
            self.assertIn("kirimasim + Kirima fix", names)
            self.assertNotIn(f"kirimasim + Kirima fix ({tag})", names)
            self.assertIn(f"verilator + Kirima fix ({tag})", names)
            self.assertIn("runs/2) | kirimasim | 4 | 1 | 1 |", report)
            self.assertIn(f"runs/1) | verilator ({tag}) | 4 | 1 | 1 |", report)
            self.assertIn(f"/releases/tag/{tag})", report)
            self.assertNotIn(f"UVM {earlier}", report)
            self.assertEqual(report.count("KIRIMA_UVM_FIX_ALL"), 1)
            self.assertTrue((charts / f"status-kirimasim{history.KIRIMA_SUFFIX}{suffix}.svg").is_file())
            self.assertTrue((charts / f"status-verilator{history.KIRIMA_SUFFIX}{suffix}.svg").is_file())
            self.assertFalse((charts / f"status-kirimasim@{earlier}{suffix}.svg").exists())

    def test_a_second_release_is_compared_in_the_report(self):
        pinned = self.kirimasim(["pass", "fail", "fail", "pass"])
        other = result("kirimasim", "kirimasim", dict(zip(
            ["u05/test_a", "u05/test_b", "u18/test_c", "uB/test_d"],
            ["pass", "fail", "pass", "unsupported"])), {"uvm": "2020.3.1"})
        run = self.add("2026-12-12T17:00:00Z", "https://example.test/runs/3", pinned, other)
        self.assertEqual(list(run["simulators"]), ["kirimasim", "kirimasim@2020.3.1"])
        # The cause record is that of the pinned release only.
        self.assertEqual(run["simulators"]["kirimasim"]["library_fails"], 1)
        self.assertEqual(run["simulators"]["kirimasim@2020.3.1"]["library_fails"], 0)
        self.assertNotIn("interpretation_fails", run["simulators"]["kirimasim@2020.3.1"])
        cmp = run["releases"]["kirimasim@2020.3.1"]
        self.assertEqual((cmp["both"], cmp["only_release"], cmp["only_pinned"]), (1, 1, 1))
        self.assertEqual((cmp["library_matched"], cmp["library_total"]), (1, 1))
        english = (self.directory / "README.md").read_text(encoding="utf-8")
        japanese = (self.directory / "README.ja.md").read_text(encoding="utf-8")
        self.assertIn("## UVM 2020.3.1 compared with the pinned release", english)
        self.assertIn("| kirimasim | 4 | 1 | 1 | 1 | 1 | 1 / 1 |", english)
        self.assertIn("(#uvm-202031-compared-with-the-pinned-release)", english)
        self.assertIn("## UVM 2020.3.1と固定版の比較", japanese)
        self.assertIn("(#uvm-202031と固定版の比較)", japanese)
        self.assertIn("kirimasim, only on 2020.3.1 (1): `u18/test_c`", english)
        ET.parse(self.directory / "charts" / "status-kirimasim@2020.3.1.svg")
        self.assertIn("kirimasim (UVM 2020.3.1)",
                      (self.directory / "charts" / "summary.svg").read_text(encoding="utf-8"))

    def test_the_first_run_after_the_release_moved_is_compared_with_that_release(self):
        before = self.kirimasim(["pass", "pass", "fail", "fail"])
        newer = result("kirimasim", "kirimasim", dict(zip(
            ["u05/test_a", "u05/test_b", "u18/test_c", "uB/test_d"],
            ["pass", "fail", "pass", "fail"])), {"uvm": "2020.3.2"})
        with mock.patch.object(history, "pinned_uvm", return_value="2020.3.1"):
            self.add("2026-12-12T17:00:00Z", "https://example.test/runs/3", before, newer)
        moved = result("kirimasim", "kirimasim", dict(zip(
            ["u05/test_a", "u05/test_b", "u18/test_c", "uB/test_d"],
            ["pass", "fail", "pass", "pass"])), {"uvm": "2020.3.2"})
        with mock.patch.object(history, "pinned_uvm", return_value="2020.3.2"):
            run = self.add("2026-12-13T17:00:00Z", "https://example.test/runs/4", moved)
            changes = run["simulators"]["kirimasim"]["changes"]
            # Compared with 2020.3.2 of the run before: only uB/test_d changed.
            self.assertEqual((changes["passing"], changes["failing"]), (1, 0))
            # A later run is compared with the pinned track again.
            later = self.add("2026-12-14T17:00:00Z", "https://example.test/runs/5",
                             self.kirimasim(["pass", "pass", "pass", "pass"]))
            changes = later["simulators"]["kirimasim"]["changes"]
            self.assertEqual((changes["passing"], changes["failing"]), (1, 0))

    def test_the_job_summary_lists_the_run(self):
        run = self.add("2026-12-11T17:00:00Z", "https://example.test/runs/2",
                       self.kirimasim(["pass", "fail", "pass", "unsupported"]))
        text = history.summary(run)
        self.assertIn("## Nightly results", text)
        self.assertIn("| kirimasim |", text)
        self.assertIn("first run", text)
        self.assertIn("## 夜間実行の結果", history.summary(run, "ja"))


if __name__ == "__main__":
    unittest.main()
