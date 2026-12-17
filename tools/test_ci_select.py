"""Checks of the CI selection: changed inputs, fallbacks and exact shards."""

import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

import ci_baseline

import ci_select
import suite_results

ROOT = suite_results.ROOT


class ChangedInputs(unittest.TestCase):
    def setUp(self):
        self.tests = ci_select.tagged()
        self.canary = [ROOT / name for name in ci_select.CANARY]
        # A tagged check with a declared helper shared by several tests.
        self.helper = "tests/u12/helpers112_unpack/payload_unpack112.svh"
        self.users = [t for t in self.tests
                      if ROOT / self.helper in suite_results.input_files(t)]

    def test_canary_is_a_tagged_check(self):
        self.assertTrue(self.canary)
        for path in self.canary:
            self.assertIn(path, self.tests)

    def test_compatibility_checks_only_run_on_change_outside_the_inventory(self):
        profile, root = ci_select.COMPAT
        inventory = suite_results.find_tests()
        for extra in ci_select.COMPAT:
            self.assertNotIn(extra, inventory)
            self.assertIn(extra, ci_select.run_verilator.selected([extra], False))
            self.assertTrue(suite_results.expected_output(extra))
        changes = [(profile, profile), (profile.with_suffix(".expected"), profile),
                   (root, root), (ROOT / "README.md", None)]
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "paths"
            argv = ["ci_select.py", "--base", "example", "--output", str(output)]
            for source, probe in changes:
                changed = {ci_select.relative(source)}
                with (self.subTest(source=source), mock.patch.object(sys, "argv", argv),
                      mock.patch.object(ci_select, "selection", return_value=self.canary),
                      mock.patch.object(ci_select, "changed_paths", return_value=changed),
                      contextlib.redirect_stdout(io.StringIO())):
                    self.assertEqual(ci_select.main(), 0)
                    expected = list(ci_select.CANARY)
                    if probe:
                        expected.append(ci_select.relative(probe))
                    self.assertCountEqual(output.read_text().splitlines(), expected)

    def test_unrelated_change_runs_only_the_canary_without_warning(self):
        self.assertEqual(ci_select.plan(self.tests, {"README.md", "docs/faq.md"}),
                         (self.canary, None))

    def test_changed_expectation_selects_its_test(self):
        test = next(t for t in self.tests if t not in self.canary)
        expected = sorted(p for p in suite_results.input_files(test) if p.suffix == ".expected")
        self.assertTrue(expected)
        selected, reason = ci_select.plan(self.tests, {ci_select.relative(expected[0])})
        self.assertIsNone(reason)
        self.assertIn(test, selected)
        self.assertTrue(set(self.canary) <= set(selected))

    def test_changed_helper_selects_every_tagged_user(self):
        self.assertTrue(self.users)
        selected, reason = ci_select.plan(self.tests, {self.helper})
        self.assertIsNone(reason)
        self.assertTrue(set(self.users) <= set(selected))

    def test_changes_of_a_dpi_condition_are_named_as_outside_check(self):
        dpi = next(t for t in suite_results.find_tests()
                   if suite_results.header(t).get("uvm_dpi") == "yes")
        name = ci_select.relative(dpi)
        self.assertEqual(ci_select.outside_check({name, "README.md"}), [name])
        self.assertEqual(ci_select.outside_check({"tools/run_verilator_hdl.py",
                                                  "tools/cmdline_backend/malloc.h"}),
                         ["tools/cmdline_backend/malloc.h", "tools/run_verilator_hdl.py"])
        self.assertEqual(ci_select.outside_check({"README.md", "third_party/uvm.lock"}), [])
        self.assertEqual(ci_select.outside_check(None), [])

    def test_global_change_and_unknown_base_fall_back_to_the_canary(self):
        for changed in ({"tools/suite_results.py"}, {"third_party/uvm.lock"},
                        {".github/actions/setup-verilator/action.yml"},
                        {"coverage/uvm_reports.json"}, None):
            selected, reason = ci_select.plan(self.tests, changed)
            self.assertEqual(selected, self.canary)
            self.assertTrue(reason)
        self.assertIsNone(ci_select.changed_paths("0" * 40))
        self.assertIsNone(ci_select.changed_paths(""))

    def test_too_many_affected_checks_fall_back_to_the_canary(self):
        selected, reason = ci_select.plan(self.tests, {self.helper}, limit=len(self.users) - 1)
        self.assertEqual(selected, self.canary)
        self.assertIn(str(len(self.users)), reason)

    def test_only_complete_selection_sets_complete_for_ci(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = Path(tmp) / "paths"
            status = Path(tmp) / "status"
            argv = ["ci_select.py", "--base", "example", "--output", str(paths),
                    "--status-output", str(status)]
            for changes, complete in ((None, "false"), ({"README.md"}, "true")):
                with (self.subTest(changes=changes), mock.patch.object(sys, "argv", argv),
                      mock.patch.object(ci_select, "tagged", return_value=self.canary),
                      mock.patch.object(ci_select, "changed_paths", return_value=changes),
                      contextlib.redirect_stdout(io.StringIO())):
                    self.assertEqual(ci_select.main(), 0)
                self.assertEqual(status.read_text().splitlines()[-1], f"complete={complete}")


class VerifiedBaselines(unittest.TestCase):
    def test_only_marked_successful_ancestors_are_eligible(self):
        def run(number):
            return {"databaseId": number, "headSha": str(number) * 40,
                    "createdAt": f"2026-12-03T10:00:0{number}Z"}

        def github(repo, command, *args):
            if command == "list":
                self.assertIn("success", args)
                if "check.yml" in args:
                    self.assertIn("--event", args)
                    self.assertIn("push", args)
                    return [run(4), run(2)]
                return [run(5), run(3), run(1)]
            self.assertEqual(command, "view")
            self.assertNotEqual(args[0], "5")  # The newest result is on another history.
            return {"jobs": [{"name": "verilator", "conclusion": "success",
                              "steps": [{"name": ci_baseline.MARKER,
                                         "conclusion": "skipped" if args[0] in ("3", "4")
                                         else "success"}]}]}

        with (mock.patch.object(ci_baseline, "github", side_effect=github),
              mock.patch.object(ci_baseline, "is_ancestor",
                                side_effect=lambda sha: not sha.startswith("5"))):
            self.assertEqual(ci_baseline.verified_base("owner/repo"), "2" * 40)

    def test_unverified_history_has_no_baseline(self):
        with mock.patch.object(ci_baseline, "github", return_value=[]):
            self.assertEqual(ci_baseline.verified_base("owner/repo"), "")


class Shards(unittest.TestCase):
    def test_shards_cover_the_selection_exactly_once(self):
        tests = ci_select.tagged()
        parts = [ci_select.shard(tests, i, 20) for i in range(20)]
        flat = [t for part in parts for t in part]
        self.assertEqual(len(flat), len(set(flat)))
        self.assertEqual(set(flat), set(tests))

    def test_all_selects_every_two_state_test(self):
        everything = ci_select.selection(True)
        tagged = set(ci_select.tagged())
        self.assertTrue(tagged < set(everything))
        self.assertTrue(all(suite_results.header(t).get("fourstate") == "no" for t in everything))
        untagged = [t for t in everything if t not in tagged]
        self.assertTrue(untagged)
        parts = [ci_select.shard(everything, i, 20) for i in range(20)]
        flat = [t for part in parts for t in part]
        self.assertEqual(sorted(flat), everything)
        plan = ci_select.regression_plan([], everything=True)
        self.assertEqual(plan["checks"], str(len(everything)))
        self.assertEqual(plan["count"], str(ci_select.SHARDS))

    def test_out_of_range_or_empty_shard_is_rejected(self):
        with self.assertRaises(ValueError):
            ci_select.shard(["a"], 1, 1)
        with self.assertRaises(ValueError):
            ci_select.shard(["a"], 1, 2)



class Directories(unittest.TestCase):
    def setUp(self):
        self.tests = ci_select.tagged()

    def test_a_directory_selects_its_tests_and_the_users_of_its_helpers(self):
        helper = ROOT / "tests/u19/helpers116_rtl/rf_env116.svh"
        users = [t for t in self.tests if helper in suite_results.input_files(t)]
        outside = [t for t in users if t.parent.name != "u19"]
        self.assertTrue(outside)
        selected = ci_select.in_directories(self.tests, ["u19"])
        self.assertTrue(set(users) <= set(selected))
        own = [t for t in self.tests if t.parent.name == "u19"]
        self.assertTrue(set(own) <= set(selected))
        self.assertFalse(any(t.parent.name == "u05" for t in selected))

    def test_unknown_directories_are_rejected(self):
        for name in ("", ".", "..", "u99", "../tools", "u05/helpers"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                ci_select.in_directories(self.tests, [name])

    def test_shard_count_follows_the_narrowed_size(self):
        self.assertEqual(ci_select.shard_count(2293, False), ci_select.SHARDS)
        self.assertEqual(ci_select.shard_count(6, True), 1)
        self.assertEqual(ci_select.shard_count(ci_select.SHARD_SIZE + 1, True), 2)
        self.assertEqual(ci_select.shard_count(10 ** 6, True), ci_select.SHARDS)
        self.assertEqual(ci_select.shard_count(0, True), 0)

    def test_the_plan_narrows_every_job(self):
        whole = ci_select.regression_plan([])
        self.assertEqual(whole["count"], str(ci_select.SHARDS))
        self.assertEqual(whole["full"], "true")
        self.assertEqual((whole["cmdline"], whole["cmdline_tests"]), ("true", ""))
        self.assertEqual((whole["regex"], whole["regex_tests"]), ("true", ""))
        narrow = ci_select.regression_plan(["u17"])
        self.assertEqual(narrow["shards"], "[0]")
        self.assertEqual(narrow["full"], "false")
        self.assertEqual((narrow["cmdline"], narrow["regex"]), ("false", "false"))
        uc = ci_select.regression_plan(["uC"])
        self.assertEqual(uc["cmdline"], "true")
        cmdline_tests = uc["cmdline_tests"].split()
        self.assertIn("tests/uC/test_regex_resource_db_scope_119.sv", cmdline_tests)
        for name in cmdline_tests:
            self.assertTrue(any(p.is_relative_to(ROOT / "tests/uC")
                                for p in suite_results.input_files(ROOT / name)), name)


if __name__ == "__main__":
    unittest.main()
