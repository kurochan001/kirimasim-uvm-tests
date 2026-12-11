# Nightly results of kirimasim-uvm-tests

[English](README.md) / [日本語](README.ja.md)

The [Nightly workflow](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml) of [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) writes this branch. Each night it builds the latest kirimasim and the latest iverilog-uvm from source, runs every test on `main` with the pinned UVM 2020.3.1 library and DPI disabled, adds the results to `history.json` and draws the charts below. Local runs can also be imported and are marked `local`.

Latest run: 2026-12-11 22:48 UTC, suite commit [`14e47d7`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/14e47d79b432c8e836e29e750f1063698dfd4a3a), 2826 tests, [workflow run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48876882951).

![Latest results of each simulator](charts/summary.svg?v=20261211T224830)

## Latest results per simulator

Each row uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results keep their own dates.

A green workflow does not mean every test matched, and a match is a check of the standard-derived expectation, not proof of conformance. Read [how to read a result](https://github.com/kurochan001/kirimasim-uvm-tests/blob/14e47d79b432c8e836e29e750f1063698dfd4a3a/docs/reading-guide.md#read-a-result) and [what each status means](https://github.com/kurochan001/kirimasim-uvm-tests/blob/14e47d79b432c8e836e29e750f1063698dfd4a3a/docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) before comparing totals. Runtime matches ran the design and printed the expected lines; rejections are tests of illegal designs that the compiler refused with the expected diagnostic. Unsupported counts the constructs the simulator reported as not supported, and the tests that need DPI, which the runners do not pass (in parentheses). A difference caused by the pinned library (in parentheses after the differences) is one whose test has the cause library or interpretation in [the cause record](https://github.com/kurochan001/kirimasim-uvm-tests/blob/14e47d79b432c8e836e29e750f1063698dfd4a3a/docs/known-differences.md#causes-of-the-known-differences): the pinned UVM 2020.3.1 itself keeps it from its expectation on any simulator, so it does not measure the simulator. The other differences do.

| Simulator | Build | Run (UTC) | Suite | Seeds | Match | Runtime / rejection | Differ (pinned library) | Unsupported (needs DPI) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.6.1 (commit c52e6bc4ab4b), built with GNU 13.3.0, [`c52e6bc4a`](https://github.com/kurochan001/kirimasim/commit/c52e6bc4ab4b0c0eb344e21c8852b1ea2f802549) | 2026-12-11 22:48 | [`14e47d7`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/14e47d79b432c8e836e29e750f1063698dfd4a3a) | default | 2270 (80.3%) | 2171 / 99 | 386 (380) | 170 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (a5c63134), [`a5c63134f`](https://github.com/dsellerbrock/iverilog-uvm/commit/a5c63134f3101c1d8a5047322c424a7243c5f24c) | 2026-12-11 22:48 | [`14e47d7`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/14e47d79b432c8e836e29e750f1063698dfd4a3a) | 1, 73 | 2246 (79.5%) | 2244 / 2 | 519 (381) | 61 (61) |
| iverilog-uvm (UVM 2020.3.2) | Icarus Verilog version 13.0 (devel) (a5c63134), [`a5c63134f`](https://github.com/dsellerbrock/iverilog-uvm/commit/a5c63134f3101c1d8a5047322c424a7243c5f24c) | 2026-12-11 22:48 | [`14e47d7`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/14e47d79b432c8e836e29e750f1063698dfd4a3a) | 1, 73 | 2249 (79.6%) | 2247 / 2 | 516 (0) | 61 (61) |

iverilog-uvm is a separate fork of Icarus Verilog that adds UVM support. A test matches only when it matches on both seeds 1 and 73.

The rows marked (UVM 2020.3.2) run the same tests with UVM 2020.3.2 instead of the pinned 2020.3.1 (tools/run_with_uvm.py). The expectations and the cause record are those of the pinned release, so its differences are not split by cause; [the comparison below](#uvm-202032-compared-with-the-pinned-release) shows which results the release changes.

![Tests that match their expected results](charts/overview.svg?v=20261211T224830)

![Share of the tests that match](charts/rate.svg?v=20261211T224830)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table of recent runs.

No test changed its result since the previous run.

## UVM 2020.3.2 compared with the pinned release

The same tests, run in the same night (2026-12-11) with the pinned UVM 2020.3.1 and with UVM 2020.3.2. A test matches on a release when its output matches the expectation, which comes from the standard and does not depend on the release. The last column counts the differences that the pinned release causes according to the cause record and that match with UVM 2020.3.2.

| Simulator | Tests | Match on both | Only on 2020.3.2 | Only on 2020.3.1 | On neither | Pinned-release differences that match on 2020.3.2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| iverilog-uvm | 2826 | 2243 | 6 | 3 | 574 | 6 / 381 |

iverilog-uvm, only on 2020.3.2 (6): `u01/test_case_sensitive_register_0_101`, `u01/test_case_sensitive_register_1_101`, `u18/test_block_name_lookup_uses_simple_descendant_names_and_excludes_external_roots`, `u18/test_block_register_name_lookup_prefers_local_scope_and_finds_descendants`, `uF/test_run_test_callbacks_bracket_real_phasing_and_observe_core_lifecycle_states`, `uF/test_run_test_callbacks_without_deletion_observe_each_registered_hook_and_core_states`

iverilog-uvm, only on 2020.3.1 (3): `u05/test_field_op_rejects_combined_pack_unpack_flags`, `uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods`, `uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state`


## By kirimasim bring-up stage

Every test has the [bring-up stage](https://github.com/kurochan001/kirimasim-uvm-tests/blob/14e47d79b432c8e836e29e750f1063698dfd4a3a/docs/kirimasim-stages.md) of the parts of UVM it uses, from 0 (uvm_pkg only) to 6 (register layer). Cells show matching tests / recorded results.

![Matching tests by kirimasim bring-up stage](charts/stages.svg?v=20261211T224830)

## By clause and annex

Each test directory holds the tests of one clause or annex of IEEE 1800.2-2020: u05 for clause 5, uB for annex B. Cells show matching tests / recorded results.

![Matching tests by clause and annex](charts/chapters.svg?v=20261211T224830)

## Most frequent reasons

The reasons that two or more tests share in each simulator's latest result, most frequent first. `latest/<simulator>.json` has the status of every test, and the job log of the workflow run has every reason.

### kirimasim

| Unsupported: reason | Tests |
| --- | ---: |
| `associative array assignment pattern or user-defined default (not implemented yet)` | 42 |
| `class built-in method 'pre_randomize' (not implemented yet)` | 28 |
| `comparison of these types (not implemented yet)` | 18 |
| `dynamic container value of this expression kind (not implemented yet)` | 9 |
| `assignment of this unpacked array value (not implemented yet)` | 6 |
| `a class property as a ref argument of a task (not implemented yet)` | 2 |
| `aggregate assignment target (not implemented yet)` | 2 |

| Differ: reason | Tests |
| --- | ---: |
| `output differs (exit 2): error: null class handle access [uvm_pkg @ 0ps]` | 3 |

### iverilog-uvm

| Differ: reason | Tests |
| --- | ---: |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `compilation failed: tests/uB/helpers94_event/event_fixture94.svh:40: error: Class packet94 has no property active.` | 2 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 6 is 'UT: round 1 released survivor 0 victims 1 waiters 0 peer 1', expected 'UT: round 1 released survivor 1 victims 1 waiters 0 peer 1'` | 2 |
| `the design was accepted, but it is illegal` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### iverilog-uvm (UVM 2020.3.2)

| Differ: reason | Tests |
| --- | ---: |
| `output differs: line 2 is 'UT: wide_first transfer 0 count 2', expected 'UT: wide_first transfer 4 count 2'` | 12 |
| `compilation failed: tests/u18/helpers79/hdl_views79.svh:12: error: Can't find task get_slices in class uvm_hdl_path_concat` | 8 |
| `compilation failed: tests/uF/helpers92_library/library_fixture92.svh:104: error: Can't find task set_selection_mode in class library92` | 8 |
| `output differs: line 2 is 'UT: recorder_link_error present 0', expected 'UT: recorder_link_error present 1'` | 6 |
| `compilation failed: third_party/uvm/2020.3.2/src/reg/uvm_reg_predictor.svh:142: error: class value is not assignment-compatible with the context type.` | 4 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `output differs: line 1 is 'UT: p75_peer name 1 type 0 size 0', expected 'UT: p75_peer name 1 type 1 size 1'` | 4 |
| `output differs: line 1 is 'UT: recording_interval error 0', expected 'UT: recording_interval error 1'` | 4 |
| `crashed (signal 6)` | 3 |

## Each simulator over time

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261211T224830)

![iverilog-uvm: results by status](charts/status-iverilog-uvm.svg?v=20261211T224830)

![iverilog-uvm (UVM 2020.3.2): results by status](charts/status-iverilog-uvm@2020.3.2.svg?v=20261211T224830)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The build is shown when it changed.

| Run (UTC) | Suite | Tests | kirimasim | iverilog-uvm | iverilog-uvm (UVM 2020.3.2) |
| --- | --- | ---: | ---: | ---: | ---: |
| [2026-12-11 22:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48876882951) | [`14e47d7`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/14e47d79b432c8e836e29e750f1063698dfd4a3a) | 2826 | 2270 `c52e6bc4a` | 2246 | 2249 `a5c63134f` |
| [2026-12-11 14:20](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253) | [`43d790d`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/43d790dfab6e1e6986fcd8f37f21ad3c036defbf) | 2826 | 2270 `da750929b` | 2246 `a5c63134f` | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status, by stage and by clause, its most frequent reasons, and the tests whose result changed.
- `latest/<simulator>.json`: the status of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above; `charts/summary.svg` is also shown in the README of `main`.
