"""Regression checks for Verilator and kirimasim runner behavior."""

import contextlib
import hashlib
import io
import json
import signal
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_kirimasim
import run_verilator
import suite_results
import uvm_common


def result(stdout="UT: done\n", code=0, stderr=""):
    return subprocess.CompletedProcess([], code, stdout, stderr)


class RunnerTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.test = self.root / "tests/u05/test_sample.sv"
        self.test.parent.mkdir(parents=True)
        self.write()

    def write(self, extra="", *, expected="UT: done"):
        self.test.write_text(f"/*\n:uvm: 2020.3.2\n:expected_stdout: {expected}\n"
                             + extra + "\n*/\nmodule test_sample; endmodule\n")


class VerilatorSeeds(RunnerTest):
    def execute(self, runs, declarations=None):
        with (mock.patch.object(run_verilator.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_verilator.suite_results, "test_id", return_value="sample"),
              mock.patch.object(run_verilator.subprocess, "run",
                                side_effect=[result(""), *runs]) as execute):
            verdict = run_verilator.run(self.test, "verilator", 1, 1, seeds=(1, 73),
                                        declarations=declarations or {})
        return verdict, execute.call_args_list

    def test_two_seeds_share_one_build_but_use_fresh_processes(self):
        verdict, calls = self.execute([result(), result()])
        self.assertEqual(verdict, (True, ""))
        self.assertEqual(len(calls), 3)
        self.assertIn("--binary", calls[0].args[0])
        self.assertIn("+verilator+seed+1", calls[1].args[0])
        self.assertIn("+verilator+seed+73", calls[2].args[0])

    def test_the_build_uses_the_fixed_time_unit(self):
        _, calls = self.execute([result(), result()])
        self.assertIn("--timescale", calls[0].args[0])
        self.assertIn("1ns/1ps", calls[0].args[0])

    def test_failed_build_cannot_be_rescued_by_matching_observations(self):
        with (mock.patch.object(uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_verilator.subprocess, "run",
                                return_value=result(code=1, stderr="%Error: invalid type")) as call):
            ok, why = run_verilator.run(self.test, "verilator", 1, 1)
        self.assertFalse(ok)
        self.assertIn("build failed", why)
        call.assert_called_once()

    def test_declared_error_and_fatal_pass(self):
        verdict, _ = self.execute(
            [result("UT: done\nUVM_ERROR @ 0: r [ID] boom\n"),
             result("UT: done\nUVM_FATAL @ 0: r [ID] stop\n")],
            {"sample": {"error": True, "fatal": True}})
        self.assertEqual(verdict, (True, ""))

    def test_undeclared_error_fails(self):
        verdict, _ = self.execute(
            [result("UT: done\nUVM_ERROR @ 0: r [ID] boom\n"), result()])
        self.assertFalse(verdict[0])
        self.assertIn("undeclared UVM_ERROR", verdict[1])

    def test_undeclared_fatal_fails(self):
        verdict, _ = self.execute(
            [result(), result("UT: done\nUVM_FATAL @ 0: r [ID] stop\n")])
        self.assertFalse(verdict[0])
        self.assertIn("seed 73: undeclared UVM_FATAL", verdict[1])

    def test_second_seed_failure_is_not_hidden_by_first_seed_pass(self):
        verdict, _ = self.execute([result(), result("UT: wrong\n")])
        self.assertFalse(verdict[0])
        self.assertIn("seed 73: output differs", verdict[1])

    def test_crash_after_complete_observations_fails(self):
        verdict, _ = self.execute([result(code=-signal.SIGSEGV)])
        self.assertFalse(verdict[0])
        self.assertIn("crashed", verdict[1])

    def test_matching_compile_diagnostic_cannot_pass_after_a_signal(self):
        self.write(":should_fail_because: invalid declaration\n"
                   ":expected_stderr_regex: invalid declaration")
        error = "%Error: invalid declaration"
        for code, expected in ((1, (True, "")),
                               (-signal.SIGKILL, (False, "compiler crashed (signal 9)")),
                               (128 + signal.SIGKILL, (False, "compiler crashed (signal 9)"))):
            with self.subTest(code=code), mock.patch.object(
                    run_verilator.subprocess, "run", return_value=result("", code, error)) as run:
                self.assertEqual(run_verilator.run(self.test, "verilator", 1, 1), expected)
                run.assert_called_once()

    def test_nonzero_exit_after_complete_observations_fails(self):
        verdict, _ = self.execute([result(code=2)])
        self.assertFalse(verdict[0])
        self.assertIn("nonzero exit", verdict[1])

    def test_declared_nonzero_exit_is_still_supported(self):
        self.write(":expected_exit: nonzero")
        verdict, _ = self.execute([result(code=2), result(code=2)])
        self.assertEqual(verdict, (True, ""))


