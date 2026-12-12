"""Checks of the Xezim runner: its command and its verdicts."""

import contextlib
import io
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_xezim

FINISHED = "Simulation finished at time 0 ($finish called)\n"


def result(stdout="UT: done\n" + FINISHED, code=0, stderr=""):
    return subprocess.CompletedProcess([], code, stdout, stderr)


class XezimRunner(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.test = self.root / "tests/u05/test_sample.sv"
        self.test.parent.mkdir(parents=True)
        self.write()

    def write(self, extra=""):
        self.test.write_text("/*\n:uvm: 2020.3.1\n:expected_stdout: UT: done\n"
                             + extra + "\n*/\nmodule test_sample; endmodule\n")

    def execute(self, completed=None, *, seed=None):
        """Runs the test with a fake Xezim that returns completed."""
        with (mock.patch.object(run_xezim.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_xezim.suite_results, "test_id", return_value="sample"),
              mock.patch.object(run_xezim.subprocess, "run",
                                return_value=completed or result()) as execute):
            verdict = run_xezim.run(self.test, "/opt/xezim", {}, seed=seed)
        return verdict, execute.call_args_list

    def test_one_command_elaborates_and_runs_the_test_with_the_pinned_library(self):
        verdict, calls = self.execute(seed=73)
        self.assertEqual(verdict, ("pass", ""))
        self.assertEqual(len(calls), 1)
        command = calls[0].args[0]
        self.assertEqual(command[:2], ["/opt/xezim", "--no-cache"])
        self.assertEqual(command[command.index("--timescale") + 1], "1ns/1ps")
        self.assertEqual(command[command.index("--max-time") + 1], "1000000000s")
        defines = [command[i + 1] for i, a in enumerate(command) if a == "-D"]
        self.assertIn("UVM_NO_DPI", defines)
        names = [Path(a).name for a in command]
        self.assertLess(names.index("uvm_pkg.sv"), names.index("test_sample.sv"))
        self.assertEqual(command[names.index("test_sample.sv") + 1], "+seed=73")
        self.assertNotEqual(Path(calls[0].kwargs["cwd"]), Path.cwd())

    def test_without_a_seed_xezim_keeps_its_own(self):
        _, calls = self.execute()
        self.assertFalse(any(a.startswith("+seed") for a in calls[0].args[0]))

    def test_the_arguments_of_the_test_come_last(self):
        self.write(":args: +UVM_TESTNAME=sample_test")
        _, calls = self.execute(seed=1)
        self.assertEqual(calls[0].args[0][-2:], ["+seed=1", "+UVM_TESTNAME=sample_test"])

    def test_an_error_before_the_simulation_fails_whatever_it_says(self):
        for message in ("t.sv:4:5: error: randsequence is not supported yet\n",
                        "Simulation error: t.sv:2:1: 'x' is not a member of class 'c'\n"):
            verdict, _ = self.execute(result("", 1, message))
            self.assertEqual(verdict, ("fail", "elaboration failed: " + message.strip()))
        root = str(run_xezim.suite_results.ROOT)
        self.assertEqual(
            self.execute(result("", 1, f"Simulation error: {root}/tests/u05/t.sv:3:1: e\n"))[0],
            ("fail", "elaboration failed: Simulation error: tests/u05/t.sv:3:1: e"))

    def test_an_illegal_design_must_be_rejected_where_the_test_says(self):
        self.write(":should_fail_because: illegal\n:expected_stderr_regex: t\\.sv:3")
        rejected = "t.sv:3:1: error: cannot construct an abstract class\n"
        self.assertEqual(self.execute(result("", 1, rejected))[0], ("pass", ""))
        located = "Simulation error: /x/t.sv:3:7: cannot construct an abstract class\n"
        self.assertEqual(self.execute(result("", 1, located))[0], ("pass", ""))
        unplaced = "Simulation error: Cannot instantiate abstract class 'c'\n"
        self.assertEqual(self.execute(result("", 1, unplaced))[0][0], "fail")
        self.assertEqual(self.execute(result("", 1, "t.sv:9:1: error: other\n"))[0][0], "fail")
        self.assertEqual(self.execute(result(FINISHED, 0, ""))[0],
                         ("fail", "the design was accepted, but it is illegal"))

    def test_a_place_after_the_message_is_moved_to_the_front(self):
        self.write(":should_fail_because: illegal\n"
                   ":expected_stderr_regex: (?=.*t\\.sv:3:[0-9]+:)(?=.*protected)")
        trailing = ("Simulation error: Illegal access to protected member 'new' at /x/t.sv:3:7 "
                    "(member of class 'c')\n")
        self.assertEqual(self.execute(result("", 1, trailing))[0], ("pass", ""))
        elsewhere = trailing.replace("t.sv:3:7", "t.sv:9:7")
        verdict = self.execute(result("", 1, elsewhere))[0]
        self.assertEqual(verdict[0], "fail")
        self.assertIn("the first is: Simulation error: /x/t.sv:9:7: Illegal access to protected "
                      "member 'new' (member of class 'c')", verdict[1])
        self.assertEqual(
            run_xezim.place_first("Simulation error: Cannot assign to const property 'p::x' "
                                  "at t.sv:32:7 (IEEE 1800-2023 \u00a78.19)\n"),
            "Simulation error: t.sv:32:7: Cannot assign to const property 'p::x' "
            "(IEEE 1800-2023 \u00a78.19)\n")
        for unchanged in ("Simulation error: t.sv:2:1: 'x' is not a member of class 'c'",
                          "Simulation error: Cannot instantiate abstract class 'c'",
                          "Simulation error: Illegal access to local member 'x' at byte 120",
                          "t.sv:4:5: error: stopped at t.sv:4:9",
                          "UT: Simulation error: m at t.sv:1:1"):
            self.assertEqual(run_xezim.place_first(unchanged), unchanged)
        self.write()
        verdict = self.execute(result("", 1, trailing))[0]
        self.assertEqual(verdict, ("fail", "elaboration failed: Simulation error: /x/t.sv:3:7: "
                                           "Illegal access to protected member 'new' "
                                           "(member of class 'c')"))

    def test_a_test_that_needs_dpi_is_not_run(self):
        self.write(":uvm_dpi: yes")
        verdict, calls = self.execute()
        self.assertEqual(verdict, ("unsupported", run_xezim.NO_DPI))
        self.assertEqual(calls, [])

    def test_runtime_judgments(self):
        verdict, _ = self.execute(result("UT: done\nUVM_ERROR @ 0: r [ID] boom\n" + FINISHED))
        self.assertEqual(verdict[0], "fail")
        self.assertIn("undeclared UVM_ERROR", verdict[1])
        verdict, _ = self.execute(result("UT: other\n" + FINISHED))
        self.assertTrue(verdict[1].startswith("output differs"))
        self.assertEqual(self.execute(result("UT: done\n" + FINISHED, 1))[0],
                         ("fail", "unexpected nonzero exit code"))
        self.assertEqual(self.execute(result("UT: done\n", -6))[0],
                         ("fail", "crashed (signal 6)"))
        # A run-time error after the design printed lines is not unsupported.
        late = "UT: half\n" + FINISHED
        verdict, _ = self.execute(result(late, 1, "t.sv:5:3: error: x is not supported\n"))
        self.assertEqual(verdict[0], "fail")
        self.assertTrue(verdict[1].startswith("output differs (exit 1)"))

    def test_the_timeout_covers_the_whole_run(self):
        with (mock.patch.object(run_xezim.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_xezim.subprocess, "run",
                                side_effect=subprocess.TimeoutExpired("xezim", 900)) as execute):
            self.assertEqual(run_xezim.run(self.test, "xezim", {}, timeout_seconds=900),
                             ("fail", "timed out"))
        self.assertEqual(execute.call_args.kwargs["timeout"], 900)


class XezimIdentity(unittest.TestCase):
    DIGEST = "0123456789ab" + "0" * 52

    def version(self, completed):
        with mock.patch.object(run_xezim.subprocess, "run", return_value=completed) as execute:
            name = run_xezim.xezim_version(Path("/opt/xezim"), self.DIGEST)
        self.assertEqual(execute.call_args.args[0], ["/opt/xezim", "-V"])
        return name

    def test_a_build_is_named_by_its_version_and_commit(self):
        printed = "xezim version 0.11.7\ngit d79a26a (2026-12-11T11:56:05-08:00)\ntag unknown\n"
        self.assertEqual(self.version(result(printed, 0, "")),
                         "xezim version 0.11.7 (git d79a26a)")
        self.assertEqual(self.version(result("xezim version 0.11.7\n", 0, "")),
                         "xezim version 0.11.7")

    def test_a_build_without_a_version_is_named_by_its_digest(self):
        self.assertEqual(self.version(result("", 1, "Error: no source files specified\n")),
                         "build 0123456789ab")
        with mock.patch.object(run_xezim.subprocess, "run", side_effect=OSError):
            self.assertEqual(run_xezim.xezim_version(Path("/opt/xezim"), self.DIGEST),
                             "build 0123456789ab")


class XezimCommandLine(unittest.TestCase):
    def test_the_revision_must_be_a_commit_hash(self):
        for given in ("main", "D79A26A4", "d79a26", "d79a26a4fd0f "):
            stderr = io.StringIO()
            with (mock.patch("sys.argv", ["run_xezim.py", "--revision", given]),
                  contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit)):
                run_xezim.main()
            self.assertIn("--revision must be a commit hash", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
