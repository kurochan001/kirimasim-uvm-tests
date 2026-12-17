"""Regression checks for multi-seed judgments and private Ghost evidence."""

import contextlib
import hashlib
import io
import json
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_ghost
import run_kirimasim
import run_verilator
import suite_results
import uvm_common
import fetch_uvm
import merge_seeds
import uvm_reports

PROFILE = {"arguments": ["--quiet"], "environment": {"PRIVATE_SETTING": "1"},
           "uvm_mode": "pinned"}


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


class GhostEvidence(RunnerTest):
    def execute(self, completed):
        with mock.patch.object(run_ghost.subprocess, "run", return_value=completed) as execute:
            verdict = run_ghost.run(self.test, "/private/simulator", PROFILE)
        return verdict, execute.call_args

    def test_pinned_library_precedes_the_test_sources(self):
        verdict, call = self.execute(result())
        self.assertEqual(verdict, ("pass", ""))
        command = call.args[0]
        self.assertLess(command.index(str(uvm_common.sources()[0])), command.index(str(self.test)))
        self.assertIn("+define+UVM_NO_DPI", command)
        self.assertEqual(call.kwargs["env"]["PRIVATE_SETTING"], "1")

    def test_private_output_is_not_in_failure_reasons(self):
        verdict, _ = self.execute(result("private-brand internal.cpp:42\n", 255,
                                         "/private/source/file.cpp:2: error: secret"))
        self.assertEqual(verdict, ("fail", "output differs"))

    def test_crash_and_unexpected_exit_fail_even_after_complete_output(self):
        for code in (-signal.SIGSEGV, 2):
            with self.subTest(code=code):
                verdict, _ = self.execute(result(code=code))
                self.assertEqual(verdict[0], "fail")

    def test_declared_exit_and_required_diagnostic_are_checked(self):
        self.write(":expected_exit: nonzero\n:expected_stderr_regex: expected failure")
        verdict, _ = self.execute(result(code=2, stderr="expected failure"))
        self.assertEqual(verdict, ("pass", ""))
        verdict, _ = self.execute(result(code=2, stderr="secret error"))
        self.assertEqual(verdict[0], "fail")
        self.assertNotIn("secret", verdict[1])

    def test_illegal_test_requires_matching_error_and_scrubs_actual_diagnostics(self):
        self.write(":should_fail_because: invalid declaration\n"
                   ":expected_stderr_regex: invalid declaration")
        verdict, _ = self.execute(result("", 2, "private.cpp:2: error: invalid declaration"))
        self.assertEqual(verdict, ("pass", ""))
        verdict, _ = self.execute(result("", 2, "private.cpp:2: error: secret"))
        self.assertEqual(verdict, ("fail", "no error matches 'invalid declaration'"))

    def test_timeout_does_not_expose_partial_output(self):
        with mock.patch.object(run_ghost.subprocess, "run", side_effect=
                               subprocess.TimeoutExpired("private-name", 300,
                                                         output="private.cpp:1")):
            self.assertEqual(run_ghost.run(self.test, "/private/simulator", PROFILE),
                             ("fail", "timed out"))

    def test_profile_requires_explicit_library_mode_and_typed_arguments(self):
        for profile in ({}, {**PROFILE, "uvm_mode": "unknown"},
                        {**PROFILE, "arguments": "--quiet"},
                        {**PROFILE, "environment": {"KEY": 1}},
                        {**PROFILE, "uvm_library_dir": "/private/uvm"},
                        {**PROFILE, "uvm_embedded": True},
                        {**PROFILE, "dependency_files": {"dpi": "relative.so"}},
                        {k: v for k, v in PROFILE.items() if k != "uvm_mode"}):
            with self.subTest(profile=profile), self.assertRaises(ValueError):
                run_ghost.parse_profile(json.dumps(profile).encode())

    def test_pinned_options_are_limited_to_the_intended_inputs(self):
        profile = {**PROFILE, "negative_test_flag": "--strict", "cmdline_dash_prefix": "--forward"}
        self.write(":args: +one -two -three")
        def arguments():
            return run_ghost.test_arguments(self.test, suite_results.header(self.test), profile)

        self.assertEqual(arguments(), (["--quiet"], ["+one", "-two", "-three"]))
        self.write(":should_fail_because: bad input")
        self.assertEqual(arguments(), (["--quiet", "--strict"], []))
        self.write(":uvm_cmdline_backend: vpi\n:args: +one -two -three")
        self.assertEqual(arguments(), (["--quiet"], ["+one", "--forward", "-two", "--forward", "-three"]))
        self.assertEqual(profile["arguments"], ["--quiet"])

    def test_counter_library_is_scoped_and_both_backends_are_fingerprinted(self):
        for args, expected in [(["--lib", "normal"], ["--lib", "/counter.so"]),
                               (["--library=normal"], ["--library=/counter.so"])]:
            raw = {**PROFILE, "arguments": args, "hdl_counter_library": "/counter.so",
                   "dependency_files": {"normal": "/normal.so"}}
            profile, paths = run_ghost.evidence_profile(raw)
            self.assertEqual(set(paths), {Path("/normal.so"), Path("/counter.so")})
            self.write(":uvm_hdl_backend: vpi")
            fields = suite_results.header(self.test)
            original = list(profile["arguments"])
            self.assertEqual(run_ghost.test_arguments(self.test, fields, profile)[0], original)
            with self.test.open("a") as output:
                output.write('  import "DPI-C" function void uvm_test_hdl_reset_counts();\n')
            self.assertEqual(run_ghost.test_arguments(self.test, fields, profile)[0], expected)
            self.assertEqual(profile["arguments"], original)
        for args in ([], ["--lib", "/a", "/b"], ["--lib=/a", "--library=/b"]):
            with self.assertRaises(ValueError):
                run_ghost.evidence_profile({**raw, "arguments": args})

    def test_invalid_or_bundled_per_test_configuration_is_rejected(self):
        for opt in ({"negative_test_flag": "x y"}, {"cmdline_dash_prefix": "--lib"},
                    {"hdl_counter_library": "relative"}, {"counted_report_exit": 2},
                    {"counted_report_exit": 2, "report_count_pattern": "["},
                    {"counted_report_exit": 2, "report_count_pattern": "no count"},
                    {"counted_report_exit": 1, "report_count_pattern": "(.*)"},
                    {"uvm_mode": "bundled", "uvm_embedded": True, "negative_test_flag": "--strict"}):
            with self.subTest(opt=opt), self.assertRaises(ValueError):
                run_ghost.parse_profile(json.dumps({**PROFILE, **opt}).encode())

    def test_counted_exit_requires_a_matching_diagnostic_and_complete_observations(self):
        self.write(":expected_exit: 0\n:expected_stderr_regex: required")
        profile = {**PROFILE, "counted_report_exit": 2, "report_count_pattern": r"total (\d+)"}
        rule = {"u05/test_sample": {"UVM_ERROR [RegModel] Cannot reserve": 1}}
        line = "UVM_ERROR library.svh(1) @ 0: reporter [RegModel] Cannot reserve here\n"
        def check(stdout="UT: done\n" + line, code=2, stderr="required\ntotal 1\n", exits=rule):
            with (mock.patch.object(suite_results, "ROOT", self.root),
                  mock.patch.object(run_ghost.subprocess, "run", return_value=result(stdout, code, stderr))):
                return run_ghost.run(self.test, "/private/simulator", profile, exits=exits)[0]

        self.assertEqual(check(), "pass")
        self.assertEqual(check(exits={}), "fail")
        self.assertEqual(check(stdout=line), "fail")
        self.assertEqual(check(stdout="UT: done\n"), "fail")
        for code in (1, 3, -signal.SIGSEGV):
            self.assertEqual(check(code=code), "fail")
        for stderr in ("total 1\n", "required\n", "required\ntotal 2\n",
                       "required\ntotal 1\ntotal 1\n", "required\ntotal 1\n[ERROR] extra",
                       "required\ntotal 1\n  Error: unrelated", "required\ntotal 1\n  UVM_FATAL @ 0: r [x]"):
            self.assertEqual(check(stderr=stderr), "fail")
        for bad in (line + line, line.replace("ERROR", "FATAL"), line.replace("RegModel", "other"),
                    line.replace("Cannot reserve", "other"), line + "UVM_ERROR : 2\n",
                    line + "UVM_FATAL malformed\n"):
            self.assertEqual(check(stdout="UT: done\n" + bad), "fail")

    def test_report_summary_is_not_an_event_and_count_only_requires_silence(self):
        match = run_ghost.counted_reports_match
        pattern = r"total (\d+)"
        rule = {"UVM_ERROR [id]": 2, "UVM_FATAL [stop]": 1}
        events = "UVM_ERROR @ 0: r [id] text\n" * 2 + "UVM_FATAL @ 1: r [stop] stop\n"
        summary = "UVM_ERROR : 2\nUVM_FATAL : 1\ntotal 3\n"
        self.assertTrue(match(events + summary, pattern, rule))
        self.assertFalse(match(summary, pattern, rule))
        silent = {"count_only": 2}
        self.assertTrue(match("total 2", pattern, silent))
        self.assertFalse(match("total 1", pattern, silent))
        self.assertFalse(match("UVM_ERROR @ 0: r [extra] detail\ntotal 2", pattern, silent))

    def test_native_lookup_diagnostic_must_name_the_expected_missing_hdl_path(self):
        rule = {"UVM_ERROR [UVM/DPI/HDL_GET] missing (top.absent)": 1}
        event = "UVM_ERROR @ 0: r [UVM/DPI/HDL_GET] missing (top.absent)\ntotal 1\n"
        def check(extra):
            return run_ghost.counted_reports_match(event + extra, r"total (\d+)", rule)

        self.assertTrue(check("Error: vpi_handle_by_name top.absent"))
        self.assertFalse(check("Error: vpi_handle_by_name top.live"))
        self.assertFalse(check("Error: vpi_handle_by_name top.absent.other"))
        self.assertFalse(check("Error: bad write to top.absent"))

    def test_exit_rules_name_only_pinned_simulations_with_matching_severities(self):
        entries = run_ghost.report_exits()
        shared = uvm_reports.load(uvm_reports.DEFAULT)["tests"]
        for name, rule in entries.items():
            path = suite_results.ROOT / "tests" / f"{name}.sv"
            fields = suite_results.header(path)
            self.assertEqual(fields["expected_exit"], "0", name)
            self.assertEqual(fields["type"], "simulation", name)
            self.assertIsNotNone(suite_results.expected_output(path), name)
            if name in shared:
                for prefix in rule:
                    severity = prefix.split()[0].removeprefix("UVM_").lower()
                    self.assertTrue(shared[name][severity], name)
        self.assertEqual({k: v for k, v in entries.items() if "count_only" in v},
                         {"uF/test_enum_state_error_count_continuation_84": {"count_only": 2}})

    def cli(self, execute=None, profile_data=PROFILE, args=()):
        executable = self.root / "private-brand"
        executable.write_text(f"#!{sys.executable}\nprint('private-brand secret.cpp:42')\n")
        executable.chmod(0o700)
        profile = self.root / "private-profile.json"
        profile.write_text(json.dumps(profile_data))
        output = self.root / "result.json"
        log = io.StringIO()
        with (mock.patch.object(suite_results, "ROOT", self.root),
              mock.patch.object(suite_results, "runner_digest", return_value="runner"),
              mock.patch.object(sys, "argv", ["run_ghost.py", "--simulator", str(executable),
                                             "--profile", str(profile), "--json", str(output), *args,
                                             str(self.test)]),
              contextlib.redirect_stdout(log)):
            if execute is None:
                code = run_ghost.main()
            else:
                with mock.patch.object(run_ghost, "run", side_effect=execute):
                    code = run_ghost.main()
        return code, log.getvalue(), output

    def test_explicit_seeds_produce_mergeable_private_records(self):
        records = []
        profile = {**PROFILE, "counted_report_exit": 2, "report_count_pattern": r"total (\d+)"}
        for seed in (1, 73):
            def execute(test, simulator, actual, *, timeout, exits):
                self.assertEqual(actual["arguments"][-2:], ["--seed", str(seed)])
                self.assertEqual(timeout, 600)
                self.assertEqual(exits, run_ghost.report_exits())
                return "pass", ""

            code, _, output = self.cli(execute, profile, ("--seed", str(seed), "--timeout", "600"))
            self.assertEqual(code, 0)
            records.append(json.loads(output.read_text()))
        config = merge_seeds.merge(records)["configuration"]
        self.assertEqual(config["seeds"], [1, 73])
        self.assertEqual(config["timeout_seconds"], 600)
        self.assertEqual(config["report_exits_sha256"],
                         hashlib.sha256(run_ghost.REPORT_EXITS.read_bytes()).hexdigest())

    def test_changed_exit_rules_discard_results(self):
        rules = self.root / "rules.json"
        shutil.copyfile(run_ghost.REPORT_EXITS, rules)
        def change(*args, **kwargs):
            rules.write_text("{}")
            return "pass", ""

        profile = {**PROFILE, "counted_report_exit": 2, "report_count_pattern": r"total (\d+)"}
        with mock.patch.object(run_ghost, "REPORT_EXITS", rules), contextlib.redirect_stderr(io.StringIO()):
            code, _, output = self.cli(change, profile)
        self.assertEqual(code, 2)
        self.assertFalse(output.exists())

    def test_public_results_keep_private_identity_out_and_record_pinned_library(self):
        code, log, output = self.cli()
        self.assertEqual(code, 1)
        data = json.loads(output.read_text())
        configuration = data["configuration"]
        self.assertEqual(configuration["uvm_source"], "pinned")
        self.assertTrue(configuration["uvm_pinned"])
        self.assertEqual(configuration["uvm_content_sha256"], uvm_common.lock()["content_sha256"])
        self.assertEqual(configuration["uvm_files"], uvm_common.lock()["files"])
        self.assertRegex(data["version"], r"^private build [0-9a-f]{12}$")
        self.assertEqual(data["runner_sha256"], "runner")
        self.assertFalse(data["runner_changed"])
        with mock.patch.object(suite_results, "ROOT", self.root):
            self.assertEqual(data["tests"]["u05/test_sample"]["inputs_sha256"],
                             suite_results.input_digest(self.test))
        for private in ("private-brand", "secret.cpp", str(self.root), "PRIVATE_SETTING"):
            self.assertNotIn(private, log + output.read_text())

    def test_changed_profile_discards_results(self):
        def change_profile(*args):
            (self.root / "private-profile.json").write_text("{}")
            return "pass", ""

        with contextlib.redirect_stderr(io.StringIO()):
            code, _, output = self.cli(change_profile)
        self.assertEqual(code, 2)
        self.assertFalse(output.exists())

    def test_dependent_library_contents_are_recorded_without_private_paths(self):
        backend = self.root / "private-dpi.so"
        before = b"first implementation"
        backend.write_bytes(before)
        profile = {**PROFILE, "arguments": ["--lib", str(backend)]}
        code, _, output = self.cli(lambda *_: ("pass", ""), profile)
        self.assertEqual(code, 0)
        initial = json.loads(output.read_text())["configuration"]
        self.assertNotIn(str(backend), output.read_text())
        backend.write_bytes(b"second implementation")
        self.cli(lambda *_: ("fail", "output differs"), profile)
        revised = json.loads(output.read_text())["configuration"]
        self.assertEqual(initial["profile_sha256"], revised["profile_sha256"])
        self.assertNotEqual(initial["dependency_sha256"], revised["dependency_sha256"])

    def test_named_library_resolves_to_the_recorded_file_and_changes_abort_the_run(self):
        backend = self.root / "private-dpi.so"
        backend.write_bytes(b"first implementation")
        profile = {**PROFILE, "arguments": ["--library=bridge"],
                   "dependency_files": {"bridge": str(backend)}}

        def change_backend(test, executable, actual):
            self.assertEqual(actual["arguments"], [f"--library={backend}"])
            backend.write_bytes(b"second implementation")
            return "pass", ""

        with contextlib.redirect_stderr(io.StringIO()):
            code, _, output = self.cli(change_backend, profile)
        self.assertEqual(code, 2)
        self.assertFalse(output.exists())

    def test_every_library_in_a_single_argument_group_is_collected(self):
        first = str(self.root / "first.so")
        second = str(self.root / "second.so")
        profile = {**PROFILE, "arguments": ["--lib", first, "bridge", "--quiet"],
                   "dependency_files": {"bridge": second}}
        actual, paths = run_ghost.evidence_profile(profile)
        self.assertEqual(actual["arguments"], ["--lib", first, second, "--quiet"])
        self.assertEqual(paths, [Path(first), Path(second)])

    def library(self):
        directory = self.root / "private-library"
        directory.mkdir()
        (directory / "uvm_pkg.sv").write_text("package uvm_pkg; endpackage\n")
        return directory

    def test_library_change_discards_results_even_with_unchanged_executable(self):
        directory = self.library()
        value, count = fetch_uvm.digest(directory)
        lock = {**uvm_common.lock(), "content_sha256": value, "files": count}

        def change_library(*args):
            (directory / "uvm_pkg.sv").write_text("package uvm_pkg; int changed; endpackage\n")
            return "pass", ""

        with (mock.patch.object(uvm_common, "library_dir", return_value=directory),
              mock.patch.object(uvm_common, "lock", return_value=lock),
              contextlib.redirect_stderr(io.StringIO())):
            code, _, output = self.cli(change_library)
        self.assertEqual(code, 2)
        self.assertFalse(output.exists())

    def test_pinned_mode_refuses_a_library_that_differs_from_the_lock(self):
        directory = self.library()
        with (mock.patch.object(uvm_common, "library_dir", return_value=directory),
              self.assertRaises(ValueError)):
            run_ghost.library_state({"uvm_mode": "pinned"})

    def test_pinned_mode_checks_the_library_selected_by_uvmhome(self):
        directory = self.library()
        value, count = fetch_uvm.digest(directory)
        lock = {**uvm_common.lock(), "content_sha256": value, "files": count}
        home = self.root / "private-home"
        home.mkdir()
        (home / "uvm_pkg.sv").write_text("package uvm_pkg; int changed; endpackage\n")
        for arguments in (["--uvmhome", str(home)], ["-uvmhome", str(home)],
                          [f"--uvmhome={home}"]):
            with (self.subTest(arguments=arguments),
                  mock.patch.object(uvm_common, "library_dir", return_value=directory),
                  mock.patch.object(uvm_common, "lock", return_value=lock),
                  self.assertRaisesRegex(ValueError, "home differs")):
                run_ghost.library_state({**PROFILE, "arguments": arguments})

    def test_pinned_mode_checks_the_whole_library_for_a_src_uvmhome(self):
        directory = self.library()
        source = directory / "src"
        source.mkdir()
        (directory / "uvm_pkg.sv").rename(source / "uvm_pkg.sv")
        (directory / "README.md").write_text("locked library\n")
        value, count = fetch_uvm.digest(directory)
        lock = {**uvm_common.lock(), "content_sha256": value, "files": count}
        copy = Path(shutil.copytree(directory, self.root / "copy"))

        with (mock.patch.object(uvm_common, "library_dir", return_value=directory),
              mock.patch.object(uvm_common, "lock", return_value=lock)):
            for home in (source, copy / "src"):
                with self.subTest(home=home):
                    profile = {**PROFILE, "arguments": [f"--uvmhome={home}"]}
                    self.assertEqual(run_ghost.library_state(profile), run_ghost.library_state(PROFILE))

            (copy / "README.md").write_text("changed library\n")
            profile = {**PROFILE, "arguments": ["-uvmhome", str(copy / "src")]}
            with self.assertRaisesRegex(ValueError, "home differs"):
                run_ghost.library_state(profile)

    def test_changed_uvmhome_copy_discards_a_pinned_result(self):
        directory = self.library()
        value, count = fetch_uvm.digest(directory)
        lock = {**uvm_common.lock(), "content_sha256": value, "files": count}
        home = self.root / "private-home"
        home.mkdir()
        package = home / "uvm_pkg.sv"
        package.write_bytes((directory / "uvm_pkg.sv").read_bytes())

        def change_home(*args):
            package.write_text("package uvm_pkg; int changed; endpackage\n")
            return "pass", ""

        profile = {**PROFILE, "arguments": ["--uvmhome", str(home)]}
        with (mock.patch.object(uvm_common, "library_dir", return_value=directory),
              mock.patch.object(uvm_common, "lock", return_value=lock),
              contextlib.redirect_stderr(io.StringIO())):
            code, _, output = self.cli(change_home, profile)
        self.assertEqual(code, 2)
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
