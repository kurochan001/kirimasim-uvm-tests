# Nightly results of kirimasim-uvm-tests

[English](README.md) / [日本語](README.ja.md)

The [Nightly workflow](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml) of [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) writes this branch. Each night it builds the latest kirimasim, the latest iverilog-uvm and the latest Xezim from source, runs every test on `main` with the pinned UVM 2020.3.2 library and DPI disabled, adds the results to `history.json` and draws the charts below. Local runs can also be imported and are marked `local`.

The pinned library has been UVM 2020.3.2 since the run of 2026-12-14; earlier runs used UVM 2020.3.1, and a row measured with another release names it.

Latest run: 2026-12-15 14:12 UTC, suite commit [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da), 2826 tests, [workflow run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49546171914).

![Latest results of each simulator](charts/summary.svg?v=20261215T141230)

## Latest results per simulator

Each row uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results keep their own dates.

A green workflow does not mean every test matched, and a match is a check of the standard-derived expectation, not proof of conformance. Read [how to read a result](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/reading-guide.md#read-a-result) and [what each status means](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) before comparing totals. Runtime matches ran the design and printed the expected lines; rejections are tests of illegal designs that the compiler refused with the expected diagnostic. Unsupported counts the constructs the simulator reported as not supported, and the tests that need DPI, which the runners do not pass (in parentheses). A difference caused by the pinned library (in parentheses after the differences) is one whose test has the cause library or interpretation in [the cause record](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/known-differences.md#causes-of-the-known-differences): the pinned UVM 2020.3.2 itself keeps it from its expectation on any simulator, so it does not measure the simulator. The other differences do.

| Simulator | Build | Run (UTC) | Suite | Seeds | Match | Runtime / rejection | Differ (pinned library) | Known differences | Unsupported (needs DPI) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.6.1 (commit 0ded42c6a7b4), built with GNU 13.3.0, [`0ded42c6a`](https://github.com/kurochan001/kirimasim/commit/0ded42c6a7b468a0ccd0b77f33947da126d08c56) | 2026-12-15 14:12 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | default | 2277 (80.6%) | 2178 / 99 | 379 (378) | 0 | 170 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (3573b130), [`3573b1306`](https://github.com/dsellerbrock/iverilog-uvm/commit/3573b1306bc7074c67f22f496b6ed355ac856a69) | 2026-12-15 14:12 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 1, 73 | 2249 (79.6%) | 2247 / 2 | 516 (379) | 0 | 61 (61) |
| xezim | xezim version 0.11.7 (git 8621a14), [`8621a14fa`](https://github.com/aionhw/xezim/commit/8621a14fadd8a2324b434f22b18bdb474b2edbc5) | 2026-12-15 14:12 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 1, 73 | 2244 (79.4%) | 2224 / 20 | 521 (367) | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-14 12:04 | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 1, 73 | 2350 (83.4%) | 2255 / 95 | 0 (0) | 468 | 0 (0) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | default | 2359 (83.5%) | 2260 / 99 | 400 (388) | 0 | 67 (61) |
| Ghost | private build bab5ba40edd9 | 2026-12-14 01:18 (local) | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 1, 73 | 2339 (82.8%) | 2288 / 51 | 487 (391) | 0 | 0 (0) |

iverilog-uvm is a separate fork of Icarus Verilog that adds UVM support. A test matches only when it matches on both seeds 1 and 73.

A test of Xezim matches only when it matches on both seeds 1 and 73.

Verilator 5.054 is the fixed release that the oracle tags name: a test is tagged when it matched with it, so its matches are a reference rather than an independent measurement. Its results are those of the latest full run of the weekly Regression over the two-state tests, at seeds 1 and 73; a spec-only test that differs is a known difference, and the eight four-state tests are not run.

The Nightly cannot run Lyra: it needs x86-64 Linux, and a run of every test took 4 hours 40 minutes with 16 tests at a time. Its results are those of a local run, marked local. Lyra has no option for the seed, so each test ran once with its default seed.

Ghost is an unreleased simulator that takes part under an alias; its executable cannot run on the Nightly's runners. Its results are those of a local run with the library pinned at the time of the run, marked local; a test matches only when it matches on both seeds 1 and 73.

![Tests that match their expected results](charts/overview.svg?v=20261215T141230)

![Share of the tests that match](charts/rate.svg?v=20261215T141230)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table of recent runs.

### kirimasim

Newly match (3): `u18/test_block_unregister_removes_one_maps_registers_and_memories_and_preserves_another_map`, `u18/test_block_unregister_removes_virtual_registers_backed_by_the_selected_maps_memory`, `u18/test_map_unregister_disassociates_registers_memories_and_submaps_without_touching_a_peer`

No longer match (1):

- `u18/test_mam_greedy_fresh_high_history_89`: differ — output differs: line 3 is 'UT: mam89 mam_greedy_fresh_high_history trial 2 controls ...', expected 'UT: mam89 mam_greedy_fresh_high_history trial 2 controls ...'

### iverilog-uvm

No longer match (1):

- `u06/test_report_server_used_severity_set_replaces_caller_queue_without_order_assumptions`: differ — crashed (signal 11)

### xezim

Newly match (21): `u05/test_object_default_type_lookup_tracks_the_current_registered_type_name`, `u16/test_comparer_disabled_user_hook_finishes_history_and_unwinds_the_active_object`, `u16/test_comparer_field_user_and_finished_stages_follow_the_declared_order`, `u16/test_copier_disabled_user_hook_finishes_history_and_unwinds_the_active_object`, `u16/test_copier_field_user_and_finished_stages_follow_the_declared_order`, `u16/test_packer_pack_object_honors_disabled_user_hook`, `u16/test_packer_pack_object_orders_hooks_inside_active_stack`, `u16/test_packer_unpack_object_honors_disabled_user_hook`, `u16/test_packer_unpack_object_orders_hooks_inside_active_stack`, `u16/test_policy_active_object_stacks_are_independent`, `u16/test_policy_active_objects_form_a_lifo_stack`, `u16/test_policy_null_active_push_preserves_two_existing_stack_entries`, `u16/test_policy_null_active_push_reports_error_without_creating_an_entry`, `u16/test_printer_disabled_user_hook_still_finishes_history_and_unwinds_active_stack`, `u16/test_printer_object_print_orders_field_and_user_hooks_inside_active_stack`, `u16/test_recorder_default_object_hook_orders_field_user_history_and_active_pop`, `u16/test_recorder_disabled_user_hook_finishes_history_and_unwinds_the_active_object`, `u18/test_block_wait_for_lock_blocks_before_locking_and_returns_for_a_locked_model`, `u18/test_fifo_builtin_factory_exception_preserves_a_legally_registered_extension`, `u18/test_indirect_builtin_factory_exception_preserves_a_legally_registered_extension`, `u18/test_memory_builtin_factory_exception_preserves_a_legally_registered_extension`


## By kirimasim bring-up stage

Every test has the [bring-up stage](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/kirimasim-stages.md) of the parts of UVM it uses, from 0 (uvm_pkg only) to 6 (register layer). Cells show matching tests / recorded results.

![Matching tests by kirimasim bring-up stage](charts/stages.svg?v=20261215T141230)

## By clause and annex

Each test directory holds the tests of one clause or annex of IEEE 1800.2-2020: u05 for clause 5, uB for annex B. Cells show matching tests / recorded results.

![Matching tests by clause and annex](charts/chapters.svg?v=20261215T141230)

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

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261215T141230)

![iverilog-uvm: results by status](charts/status-iverilog-uvm.svg?v=20261215T141230)

![xezim: results by status](charts/status-xezim.svg?v=20261215T141230)

![Verilator: results by status](charts/status-verilator.svg?v=20261215T141230)

![lyra (UVM 2020.3.1): results by status](charts/status-lyra.svg?v=20261215T141230)

![Ghost: results by status](charts/status-ghost.svg?v=20261215T141230)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The build is shown when it changed.

| Run (UTC) | Suite | Tests | kirimasim | iverilog-uvm | xezim | Verilator | lyra (UVM 2020.3.1) | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-15 14:12](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49546171914) | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 2826 | 2277 (+3 −1) `0ded42c6a` | 2249 (+0 −1) `3573b1306` | 2244 (+21 −0) `8621a14fa` | — | — | — |
| [2026-12-14 12:04](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49132818743) | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 2826 | — | — | — | 2350 `5.054` | — | — |
| [2026-12-14 09:00](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49229760166) | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 2826 | 2275 (+1 −0) `b88a32a61` | 2250 (+1 −0) | 2223 (+7 −2) `207f8d1f2` | — | — | — |
| [2026-12-14 01:18](https://github.com/kurochan001/kirimasim-uvm-tests/blob/722d75e758dc9a70b328c93043d358e4ec265239/docs/ghost-dual-handoff.md#december-14-full-sweep-with-uvm-202032) (local) | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 2826 | — | — | — | — | — | 2339 (+7 −1) |
| [2026-12-13 08:02](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49077712605) | [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd) | 2826 | 2270 `2772e55f5` | 2246 | 2218 (+7 −0) `22a8ad2f6` | — | — | — |
| [2026-12-12 10:01](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48952383796) | [`4babfa4`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/4babfa4e343e33d5d35cb3632587baf74fe38256) | 2826 | 2270 `331705983` | 2246 | 2211 `d79a26a4f` | — | — | — |
| [2026-12-12 00:28](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48892443600) | [`8b89d2c`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8b89d2c8e3bcd16bc772f0b623cd678f8f4713e7) | 2826 | 2270 `8d6274134` | 2246 | — | — | — | — |
| [2026-12-11 22:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48876882951) | [`14e47d7`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/14e47d79b432c8e836e29e750f1063698dfd4a3a) | 2826 | 2270 `c52e6bc4a` | 2246 | — | — | — | — |
| [2026-12-11 14:20](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253) | [`43d790d`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/43d790dfab6e1e6986fcd8f37f21ad3c036defbf) | 2826 | 2270 `da750929b` | 2246 `a5c63134f` | — | — | — | — |
| [2026-12-05 13:27](https://github.com/kurochan001/kirimasim-uvm-tests/blob/46da1e344c7ea394b001d0b6705bf8dfebef8f0d/docs/history.md#2026-12-05-lyra-over-every-input) (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | 2826 | — | — | — | — | 2359 `3bdf49ae8` | — |
| [2026-12-04 07:57](https://github.com/kurochan001/kirimasim-uvm-tests/blob/46da1e344c7ea394b001d0b6705bf8dfebef8f0d/docs/ghost-dual-handoff.md#december-4-full-library-mode-sweep) (local) | [`10bdfbb`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/10bdfbbe3ab98a34d7036bd93a5d24da64068dcd) | 2826 | — | — | — | — | — | 2333 `private build bab5ba40edd9` |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status, by stage and by clause, its most frequent reasons, and the tests whose result changed.
- `latest/<simulator>.json`: the status of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above; `charts/summary.svg` is also shown in the README of `main`.
