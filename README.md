# Nightly results of kirimasim-uvm-tests

[English](README.md) / [日本語](README.ja.md)

The [Nightly workflow](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml) of [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) writes this branch. Each night it builds the latest kirimasim, the latest iverilog-uvm and the latest Xezim from source, runs every test on `main` with the pinned UVM 2020.3.2 library and DPI disabled, adds the results to `history.json` and draws the charts below. Local runs can also be imported and are marked `local`.

The pinned library has been UVM 2020.3.2 since the run of 2026-12-14; earlier runs used UVM 2020.3.1, and a row measured with another release names it.

Latest run: 2026-12-14 09:00 UTC, suite commit [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da), 2826 tests, [workflow run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49229760166).

![Latest results of each simulator](charts/summary.svg?v=20261214T090044)

## Latest results per simulator

Each row uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results keep their own dates.

A green workflow does not mean every test matched, and a match is a check of the standard-derived expectation, not proof of conformance. Read [how to read a result](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/reading-guide.md#read-a-result) and [what each status means](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) before comparing totals. Runtime matches ran the design and printed the expected lines; rejections are tests of illegal designs that the compiler refused with the expected diagnostic. Unsupported counts the constructs the simulator reported as not supported, and the tests that need DPI, which the runners do not pass (in parentheses). A difference caused by the pinned library (in parentheses after the differences) is one whose test has the cause library or interpretation in [the cause record](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/known-differences.md#causes-of-the-known-differences): the pinned UVM 2020.3.2 itself keeps it from its expectation on any simulator, so it does not measure the simulator. The other differences do.

| Simulator | Build | Run (UTC) | Suite | Seeds | Match | Runtime / rejection | Differ (pinned library) | Unsupported (needs DPI) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.6.1 (commit b88a32a6122e), built with GNU 13.3.0, [`b88a32a61`](https://github.com/kurochan001/kirimasim/commit/b88a32a6122e35e8d1ed53548a13a896cefd5fa6) | 2026-12-14 09:00 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | default | 2275 (80.5%) | 2176 / 99 | 381 (377) | 170 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (a5c63134), [`a5c63134f`](https://github.com/dsellerbrock/iverilog-uvm/commit/a5c63134f3101c1d8a5047322c424a7243c5f24c) | 2026-12-14 09:00 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 1, 73 | 2250 (79.6%) | 2248 / 2 | 515 (379) | 61 (61) |
| xezim | xezim version 0.11.7 (git 207f8d1), [`207f8d1f2`](https://github.com/aionhw/xezim/commit/207f8d1f24f16cd0ba9851515f0e5d53a498f433) | 2026-12-14 09:00 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 1, 73 | 2223 (78.7%) | 2203 / 20 | 542 (367) | 61 (61) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | default | 2359 (83.5%) | 2260 / 99 | 400 (388) | 67 (61) |
| Ghost | private build bab5ba40edd9 | 2026-12-14 01:18 (local) | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 1, 73 | 2339 (82.8%) | 2288 / 51 | 487 (391) | 0 (0) |

iverilog-uvm is a separate fork of Icarus Verilog that adds UVM support. A test matches only when it matches on both seeds 1 and 73.

A test of Xezim matches only when it matches on both seeds 1 and 73.

The Nightly cannot run Lyra: it needs x86-64 Linux, and a run of every test took 4 hours 40 minutes with 16 tests at a time. Its results are those of a local run, marked local. Lyra has no option for the seed, so each test ran once with its default seed.

Ghost is an unreleased simulator that takes part under an alias; its executable cannot run on the Nightly's runners. Its results are those of a local run with the library pinned at the time of the run, marked local; a test matches only when it matches on both seeds 1 and 73.

![Tests that match their expected results](charts/overview.svg?v=20261214T090044)

![Share of the tests that match](charts/rate.svg?v=20261214T090044)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table of recent runs.

### kirimasim

Newly match (1): `uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods`

### iverilog-uvm

Newly match (1): `uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods`

### xezim

Newly match (7): `u01/test_case_sensitive_register_0_101`, `u01/test_case_sensitive_register_1_101`, `u18/test_block_name_lookup_uses_simple_descendant_names_and_excludes_external_roots`, `u18/test_block_register_name_lookup_prefers_local_scope_and_finds_descendants`, `uC/test_config_runtime_exact_and_wildcard_writes_replace_build_precedence_in_order`, `uF/test_run_test_callbacks_bracket_real_phasing_and_observe_core_lifecycle_states`, `uF/test_run_test_callbacks_without_deletion_observe_each_registered_hook_and_core_states`

No longer match (2):

- `u05/test_field_op_rejects_combined_pack_unpack_flags`: differ — output differs: line 1 is 'UT: combined_flags_report_error 0', expected 'UT: combined_flags_report_error 1'
- `uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state`: differ — output differs: line 1 is 'UT: abort_callbacks component 1 callback 1 states 1 order...', expected 'UT: abort_callbacks component 1 callback 1 states 1 order...'


## By kirimasim bring-up stage

Every test has the [bring-up stage](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/kirimasim-stages.md) of the parts of UVM it uses, from 0 (uvm_pkg only) to 6 (register layer). Cells show matching tests / recorded results.

![Matching tests by kirimasim bring-up stage](charts/stages.svg?v=20261214T090044)

## By clause and annex

Each test directory holds the tests of one clause or annex of IEEE 1800.2-2020: u05 for clause 5, uB for annex B. Cells show matching tests / recorded results.

![Matching tests by clause and annex](charts/chapters.svg?v=20261214T090044)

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

### xezim

| Differ: reason | Tests |
| --- | ---: |
| `the design was accepted, but it is illegal` | 5 |
| `output differs (exit 1): line 8 is missing, expected 'UT: round 2 nba_queued pending 1'` | 4 |
| `output differs: line 1 is 'UT: factory_exception builtin_absent x extension 1 base_v...', expected 'UT: factory_exception builtin_absent 1 extension 1 base_v...` | 3 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 1 is 'UT: completed 1 response ', expected 'UT: completed 1 response reply_42'` | 2 |
| `output differs: line 1 is 'UT: paths79 cartesian 0', expected 'UT: paths79 cartesian 1'` | 2 |
| `output differs: line 2 is 'UT: responses \x01 \x01 \x01 reusable 1 empty 1', expected 'UT: responses alpha beta beta reusable 1 empty 1'` | 2 |
| `output differs: line 2 is 'UT: responses \x01 \x01 reusable 1 empty 1', expected 'UT: responses alpha beta reusable 1 empty 1'` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### lyra (UVM 2020.3.1)

| Unsupported: reason | Tests |
| --- | ---: |
| `the '%u' conversion is not yet supported` | 4 |
| `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` | 2 |

| Differ: reason | Tests |
| --- | ---: |
| `compilation failed: tests/u16/helpers93_table/table_fixture93.svh:31:23: error: cannot mix strings and integers in a concatenation (use a cast if this is desire` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### Ghost

| Differ: reason | Tests |
| --- | ---: |
| `exit code 2, expected 0` | 33 |
| `output differs` | 15 |

## Each simulator over time

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261214T090044)

![iverilog-uvm: results by status](charts/status-iverilog-uvm.svg?v=20261214T090044)

![xezim: results by status](charts/status-xezim.svg?v=20261214T090044)

![lyra (UVM 2020.3.1): results by status](charts/status-lyra.svg?v=20261214T090044)

![Ghost: results by status](charts/status-ghost.svg?v=20261214T090044)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The build is shown when it changed.

| Run (UTC) | Suite | Tests | kirimasim | iverilog-uvm | xezim | lyra (UVM 2020.3.1) | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-14 09:00](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49229760166) | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 2826 | 2275 (+1 −0) `b88a32a61` | 2250 (+1 −0) | 2223 (+7 −2) `207f8d1f2` | — | — |
| [2026-12-14 01:18](https://github.com/kurochan001/kirimasim-uvm-tests/blob/722d75e758dc9a70b328c93043d358e4ec265239/docs/ghost-dual-handoff.md#december-14-full-sweep-with-uvm-202032) (local) | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 2826 | — | — | — | — | 2339 (+7 −1) |
| [2026-12-13 08:02](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49077712605) | [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd) | 2826 | 2270 `2772e55f5` | 2246 | 2218 (+7 −0) `22a8ad2f6` | — | — |
| [2026-12-12 10:01](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48952383796) | [`4babfa4`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/4babfa4e343e33d5d35cb3632587baf74fe38256) | 2826 | 2270 `331705983` | 2246 | 2211 `d79a26a4f` | — | — |
| [2026-12-12 00:28](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48892443600) | [`8b89d2c`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8b89d2c8e3bcd16bc772f0b623cd678f8f4713e7) | 2826 | 2270 `8d6274134` | 2246 | — | — | — |
| [2026-12-11 22:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48876882951) | [`14e47d7`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/14e47d79b432c8e836e29e750f1063698dfd4a3a) | 2826 | 2270 `c52e6bc4a` | 2246 | — | — | — |
| [2026-12-11 14:20](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253) | [`43d790d`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/43d790dfab6e1e6986fcd8f37f21ad3c036defbf) | 2826 | 2270 `da750929b` | 2246 `a5c63134f` | — | — | — |
| [2026-12-05 13:27](https://github.com/kurochan001/kirimasim-uvm-tests/blob/46da1e344c7ea394b001d0b6705bf8dfebef8f0d/docs/history.md#2026-12-05-lyra-over-every-input) (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | 2826 | — | — | — | 2359 `3bdf49ae8` | — |
| [2026-12-04 07:57](https://github.com/kurochan001/kirimasim-uvm-tests/blob/46da1e344c7ea394b001d0b6705bf8dfebef8f0d/docs/ghost-dual-handoff.md#december-4-full-library-mode-sweep) (local) | [`10bdfbb`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/10bdfbbe3ab98a34d7036bd93a5d24da64068dcd) | 2826 | — | — | — | — | 2333 `private build bab5ba40edd9` |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status, by stage and by clause, its most frequent reasons, and the tests whose result changed.
- `latest/<simulator>.json`: the status of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above; `charts/summary.svg` is also shown in the README of `main`.
