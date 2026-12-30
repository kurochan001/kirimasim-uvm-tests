"""Running a runner with another locked UVM release: tools/uvm_common.py
follows the lock, and the tests written for the pinned release are
accepted."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import check_uvm_pair
import run_with_uvm
import suite_results
import uvm_common

SCRIPT = Path(__file__).resolve().parent / "run_with_uvm.py"


class NightlyPair(unittest.TestCase):
    def record(self, filename, status):
        lock = json.loads((check_uvm_pair.THIRD_PARTY / filename).read_text(encoding="utf-8"))
        return {"simulator": "kirimasim", "version": "v1", "runner_sha256": "r", "runner_changed": False,
                "configuration": {"uvm": lock["version"], "uvm_commit": lock["commit"],
                                  "uvm_content_sha256": lock["content_sha256"], "binary_sha256": "b"},
                "tests": {"u01/test": {"inputs_sha256": "t", "status": status}}}

    def test_only_library_and_outcomes_can_differ(self):
        pinned = self.record("uvm.lock", "fail")
        fixed = self.record("kirima-uvm-fix.lock", "pass")
        tests = set(pinned["tests"])
        check_uvm_pair.check(pinned, fixed, tests)
        with self.assertRaisesRegex(ValueError, "library"):
            check_uvm_pair.check(pinned, pinned, tests)
        with self.assertRaisesRegex(ValueError, "incomplete"):
            check_uvm_pair.check(pinned, fixed, tests | {"u01/extra"})
        fixed["tests"]["u01/test"]["inputs_sha256"] = "changed"
        with self.assertRaisesRegex(ValueError, "inputs"):
            check_uvm_pair.check(pinned, fixed, tests)
        fixed["configuration"]["binary_sha256"] = "different"
        with self.assertRaisesRegex(ValueError, "builds"):
            check_uvm_pair.check(pinned, fixed, tests)

    def test_a_missing_lyra_runtime_is_not_a_library_result(self):
        pinned = self.record("uvm.lock", "fail")
        fixed = self.record("kirima-uvm-fix.lock", "fail")
        pinned["simulator"] = fixed["simulator"] = "lyra"
        pinned["tests"]["u01/test"]["reason"] = "compilation failed: error: cannot locate the Lyra runtime headers"
        with self.assertRaisesRegex(ValueError, "runtime missing"):
            check_uvm_pair.check(pinned, fixed, {"u01/test"})

    def test_only_matching_builds_and_both_seeds_can_be_compared(self):
        for sim in ("iverilog", "xezim", "verilator", "lyra"):
            pinned = self.record("uvm.lock", "fail")
            fixed = self.record("kirima-uvm-fix.lock", "pass")
            for run in (pinned, fixed):
                run["simulator"] = sim
                config = run["configuration"]
                if sim == "iverilog":
                    config["variant"] = "iverilog-uvm"
                    config["build_sha256"] = config.pop("binary_sha256")
                if sim != "lyra":
                    config["seeds"] = [1, 73]
            check_uvm_pair.check(pinned, fixed, {"u01/test"})
            fixed["configuration"]["seed"] = 1
            with self.assertRaisesRegex(ValueError, "seed"):
                check_uvm_pair.check(pinned, fixed, {"u01/test"})


class UseLock(unittest.TestCase):
    def setUp(self):
        saved = (uvm_common.LOCK, uvm_common.version_problem)

        def restore():
            uvm_common.LOCK, uvm_common.version_problem = saved
        self.addCleanup(restore)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.lock = Path(temp.name) / "other.lock"
        data = dict(uvm_common.lock(), version="test-unfetched-release", commit="")
        self.lock.write_text(json.dumps(data), encoding="utf-8")
        self.pinned = uvm_common.lock()["version"]

    def test_uvm_common_follows_the_lock(self):
        lock = run_with_uvm.use_lock(self.lock)
        self.assertEqual(lock["version"], "test-unfetched-release")
        self.assertEqual(uvm_common.lock()["version"], "test-unfetched-release")
        self.assertEqual(uvm_common.library_dir(),
                         uvm_common.ROOT / "third_party" / "uvm" / "test-unfetched-release")
        self.assertEqual(uvm_common.sources(),
                         [uvm_common.library_dir() / "src" / "uvm_pkg.sv"])

    def test_tests_of_the_pinned_release_are_accepted(self):
        run_with_uvm.use_lock(self.lock)
        test = Path("t.sv")
        with mock.patch.object(suite_results, "header", return_value={"uvm": self.pinned}):
            self.assertIn("is not fetched", uvm_common.version_problem(test))
        with mock.patch.object(suite_results, "header", return_value={"uvm": "1.2"}):
            self.assertIn("asks for UVM 1.2", uvm_common.version_problem(test))
        with mock.patch.object(suite_results, "header", return_value={"uvm": self.pinned}), \
                mock.patch.object(Path, "is_file", return_value=True):
            self.assertEqual(uvm_common.version_problem(test), "")

    def test_only_the_runners_that_take_another_release(self):
        for runner in ("run_lyra.py", "run_xezim.py"):
            self.assertIn(runner, run_with_uvm.RUNNERS)
        for runner in ("tools/run_ghost.py", "tools/run_verilator_hdl.py"):
            r = subprocess.run([sys.executable, str(SCRIPT), "--lock", str(self.lock), runner],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("must be one of run_kirimasim.py, run_iverilog.py, run_verilator.py",
                          r.stderr)

    def test_the_locks_of_2020_3_2_and_2020_3_1(self):
        pinned = uvm_common.lock()
        self.assertEqual(pinned["version"], "2020.3.2")
        self.assertEqual(pinned["license"], "Apache-2.0")
        self.assertRegex(pinned["content_sha256"], r"^[0-9a-f]{64}$")
        self.assertTrue(pinned["archive"].startswith("https://www.accellera.org/"))
        earlier = json.loads((uvm_common.ROOT / "third_party" / "uvm-2020.3.1.lock")
                             .read_text(encoding="utf-8"))
        self.assertEqual(earlier["version"], "2020.3.1")
        self.assertEqual(earlier["commit"], "78c06547a2a0a29b3dc9dcafae62b75b2ff61544")
        self.assertRegex(earlier["content_sha256"], r"^[0-9a-f]{64}$")


class Fetch(unittest.TestCase):
    """tools/fetch_uvm.py reports a download that is not the archive."""

    def test_a_page_instead_of_the_archive_is_refused(self):
        import io
        import fetch_uvm
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        lock = Path(temp.name) / "page.lock"
        lock.write_text(json.dumps(dict(uvm_common.lock(), version="test-page-release",
                                        archive="https://example.test/release.gz")),
                        encoding="utf-8")
        page = io.BytesIO(b"<!DOCTYPE html><html></html>")
        page.__enter__ = lambda *_: page
        page.__exit__ = lambda *_: None
        stderr = io.StringIO()
        with mock.patch.object(fetch_uvm.urllib.request, "urlopen", return_value=page), \
                mock.patch.object(sys, "argv", ["fetch_uvm.py", "--lock", str(lock)]), \
                mock.patch.object(sys, "stderr", stderr):
            self.assertEqual(fetch_uvm.main(), 1)
        self.assertIn("the download is not the archive", stderr.getvalue())
        self.assertIn("<!DOCTYPE", stderr.getvalue())
        self.assertFalse((uvm_common.ROOT / "third_party" / "uvm" / "test-page-release").exists())


if __name__ == "__main__":
    unittest.main()
