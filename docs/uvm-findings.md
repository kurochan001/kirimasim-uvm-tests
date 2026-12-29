# Problems found in the Accellera UVM reference implementation

[日本語](uvm-findings.ja.md) · [README](../README.md) · [Findings we have yet to file](#findings-we-have-yet-to-file) · [Open questions](#open-questions) · [Scope and reproduction](#scope-and-reproduction)

As of December 29, 2026, all three issues this project filed with Accellera are open. **Of the three, only the ordering change in #42 first appeared in our 2020.3.2 comparison. We reproduced #43 and #44 on 2020.3.1 as well.** The sections below connect our observations to IEEE 1800.2-2020. Follow the issues for the maintainers' assessment and any fixes.

## Three reports to Accellera

| Issue and impact | Expected | UVM 2020.3.1 | UVM 2020.3.2 |
| --- | --- | --- | --- |
| [#42 Shutdown diagnostics see stale data](https://github.com/accellera-official/uvm-core/issues/42) | Callback runs after component cleanup | Cleanup flag `1` | Cleanup flag `0` |
| [#43 Writing the high byte clears the low byte](https://github.com/accellera-official/uvm-core/issues/43) | Binary mask `10`, readback `0x435D` | `11`, `0x4300` | `11`, `0x4300` |
| [#44 Packer loses the end of a payload](https://github.com/accellera-official/uvm-core/issues/44) | Recover all 4,096 bytes via a byte array | Last 8 bytes differ | Last 8 bytes differ |

All four simulators gave the results above. We used Verilator 5.054, kirimasim 0.6.1 (`0ded42c6` with slang `ee345d42`), Xezim 0.11.7 (`e349bf4e` with its own `sv-parser`) and iverilog-uvm 13.0 devel (`3573b130`). The original report for #42 used Verilator and kirimasim. We subsequently ran the same minimal example on the other two simulators. For #43 and #44 we used seeds 1 and 73 on all four. We did not test commercial simulators because we lack licenses for them.

### #42 Shutdown order

The [hierarchy test](../tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv) checks the sequence in F.7.3.2. The state changes first, then `uvm_component::pre_abort()` runs from children to parents, then the registered `uvm_run_test_callback::pre_abort()` runs. In the [minimal example](https://github.com/accellera-official/uvm-core/issues/42), the component sets `component_done` and the callback reads it.

In 2020.3.2, `die()` in `uvm_test_runner.svh` dispatches the callback as it changes state to `UVM_CORE_PRE_ABORT`. It calls `top.m_do_pre_abort()` afterwards. Both hooks run once, but the callback sees the old value.

### #43 Successful write with unintended changes to RTL

The [16-bit RTL register test](../tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv) starts with `0xAB5D` and writes `0x43` to the high field. The field owns the upper byte lane, the adapter supports byte enables and `is_indv_accessible()` returns `1` (18.5.5.9 and 18.5.5.16).

`uvm_reg_map::do_bus_access()` enables the lower lane as it shifts the data by eight bits. Both operations return `UVM_IS_OK` and the high field's mirror reads `0x43`. **Checking the bus mask and reading back the entire RTL word**, including the unmodeled low byte, exposes the overwrite.

### #44 Packer capacity and the path used to recover data

The [byte-array reproducer](https://github.com/accellera-official/uvm-core/issues/44) passes the output of `get_packed_bytes()` to `set_packed_bytes()` on a fresh packer. Both releases recover 4,088 bytes correctly. One byte differs at 4,089 bytes and eight differ at 4,096. In the last case the packer reports 32,768 bits before unpacking and zero bits left afterwards.

| Simulator | Wrong bytes on direct unpack | Wrong bytes via byte array | Last 8 bytes recovered via byte array |
| --- | ---: | ---: | --- |
| Verilator | 0 | 8 | `40 80 00 00 40 00 00 00` |
| kirimasim | 8 | 8 | All `00` |
| Xezim | 8 | 8 | All `xx` |
| iverilog-uvm | 8 | 8 | All `00` |

The expected tail is `5D 5C 5F 5E 59 58 5B 5A`. The table applies to both releases. The existing [8-bit](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv) and [64-bit](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv) tests unpack directly from the same object. On Verilator, [a control without UVM](repro/2026-12-12/wide_vector_out_of_range_index.sv) showed that an out-of-range write changed the low bits. This could hide the overflow on direct unpack.

`uvm_packer::flush()` reserves the first 64 bits for the cursors. That leaves 32,704 of the default 32,768 bits for data. Recompiling the library and test with `UVM_PACKER_MAX_BYTES=4104` recovered all 4,096 bytes in every configuration tested. This workaround is specific to the tested payload. Whether the minimum in B.6.3 includes internal state depends on how one reads it alongside 16.5.3.2. The [cause records](../coverage/known_causes.json) classify the two direct tests as `interpretation`.

## Regression tests for the three reports

In the [December 29 Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595), kirimasim, iverilog-uvm and Xezim all recorded `fail` for the three tests covering shutdown order (#42), RTL writes (#43) and recovery via a byte array (#44). The [December 27 Verilator Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) recorded `known` for the same three tests. [How the runners label differences](faq.md#q5-what-do-pass-fail-known-and-unsupported-mean)

Run these tests with Verilator 5.054 and the pinned UVM 2020.3.2. All three produce `known` differences. The expected files retain the values derived from the cited clauses.

```sh
python3 tools/run_verilator.py --all --seed 1 \
  tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv \
  tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv \
  tests/uB/test_packer_byte_snapshot_preserves_payload_at_minimum_capacity.sv
```

We also ran both seeds (1 and 73) separately on Verilator, kirimasim, Xezim and iverilog-uvm. All four reproduced these observations on 2020.3.2.

- [#42](../tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv) — The child saves `A5` and the parent appends `5A`. The callback captures `0000` at entry even though the parent's final value is `A55A`. With 2020.3.1, kirimasim captured `A55A` in the callback too.
- [#43](../tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv) — On the rising edge when the DUT accepts the write, the bus mask is `11` and the full read returns `4300`. The expected values are `10` and `435D`. In a separate kirimasim run, we drove both enables while writing the original low byte `5D`. Readback matched and the bus check still caught the extra enable.
- [#44](../tests/uB/test_packer_byte_snapshot_preserves_payload_at_minimum_capacity.sv) — A fresh packer restores the byte array for each length from 4,087 through 4,096. The first two lengths match. Each longer transfer differs from byte 4,089 through the end, counting from one. Rebuilding with `UVM_PACKER_MAX_BYTES=4104` made all ten lengths match on all four simulators. The new test shares the `interpretation` classification of the two direct tests.

## Findings we have yet to file

This section covers findings for which this project has not filed a separate issue with Accellera. Other reporters or the working group may already be tracking them. We retested representative cases on kirimasim and Xezim with 2020.3.2. The [22-test results](repro/2026-12-16/library-checks.tsv) also cover controls and open questions.

### A combination of flags that stops raising an error in 2020.3.2

[`uvm_field_op::set(UVM_PACK | UVM_UNPACK)`](../tests/u05/test_field_op_rejects_combined_pack_unpack_flags.sv) checks the error required when multiple reserved operations are selected (5.7.2.2). The error count increases on 2020.3.1 and stays unchanged on 2020.3.2. We observed the change with both seeds on kirimasim, Xezim and iverilog-uvm. The [release comparison](history.md#2026-12-13-two-differences-of-uvm-202032-from-the-standard) also recorded it on Verilator.

The expression `flag_check & !$onehot(flag_check)` in `uvm_field_op.svh` applies a bitwise AND to a one-bit negation result, so only the low bit affects the decision. [`UVM_COPY | UVM_COMPARE`](../tests/u05/test_field_op_rejects_combined_copy_compare_flags.sv) includes that bit and still triggers the error. This check is independent of the storage limit in #44.

### Registers and memory

| Test and clause | Observed behavior and impact |
| --- | --- |
| [Freeing a region backing an active virtual register](../tests/u18/test_mam_cannot_release_active_virtual_register_region.sv) (18.9.1.1.5–6) | `uvm_mem_mam::release_region()` drops the reservation. The manager accepts a new reservation for the same range while the virtual register still holds it. A separate model checks release through the virtual register itself. |
| [GREEDY](../tests/u18/test_mam_greedy_fresh_high_history_89.sv), [THRIFTY](../tests/u18/test_mam_thrifty_reuses_released_space_after_reconfiguration.sv) and [NEARBY](../tests/u18/test_mam_nearby_uses_adjacent_space_after_reconfiguration.sv) (18.12.2.1–2) | The default allocation policy ignores release history and placement settings. GREEDY can reuse freed space while unused space remains. The outcome depends on the seed. This case concerns previously freed space, unlike the active reservation above. |
| [Predicting a multi-beat write](../tests/u19/test_reg_predictor_wide_write_preserves_per_beat_byte_enables.sv) (19.3.2.1) | The predictor applies the last beat's byte mask to the combined value. Sending the low beat first gives a mirror of `0x1122BB44` instead of `0xDD2233AA`. This probes mirror updates separately from the RTL write in #43. |
| [Big-endian read](../tests/u18/test_reg_frontdoor_big_endian_wide_read_preserves_returned_bus_words.sv) (17.2.2.4, 18.4.4.10) | Two transfers apparently succeed, but the returned value and mirror are both zero when the expected word is `0x3C3C3C3C`. |
| [Read with a custom bus order](../tests/u18/test_reg_order_policy_little_endian_read_uses_requested_bus_order.sv) (18.4.2.4, 18.2.5.5) | The addresses follow the requested order. Assembling the data in transfer order changes `0x12345678` to `0x78563412`. |
| [Backdoor encoding](../tests/u18/test_user_backdoor_encode_single_propagates_all_value_elements.sv) and [decoding](../tests/u18/test_user_backdoor_decode_single_propagates_all_value_elements.sv) (18.11.2.7–8) | The library never stores a callback's result. An encoder that turns `0x13` into `0x0C` still writes `0x13`, and `post_read()` sees data that has not been decoded. When several [encoders](../tests/u18/test_user_backdoor_encode_chain_propagates_all_value_elements.sv) or [decoders](../tests/u18/test_user_backdoor_decode_chain_propagates_all_value_elements.sv) are registered, each one starts from the original data, so the changes made by the previous one are lost. |
| [Field and register pre-write hooks](../tests/u18/test_field_write_callbacks_follow_the_containing_register_and_reverse_post_hook_order.sv) (18.4.8.1) | Field hooks run first. Call counts and status can agree while the order differs. |
| [FIFO register prediction](../tests/u18/test_register_fifo_predict_updates_the_abstract_queue_for_selected_write_and_read_kinds.sv) (18.8) | The library creates the value field in its own `build()` method. Without that call kirimasim reports a null access and Xezim misses the expected ordering. A [write test that calls `build()`](../tests/u18/test_pinned_fifo_build_control_auto_predicted_transfer.sv) separately encounters `Needs Update`. |

### Notifications, diagnostics and APIs

| Test and clause | Observed behavior and impact |
| --- | --- |
| [Resource pool virtual dispatch](../tests/uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle.sv) (C.2.4.4.7–8) | The base declarations of `lookup_regex` and `lookup_scope` omit `virtual`. Calls through a base handle bypass the derived implementation. [Suite issue #2](https://github.com/kurochan001/kirimasim-uvm-tests/issues/2) corrected the test. [Adding `virtual` to the base declarations](known-differences.md#virtual-methods-of-the-resource-pool) let both calls reach the derived methods. |
| [Two processes waiting for one change](../tests/uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write.sv) (C.2.3.4, C.2.5.4.2) | `wait_modified()` clears the shared flag as soon as one process resumes, so the other can keep waiting. Both resumed on kirimasim and Verilator. On Xezim and iverilog-uvm they did not. [Cause and control experiment](known-differences.md#two-processes-waiting-for-one-resource) |
| [Errors during end of elaboration](../tests/uF/test_root_guard_error_in_end_of_elaboration_88.sv) (F.7.3.6) | `uvm_root` checks the count when the phase starts. An error raised during the phase goes unnoticed and simulation starts. An [error raised during build](../tests/uF/test_root_guard_error_in_build_88.sv) instead stops the run too early. |
| [Removing an item from an empty queue](../tests/u11/test_queue_empty_pop_back_warns_returns_default_and_allows_refill.sv) (11.3.2.8–9) | `pop_back()` returns the default value without the expected UVM warning. |
| [Deleting an unregistered callback](../tests/uB/test_callback_macro_unregistered_delete_instance_82.sv) (B.4.1) | If the object has no callback queue, the library calls `size()` through a null handle before it reaches the required warning. IEEE 1800-2023 8.4 leaves the result of such a call indeterminate, so simulators can differ. Xezim continued and printed the warning. kirimasim and Verilator stopped at the null access. |
| [HDL path slices](../tests/u17/test_hdl_concat_standard_get_slices_returns_the_appended_most_to_least_order.sv) (17.2.3.3) | `uvm_hdl_path_concat` lacks `get_slices()`, so code using the standard API cannot compile. |
| [Extending the core service](../tests/uF/test_core_service_all_declared_methods_dispatch_through_the_abstract_base_view.sv) (F.4.1) | A class implementing the standard methods must also implement four additional pure virtual methods, `get_phase_hopper`, `get_test_runner`, `set_core_state` and `initialize`. |
| [Direct construction of a built-in sequence](../tests/uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction.sv) (E.8.1) | The declaration of `uvm_reg_mem_built_in_seq` omits `virtual`. Both simulators accept construction that the test expects them to reject. |
| [Minimum packer capacity macro](../tests/uB/test_size_version_packer_minimum_define_83.sv) (B.6.3) | Referencing the undefined `UVM_PACKER_MIN_BITS` stops the build. The data retention test in #44 runs without referencing this macro. |

## Open questions

- **Interpretation.** When [only the last beat of a read fails](../tests/u19/test_reg_predictor_wide_read_preserves_mirror_after_failed_beat.sv), both simulators changed the mirror from `0x11223344` to `0xCF77A53C`. The test expects the old value to survive. Clause 19.3.2.1 leaves the rule for combining beat statuses unclear, so the record uses `interpretation`.

## Published deviations and improvements since the previous release

- [`get_local_map(null)`](../tests/u18/test_register_local_map_null_uses_parent_default_even_with_one_registered_map.sv) can select a different map from the parent block's default. Accellera lists this case ([Mantis 7091](https://accellera.mantishub.io/view.php?id=7091)), multiple parent maps ([Mantis 4009](https://accellera.mantishub.io/view.php?id=4009)) and the search scope of `apply_config_settings` in `DEVIATIONS.md` in the 2020.3.2 distribution.
- A [severity override for one message ID](../tests/u06/test_report_handler_reset_clears_pair_severity_override.sv) survives `reset_report_handler()`. Clause 6.3.8.3 requires the reset to clear it. Another user reported this in [#15](https://github.com/accellera-official/uvm-core/issues/15). Accellera closed that issue in August 2024 and tracks the problem as [Mantis 8478](https://accellera.mantishub.io/view.php?id=8478). Version 2020.3.2 still keeps the override.
- The [move to 2020.3.2](history.md#2026-12-13-the-pinned-uvm-moves-to-202032) brought six tests into agreement with their expectations. They cover register name lookup before locking, descendant block lookup, callback deletion and the state visible to `pre_run_test`. Public issues [#21](https://github.com/accellera-official/uvm-core/issues/21) and [#26](https://github.com/accellera-official/uvm-core/issues/26) describe the block lookup and callback deletion problems. We exclude the six tests from current candidates.

## Scope and reproduction

At suite revision [`91962288`](https://github.com/kurochan001/kirimasim-uvm-tests/tree/91962288360244d44cee23b177bf49097ecba3d0), the [cause records](../coverage/known_causes.json) classify **330 inputs** as `library` (259 runtime, 69 build, one accepted illegal input and one static analysis) and **67 inputs** as `interpretation`. Several inputs can exercise the same underlying problem. The first group includes #42 and #43. The second includes all three tests for #44. The classifications have AI review only. [Known differences](known-differences.md#causes-of-the-known-differences) explains the evidence and classification rules.

The records describe the ordinary test run, which disables DPI with `UVM_NO_DPI`. On December 19, 2026, we ran four tests again with the library's command-line and regular-expression DPI code enabled, using Verilator 5.054 at seeds 1 and 73.

- **Three of the 330 inputs match with DPI enabled.** Two query command-line arguments ([no match and repeated queries](../tests/uG/test_command_arg_values_clear_on_no_match_and_repeat_without_appending.sv), [several matches](../tests/uG/test_command_arg_values_collect_matching_suffixes_without_stale_entries.sv)) and one checks [`+` in a name pattern](../tests/uF/test_is_match_plus_requires_at_least_one_character.sv). Without DPI the library returns no arguments and treats `+` as a literal character.
- One [resource lookup](../tests/uC/test_resource_pool_regex_alternation_filters_names_and_scopes_without_queue_order.sv) passes a regular expression without enclosing `/` characters. C.2.4.4.7 calls the argument a regular expression and does not mention them. The library applies the rule that F.3.3.1 gives for `uvm_is_match`, which treats a string without `/` as simplified notation. With DPI enabled, a copy of the test that adds the slashes matched. The clause allows either reading, so this test now counts as `interpretation`.

<details>
<summary>Breakdown of the 330 inputs attributed to the library, with an example from each area</summary>

| Test directory | Inputs | Examples of what the tests cover |
| --- | ---: | --- |
| [u01](../tests/u01) | 4 | [Field lookup before locking and component renaming](../tests/u01/test_case_sensitive_field_0_101.sv) |
| [u05](../tests/u05) | 22 | [Default time arguments, field operations and changing recording settings](../tests/u05/test_canonical_time_decrements_follow_declared_units_and_defaults.sv) |
| [u06](../tests/u06) | 6 | [Report retrieval and settings retained after handler reset](../tests/u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter.sv) |
| [u07](../tests/u07) | 2 | [Implicit database opening and stream warnings](../tests/u07/test_recording_database_ignores_stream_opens_until_connection_succeeds.sv) |
| [u08](../tests/u08) | 9 | [Parentless abstract component creation and factory lookup](../tests/u08/test_abstract_component_registry_without_override_reports_error_and_returns_null.sv) |
| [u09](../tests/u09) | 2 | [Built-in domain enumeration and phase lookup](../tests/u09/test_domain_listing_contains_required_builtin_domains_and_retains_new_named_instances.sv) |
| [u10](../tests/u10) | 7 | [Callback iterator exhaustion, event reset and waiting processes](../tests/u10/test_callback_static_next_exhausted_growth_local_103.sv) |
| [u11](../tests/u11) | 3 | [Empty queue warnings, including one static four-state check](../tests/u11/test_fourstate_queue_missing_entries_117.sv) |
| [u12](../tests/u12) | 7 | [Default interface selection and TLM FIFO peek notifications](../tests/u12/test_blocking_export_default_index_switches_the_selected_implementation_after_elaboration.sv) |
| [u13](../tests/u13) | 6 | [Component configuration and phase hooks](../tests/u13/test_component_config_application_matches_scope_and_passes_exact_resource.sv) |
| [u14](../tests/u14) | 29 | [Dispatch in finish_item, response queues and sequence libraries](../tests/u14/test_sequence_finish_item_invokes_sequence_completion_wait_override.sv) |
| [u15](../tests/u15) | 12 | [Default sequence diagnostics, locks and arbitration](../tests/u15/test_default_sequence_rejects_object_wrapper_with_required_error.sv) |
| [u16](../tests/u16) | 28 | [Shallow comparisons, copying, printing, recording and packer argument checks](../tests/u16/test_comparer_field_automation_distinguishes_nested_recursion_and_alias_conditions.sv) |
| [u17](../tests/u17) | 5 | [HDL path slice access](../tests/u17/test_hdl_concat_standard_add_slice_appends_after_replacement_and_preserves_peer.sv) |
| [u18](../tests/u18) | 106 | [HDL path inheritance, register and memory access, allocation and address translation](../tests/u18/test_block_has_hdl_path_uses_nearest_explicit_ancestor_kind_without_changing_explicit_queries.sv) |
| [u19](../tests/u19) | 19 | [Bus data assembly, prediction and adapter byte masks](../tests/u19/test_busop_access_memory_read_big_partial48.sv) |
| [uB](../tests/uB) | 20 | [Callback, field and recording macros and capacity definitions](../tests/uB/test_callback_macro_unregistered_delete_instance_82.sv) |
| [uC](../tests/uC) | 10 | [Configuration regex matching, precedence, waiting processes and virtual dispatch](../tests/uC/test_regex_config_db_scope_and_field_119.sv) |
| [uE](../tests/uE) | 6 | [Built-in sequence construction and block exclusions](../tests/uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction.sv) |
| [uF](../tests/uF) | 24 | [Phase iteration limits, reporting and shutdown](../tests/uF/test_core_phase_default_limit_bounds_real_ready_to_end_reentry.sv) |
| [uG](../tests/uG) | 3 | [Missing warning on changing the quit limit](../tests/uG/test_command_max_quit_count_rejects_a_later_user_setting.sv) and the two argument queries above |

</details>

Run these commands from the repository root to list the clauses, evidence and candidate causes for individual tests. The `interpretation` entries include open questions beyond #44.

```sh
python3 tools/fetch_uvm.py
python3 tools/known_causes.py check
python3 tools/known_causes.py candidates --lang en | grep -E '\[(library|interpretation)'
```

The [22 supplemental inputs](repro/2026-12-16/library-checks.tsv) use 2020.3.2, `UVM_NO_DPI` and seeds 1 and 73. Put both executables on `PATH` to repeat the comparison. A `fail` records a mismatch. Check the individual log for its cause. Each run matched two of the 22 inputs. Both simulators matched the COPY and COMPARE control. Xezim also matched the unregistered callback deletion test, and kirimasim matched the resource waiter test. Each runner returned status 1 because of the known differences.

```sh
cases=docs/repro/2026-12-16/library-checks.tsv
for seed in 1 73
do
  python3 tools/run_xezim.py --seed "$seed" -j 4 $(tail -n +2 "$cases" | cut -f1)
  python3 tools/run_kirimasim.py --seed "$seed" -j 4 $(tail -n +2 "$cases" | cut -f1)
done
```

The [2020.3.1 lock](../third_party/uvm-2020.3.1.lock) and the [2020.3.2 lock](../third_party/uvm.lock) identify separate releases. The commands above use the current pin. For comparisons across versions, use the minimal examples and instructions in #42–#44 with a separate build directory for each release.
