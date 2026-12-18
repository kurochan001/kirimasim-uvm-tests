# Coverage of the public Accellera uvm-tests proposal

[日本語](accellera-pr1.ja.md) · [README](../README.md)

We compared the 27 `test.sv` files in [Accellera uvm-tests PR #1](https://github.com/accellera-official/uvm-tests/pull/1) at [`c3c4e3a4`](https://github.com/accellera-official/uvm-tests/pull/1/commits/c3c4e3a48ddba52131ad57d6f0ca19c9cf904427) with the [2,826 original cases](https://github.com/kurochan001/kirimasim-uvm-tests/tree/0ba1ef88ade3cbd3aecf7318426d4561e7272fac). We compared each stimulus, observable result and failure condition with the [requirements ledger](../coverage/requirements.json), sources, expectations and runner judgments. The new checks are independent implementations. No PR source files, logs or scripts were imported.

Seven cases have existing checks. Two called for new standard tests, five share one compatibility check, ten map to new or strengthened runner checks, and three require features specific to Perl hooks. Rows can share a test. Only the two standard tests increase the IEEE 1800.2 inventory to 2,828. This comparison makes no claim of Accellera certification or execution of the proposed suite on vendor tools.

## Case mapping

| PR path under tests/ | Disposition | Observation or decision |
| --- | --- | --- |
| `00basic/00hello` | [Existing](../tests/u09/test_common_phases_run_in_order.sv) | Select a test with `+UVM_TESTNAME` and reach report and final through `run_test()`. |
| `00basic/01compfail` | [Existing](../tools/test_suite_results.py) | Require a matching compiler diagnostic for an illegal design. The invalid assignment is a language example. |
| `00basic/02runfail` | [Existing](../tools/test_runners.py) | Require the declared nonzero exit. The failing `$cast` is a language example. |
| `00basic/03error` | [New standard test](../tests/u06/test_report_server_counts_repeated_errors_across_ids.sv) | Check the severity delta of three and the two ID deltas independently. |
| `00basic/06plusargs` | [New compatibility check](../tests/compat/accellera_profile.sv) | Observe a compile-time define together with a runtime argument. |
| `00basic/07toolargs` | [New compatibility check](../tests/compat/accellera_profile.sv) | Combine two sources of defines and two runtime arguments. Vendor-specific flags are outside scope. |
| `00basic/10post_test` | Out of scope | There is no Perl log-existence hook. See `00nopass` for missing observations. |
| `00basic/20subgroup` | [New runner check](../tools/test_suite_results.py) | Keep a case at the starting directory. |
| `00basic/20subgroup/10subsub` | [New runner check](../tools/test_suite_results.py) | Keep a child with the same file name. |
| `00basic/20subgroup/10subsub/10subsubsub` | [New runner check](../tools/test_suite_results.py) | Keep the relative path in the ID at the next depth. |
| `00basic/20subgroup/20subsub/10subsubsub` | [New runner check](../tools/test_suite_results.py) | Distinguish the same name on the other branch and exclude a helper. |
| `00basic/25typename` | [New compatibility check](../tests/compat/accellera_profile.sv) | Compare `uvm_typename` with `$typename` for nested parameterized classes and distinguish a base handle to the same object. |
| `00basic/30static_init` | [New standard test](../tests/uF/test_first_init_selects_statically_constructed_core_service.sv) | Check state before the first `uvm_init` and service and factory identity afterwards. See the root case below. |
| `00basic/40split_string` | [Existing](../tests/uF/test_string_split_preserves_consecutive_and_edge_empty_fields.sv) | `uvm_string_split` preserves empty fields for empty input, separator-only input, repeated and edge separators. |
| `00basic/99compat/7455` | [New compatibility check](../tests/compat/accellera_profile.sv) | Supplement the standard version check with legacy macros, the expansion of the version alias and the pinned release value. |
| `00basic/99compat/7528_split_string` | [New compatibility check](../tests/compat/accellera_profile.sv) | Legacy `uvm_split_string` discards empty fields and replaces the previous queue. |
| `XXfail/00nopass` | [New runner check](../tools/test_runners.py) | Reject success text without required observations. |
| `XXfail/01fatal` | [Existing](../tools/test_runners.py) | Reject an undeclared `UVM_FATAL`. |
| `XXfail/02error` | [Existing](../tools/test_runners.py) | Reject an undeclared `UVM_ERROR`. |
| `XXfail/03error` | [New runner check](../tools/test_runners.py) | Permit error reports and require the observed count of three. Reject two and four. |
| `XXfail/05failed` | [New runner check](../tools/test_runners.py) | Reject conflicting observations in either order. |
| `XXfail/10comfail` | [New runner check](../tools/test_runners.py) | Stop before simulation after an unexpected compile failure. |
| `XXfail/20runfail` | [Existing](../tools/test_runners.py) | Reject an unexpected nonzero exit even with complete observations. |
| `XXfail/30postcompfail` | [New runner check](../tools/test_runners.py) | Keep a build failure even if compiler output matches the expected text. |
| `XXfail/31postfail` | [New runner check](../tools/test_runners.py) | Fail a clean exit with matching observations when a separately required diagnostic is missing. |
| `XXfail/32postbad` | Out of scope | Syntax error in a Perl hook. |
| `XXfail/33postpoor` | Out of scope | Missing Perl hook return value. |

## How the expectations were chosen

- The [existing repeated-call check](../tests/uF/test_package_repeated_initialization_preserves_the_selected_service_and_initialized_state.sv) permits prior implicit initialization. The first-call check detects it as a failed precondition. It prepares the factory, report server and policy objects during static initialization and checks which service the first call installs.
- The new case extends the [existing count check](../tests/u06/test_report_server_counts_severity_and_id.sv) by issuing RX, TX and RX in order. The severity count must rise by three, RX by two and TX by one even with display disabled. The undeclared-error guard stays enabled.
- The standard API already has [empty and separator-only input tests](../tests/uF/test_string_split_empty_and_single_separator_replace_prior_queue.sv). Legacy splitting, type-name representation and legacy macros belong to the compatibility check. It tests six historical defines in addition to the [existing version macro check](../tests/uB/test_size_version_prior_standard_version_ladder_83.sv). The expected minor revision follows the [pin](../third_party/uvm.lock), moving from the proposal’s `2.0` to `3.2`.
- The runners compare `UT: ` observations, exit status and required diagnostics. They do not parse the proposed pass/fail banners. The count comes from the report server. Printed error lines are not a counting interface.

## Running the additions

Follow the [setup instructions](testing.md#running-the-suite) and put `verilator` and `kirimasim` on your `PATH`. Run these commands in Bash from the repository root. The `--` after the seeds tells the Verilator runner where the test paths begin.

Check selects the compatibility check and root diagnostic in `tests/compat/` when their inputs change, subject to the [canary fallback rules](results.md#continuous-integration). Nightly and Regression exclude both from the standard suite. A manual Regression with `directories=compat` selects zero tests. Measure accepts only `tests/*/test_*.sv` paths. Use the commands below to rerun these two files locally.

```bash
python3 tools/fetch_uvm.py
cases=(
  tests/u06/test_report_server_counts_repeated_errors_across_ids.sv
  tests/uF/test_first_init_selects_statically_constructed_core_service.sv
  tests/compat/accellera_profile.sv
)
python3 tools/run_verilator.py --seeds 1 73 -- "${cases[@]}" tests/compat/static_root.sv
for seed in 1 73; do
  python3 tools/run_kirimasim.py --seed "$seed" "${cases[@]}"
done
python3 -m unittest discover -s tools -p 'test_*.py'
```

## Static root construction

The [diagnostic](../tests/compat/static_root.sv) also constructs a subclass of `uvm_root` inside the supplied service. Only the construction time changes. We observed the following on kirimasim 0.6.2 with UVM 2020.3.2, no DPI and seeds 1 and 73.

| Service construction | Observation |
| --- | --- |
| In the `initial` process | Initially uninitialized, supplied service selected, exit 0 |
| During static initialization | Repeated `UVM/BAD_TOP`, call-depth limit, exit 6 |

Verilator 5.054 completed the static case successfully on both seeds. The cause remains unassigned. This diagnostic stays outside the conformance totals. The second command for each seed reproduces the failure.

```bash
uvm=third_party/uvm/2020.3.2/src
for seed in 1 73; do
  cmd=(kirimasim --seed="$seed" --timescale=1ns/1ps "+incdir+$uvm" -DUVM_NO_DPI)
  inputs=("$uvm/uvm_pkg.sv" tests/compat/static_root.sv)
  "${cmd[@]}" -DCONSTRUCT_IN_PROCESS "${inputs[@]}"
  "${cmd[@]}" "${inputs[@]}"
done
```