class VerilatorRelease(unittest.TestCase):
    def main(self, version, *extra):
        with (mock.patch.object(run_verilator.suite_results, "tool_version", return_value=version),
              mock.patch.object(run_verilator, "selected", return_value=[]),
              mock.patch.object(sys, "argv", ["run_verilator.py", *extra]),
              mock.patch("sys.stderr", new_callable=io.StringIO) as err,
              mock.patch("sys.stdout", new_callable=io.StringIO)):
            try:
                return run_verilator.main(), err.getvalue()
            except SystemExit as stop:
                return stop.code, err.getvalue()

    def test_pair_identity_covers_the_compiler_and_the_actual_uvm_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            driver = root / "verilator"
            binary = root / "verilator_bin"
            driver.write_bytes(b"driver")
            binary.write_bytes(b"build one")
            library = root / "lib"
            library.mkdir()
            file = library / "uvm_pkg.sv"
            file.write_bytes(b"library")
            digest, count = run_verilator.fetch_uvm.digest(library)
            lock = dict(version="2020.3.2", commit="", content_sha256=digest, files=count)
            with (mock.patch.object(run_verilator.shutil, "which", return_value=str(driver)),
                  mock.patch.object(uvm_common, "library_dir", return_value=library),
                  mock.patch.object(uvm_common, "lock", return_value=lock)):
                first = run_verilator.evidence_configuration("verilator")
                self.assertEqual(first["uvm_content_sha256"], digest)
                binary.write_bytes(b"build two")
                second = run_verilator.evidence_configuration("verilator")
                self.assertNotEqual(first["binary_sha256"], second["binary_sha256"])
                file.write_bytes(b"unexpected")
                with self.assertRaisesRegex(ValueError, "differs from the lock"):
                    run_verilator.evidence_configuration("verilator")

    def test_only_the_tagged_release_measures_without_a_flag(self):
        code, err = self.main("Verilator 5.056 2027-01-01 rev v5.056")
        self.assertEqual(code, 2)
        self.assertIn("--any-release", err)
        self.assertEqual(self.main(f"Verilator {run_verilator.RELEASE} 2026-11-01 rev v")[0], 0)
        self.assertEqual(self.main("Verilator 5.056 2027-01-01 rev v5.056", "--any-release")[0], 0)
        self.assertEqual(run_verilator.ORACLE, f"verilator@{run_verilator.RELEASE}")


class KirimasimReports(RunnerTest):
    def execute(self, output, declarations=None):
        with (mock.patch.object(run_kirimasim.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_kirimasim.suite_results, "test_id", return_value="sample"),
              mock.patch.object(run_kirimasim.subprocess, "run", return_value=result(output))):
            return run_kirimasim.run(self.test, "kirimasim", declarations or {})

    def test_declared_error_passes(self):
        self.assertEqual(self.execute("UT: done\nUVM_ERROR @ 0: r [ID] boom\n",
                                      {"sample": {"error": True}}),
                         ("pass", ""))

    def test_undeclared_fatal_fails(self):
        verdict, why = self.execute("UT: done\nUVM_FATAL @ 0: r [ID] stop\n")
        self.assertEqual(verdict, "fail")
        self.assertIn("undeclared UVM_FATAL", why)

    def test_success_text_cannot_replace_or_contradict_observations(self):
        for output in ("PASS\n", "UT: done\nUT: failed\n", "UT: failed\nUT: done\n"):
            with self.subTest(output=output):
                status, reason = self.execute(output)
                self.assertEqual(status, "fail")
                self.assertIn("output differs", reason)

    def test_allowed_severity_does_not_waive_the_observed_count(self):
        # The server counter is an observation. The declaration only permits
        # logging that severity; a summary or a success banner is no oracle.
        self.write(expected="UT: errors 3")
        allowed = {"sample": {"error": True}}
        for count in (2, 3, 4):
            with self.subTest(count=count):
                log = "UVM_ERROR @ 0: rx [FRAME] bad\n" * count
                status, _ = self.execute(log + f"UT: errors {count}\n", allowed)
                self.assertEqual(status, "pass" if count == 3 else "fail")


