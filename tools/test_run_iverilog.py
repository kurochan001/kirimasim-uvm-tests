"""Checks of the Icarus Verilog runner: its commands and its verdicts."""

import contextlib
import io
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_iverilog


def result(stdout="UT: done\n", code=0, stderr=""):
    return subprocess.CompletedProcess([], code, stdout, stderr)


class IverilogRunner(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.test = self.root / "tests/u05/test_sample.sv"
        self.test.parent.mkdir(parents=True)
        self.write()
        self.iverilog = str(self.root / "install/bin/iverilog")

    def write(self, extra=""):
        self.test.write_text("/*\n:uvm: 2020.3.1\n:expected_stdout: UT: done\n"
                             + extra + "\n*/\nmodule test_sample; endmodule\n")

    def execute(self, compiled=None, ran=None, *, seed=None, timeout_seconds=300):
        """Runs the test with a fake compiler and runtime. The compiler writes
        its program when it succeeds, as iverilog does."""
        compiled = compiled or result("", 0, "")
        ran = ran or result()
        scales = []

        def simulate(command, **options):
            if command[0] == self.iverilog:
                scale = Path(next(a for a in command if a.endswith("timescale.sv")))
                scales.append(scale.read_text())
                if compiled.returncode == 0:
                    Path(command[command.index("-o") + 1]).write_text("program")
                return compiled
            return ran

        with (mock.patch.object(run_iverilog.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_iverilog.suite_results, "test_id", return_value="sample"),
              mock.patch.object(run_iverilog.subprocess, "run", side_effect=simulate) as execute):
            verdict = run_iverilog.run(self.test, self.iverilog, {}, seed=seed,
                                       timeout_seconds=timeout_seconds)
        return verdict, execute.call_args_list, scales

    def test_compiles_with_the_pinned_library_and_runs_with_vvp_beside_it(self):
        verdict, calls, scales = self.execute()
        self.assertEqual(verdict, ("pass", ""))
        compile_, run = (call.args[0] for call in calls)
        self.assertEqual(compile_[:2], [self.iverilog, "-g2012"])
        self.assertIn("-DUVM_NO_DPI", compile_)
        self.assertFalse(any(a in compile_ for a in ("-uvm", "--uvm-no-dpi"))
                         or any(a.startswith("--uvm-home") for a in compile_))
        names = [Path(a).name for a in compile_]
        self.assertLess(names.index("timescale.sv"), names.index("uvm_pkg.sv"))
        self.assertLess(names.index("uvm_pkg.sv"), names.index("test_sample.sv"))
        self.assertEqual(scales, ["`timescale 1ns/1ps\n"])
        self.assertEqual(run[:2], [str(self.root / "install/bin/vvp"), "-n"])
        self.assertFalse(any(a.startswith("+ntb_random_seed") for a in run))
        self.assertEqual(run_iverilog.TIMESCALE, "1ns/1ps")

    def test_a_seed_goes_to_the_runtime(self):
        verdict, calls, _ = self.execute(seed=73)
        self.assertEqual(verdict, ("pass", ""))
        self.assertIn("+ntb_random_seed=73", calls[1].args[0])

    def test_sorry_first_is_unsupported_and_other_errors_fail(self):
        sorry = "uvm_object_globals.svh:707: sorry: Unpacked structs not supported.\n"
        syntax = "uvm_svcmd_dpi.svh:81: syntax error\n"
        verdict, calls, _ = self.execute(result("", 3, sorry + syntax))
        self.assertEqual(verdict, ("unsupported", "Unpacked structs not supported."))
        self.assertEqual(len(calls), 1)
        verdict, _, _ = self.execute(result("", 2, syntax + sorry))
        self.assertEqual(verdict, ("fail", "compilation failed: uvm_svcmd_dpi.svh:81: syntax error"))
        verdict, _, _ = self.execute(result("", -11, ""))
        self.assertEqual(verdict, ("fail", "compiler crashed (signal 11)"))

    def test_an_illegal_design_must_be_rejected_where_the_test_says(self):
        self.write(":should_fail_because: illegal\n:expected_stderr_regex: test_sample\\.sv:9")
        here = "tests/u05/test_sample.sv:9: error: Cannot instantiate an abstract class.\n"
        verdict, calls, _ = self.execute(result("", 1, here))
        self.assertEqual(verdict, ("pass", ""))
        self.assertEqual(len(calls), 1)
        verdict, _, _ = self.execute(result("", 1, "uvm_misc.svh:637: syntax error\n"))
        self.assertEqual(verdict[0], "fail")
        verdict, calls, _ = self.execute(result("", 0, ""))
        self.assertEqual(verdict, ("fail", "the design was accepted, but it is illegal"))
        self.assertEqual(len(calls), 1)

    def test_a_test_that_needs_dpi_is_not_run(self):
        self.write(":uvm_dpi: yes")
        verdict, calls, _ = self.execute()
        self.assertEqual(verdict, ("unsupported", run_iverilog.NO_DPI))
        self.assertEqual(calls, [])

    def test_runtime_judgments(self):
        verdict, _, _ = self.execute(ran=result("UT: done\nUVM_FATAL @ 0: r [ID] stop\n"))
        self.assertEqual(verdict[0], "fail")
        self.assertIn("undeclared UVM_FATAL", verdict[1])
        verdict, _, _ = self.execute(ran=result("", 1, "sorry: class property not supported\n"))
        self.assertEqual(verdict, ("unsupported", "class property not supported"))
        verdict, _, _ = self.execute(ran=result("UT: other\n"))
        self.assertEqual(verdict[0], "fail")
        self.assertTrue(verdict[1].startswith("output differs"))
        verdict, _, _ = self.execute(ran=result("UT: done\n", 1))
        self.assertEqual(verdict, ("fail", "unexpected nonzero exit code"))
        verdict, _, _ = self.execute(ran=result("UT: done\n", -6))
        self.assertEqual(verdict, ("fail", "crashed (signal 6)"))

    def test_the_timeout_covers_compilation_and_run(self):
        with (mock.patch.object(run_iverilog.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_iverilog.subprocess, "run",
                                side_effect=subprocess.TimeoutExpired("iverilog", 900)) as execute):
            self.assertEqual(run_iverilog.run(self.test, self.iverilog, {}, timeout_seconds=900),
                             ("fail", "timed out"))
        self.assertEqual(execute.call_args.kwargs["timeout"], 900)


class IverilogBuild(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        prefix = Path(self.temp.name)
        for name in ("bin/iverilog", "bin/vvp", "lib/ivl/ivl", "lib/ivl/vvp.tgt"):
            (prefix / name).parent.mkdir(parents=True, exist_ok=True)
            (prefix / name).write_text(name)
        self.iverilog = prefix / "bin/iverilog"
        self.iverilog.chmod(0o755)
        self.prefix = prefix

    def test_the_digest_covers_the_runtime_and_the_library_directory(self):
        before = run_iverilog.build_digest(self.iverilog)
        self.assertEqual(len(run_iverilog.build_files(self.iverilog)), 4)
        (self.prefix / "lib/ivl/vvp.tgt").write_text("changed")
        self.assertNotEqual(run_iverilog.build_digest(self.iverilog), before)

    def test_the_variant_is_the_one_the_build_documents(self):
        for text, variant in (("  --uvm-home=dir  Use the UVM library", "iverilog-uvm"),
                              ("Usage: iverilog [-EiRSuvV]", "icarus")):
            with mock.patch.object(run_iverilog.subprocess, "run", return_value=result(text, 1)):
                self.assertEqual(run_iverilog.variant_of(self.iverilog), variant)

    def main(self, *arguments, variant="icarus"):
        stderr = io.StringIO()
        with (mock.patch.object(run_iverilog, "variant_of", return_value=variant),
              mock.patch("sys.argv", ["run_iverilog.py", "--iverilog", str(self.iverilog),
                                      *arguments]),
              contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit)):
            run_iverilog.main()
        return stderr.getvalue()

    def test_the_builds_are_never_mixed(self):
        self.assertIn("is a build of iverilog-uvm, not icarus",
                      self.main("--variant", "icarus", variant="iverilog-uvm"))
        self.assertIn("--seed needs --variant iverilog-uvm",
                      self.main("--variant", "icarus", "--seed", "1"))
        (self.prefix / "bin/vvp").unlink()
        self.assertIn("no vvp beside", self.main("--variant", "icarus"))


if __name__ == "__main__":
    unittest.main()
