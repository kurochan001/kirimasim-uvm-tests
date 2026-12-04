"""Checks of tools/full_output.py that need no simulator."""

import contextlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import types
import unittest
from unittest import mock

import full_output
import run_kirimasim
import suite_results


class FullOutput(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def capture(self, name, outputs, simulator="verilator", identities=None):
        out = self.root / name
        if identities is None:
            identities = {n: {"inputs_sha256": full_output.digest(n)} for n in outputs}
        full_output.write_capture(out, simulator, "Sim 1.0", 1, "abc", outputs,
                                  {n: "match" for n in outputs}, identities)
        return out

    def test_place_and_run_lines_are_normalized(self):
        text = (f"UVM_INFO {self.root}/third_party/x.svh(3) @ 0: r [ID] text\n"
                "- Verilator: $finish at 55ns; walltime 0.001 s\n"
                "wrote /tmp/tmpabc123/obj/log.txt\nUT: one\n")
        got = full_output.normalize(text, "verilator", self.root)
        self.assertEqual(got, "UVM_INFO <root>/third_party/x.svh(3) @ 0: r [ID] text\n"
                              "wrote <tmp>\nUT: one\n")
        self.assertIn("- Verilator", full_output.normalize(text, "kirimasim", self.root))

    def test_reports_can_name_the_checkout_relative_to_the_run_directory(self):
        root = self.root / "checkout"
        cwd = self.root / "runs" / "simulation"
        absolute = f"UVM_INFO {root}/uvm.svh(3) @ 0: r [ID] message\n"
        relative = "UVM_INFO ../../checkout/uvm.svh(3) @ 0: r [ID] message\n"
        self.assertEqual(full_output.normalize(absolute, "verilator", root, cwd=cwd),
                         full_output.normalize(relative, "kirimasim", root, cwd=cwd))
        outside = "UVM_INFO ../../../checkout/uvm.svh(3) @ 0: r [ID] message\n"
        self.assertEqual(full_output.normalize(outside, "kirimasim", root, cwd=cwd), outside)

    def test_compare_separates_differences_in_and_outside_the_observed_lines(self):
        base = self.capture("base", {"u05/test_a": "UVM_INFO x\nUT: 1\n",
                                     "u05/test_b": "banner\nUT: 1\n",
                                     "u05/test_c": "UT: 1\n", "u05/test_d": "UT: 1\n"})
        other = self.capture("other", {"u05/test_a": "UVM_INFO x\nUT: 1\n",
                                       "u05/test_b": "other banner\nUT: 1\n",
                                       "u05/test_c": "UT: 2\n", "u05/test_e": "UT: 1\n"},
                             simulator="kirimasim")
        result = full_output.compare(base, other)
        self.assertEqual(result["counts"], {
            "differs in UT lines": 1, "differs outside UT lines": 1, "identical": 1,
            "missing in base": 1, "missing in other": 1})
        self.assertEqual(result["tests"]["u05/test_b"]["first"],
                         {"line": 1, "base": "banner", "other": "other banner"})
        self.assertEqual(result["other"]["simulator"], "kirimasim")

    def test_a_longer_output_differs_at_its_first_extra_line(self):
        self.assertEqual(full_output.first_difference("a\n", "a\nb\n"),
                         {"line": 2, "base": None, "other": "b"})
        self.assertEqual(full_output.first_difference("a\nlong line\n", "a\n"),
                         {"line": 2, "base": "long line", "other": None})
        self.assertEqual(full_output.first_difference("x" * 300, "")["base"], "x" * 200)
        self.assertEqual(full_output.first_difference("a\n", "a"),
                         {"line": 1, "base": "a\n", "other": "a"})

    def test_the_index_lists_the_digest_and_the_status_of_each_output(self):
        out = self.root / "cap"
        full_output.write_capture(out, "verilator", "Sim 1.0", 73, "sha",
                                  {"u05/test_a": "UT: 1\nUT: 2\n"},
                                  {"u05/test_a": "match", "u05/test_b": "seed 1"},
                                  {"u05/test_a": {"inputs_sha256": "a" * 64}})
        index = json.loads((out / "index.json").read_text())
        self.assertEqual(index["seed"], 73)
        self.assertEqual(index["runner_sha256"], "sha")
        self.assertEqual(index["tests"]["u05/test_a"],
                         {"sha256": full_output.digest("UT: 1\nUT: 2\n"), "lines": 2,
                          "status": "match", "inputs_sha256": "a" * 64})
        self.assertEqual(index["without_output"], ["u05/test_b"])
        self.assertEqual((out / "u05/test_a.txt").read_text(), "UT: 1\nUT: 2\n")

    def test_the_command_reports_only_the_differences_and_their_total(self):
        base = self.capture("base", {"u05/test_a": "UT: 1\n", "u05/test_c": "UT: 1\n"})
        other = self.capture("other", {"u05/test_a": "UT: 1\n", "u05/test_c": "UT: 2\n"})
        out = self.root / "cmp.json"
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            self.assertEqual(full_output.main(["compare", str(base), str(other),
                                               "--json", str(out)]), 0)
        printed = stream.getvalue()
        self.assertNotIn("u05/test_a", printed)
        self.assertIn("differs in UT lines: u05/test_c (line 1)", printed)
        self.assertIn("1 differs in UT lines, 1 identical", printed)
        self.assertEqual(json.loads(out.read_text())["counts"],
                         {"identical": 1, "differs in UT lines": 1})

    def test_the_command_fails_only_when_a_directory_is_not_a_capture(self):
        base = self.capture("base", {"u05/test_a": "UT: 1\n"})
        stream = io.StringIO()
        with contextlib.redirect_stderr(stream):
            self.assertEqual(full_output.main(["compare", str(self.root / "absent"),
                                               str(base)]), 1)
        self.assertIn("not a capture", stream.getvalue())
        other = self.capture("empty", {})
        self.capture("empty2", {})
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            self.assertEqual(full_output.main(["compare", str(self.root / "empty2"),
                                               str(other)]), 0)
        self.assertIn("no test in either capture", stream.getvalue())

    def test_capturing_kirimasim_needs_the_simulator_to_be_findable(self):
        stream = io.StringIO()
        with contextlib.redirect_stderr(stream):
            self.assertEqual(full_output.main(
                ["capture", "--simulator", "kirimasim", "--output", str(self.root / "o"),
                 "--kirimasim", "no-such-kirimasim-4f2a"]), 1)
        self.assertIn("cannot find", stream.getvalue())

    def test_kirimasim_capture_requires_the_same_configuration_after_execution(self):
        test = self.root / "tests/u05/test_sample.sv"
        test.parent.mkdir(parents=True)
        test.write_text("module t; endmodule\n")
        executable = self.root / "kirimasim"
        configuration = {"binary_sha256": "a" * 64}
        revised = {"binary_sha256": "b" * 64}

        def simulate(test, exe, *_, seed):
            self.assertEqual(seed, 73)
            run_kirimasim.subprocess.run([exe], capture_output=True)
            return "pass", ""

        for changed, final_configuration in ((False, configuration), (True, revised)):
            with self.subTest(changed=changed):
                out = self.root / f"capture-{changed}"
                argv = ["capture", "--simulator", "kirimasim", "--seed", "73", "--output", str(out),
                        "--kirimasim", str(executable), str(test)]
                with (mock.patch.object(suite_results, "ROOT", self.root),
                      mock.patch.object(suite_results, "runner_digest", return_value="runner"),
                      mock.patch.object(suite_results, "tool_version", return_value="test build"),
                      mock.patch.object(full_output.shutil, "which", return_value=str(executable)),
                      mock.patch.object(run_kirimasim, "evidence_configuration",
                                        side_effect=[configuration, final_configuration]),
                      mock.patch.object(run_kirimasim, "run", side_effect=simulate),
                      mock.patch.object(run_kirimasim.subprocess, "run", return_value=
                                        subprocess.CompletedProcess([], 0, "UT: first\n", "")),
                      contextlib.redirect_stderr(io.StringIO()) as stderr,
                      contextlib.redirect_stdout(io.StringIO())):
                    self.assertEqual(full_output.main(argv), int(changed))
                if changed:
                    self.assertIn("changed during capture", stderr.getvalue())
                    self.assertFalse(out.exists())
                else:
                    index = full_output.load_capture(out)
                    self.assertEqual(index["configuration"], configuration)
                    self.assertEqual(index["seed"], 73)
                    self.assertEqual(full_output.compare(out, out)["base"]["configuration"],
                                     configuration)

    def test_a_directory_without_an_index_is_not_a_capture(self):
        with self.assertRaisesRegex(ValueError, "not a capture"):
            full_output.load_capture(self.root)
        (self.root / "index.json").write_text(json.dumps({"kind": "other"}))
        with self.assertRaisesRegex(ValueError, "not a capture"):
            full_output.load_capture(self.root)

    def test_compare_refuses_missing_or_changed_output_even_when_the_indexes_match(self):
        base = self.capture("base", {"u05/test_a": "UT: 1\n"})
        other = self.capture("other", {"u05/test_a": "UT: 1\n"})
        output = other / "u05/test_a.txt"
        for content in (None, b"UT: 2\n", b"UT: 1\r\n"):
            with self.subTest(content=content):
                if content is None:
                    output.unlink()
                else:
                    output.write_bytes(content)
                with contextlib.redirect_stderr(io.StringIO()) as err:
                    self.assertEqual(full_output.main(["compare", str(base), str(other)]), 1)
                self.assertIn("test_a.txt", err.getvalue())

    def test_compare_separates_differing_unverified_and_changed_inputs(self):
        outputs = {f"u05/test_{letter}": "UT: same\n" for letter in "abcd"}
        base = self.capture("base", outputs)
        other = self.capture("other", outputs, identities={
            "u05/test_a": {"inputs_sha256": "b" * 64},
            "u05/test_b": {},  # A pre-fingerprint capture.
            "u05/test_c": {"inputs_changed": True},
            "u05/test_d": {"inputs_sha256": full_output.digest("u05/test_d")},
        })
        result = full_output.compare(base, other)
        self.assertEqual(result["counts"], {
            "inputs differ": 1, "inputs unverified": 2, "identical": 1})

    def test_input_edit_during_capture_is_recorded(self):
        test = self.root / "tests/u05/test_sample.sv"
        test.parent.mkdir(parents=True)
        test.write_text("module t; endmodule\n")
        with mock.patch.object(suite_results, "ROOT", self.root):
            before = suite_results.fingerprints([test])
            test.write_text("module revised; endmodule\n")
            identities = full_output.captured_inputs([test], before, {"u05/test_sample": "UT: 1\n"})
        self.assertEqual(identities, {"u05/test_sample": {"inputs_changed": True}})

    def test_the_recorder_keeps_only_simulation_output_and_restores_the_module(self):
        calls = []

        def fake_run(command, *args, **kwargs):
            calls.append(command[0])
            return subprocess.CompletedProcess(command, 0, f"out of {command[0]}\n", "")
        module = types.SimpleNamespace(subprocess=types.SimpleNamespace(run=fake_run, PIPE=-1))
        original = module.subprocess
        with full_output.Recorder(module, lambda c: c[0] == "model") as recorder:
            self.assertEqual(module.subprocess.PIPE, -1)
            _, got = recorder.collect(lambda: [module.subprocess.run(["build"]),
                                               module.subprocess.run(["model"], cwd=self.root)])
            module.subprocess.run(["model"])   # outside collect: not kept
        self.assertEqual(got, [("out of model\n", self.root)])
        self.assertEqual(calls, ["build", "model", "model"])
        self.assertIs(module.subprocess, original)


if __name__ == "__main__":
    unittest.main()