class KirimasimConditions(RunnerTest):
    def execute(self, completed):
        with (mock.patch.object(run_kirimasim.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_kirimasim.suite_results, "test_id", return_value="sample"),
              mock.patch.object(run_kirimasim.subprocess, "run",
                                return_value=completed) as execute):
            return run_kirimasim.run(self.test, "kirimasim", {}), execute

    def test_unsupported_is_the_first_error_of_a_design_that_did_not_run(self):
        message = "t.sv:3:1: error: unsupported: covergroup\n"
        verdict, _ = self.execute(result("", 2, message))
        self.assertEqual(verdict, ("unsupported", "covergroup"))
        other = "t.sv:2:1: error: use of undeclared identifier 'x'\n"
        verdict, _ = self.execute(result("", 2, other + message))
        self.assertEqual(verdict[0], "fail")
        verdict, _ = self.execute(result("UT: wrong\n", 2, message))
        self.assertEqual(verdict[0], "fail")
        verdict, _ = self.execute(result("", 1, message))
        self.assertEqual(verdict[0], "fail")

    def test_an_illegal_design_must_be_rejected_before_it_runs(self):
        self.write(":should_fail_because: illegal\n:expected_stderr_regex: t\\.sv:3")
        rejected = "t.sv:3:1: error: cannot create an abstract class\n"
        self.assertEqual(self.execute(result("", 2, rejected))[0], ("pass", ""))
        self.assertEqual(self.execute(result("", 0, ""))[0][0], "fail")
        self.assertEqual(self.execute(result("", 2, "t.sv:9:1: error: other\n"))[0][0], "fail")
        self.assertEqual(self.execute(result("", 1, rejected))[0][0], "fail")
        verdict, _ = self.execute(result("UT: ran\n", 2, rejected))
        self.assertEqual(verdict, ("fail", "the design ran, but it is illegal"))

    def test_a_crash_and_a_timeout_fail(self):
        self.assertEqual(self.execute(result("UT: done\n", -11))[0],
                         ("fail", "crashed (signal 11)"))
        with (mock.patch.object(run_kirimasim.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_kirimasim.subprocess, "run",
                                side_effect=subprocess.TimeoutExpired("kirimasim", 900)) as execute):
            self.assertEqual(run_kirimasim.run(self.test, "kirimasim", {}, timeout_seconds=900),
                             ("fail", "timed out"))
        self.assertEqual(execute.call_args.kwargs["timeout"], 900)

    def test_the_default_time_scale_is_passed(self):
        verdict, execute = self.execute(result())
        self.assertEqual(verdict, ("pass", ""))
        self.assertEqual(execute.call_args.args[0][1], "--timescale=1ns/1ps")
        self.assertEqual(execute.call_args.kwargs["timeout"], 300)
        self.assertFalse(any(arg.startswith("--seed=") for arg in execute.call_args.args[0]))
        self.assertEqual(run_kirimasim.TIMESCALE, run_verilator.TIMESCALE)

    def test_an_explicit_seed_is_passed_to_kirimasim(self):
        with (mock.patch.object(run_kirimasim.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_kirimasim.subprocess, "run", return_value=result()) as execute):
            self.assertEqual(run_kirimasim.run(self.test, "kirimasim", seed=73), ("pass", ""))
        self.assertIn("--seed=73", execute.call_args.args[0])

    def test_single_unit_is_passed_only_when_asked(self):
        with (mock.patch.object(run_kirimasim.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_kirimasim.subprocess, "run", return_value=result()) as execute):
            run_kirimasim.run(self.test, "kirimasim", {}, single_unit=True)
        self.assertEqual(execute.call_args.args[0][1:3], ["--timescale=1ns/1ps", "--single-unit"])
        _, execute = self.execute(result())
        self.assertNotIn("--single-unit", execute.call_args.args[0])
        record = self.root / "slang_frontend.json"
        record.write_text(json.dumps({"tests": {"u19/test_a": {"reason": "single-unit"},
                                                "u14/test_b": {"reason": "suspected-limit"}}}))
        with mock.patch.object(run_kirimasim, "FRONTEND", record):
            self.assertEqual(run_kirimasim.single_unit_tests(), {"u19/test_a"})

    def test_macros_are_passed_whole_with_d(self):
        self.write(":uvm_defines: UVM_FIELD_FLAG_SIZE=(UVM_FIELD_FLAG_RESERVED_BITS+17)")
        _, execute = self.execute(result())
        command = execute.call_args.args[0]
        self.assertIn("-DUVM_FIELD_FLAG_SIZE=(UVM_FIELD_FLAG_RESERVED_BITS+17)", command)
        self.assertIn("-DUVM_NO_DPI", command)
        self.assertFalse(any(a.startswith("+define+") for a in command))

    def test_a_dpi_test_is_unsupported_without_a_run(self):
        self.write(":uvm_dpi: yes")
        verdict, execute = self.execute(result())
        self.assertEqual(verdict, ("unsupported", "this runner passes no DPI back end"))
        execute.assert_not_called()

    def test_cli_selects_single_unit_per_test_and_records_input_evidence(self):
        ordinary = self.test.with_name("test_ordinary.sv")
        ordinary.write_text(self.test.read_text())
        frontend = self.root / "slang_frontend.json"
        frontend.write_text(json.dumps({"tests": {
            "u05/test_sample": {"reason": "single-unit"},
            "u05/test_ordinary": {"reason": "suspected-limit"},
        }}))
        output = self.root / "out/kirimasim.json"
        executable = self.root / "kirimasim"
        executable.write_bytes(b"kirimasim test build")
        with (mock.patch.object(suite_results, "ROOT", self.root),
              mock.patch.object(suite_results, "runner_digest", return_value="kirimasim-runner"),
              mock.patch.object(suite_results, "tool_version", return_value="kirimasim test build"),
              mock.patch.object(run_kirimasim, "FRONTEND", frontend),
              mock.patch.object(run_kirimasim.shutil, "which", return_value=str(executable)),
              mock.patch.object(run_kirimasim, "run", return_value=("pass", "")) as run,
              mock.patch.object(sys, "argv", ["run_kirimasim.py", "--timeout", "900", "--seed", "73",
                                             "--json", str(output),
                                             str(self.test), str(ordinary)]),
              contextlib.redirect_stdout(io.StringIO())):
            expected_inputs = suite_results.fingerprints([self.test, ordinary])
            self.assertEqual(run_kirimasim.main(), 0)
        self.assertEqual([(call.args[0], call.args[3]) for call in run.call_args_list],
                         [(self.test, True), (ordinary, False)])
        self.assertEqual([call.kwargs["timeout_seconds"] for call in run.call_args_list],
                         [900, 900])
        self.assertEqual([call.kwargs["seed"] for call in run.call_args_list], [73, 73])
        data = json.loads(output.read_text())
        self.assertEqual(data["runner_sha256"], "kirimasim-runner")
        self.assertFalse(data["runner_changed"])
        self.assertEqual(data["configuration"]["timeout_seconds"], 900)
        self.assertEqual(data["configuration"]["seed"], 73)
        self.assertEqual(data["configuration"]["binary_sha256"],
                         hashlib.sha256(executable.read_bytes()).hexdigest())
        self.assertEqual(data["configuration"]["uvm_content_sha256"],
                         uvm_common.lock()["content_sha256"])
        self.assertEqual(data["configuration"]["slang_frontend_sha256"],
                         hashlib.sha256(frontend.read_bytes()).hexdigest())
        self.assertEqual(data["tests"], {
            name: {"status": "pass", "inputs_sha256": digest}
            for name, digest in expected_inputs.items()
        })

    def test_replacing_kirimasim_mid_run_discards_the_result_record(self):
        executable = self.root / "kirimasim"
        executable.write_bytes(b"kirimasim before rebuild")
        output = self.root / "kirimasim.json"

        def replace_executable(*args, **kwargs):
            executable.write_bytes(b"kirimasim after rebuild")
            return "pass", ""

        with (mock.patch.object(suite_results, "ROOT", self.root),
              mock.patch.object(suite_results, "runner_digest", return_value="kirimasim-runner"),
              mock.patch.object(suite_results, "tool_version", return_value="kirimasim test build"),
              mock.patch.object(run_kirimasim.shutil, "which", return_value=str(executable)),
              mock.patch.object(run_kirimasim, "run", side_effect=replace_executable),
              mock.patch.object(sys, "argv", ["run_kirimasim.py", "--json", str(output),
                                             str(self.test)]),
              contextlib.redirect_stdout(io.StringIO()),
              contextlib.redirect_stderr(io.StringIO()) as stderr):
            self.assertEqual(run_kirimasim.main(), 2)
        self.assertIn("configuration changed", stderr.getvalue())
        self.assertFalse(output.exists())

    def test_an_undeclared_nonzero_exit_fails(self):
        verdict, _ = self.execute(result(code=1))
        self.assertEqual(verdict, ("fail", "unexpected nonzero exit code"))
        self.write(":expected_exit: nonzero")
        verdict, _ = self.execute(result(code=1))
        self.assertEqual(verdict, ("pass", ""))

    def test_runtime_message_can_appear_in_either_stream(self):
        self.write(":expected_stderr_regex: FACTORY_INVENTORY")
        verdict, _ = self.execute(result())
        self.assertEqual(verdict, ("fail", "no message matches 'FACTORY_INVENTORY'"))
        for capture in (result("UT: done\nFACTORY_INVENTORY\n"),
                        result(stderr="FACTORY_INVENTORY\n")):
            with self.subTest(capture=capture):
                verdict, _ = self.execute(capture)
                self.assertEqual(verdict, ("pass", ""))


if __name__ == "__main__":
    unittest.main()
