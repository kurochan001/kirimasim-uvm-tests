"""Merging the seed records of one build: a test matches only when it matches
with every seed, and records of different builds or runners are refused."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import merge_seeds

SCRIPT = Path(__file__).resolve().parent / "merge_seeds.py"


def record(seed, tests, **overrides):
    data = {"simulator": "iverilog", "name": "iverilog-uvm", "version": "Icarus Verilog 13.0",
            "tests": tests, "generated_at": f"2026-12-11T0{seed % 10}:00:00+00:00",
            "runner_sha256": "r", "runner_changed": False,
            "configuration": {"variant": "iverilog-uvm", "build_sha256": "b", "seed": seed}}
    data.update(overrides)
    return data


class Merge(unittest.TestCase):
    def test_a_match_needs_every_seed(self):
        one = record(1, {"u05/a": {"status": "pass", "inputs_sha256": "x"},
                         "u05/b": {"status": "pass", "inputs_sha256": "y"},
                         "u05/c": {"status": "fail", "reason": "output differs: 1"}})
        other = record(73, {"u05/a": {"status": "pass", "inputs_sha256": "x"},
                            "u05/b": {"status": "fail", "reason": "output differs: 2",
                                      "inputs_sha256": "y"},
                            "u05/c": {"status": "fail", "reason": "output differs: 3"}})
        merged = merge_seeds.merge([one, other])
        self.assertEqual(merged["tests"]["u05/a"], {"status": "pass", "inputs_sha256": "x"})
        self.assertEqual(merged["tests"]["u05/b"],
                         {"status": "fail", "reason": "seed 73: output differs: 2",
                          "inputs_sha256": "y"})
        self.assertEqual(merged["tests"]["u05/c"]["reason"], "seed 1: output differs: 1")
        self.assertEqual(merged["configuration"],
                         {"variant": "iverilog-uvm", "build_sha256": "b", "seeds": [1, 73]})
        self.assertEqual(merged["generated_at"], "2026-12-11T03:00:00+00:00")
        self.assertEqual(merged["simulator"], "iverilog")

    def test_the_same_verdict_keeps_its_reason(self):
        dpi = {"status": "unsupported", "reason": "this runner passes no DPI back end"}
        merged = merge_seeds.merge([record(1, {"u05/a": dict(dpi)}), record(73, {"u05/a": dict(dpi)})])
        self.assertEqual(merged["tests"]["u05/a"], dpi)

    def test_fail_comes_before_unsupported(self):
        merged = merge_seeds.merge([
            record(1, {"u05/a": {"status": "unsupported", "reason": "x"}}),
            record(73, {"u05/a": {"status": "fail", "reason": "timed out"}})])
        self.assertEqual(merged["tests"]["u05/a"], {"status": "fail", "reason": "seed 73: timed out"})

    def test_changed_or_different_inputs_are_marked(self):
        merged = merge_seeds.merge([
            record(1, {"u05/a": {"status": "pass", "inputs_sha256": "x"},
                       "u05/b": {"status": "pass", "inputs_changed": True}}),
            record(73, {"u05/a": {"status": "pass", "inputs_sha256": "z"},
                        "u05/b": {"status": "pass"}})])
        self.assertEqual(merged["tests"]["u05/a"], {"status": "pass", "inputs_changed": True})
        self.assertEqual(merged["tests"]["u05/b"], {"status": "pass", "inputs_changed": True})

    def test_records_that_cannot_be_merged_are_refused(self):
        tests = {"u05/a": {"status": "pass"}}
        cases = [
            [record(1, tests)],
            [record(1, tests), record(1, tests)],
            [record(1, tests), record(73, tests, version="other")],
            [record(1, tests), record(73, tests, runner_sha256="other")],
            [record(1, tests), record(73, {"u05/b": {"status": "pass"}})],
            [record(1, tests), record(73, tests, configuration={"variant": "iverilog-uvm",
                                                                "build_sha256": "c", "seed": 73})],
            [record(1, tests), record(73, tests, configuration={"variant": "iverilog-uvm",
                                                                "build_sha256": "b"})],
        ]
        for records in cases:
            with self.assertRaises(merge_seeds.MergeError):
                merge_seeds.merge(records)

    def test_the_script_writes_nothing_on_a_refusal(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for seed, version in ((1, "a"), (73, "b")):
                path = Path(tmp) / f"{seed}.json"
                path.write_text(json.dumps(record(seed, {"u05/a": {"status": "pass"}},
                                                  version=version)))
                paths.append(str(path))
            out = Path(tmp) / "merged.json"
            r = subprocess.run([sys.executable, str(SCRIPT), "--output", str(out), *paths],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("differ in version", r.stderr)
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
