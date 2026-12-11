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

import run_with_uvm
import suite_results
import uvm_common

SCRIPT = Path(__file__).resolve().parent / "run_with_uvm.py"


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
        r = subprocess.run([sys.executable, str(SCRIPT), "--lock", str(self.lock),
                            "tools/run_verilator.py"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn("must be one of run_kirimasim.py, run_iverilog.py", r.stderr)

    def test_the_lock_of_2020_3_2(self):
        lock = json.loads((uvm_common.ROOT / "third_party" / "uvm-2020.3.2.lock")
                          .read_text(encoding="utf-8"))
        self.assertEqual(lock["version"], "2020.3.2")
        self.assertEqual(lock["license"], "Apache-2.0")
        self.assertRegex(lock["content_sha256"], r"^[0-9a-f]{64}$")
        self.assertTrue(lock["archive"].startswith("https://www.accellera.org/"))


if __name__ == "__main__":
    unittest.main()
