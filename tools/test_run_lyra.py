"""Checks of the Lyra runner: its commands and its verdicts."""

import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_lyra


def result(stdout="UT: done\n", code=0, stderr=""):
    return subprocess.CompletedProcess([], code, stdout, stderr)


class LyraRunner(unittest.TestCase):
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

    def execute(self, built=None, ran=None, *, single_unit=False):
        """Runs the test with a fake Lyra and program. Lyra writes the program
        when the build succeeds."""
        built = built or result("", 0, "")
        ran = ran or result()

        def simulate(command, **options):
            if command[0] == "lyra":
                if built.returncode == 0:
                    Path(command[command.index("-o") + 1]).write_text("program")
                return built
            return ran

        with (mock.patch.object(run_lyra.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_lyra.suite_results, "test_id", return_value="sample"),
              mock.patch.object(run_lyra.subprocess, "run", side_effect=simulate) as execute):
            verdict = run_lyra.run(self.test, "lyra", "/usr/bin/clang++", {}, single_unit)
        return verdict, execute.call_args_list

    def test_builds_with_the_pinned_library_then_runs_the_program(self):
        verdict, calls = self.execute()
        self.assertEqual(verdict, ("pass", ""))
        build, run = (call.args[0] for call in calls)
        self.assertEqual(build[:3], ["lyra", "build", "--cxx"])
        self.assertEqual(build[3], "/usr/bin/clang++")
        cache = Path(build[build.index("--cache-dir") + 1])
        program = Path(build[build.index("-o") + 1])
        self.assertEqual(cache.parent, program.parent)
        self.assertEqual(build[build.index("--timescale") + 1], "1ns/1ps")
        self.assertIn("-DUVM_NO_DPI", build)
        self.assertNotIn("--single-unit", build)
        names = [Path(a).name for a in build]
        self.assertLess(names.index("uvm_pkg.sv"), names.index("test_sample.sv"))
        self.assertEqual(run, [str(program)])
        self.assertEqual(run_lyra.TIMESCALE, "1ns/1ps")

    def test_single_unit_is_passed_only_when_asked(self):
        _, calls = self.execute(single_unit=True)
        self.assertIn("--single-unit", calls[0].args[0])
        record = self.root / "slang_frontend.json"
        record.write_text(json.dumps({"tests": {"u19/test_a": {"reason": "single-unit"},
                                                "u14/test_b": {"reason": "suspected-limit"}}}))
        with mock.patch.object(run_lyra, "FRONTEND", record):
            self.assertEqual(run_lyra.single_unit_tests(), {"u19/test_a"})

    def test_not_yet_supported_first_is_unsupported_and_other_errors_fail(self):
        gap = "t.sv:4:5: error: 'randsequence' is not yet supported\n"
        other = "t.sv:2:1: error: use of undeclared identifier 'x'\n"
        verdict, calls = self.execute(result("", 1, gap + other))
        self.assertEqual(verdict, ("unsupported", "'randsequence' is not yet supported"))
        self.assertEqual(len(calls), 1)
        verdict, _ = self.execute(result("", 1, other + gap))
        self.assertEqual(verdict, ("fail", "compilation failed: t.sv:2:1: error: use of "
                                           "undeclared identifier 'x'"))

    def test_a_failure_of_the_compiler_itself_fails(self):
        verdict, _ = self.execute(result("", 2, "t.sv:1:1: error: internal error: boom\n"))
        self.assertEqual(verdict[0], "fail")
        self.assertTrue(verdict[1].startswith("compiler failed"))
        self.assertEqual(self.execute(result("", -11, ""))[0],
                         ("fail", "compiler crashed (signal 11)"))

    def test_an_internal_error_is_the_compiler_failing_whatever_the_exit_code(self):
        self.write(":should_fail_because: illegal\n:expected_stderr_regex: test_sample\\.sv:3")
        rejected = "test_sample.sv:3:1: error: cannot create an abstract class\n"
        internal = "error: internal error: boom\n"
        verdict, calls = self.execute(result("", 1, rejected + internal))
        self.assertEqual(verdict, ("fail", "compiler failed: error: internal error: boom"))
        self.assertEqual(len(calls), 1)
        gap = "t.sv:4:5: error: 'randsequence' is not yet supported\n"
        self.assertEqual(self.execute(result("", 1, gap + internal))[0][0], "fail")
        # A build that succeeded is judged by what the program prints.
        self.write()
        self.assertEqual(self.execute(result("", 0, "note: internal error: text\n"))[0],
                         ("pass", ""))

    def test_a_reason_drops_the_checkout_however_lyra_wrote_its_path(self):
        root = str(run_lyra.suite_results.ROOT)
        for prefix in ("", "..", "../..", "../../../../.."):
            self.assertEqual(
                run_lyra.short(f"{prefix}{root}/tests/u05/t.sv:30:19: error: e"),
                "tests/u05/t.sv:30:19: error: e")
        self.assertEqual(run_lyra.short("t.sv:1:1: error: e"), "t.sv:1:1: error: e")

    def test_an_illegal_design_must_be_rejected_where_the_test_says(self):
        self.write(":should_fail_because: illegal\n:expected_stderr_regex: t\\.sv:3")
        rejected = "t.sv:3:1: error: cannot create an abstract class\n"
        verdict, calls = self.execute(result("", 1, rejected))
        self.assertEqual(verdict, ("pass", ""))
        self.assertEqual(len(calls), 1)
        self.assertEqual(self.execute(result("", 1, "t.sv:9:1: error: other\n"))[0][0], "fail")
        self.assertEqual(self.execute(result("", 2, rejected))[0][0], "fail")
        verdict, calls = self.execute(result("", 0, ""))
        self.assertEqual(verdict, ("fail", "the design was accepted, but it is illegal"))
        self.assertEqual(len(calls), 1)

    def test_a_test_that_needs_dpi_is_not_run(self):
        self.write(":uvm_dpi: yes")
        verdict, calls = self.execute()
        self.assertEqual(verdict, ("unsupported", run_lyra.NO_DPI))
        self.assertEqual(calls, [])

    def test_runtime_judgments(self):
        verdict, _ = self.execute(ran=result("UT: done\nUVM_ERROR @ 0: r [ID] boom\n"))
        self.assertEqual(verdict[0], "fail")
        self.assertIn("undeclared UVM_ERROR", verdict[1])
        verdict, _ = self.execute(ran=result("", 1, "t.sv:3:3: error: 'x' is not yet supported\n"))
        self.assertEqual(verdict, ("unsupported", "'x' is not yet supported"))
        verdict, _ = self.execute(ran=result("UT: other\n"))
        self.assertTrue(verdict[1].startswith("output differs"))
        self.assertEqual(self.execute(ran=result("UT: done\n", 1))[0],
                         ("fail", "unexpected nonzero exit code"))
        self.assertEqual(self.execute(ran=result("UT: done\n", -6))[0],
                         ("fail", "crashed (signal 6)"))

    def test_the_timeout_covers_build_and_run(self):
        with (mock.patch.object(run_lyra.uvm_common, "version_problem", return_value=""),
              mock.patch.object(run_lyra.subprocess, "run",
                                side_effect=subprocess.TimeoutExpired("lyra", 900)) as execute):
            self.assertEqual(run_lyra.run(self.test, "lyra", "c++", {}, timeout_seconds=900),
                             ("fail", "timed out"))
        self.assertEqual(execute.call_args.kwargs["timeout"], 900)


