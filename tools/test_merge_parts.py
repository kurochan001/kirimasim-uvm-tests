"""Checks of tools/merge_parts.py: disjoint parts of one run become one record."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import merge_parts

TOOL = Path(__file__).resolve().parent / "merge_parts.py"


def record(tests, generated_at="2026-12-12T17:00:00+00:00", **changes):
    data = {"simulator": "verilator", "name": "Verilator", "version": "Verilator 5.054",
            "tests": tests, "generated_at": generated_at, "runner_sha256": "r" * 64,
            "runner_changed": False,
            "configuration": {"seeds": [1, 73], "uvm": "2020.3.1", "uvm_reports": "d" * 64}}
    data.update(changes)
    return data


class Merge(unittest.TestCase):
    def test_parts_become_one_record(self):
        a = record({"u05/test_a": {"status": "pass", "inputs_sha256": "1" * 64}})
        b = record({"u01/test_b": {"status": "known", "reason": "differs", "inputs_sha256": "2" * 64}},
                   generated_at="2026-12-12T19:00:00+00:00", runner_changed=True)
        merged = merge_parts.merge([a, b], expect=2)
        self.assertEqual(list(merged["tests"]), ["u01/test_b", "u05/test_a"])
        self.assertEqual(merged["tests"]["u01/test_b"],
                         {"status": "known", "reason": "differs", "inputs_sha256": "2" * 64})
        self.assertEqual(merged["generated_at"], "2026-12-12T19:00:00+00:00")
        self.assertTrue(merged["runner_changed"])
        self.assertEqual(merged["configuration"], a["configuration"])

    def test_parts_of_different_runs_are_refused(self):
        a = record({"u05/test_a": {"status": "pass"}})
        for change in ({"version": "Verilator 5.052"}, {"runner_sha256": "s" * 64},
                       {"configuration": {"seeds": [1], "uvm": "2020.3.1", "uvm_reports": "d" * 64}}):
            with self.assertRaises(merge_parts.MergeError):
                merge_parts.merge([a, record({"u01/test_b": {"status": "pass"}}, **change)])

    def test_a_test_in_two_parts_or_a_missing_part_is_refused(self):
        a = record({"u05/test_a": {"status": "pass"}})
        with self.assertRaisesRegex(merge_parts.MergeError, "in two records"):
            merge_parts.merge([a, record({"u05/test_a": {"status": "pass"}})])
        with self.assertRaisesRegex(merge_parts.MergeError, "not 2"):
            merge_parts.merge([a], expect=2)

    def test_the_command_writes_nothing_when_it_refuses(self):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            paths = []
            for i, tests in enumerate(({"u05/test_a": {"status": "pass"}},
                                       {"u01/test_b": {"status": "known", "reason": "x"}})):
                paths.append(temp / f"part-{i}.json")
                paths[-1].write_text(json.dumps(record(tests)), encoding="utf-8")
            out = temp / "merged.json"
            done = subprocess.run([sys.executable, str(TOOL), "--output", str(out), "--expect", "2",
                                   *map(str, paths)], capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn("2 records, 2 tests: 1 known, 1 pass", done.stdout)
            self.assertEqual(len(json.loads(out.read_text(encoding="utf-8"))["tests"]), 2)
            refused = temp / "refused.json"
            done = subprocess.run([sys.executable, str(TOOL), "--output", str(refused), "--expect", "3",
                                   *map(str, paths)], capture_output=True, text=True)
            self.assertEqual(done.returncode, 2)
            self.assertFalse(refused.exists())


if __name__ == "__main__":
    unittest.main()
