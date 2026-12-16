# Nightly results of kirimasim-uvm-tests

[English](README.md) / [日本語](README.ja.md)

The [Nightly workflow](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml) of [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) writes this branch. Each night it builds the latest kirimasim, the latest iverilog-uvm and the latest Xezim from source, runs every test on `main` with the pinned UVM 2020.3.2 library and DPI disabled, adds the results to `history.json` and draws the charts below. Local runs can also be imported and are marked `local`.

The pinned library has been UVM 2020.3.2 since the run of 2026-12-14; earlier runs used UVM 2020.3.1, and a row measured with another release names it.

Latest run: 2026-12-16 12:59 UTC, suite commit [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa), 2826 tests.

![Latest results of each simulator](charts/summary.svg?v=20261216T125944)

## Latest results per simulator

Each row uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results keep their own dates.

A green workflow does not mean every test matched, and a match is a check of the standard-derived expectation, not proof of conformance. Read [how to read a result](https://github.com/kurochan001/kirimasim-uvm-tests/blob/6be5a233eff8d24d9d62998be8615f474d9c81aa/docs/reading-guide.md#read-a-result) and [what each status means](https://github.com/kurochan001/kirimasim-uvm-tests/blob/6be5a233eff8d24d9d62998be8615f474d9c81aa/docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) before comparing totals. Runtime matches ran the design and printed the expected lines; rejections are tests of illegal designs that the compiler refused with the expected diagnostic. Unsupported counts the constructs the simulator reported as not supported, and the tests that need DPI, which the runners do not pass (in parentheses).

**Fail total** includes all three categories. Each row uses the suite's [cause record](https://github.com/kurochan001/kirimasim-uvm-tests/blob/6be5a233eff8d24d9d62998be8615f474d9c81aa/docs/known-differences.md#causes-of-the-known-differences) at the time of the run. Accellera UVM implementation (`library`) and spec interpretation (`interpretation`) count failing tests with those labels. Other failures include unclassified tests and may depend on the runner. These counts alone cannot establish a simulator bug. Legacy rows show the combined count where available. A dash means no separate count.

| Simulator | Build | Run (UTC) | Suite | Seeds | Match | Runtime / rejection | Fail total | Accellera UVM implementation | Spec interpretation | UVM + spec (legacy) | Other failures | Known differences | Unsupported (needs DPI) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.6.2 (commit dd31846ae547), built with GNU 13.3.0, [`dd31846ae`](https://github.com/kurochan001/kirimasim/commit/dd31846ae5478205726ec67747fafb3d396b7a4b) | 2026-12-16 10:24 | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | default | 2277 (80.6%) | 2178 / 99 | 379 | 314 | 65 | — | 0 | 0 | 170 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (284dde06), [`284dde06c`](https://github.com/dsellerbrock/iverilog-uvm/commit/284dde06c902d540049e35bc21b4ebd0a2d2d0db) | 2026-12-16 10:24 | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 1, 73 | 2249 (79.6%) | 2247 / 2 | 516 | 319 | 61 | — | 136 | 0 | 61 (61) |
| xezim | xezim version 0.11.7 (git 779fd16), [`779fd160c`](https://github.com/aionhw/xezim/commit/779fd160cc0eaf274872bfc22d5ddafd8c8d49bd) | 2026-12-16 10:24 | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 1, 73 | 2244 (79.4%) | 2224 / 20 | 521 | 311 | 57 | — | 153 | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-14 12:04 | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 1, 73 | 2350 (83.4%) | 2255 / 95 | 0 | 0 | 0 | — | 0 | 468 | 0 (0) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | default | 2359 (83.5%) | 2260 / 99 | 400 | — | — | 388 | 12 | 0 | 67 (61) |
| Ghost | private build 9907f8ca59de | 2026-12-16 12:59 (local) | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 1, 73 | 2432 (86.1%) | 2333 / 99 | 394 | 327 | 65 | — | 2 | 0 | 0 (0) |

iverilog-uvm is a separate fork of Icarus Verilog that adds UVM support. A test matches only when it matches on both seeds 1 and 73.

A test of Xezim matches only when it matches on both seeds 1 and 73.

Verilator 5.054 is the fixed release that the oracle tags name: a test is tagged when it matched with it, so its matches are a reference rather than an independent measurement. Its results are those of the latest full run of the weekly Regression over the two-state tests, at seeds 1 and 73; a spec-only test that differs is a known difference, and the eight four-state tests are not run.

The Nightly cannot run Lyra: it needs x86-64 Linux, and a run of every test took 4 hours 40 minutes with 16 tests at a time. Its results are those of a local run, marked local. Lyra has no option for the seed, so each test ran once with its default seed.

Ghost is an unreleased simulator that takes part under an alias; its executable cannot run on the Nightly's runners. Its results are those of a local run with the library pinned at the time of the run, marked local; a test matches only when it matches on both seeds 1 and 73.

![Tests that match their expected results](charts/overview.svg?v=20261216T125944)

![Share of the tests that match](charts/rate.svg?v=20261216T125944)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table of recent runs.

### Ghost

Newly match (93): `u05/test_field_op_rejects_combined_copy_compare_flags`, `u05/test_field_op_repeated_set_rejects_different_operation`, `u05/test_field_op_repeated_set_rejects_same_operation`, `u06/test_report_catcher_concrete_subclass_must_implement_catch`, `u06/test_report_catcher_error_helper_bypasses_both_catching_callbacks`, `u06/test_report_server_used_severity_set_replaces_caller_queue_without_order_assumptions`, `u07/test_database_concrete_subclass_must_implement_do_close_db`, `u07/test_database_concrete_subclass_must_implement_do_establish_link`, `u07/test_database_concrete_subclass_must_implement_do_open_db`, `u07/test_database_concrete_subclass_must_implement_do_open_stream`, `u07/test_link_concrete_subclass_must_implement_do_get_lhs`, `u07/test_link_concrete_subclass_must_implement_do_get_rhs`, `u07/test_link_concrete_subclass_must_implement_do_set_lhs`, `u07/test_link_concrete_subclass_must_implement_do_set_rhs`, `u09/test_function_phase_count_query_reports_error`, `u09/test_function_phase_rejects_raise_and_drop_objections`, `u09/test_run_phase_timeout_reports_fatal_at_the_locked_absolute_limit`, `u10/test_heartbeat_rejects_a_different_running_event_but_accepts_it_after_stop`, `u12/test_tlm2_blocking_target_socket_connect_reports_error_for_each_forbidden_call`, `u12/test_tlm2_nonblocking_target_socket_connect_reports_error_for_each_forbidden_call`, `u13/test_subscriber_concrete_subclass_must_implement_write`, `u14/test_sequence_response_queue_overflow_reports_error`, `u16/test_packer_unpack_object_rejects_nonnull_into_null`, `u16/test_packer_unpack_object_rejects_null_into_nonnull`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field_int`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field_real`, `u16/test_recorder_concrete_subclass_must_implement_do_record_generic`, `u16/test_recorder_concrete_subclass_must_implement_do_record_string`, `u16/test_recorder_concrete_subclass_must_implement_do_record_time`, `u18/test_block_update_writes_changed_local_and_nested_registers_and_skips_clean_values`, `u18/test_mam_policy_contradiction_then_repair_0_90`, `u18/test_mam_policy_contradiction_then_repair_1_90`, `u18/test_mam_reconfigure_expand_request_115`, `u18/test_mam_reconfigure_expand_reserve_115`, `u18/test_mam_reconfigure_shrink_request_115`, `u18/test_mam_reconfigure_shrink_reserve_115`, `u18/test_memory_manager_rejects_overlap_and_accepts_an_adjacent_region`, `u18/test_memory_manager_rejects_reservations_outside_its_address_range`, `u18/test_reg_hdl_whole_vs_split_direct_read_16_79`, `u18/test_reg_hdl_whole_vs_split_direct_read_40_79`, `u18/test_reg_hdl_whole_vs_split_peek_control_16_79`, `u18/test_reg_hdl_whole_vs_split_peek_control_40_79`, `u18/test_vreg_allocate_cannot_replace_a_static_implementation`, `u18/test_vreg_allocate_returns_null_when_its_policy_has_no_free_start`, `u18/test_vreg_dynamic_implementation_rejects_an_overlapping_destination`, `u18/test_vreg_static_implementation_cannot_be_released_dynamically`, `u19/test_hdl_deposit_sets_only_the_selected_variable_and_reports_missing_paths`, `u19/test_hdl_force_time_default_time_delegates_to_deposit_without_force_or_release`, `u19/test_hdl_force_time_explicit_zero_time_delegates_to_deposit_without_force_or_release`, `u19/test_hdl_read_returns_actual_wide_storage_without_modifying_either_variable`, `u19/test_reg_adapter_concrete_subclass_must_implement_bus2reg`, `u19/test_reg_adapter_concrete_subclass_must_implement_reg2bus`, `uC/test_resource_base_concrete_extension_must_implement_the_pure_type_handle_hook`, `uE/test_hdl_path_sequence_accepts_an_accessible_default_abstraction_without_advancing_time`, `uE/test_hdl_path_sequence_uses_an_explicit_abstraction_instead_of_the_invalid_default`, `uE/test_hdl_path_sequence_uses_the_block_default_abstraction_when_the_list_is_empty`, `uF/test_core_service_concrete_extension_must_implement_get_component_visitor`, `uF/test_core_service_concrete_extension_must_implement_get_default_comparer`, `uF/test_core_service_concrete_extension_must_implement_get_default_copier`, `uF/test_core_service_concrete_extension_must_implement_get_default_packer`, `uF/test_core_service_concrete_extension_must_implement_get_default_printer`, `uF/test_core_service_concrete_extension_must_implement_get_default_tr_database`, `uF/test_core_service_concrete_extension_must_implement_get_factory`, `uF/test_core_service_concrete_extension_must_implement_get_global_seed`, `uF/test_core_service_concrete_extension_must_implement_get_phase_max_ready_to_end`, `uF/test_core_service_concrete_extension_must_implement_get_report_server`, `uF/test_core_service_concrete_extension_must_implement_get_resource_pool`, `uF/test_core_service_concrete_extension_must_implement_get_resource_pool_default_precedence`, `uF/test_core_service_concrete_extension_must_implement_get_root`, `uF/test_core_service_concrete_extension_must_implement_get_uvm_seeding`, `uF/test_core_service_concrete_extension_must_implement_set_component_visitor`, `uF/test_core_service_concrete_extension_must_implement_set_default_comparer`, `uF/test_core_service_concrete_extension_must_implement_set_default_copier`, `uF/test_core_service_concrete_extension_must_implement_set_default_packer`, `uF/test_core_service_concrete_extension_must_implement_set_default_printer`, `uF/test_core_service_concrete_extension_must_implement_set_default_tr_database`, `uF/test_core_service_concrete_extension_must_implement_set_factory`, `uF/test_core_service_concrete_extension_must_implement_set_phase_max_ready_to_end`, `uF/test_core_service_concrete_extension_must_implement_set_report_server`, `uF/test_core_service_concrete_extension_must_implement_set_resource_pool`, `uF/test_core_service_concrete_extension_must_implement_set_resource_pool_default_precedence`, `uF/test_core_service_concrete_extension_must_implement_set_uvm_seeding`, `uF/test_enum_state_error_count_continuation_84`, `uF/test_root_extension_construction_requires_fatal_88`, `uF/test_root_extension_fatal_positive_time_control_88`, `uF/test_root_guard_build_before_start_control_88`, `uF/test_traversal_decl_adapter_missing_accept_requires_compile_rejection`, `uF/test_traversal_decl_proxy_missing_children_requires_compile_rejection`, `uF/test_visitor_concrete_subclass_must_implement_visit`, `uG/test_command_vpi_plusargs_exclude_dash_arguments_and_replace_caller_contents`, `uG/test_command_vpi_singleton_and_all_arguments_preserve_supplied_membership`, `uG/test_command_vpi_uvm_arguments_accept_mixed_case_keywords_and_both_prefixes`


## By kirimasim bring-up stage

Every test has the [bring-up stage](https://github.com/kurochan001/kirimasim-uvm-tests/blob/6be5a233eff8d24d9d62998be8615f474d9c81aa/docs/kirimasim-stages.md) of the parts of UVM it uses, from 0 (uvm_pkg only) to 6 (register layer). Cells show matching tests / recorded results.

![Matching tests by kirimasim bring-up stage](charts/stages.svg?v=20261216T125944)

## By clause and annex

Each test directory holds the tests of one clause or annex of IEEE 1800.2-2020: u05 for clause 5, uB for annex B. Cells show matching tests / recorded results.

![Matching tests by clause and annex](charts/chapters.svg?v=20261216T125944)

## Most frequent reasons

The reasons that two or more tests share in each simulator's latest result, most frequent first. Failures classified as implementation or interpretation differences are covered in the cause record and omitted here. `latest/<simulator>.json` has the status of every test, and the job log of the workflow run has every reason.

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
| `output differs` | 2 |

## Each simulator over time

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261216T125944)

![iverilog-uvm: results by status](charts/status-iverilog-uvm.svg?v=20261216T125944)

![xezim: results by status](charts/status-xezim.svg?v=20261216T125944)

![Verilator: results by status](charts/status-verilator.svg?v=20261216T125944)

![lyra (UVM 2020.3.1): results by status](charts/status-lyra.svg?v=20261216T125944)

![Ghost: results by status](charts/status-ghost.svg?v=20261216T125944)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The build is shown when it changed.

| Run (UTC) | Suite | Tests | kirimasim | iverilog-uvm | xezim | Verilator | lyra (UVM 2020.3.1) | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-16 12:59 (local) | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 2826 | — | — | — | — | — | 2432 (+93 −0) `private build 9907f8ca59de` |
| [2026-12-16 10:24](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49746903541) | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 2826 | 2277 `dd31846ae` | 2249 `284dde06c` | 2244 `779fd160c` | — | — | — |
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
