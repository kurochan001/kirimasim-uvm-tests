"""The Verilator runners record a build error in an included file without the
path of the checkout."""

import unittest

import run_verilator
import run_verilator_cmdline
import run_verilator_hdl
import run_verilator_regex
import uvm_common


class WithoutCheckout(unittest.TestCase):
    def test_the_checkout_is_removed_from_a_reason(self):
        root = str(uvm_common.ROOT)
        reason = (f"build failed: %Error: {root}/tests/u18/helpers79/hdl_views79.svh:12:8: "
                  f"Class method 'get_slices' not found (see {root}/third_party/uvm/x/src/a.svh)")
        want = ("build failed: %Error: tests/u18/helpers79/hdl_views79.svh:12:8: "
                "Class method 'get_slices' not found (see third_party/uvm/x/src/a.svh)")
        for runner in (run_verilator, run_verilator_cmdline, run_verilator_hdl,
                       run_verilator_regex):
            with self.subTest(runner=runner.__name__):
                self.assertEqual(runner.without_checkout(reason), want)
                self.assertEqual(runner.without_checkout("seed 1: output differs"),
                                 "seed 1: output differs")


if __name__ == "__main__":
    unittest.main()