class LyraIdentity(unittest.TestCase):
    DIGEST = "bafca73a61ed" + "0" * 52

    def version(self, completed):
        with mock.patch.object(run_lyra.subprocess, "run", return_value=completed) as execute:
            name = run_lyra.lyra_version(Path("/opt/lyra"), self.DIGEST)
        self.assertEqual(execute.call_args.args[0], ["/opt/lyra", "--version"])
        return name

    def test_a_build_without_a_version_option_is_named_by_its_digest(self):
        refused = result("", 1, "error: '--version' is not a command\n")
        self.assertEqual(self.version(refused), "build bafca73a61ed")
        self.assertEqual(self.version(result("", 0, "")), "build bafca73a61ed")
        with mock.patch.object(run_lyra.subprocess, "run", side_effect=OSError):
            self.assertEqual(run_lyra.lyra_version(Path("/opt/lyra"), self.DIGEST),
                             "build bafca73a61ed")

    def test_a_build_with_a_version_option_is_named_by_its_first_line(self):
        self.assertEqual(self.version(result("lyra 1.2.3\nmore\n", 0, "")), "lyra 1.2.3")


class LyraPrograms(unittest.TestCase):
    def test_a_compiler_keeps_the_name_it_was_given(self):
        with tempfile.TemporaryDirectory() as temp:
            real = Path(temp).resolve() / "llvm" / "clang"
            real.parent.mkdir()
            real.write_text("#!/bin/sh\n")
            real.chmod(0o755)
            link = real.parent.parent / "clang++"
            link.symlink_to(real)
            self.assertEqual(run_lyra.located(str(link)), link)
            with mock.patch.dict(run_lyra.os.environ, {"PATH": str(link.parent)}):
                self.assertEqual(run_lyra.located("clang++"), link)
                self.assertIsNone(run_lyra.located("no-such-compiler"))
            self.assertEqual(run_lyra.digest_of(link), run_lyra.digest_of(real))


class LyraCommandLine(unittest.TestCase):
    def test_the_revision_must_be_a_commit_hash(self):
        for given in ("main", "3BDF49AE", "3bdf49", "3bdf49ae8016 "):
            stderr = io.StringIO()
            with (mock.patch("sys.argv", ["run_lyra.py", "--revision", given]),
                  contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit)):
                run_lyra.main()
            self.assertIn("--revision must be a commit hash", stderr.getvalue())

    def test_there_is_no_seed_option(self):
        stderr = io.StringIO()
        with (mock.patch("sys.argv", ["run_lyra.py", "--seed", "1"]),
              contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit)):
            run_lyra.main()
        self.assertIn("unrecognized arguments: --seed", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
