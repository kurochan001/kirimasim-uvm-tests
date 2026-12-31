# Nightly results of kirimasim-uvm-tests

[English](README.md) / [日本語](README.ja.md)

The [Nightly workflow](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml) of [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) writes this branch. Each night it builds the latest kirimasim, the latest iverilog-uvm and the latest Xezim from source, runs every test on `main` with the pinned UVM 2020.3.2 library and DPI disabled, adds the results to `history.json` and draws the charts below. Local runs can also be imported and are marked `local`.

The pinned library has been UVM 2020.3.2 since the run of 2026-12-14; earlier runs used UVM 2020.3.1, and a row measured with another release names it.

Latest run: 2026-12-31 23:48 UTC, suite commit [`cc07bf6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b), 2829 tests, [workflow run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53046942322).

![Latest results of each simulator](charts/summary.svg?v=20261231T234806)

## Latest results per simulator

Each row uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results keep their own dates.

A green workflow does not mean every test matched, and a match is a check of the standard-derived expectation, not proof of conformance. Read [how to read a result](https://github.com/kurochan001/kirimasim-uvm-tests/blob/cc07bf641d064b895ce38ce71a12e47d77465e2b/docs/reading-guide.md#read-a-result) and [what each status means](https://github.com/kurochan001/kirimasim-uvm-tests/blob/cc07bf641d064b895ce38ce71a12e47d77465e2b/docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) before comparing totals. Runtime matches ran the design and printed the expected lines; rejections are tests of illegal designs that the compiler refused with the expected diagnostic. Unsupported counts tests that use features the simulator reports as unsupported and tests skipped because the runner provides no DPI backend. The number in parentheses counts only those skipped tests.

**Fail total** includes all three categories. Each row uses the suite's [cause record](https://github.com/kurochan001/kirimasim-uvm-tests/blob/cc07bf641d064b895ce38ce71a12e47d77465e2b/docs/known-differences.md#causes-of-the-known-differences) at the time of the run. Accellera UVM implementation (`library`) and spec interpretation (`interpretation`) count failing tests with those labels. Other failures include unclassified tests and may depend on the runner. These counts alone cannot establish a simulator bug. Legacy rows show the combined count where available. A dash means no separate count.

| Simulator | Build | Run (UTC) | Suite | Seeds | Match | Runtime / rejection | Fail total | Accellera UVM implementation | Spec interpretation | Other failures | Known differences | Unsupported (needs DPI) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.7.5 (commit 60bc82113a60), built with GNU 13.3.0, [`60bc82113`](https://github.com/kurochan001/kirimasim/commit/60bc82113a605b32dc1a83643419ded4c89c52a6) | 2026-12-31 23:48 | [`cc07bf6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | default | 2376 (84.0%) | 2277 / 99 | 392 | 325 | 67 | 0 | 0 | 61 (61) |
| kirimasim + Kirima fix | kirimasim 0.7.5 (commit 60bc82113a60), built with GNU 13.3.0, [`60bc82113`](https://github.com/kurochan001/kirimasim/commit/60bc82113a605b32dc1a83643419ded4c89c52a6) | 2026-12-31 23:48 | [`cc07bf6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | default | 2712 (95.9%) | 2612 / 100 | 56 | — | — | 56 | 0 | 61 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (d199cc16), [`d199cc160`](https://github.com/dsellerbrock/iverilog-uvm/commit/d199cc160b88755c3e49dcd7c99f38ce29fe9cbd) | 2026-12-31 23:48 | [`cc07bf6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | 1, 73 | 2254 (79.7%) | 2252 / 2 | 514 | 318 | 63 | 133 | 0 | 61 (61) |
| iverilog-uvm + Kirima fix | Icarus Verilog version 13.0 (devel) (d199cc16), [`d199cc160`](https://github.com/dsellerbrock/iverilog-uvm/commit/d199cc160b88755c3e49dcd7c99f38ce29fe9cbd) | 2026-12-31 23:48 | [`cc07bf6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | 1, 73 | 0 (0.0%) | 0 / 0 | 2768 | — | — | 2768 | 0 | 61 (61) |
| xezim | xezim version 0.12.0 (git aeb82d3), [`aeb82d387`](https://github.com/aionhw/xezim/commit/aeb82d387db102c84e773d4bbd67c9bff5adea1a) | 2026-12-31 23:48 | [`cc07bf6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | 1, 73 | 2296 (81.2%) | 2276 / 20 | 472 | 310 | 59 | 103 | 0 | 61 (61) |
| xezim + Kirima fix | xezim version 0.12.0 (git aeb82d3), [`aeb82d387`](https://github.com/aionhw/xezim/commit/aeb82d387db102c84e773d4bbd67c9bff5adea1a) | 2026-12-31 23:48 | [`cc07bf6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | 1, 73 | 2589 (91.5%) | 2569 / 20 | 179 | — | — | 179 | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-31 16:17 | [`e5451ef`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e5451ef473791c5dfa7a38ee934cad70ab0dfea0) | 1, 73 | 2351 (83.3%) | 2256 / 95 | 0 | 0 | 0 | 0 | 470 | 0 (0) |
| Verilator + Kirima fix | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-31 16:17 | [`e5451ef`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e5451ef473791c5dfa7a38ee934cad70ab0dfea0) | 1, 73 | 2678 (94.9%) | 2582 / 96 | 0 | 0 | 0 | 0 | 143 | 0 (0) |
| lyra | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-31 03:05 (manual) | [`857cbde`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/857cbdec50f2084643b059c23b6097ab7274f50f) | default | 2367 (83.7%) | 2268 / 99 | 395 | 324 | 65 | 6 | 0 | 67 (61) |
| lyra + Kirima fix | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-31 03:05 (manual) | [`857cbde`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/857cbdec50f2084643b059c23b6097ab7274f50f) | default | 2702 (95.5%) | 2602 / 100 | 60 | — | — | 60 | 0 | 67 (61) |

Rows marked **+ Kirima fix** use [Kirima UVM v2020.3.2-1](https://github.com/kurochan001/kirima-uvm/releases/tag/v2020.3.2-1) with `KIRIMA_UVM_FIX_ALL`. Each pair shares the simulator build, seeds, inputs and expectations. Only the Accellera rows use the cause record. [Compare the libraries](#kirima-uvm-fix-vs-accellera-uvm).

iverilog-uvm is a separate fork of Icarus Verilog that adds UVM support. A test matches only when it matches on both seeds 1 and 73.

A test of Xezim matches only when it matches on both seeds 1 and 73.

Tests that matched Verilator 5.054 carry its oracle tag, so its matches serve as a baseline. The weekly Regression and manual full runs test two-state cases with seeds 1 and 73. The row shows the latest full run imported into the history. If Nightly imports no new result, the previous row keeps its original date and suite commit. A spec-only test that differs is a known difference. The eight four-state tests are excluded.

Lyra runs separately on x86-64 Linux. Each library uses the default seed once per test. The table distinguishes manual comparisons from earlier local measurements.

![Tests that match their expected results](charts/overview.svg?v=20261231T234806)

![Share of the tests that match](charts/rate.svg?v=20261231T234806)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table of recent runs.

No test changed its result since the previous run.

## Kirima UVM fix vs Accellera UVM

Each row uses the most recent run with both Accellera UVM 2020.3.2 and Kirima UVM v2020.3.2-1 (fix). A test matches on a release when its output matches the expectation, which comes from the standard and does not depend on the release. The last column shows how many failures classified as implementation or interpretation differences on the pinned release match with UVM v2020.3.2-1 (fix).

| Run (UTC) | Simulator | Tests | Match on both | Only on v2020.3.2-1 (fix) | Only on 2020.3.2 | On neither | Implementation or interpretation differences matching on v2020.3.2-1 (fix) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-31 23:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53046942322) | kirimasim | 2829 | 2376 | 336 | 0 | 117 | 336 / 392 |
| [2026-12-31 23:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53046942322) | iverilog-uvm | 2829 | 0 | 0 | 2254 | 575 | 0 / 381 |
| [2026-12-31 23:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53046942322) | xezim | 2829 | 2286 | 303 | 10 | 230 | 303 / 369 |
| [2026-12-31 16:17](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52739868815) | verilator | 2821 | 2351 | 327 | 0 | 143 | 0 / 0 |
| [2026-12-31 03:05](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52752825865) | lyra | 2829 | 2367 | 335 | 0 | 127 | 335 / 389 |

kirimasim, only on v2020.3.2-1 (fix) (336): `u01/test_case_sensitive_field_0_101`, `u01/test_case_sensitive_field_1_101`, `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_port_relationship_checks_default_off_and_explicit_zero_allow_remote_providers`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin` and 306 more

iverilog-uvm, only on 2020.3.2 (2254): `u01/test_boolean_return_lock_0_98`, `u01/test_boolean_return_lock_1_98`, `u01/test_boolean_return_memory_0_98`, `u01/test_boolean_return_memory_1_98`, `u01/test_boolean_return_register_0_98`, `u01/test_boolean_return_register_1_98`, `u01/test_boolean_return_virtual_0_98`, `u01/test_boolean_return_virtual_1_98`, `u01/test_case_sensitive_component_0_101`, `u01/test_case_sensitive_component_1_101`, `u01/test_case_sensitive_memory_0_101`, `u01/test_case_sensitive_memory_1_101`, `u01/test_case_sensitive_pool_0_101`, `u01/test_case_sensitive_pool_1_101`, `u01/test_case_sensitive_register_0_101`, `u01/test_case_sensitive_register_1_101`, `u01/test_inherited_api_callback_0_99`, `u01/test_inherited_api_callback_1_99`, `u01/test_inherited_api_item_0_99`, `u01/test_inherited_api_item_1_99`, `u01/test_inherited_api_memory_0_99`, `u01/test_inherited_api_memory_1_99`, `u01/test_inherited_api_register_0_99`, `u01/test_inherited_api_register_1_99`, `u01/test_inherited_api_transaction_0_99`, `u01/test_inherited_api_transaction_1_99`, `u01/test_random_stability_enum_1_97`, `u01/test_random_stability_object_0_97`, `u01/test_random_stability_object_1_97`, `u01/test_random_stability_split_0_97` and 2224 more

xezim, only on v2020.3.2-1 (fix) (303): `u01/test_case_sensitive_field_0_101`, `u01/test_case_sensitive_field_1_101`, `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin`, `u06/test_report_catcher_message_handle_mutations_are_live_in_tail_and_caller` and 273 more

xezim, only on 2020.3.2 (10): `u14/test_sequence_library_randc_field_preserves_cycles_for_subset`, `u19/test_predictor_resolves_each_bus_observation_after_locked_register_relocation`, `u19/test_reg_tlm_adapter_alternating_lanes_roundtrip_preserves_valid_operation_fields`, `u19/test_reg_tlm_adapter_base_view_dispatches_consistent_payload_conversion`, `u19/test_reg_tlm_adapter_bus2reg_preserves_enabled_data_pairs`, `u19/test_reg_tlm_adapter_frontdoor_reads_use_fresh_payloads_and_operation_context`, `u19/test_reg_tlm_adapter_nonuniform_full_word_roundtrip_preserves_valid_operation_fields`, `u19/test_reg_tlm_adapter_partial_final_byte_roundtrip_preserves_valid_operation_fields`, `u19/test_reg_tlm_adapter_reused_operation_preserve_conversion_contracts`, `u19/test_reg_tlm_adapter_write_response_updates_generic_operation_fields`

verilator, only on v2020.3.2-1 (fix) (327): `u01/test_case_sensitive_field_0_101`, `u01/test_case_sensitive_field_1_101`, `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_port_relationship_checks_default_off_and_explicit_zero_allow_remote_providers`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin` and 297 more

lyra, only on v2020.3.2-1 (fix) (335): `u01/test_case_sensitive_field_0_101`, `u01/test_case_sensitive_field_1_101`, `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_port_relationship_checks_default_off_and_explicit_zero_allow_remote_providers`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin` and 305 more


## By kirimasim bring-up stage

Every test has the [bring-up stage](https://github.com/kurochan001/kirimasim-uvm-tests/blob/cc07bf641d064b895ce38ce71a12e47d77465e2b/docs/kirimasim-stages.md) of the parts of UVM it uses, from 0 (uvm_pkg only) to 6 (register layer). Cells show matching tests / recorded results.

![Matching tests by kirimasim bring-up stage](charts/stages.svg?v=20261231T234806)

## By clause and annex

Each test directory holds the tests of one clause or annex of IEEE 1800.2-2020: u05 for clause 5, uB for annex B. Cells show matching tests / recorded results.

![Matching tests by clause and annex](charts/chapters.svg?v=20261231T234806)

## Most frequent reasons

The reasons that two or more tests share in each simulator's latest result, most frequent first. Failures classified as implementation or interpretation differences are covered in the cause record and omitted here. `latest/<simulator>.json` has the status of every test, and the job log of the workflow run has every reason.

### kirimasim + Kirima fix

| Differ: reason | Tests |
| --- | ---: |
| `output differs (exit 2): error: too many arguments provided to function-like macro` | 6 |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `output differs: line 1 is 'UT: heartbeat92 disabled_selected 0', expected 'UT: heartbeat92 disabled_selected 1'` | 2 |
| `output differs: line 2 is 'UT: helper_override 1 correct 0', expected 'UT: helper_override 1 correct 1'` | 2 |
| `output differs: line 3 is missing, expected 'UT: fifo_external after_observation 1 one_transfer 1'` | 2 |
| `output differs: line 4 is 'UT: vcb86 present 1 pre_order 0 post_order 1', expected 'UT: vcb86 present 1 pre_order 1 post_order 1'` | 2 |

### iverilog-uvm

| Differ: reason | Tests |
| --- | ---: |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `compilation failed: tests/uB/helpers94_event/event_fixture94.svh:40: error: Class packet94 has no property active.` | 2 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 6 is 'UT: round 1 released survivor 0 victims 1 waiters 0 peer 1', expected 'UT: round 1 released survivor 1 victims 1 waiters 0 peer 1'` | 2 |
| `the design was accepted, but it is illegal` | 2 |

### iverilog-uvm + Kirima fix

| Differ: reason | Tests |
| --- | ---: |
| `compilation failed: third_party/uvm/2020.3.2-kirima-1-fix/src/reg/uvm_vreg.svh:647: syntax error` | 2668 |

### xezim

| Differ: reason | Tests |
| --- | ---: |
| `the design was accepted, but it is illegal` | 5 |
| `output differs: line 1 is 'UT: paths79 cartesian 0', expected 'UT: paths79 cartesian 1'` | 2 |
| `output differs: line 2 is 'UT: responses alpha beta  reusable 1 empty 0', expected 'UT: responses alpha beta beta reusable 1 empty 1'` | 2 |
| `output differs: line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...` | 2 |

### xezim + Kirima fix

| Differ: reason | Tests |
| --- | ---: |
| `the design was accepted, but it is illegal` | 5 |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `output differs: line 1 is 'UT: paths79 cartesian 0', expected 'UT: paths79 cartesian 1'` | 4 |
| `elaboration failed: Simulation error: duplicate declaration of 'ADDRESS' in the same scope` | 3 |
| `exit code 1, expected 0` | 3 |
| `output differs: line 1 is 'UT: heartbeat92 disabled_selected 0', expected 'UT: heartbeat92 disabled_selected 1'` | 2 |
| `output differs: line 1 is 'UT: paths79 default_rtl 0 parent_kind 1 peer 1', expected 'UT: paths79 default_rtl 1 parent_kind 1 peer 1'` | 2 |
| `output differs: line 1 is 'UT: paths79 duplicate_snapshots 0 peer 1', expected 'UT: paths79 duplicate_snapshots 1 peer 1'` | 2 |
| `output differs: line 2 is 'UT: helper_override 1 correct 0', expected 'UT: helper_override 1 correct 1'` | 2 |
| `output differs: line 2 is 'UT: responses alpha beta  reusable 1 empty 0', expected 'UT: responses alpha beta beta reusable 1 empty 1'` | 2 |

### lyra

| Unsupported: reason | Tests |
| --- | ---: |
| `the '%u' conversion is not yet supported` | 4 |
| `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` | 2 |

| Differ: reason | Tests |
| --- | ---: |
| `compilation failed: tests/u16/helpers93_table/table_fixture93.svh:31:23: error: cannot mix strings and integers in a concatenation (use a cast if this is desire` | 2 |

### lyra + Kirima fix

| Unsupported: reason | Tests |
| --- | ---: |
| `the '%u' conversion is not yet supported` | 4 |
| `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` | 2 |

| Differ: reason | Tests |
| --- | ---: |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `compilation failed: tests/u16/helpers93_table/table_fixture93.svh:31:23: error: cannot mix strings and integers in a concatenation (use a cast if this is desire` | 2 |
| `output differs: line 1 is 'UT: heartbeat92 disabled_selected 0', expected 'UT: heartbeat92 disabled_selected 1'` | 2 |
| `output differs: line 2 is 'UT: helper_override 1 correct 0', expected 'UT: helper_override 1 correct 1'` | 2 |
| `output differs: line 3 is missing, expected 'UT: fifo_external after_observation 1 one_transfer 1'` | 2 |
| `output differs: line 4 is 'UT: vcb86 present 1 pre_order 0 post_order 1', expected 'UT: vcb86 present 1 pre_order 1 post_order 1'` | 2 |

## Each simulator over time

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261231T234806)

![kirimasim + Kirima fix: results by status](charts/status-kirimasim@2020.3.2-kirima-1-fix.svg?v=20261231T234806)

![iverilog-uvm: results by status](charts/status-iverilog-uvm.svg?v=20261231T234806)

![iverilog-uvm + Kirima fix: results by status](charts/status-iverilog-uvm@2020.3.2-kirima-1-fix.svg?v=20261231T234806)

![xezim: results by status](charts/status-xezim.svg?v=20261231T234806)

![xezim + Kirima fix: results by status](charts/status-xezim@2020.3.2-kirima-1-fix.svg?v=20261231T234806)

![Verilator: results by status](charts/status-verilator.svg?v=20261231T234806)

![Verilator + Kirima fix: results by status](charts/status-verilator@2020.3.2-kirima-1-fix.svg?v=20261231T234806)

![lyra: results by status](charts/status-lyra.svg?v=20261231T234806)

![lyra + Kirima fix: results by status](charts/status-lyra@2020.3.2-kirima-1-fix.svg?v=20261231T234806)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The build is shown when it changed.

| Run (UTC) | Suite | Tests | kirimasim | kirimasim + Kirima fix | iverilog-uvm | iverilog-uvm + Kirima fix | xezim | xezim + Kirima fix | Verilator | Verilator + Kirima fix | lyra | lyra + Kirima fix |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-31 23:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53046942322) | [`cc07bf6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | 2829 | 2376 `60bc82113` | 2712 `60bc82113` | 2254 | 0 | 2296 `aeb82d387` | 2589 `aeb82d387` | — | — | — | — |
| [2026-12-31 16:17](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52739868815) | [`e5451ef`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e5451ef473791c5dfa7a38ee934cad70ab0dfea0) | 2829 | — | — | — | — | — | — | 2351 | 2678 `5.054` | — | — |
| [2026-12-31 03:05](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52752825865) (manual) | [`857cbde`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/857cbdec50f2084643b059c23b6097ab7274f50f) | 2829 | — | — | — | — | — | — | — | — | 2367 (+10 −2) | 2702 `3bdf49ae8` |
| [2026-12-31 00:04](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52853362310) | [`a1cd91d`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/a1cd91d58c28a294c1d915afba10342993de9413) | 2829 | 2376 `6a1240968` | 2712 `6a1240968` | 2254 | 0 | 2296 (+5 −0) `d272f3605` | 2589 (+9 −0) `d272f3605` | — | — | — | — |
| [2026-12-30 12:40](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938) | [`2bcfdeb`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/2bcfdebf84a8f8a8ab89328f9851b5f6dfb84c6b) | 2829 | 2376 `9f103dfb2` | 2712 `9f103dfb2` | 2254 `d199cc160` | 0 `d199cc160` | 2291 `51ef87363` | 2580 `51ef87363` | — | — | — | — |
| [2026-12-30 10:41](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52723630335) | [`3f38e0b`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/3f38e0bcbb5792ffc1c276894abac33d7e8b8d02) | 2829 | 2376 `2bf1d5f6c` | 2712 `2bf1d5f6c` | — | — | — | — | — | — | — | — |
| [2026-12-30 03:30](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52627112277) | [`d0658e6`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/d0658e663c7a9997c33f264c0ce0c84c7df4a4b8) | 2829 | 2376 `b6266ce0e` | — | 2254 | — | 2291 `f0bf68e02` | — | — | — | — | — |
| [2026-12-29 02:16](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595) | [`d70d4cf`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/d70d4cfe68618c05d96972d7f46de205747e0682) | 2829 | 2376 (+1 −0) `4e16e4003` | — | 2254 (+1 −0) `998f5bd2a` | — | 2291 `8138069b4` | — | — | — | — | — |
| [2026-12-27 22:29](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52170924475) | [`d70d4cf`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/d70d4cfe68618c05d96972d7f46de205747e0682) | 2829 | 2375 (+2 −0) `632a8c0b9` | — | 2253 (+2 −0) | — | 2291 (+4 −0) `b05fda126` | — | — | — | — | — |
| [2026-12-27 13:52](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | — | — | — | — | — | — | 2351 | — | — | — |
| [2026-12-26 21:52](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52004247560) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2373 `3cc747303` | — | 2251 `64f97dd28` | — | 2287 (+14 −0) `f9909a849` | — | — | — | — | — |
| [2026-12-25 23:11](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51851694606) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2373 (+57 −0) `519e542a7` | — | 2251 `d9cfef742` | — | 2273 (+15 −0) `a8354f67b` | — | — | — | — | — |
| [2026-12-24 23:01](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51670913846) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | — | — | 2251 | — | 2258 (+3 −0) `b51bd3be7` | — | — | — | — | — |
| [2026-12-23 22:40](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51443725506) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 `1a0fe8abd` | — | 2251 `91979dc3d` | — | 2255 (+4 −5) `7509558ca` | — | — | — | — | — |
| [2026-12-22 22:40](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51177184369) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 `ab81fb458` | — | 2251 | — | 2256 (+23 −4) `81bced4c2` | — | — | — | — | — |
| [2026-12-22 00:47](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50923120389) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 `f830f1f46` | — | 2251 `5ac6c0717` | — | 2237 (+0 −8) `b82321cd0` | — | — | — | — | — |
| [2026-12-20 22:06](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50674933615) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 (+323 −0) `1e2a3d396` | — | 2251 | — | 2245 `5b13f0493` | — | — | — | — | — |
| [2026-12-20 11:44](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50535444208) | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 2829 | — | — | — | — | — | — | 2351 (+2 −1) | — | — | — |
| [2026-12-19 21:05](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50532782627) | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 2829 | 1993 (+2 −288) `18b858aad` | — | 2251 `069a43a4d` | — | 2245 `50678682c` | — | — | — | — | — |
| [2026-12-18 21:51](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50385446918) | [`faceee3`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/faceee3fbad9c7c352eefb7f5be4ff872934c396) | 2829 | 2279 `8fa0b9215` | — | 2251 `62db56b87` | — | 2245 (+0 −2) `58d6311f3` | — | — | — | — | — |
| [2026-12-17 22:13](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50154166168) | [`5ff2fa4`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/5ff2fa4d36bf9cef3b0718cf43512df27826a1f5) | 2829 | 2279 (+2 −0) `59af0d0bf` | — | 2251 (+2 −0) | — | 2247 (+3 −0) `6e22fbac6` | — | — | — | — | — |
| [2026-12-17 01:21](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49929483020) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 2826 | 2277 `00e538d1f` | — | 2249 `b69e63981` | — | 2244 `22973b49e` | — | — | — | — | — |
| [2026-12-16 10:24](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49746903541) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 2826 | 2277 `dd31846ae` | — | 2249 `284dde06c` | — | 2244 `779fd160c` | — | — | — | — | — |
| [2026-12-15 14:12](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49546171914) | [`c273b47`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c273b47a343df4da73cabe7c559d1aafb9a21bd1) | 2826 | 2277 (+3 −1) `0ded42c6a` | — | 2249 (+0 −1) `3573b1306` | — | 2244 (+21 −0) `8621a14fa` | — | — | — | — | — |
| [2026-12-14 12:04](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49132818743) | [`e68e039`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e68e039a4a84191bf6de0e63322f33d52fcf165b) | 2826 | — | — | — | — | — | — | 2350 `5.054` | — | — | — |
| [2026-12-14 09:00](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49229760166) | [`c273b47`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c273b47a343df4da73cabe7c559d1aafb9a21bd1) | 2826 | 2275 (+1 −0) `b88a32a61` | — | 2250 (+1 −0) | — | 2223 (+7 −2) `207f8d1f2` | — | — | — | — | — |
| [2026-12-13 08:02](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49077712605) | [`f36e809`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/f36e8093c2a0fea6399a54461ec7a6af761e9873) | 2826 | 2270 `2772e55f5` | — | 2246 | — | 2218 (+7 −0) `22a8ad2f6` | — | — | — | — | — |
| [2026-12-12 10:01](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48952383796) | [`ab13e12`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/ab13e1224b6e260735ca5f5c8461793b85ede85a) | 2826 | 2270 `331705983` | — | 2246 | — | 2211 `d79a26a4f` | — | — | — | — | — |
| [2026-12-12 00:28](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48892443600) | [`9472f45`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/9472f450c4bddac14cb8bcf24f2e627c90469178) | 2826 | 2270 `8d6274134` | — | 2246 | — | — | — | — | — | — | — |
| [2026-12-11 22:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48876882951) | [`88dbbd2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/88dbbd27f8ba21f3f9803faaa2cb9f3254fec9fb) | 2826 | 2270 `c52e6bc4a` | — | 2246 | — | — | — | — | — | — | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status, by stage and by clause, its most frequent reasons, and the tests whose result changed.
- `latest/<simulator>.json`: the status of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above; `charts/summary.svg` is also shown in the README of `main`.
