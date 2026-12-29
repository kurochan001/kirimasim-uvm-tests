# kirimasim bring-up stages

[日本語](kirimasim-stages.ja.md) · [README](../README.md) · [Results](results.md)

The bring-up stages order the parts of UVM that a simulator meets while it learns to run the library, so that the progress of kirimasim can be measured stage by stage. This page explains how each test gets its stage, the short set of representatives for each stage, the current kirimasim records by stage, and the SystemVerilog features that each stage needs, with tests of kirimasim-tests for each feature.

- [Why stages](#why-stages)
- [How a test gets its stage](#how-a-test-gets-its-stage)
- [Short sets](#short-sets)
- [Current kirimasim records by stage](#current-kirimasim-records-by-stage)
- [SystemVerilog features by stage](#systemverilog-features-by-stage)
- [Keeping the stages current](#keeping-the-stages-current)

## Why stages

The released kirimasim 0.4.0 reported the type `uvm_object_wrapper` as unsupported on 2,588 of the 2,824 inputs. Another 76 simulation tests failed to compile with the pinned library, and the runner skipped the 61 DPI inputs. No simulation reached its runtime checks in that measurement. The short sets let each development build be checked across the seven stages and point to the language tests that cover any remaining blockers. [Full-suite results](results.md#current-snapshot)

The stages are not the M1 to M4 milestones, which group tests by the functional subject that development covers ([milestone grouping](glossary.md#scope-and-coverage)). A stage changes no expectation and adds no metadata field: the record is a separate file, so no input fingerprint changes.

## How a test gets its stage

The record is [`coverage/kirimasim_stages.json`](../coverage/kirimasim_stages.json), and [`tools/kirimasim_stages.py`](../tools/kirimasim_stages.py) checks it; Check runs the check on every push.

Each of the stages 2 to 6 lists markers, regular expressions that find a use of its part of UVM. The tool searches the test and every file that it collects under `tests/` (`:files:` and the files they include), with comments and string literals removed. The stage of a test is the highest stage whose marker matches, or stage 1 when none does. A test with markers of two stages, such as a driver that also writes to an analysis port, takes the higher one, because the simulator needs both parts.

| Stage | Part of UVM | Markers (examples) | Tests | Recorded with Verilator 5.054 | Short set |
| --- | --- | --- | --- | --- | --- |
| 0 | uvm_pkg only | None; set by an override | 1 | 1 | 1 |
| 1 | minimal run_test | None; the default stage | 1038 | 878 | 5 |
| 2 | factory | `::type_id`, `uvm_factory`, `uvm_object_wrapper`, overrides, `create_*_by_name`, `get_type()` | 103 | 94 | 5 |
| 3 | config_db | `uvm_config_db`, `uvm_resource*`, `apply_config_settings` | 114 | 93 | 5 |
| 4 | sequence | `uvm_sequence`, `uvm_sequencer`, `uvm_driver`, `start_item`, the sequence macros such as `` `uvm_do `` | 340 | 277 | 5 |
| 5 | TLM | ports, exports and imps, `uvm_analysis_*`, `uvm_tlm_*`, `` `uvm_*_imp_decl ``, `uvm_subscriber` | 252 | 226 | 5 |
| 6 | register layer | `uvm_reg*`, `uvm_mem*`, `uvm_vreg*`, `uvm_hdl_*`, the register-layer enumerations | 981 | 778 | 5 |
| Total | | | 2829 | 2347 | 31 |

A few lookalikes are left out on purpose: a sequence item alone (`uvm_sequence_item`) does not place a test at stage 4, typedefs such as `uvm_reg_data_t` do not place it at stage 6, and `` `uvm_do_callbacks `` is a callback macro, not a sequence macro. The unit tests of the tool check these cases on short snippets.

An override sets the stage of a test that the markers cannot place, with a reason in English and Japanese. Stage 0 is reached only this way: [test_uvm_pkg_import_only_reaches_package_items](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv) imports uvm_pkg and names one enumeration value, through the import and through the package name, without creating a UVM object or calling run_test. Its expectation follows from 1.4.5 and F.2.2.4, and it matches with Verilator 5.054 at seeds 1 and 73.

Every stage compiles the whole of uvm_pkg. A construct that the simulator cannot compile anywhere in the library can stop every stage, as it did in the released 0.4.0 measurement. A stage names what the test elaborates and runs beyond the package itself, including the parameterized classes and library code it uses.

## Short sets

Each stage lists up to ten representatives; the current sets hold five tests for each of the stages 1 to 6 and the one stage-0 test. A representative is a simulation test recorded with `verilator@5.054`, so its expectation matches at seeds 1 and 73 with the pinned library, and it needs no DPI or back-end condition and no run-time argument. Within a stage, the sets prefer small tests of the stage's main subject.

| Stage | Tests |
| --- | --- |
| 0 | [u01/test_uvm_pkg_import_only_reaches_package_items](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv) |
| 1 | [u13/test_test_argument_selection_creates_the_registered_test_under_the_implicit_root](../tests/u13/test_test_argument_selection_creates_the_registered_test_under_the_implicit_root.sv)<br>[u09/test_common_phases_before_run_stay_at_zero_and_run_end_shares_the_final_time](../tests/u09/test_common_phases_before_run_stay_at_zero_and_run_end_shares_the_final_time.sv)<br>[u13/test_component_run_phase_return_does_not_end_an_objection_held_phase](../tests/u13/test_component_run_phase_return_does_not_end_an_objection_held_phase.sv)<br>[u06/test_report_server_counts_severity_and_id](../tests/u06/test_report_server_counts_severity_and_id.sv)<br>[u05/test_object_rename_updates_identity](../tests/u05/test_object_rename_updates_identity.sv) |
| 2 | [u08/test_factory_type_override_replaces_previous](../tests/u08/test_factory_type_override_replaces_previous.sv)<br>[u08/test_factory_instance_override_is_scoped](../tests/u08/test_factory_instance_override_is_scoped.sv)<br>[u08/test_factory_type_alias_creates_original_type](../tests/u08/test_factory_type_alias_creates_original_type.sv)<br>[u08/test_object_registry_create_uses_parent_context](../tests/u08/test_object_registry_create_uses_parent_context.sv)<br>[u05/test_object_wrapper_follows_dynamic_type](../tests/u05/test_object_wrapper_follows_dynamic_type.sv) |
| 3 | [uC/test_config_db_exists_checks_scope_and_field](../tests/uC/test_config_db_exists_checks_scope_and_field.sv)<br>[uC/test_config_db_omitted_type_matches_int_without_merging_string_settings](../tests/uC/test_config_db_omitted_type_matches_int_without_merging_string_settings.sv)<br>[uC/test_resource_pool_scope_collection_includes_an_unnamed_visible_resource](../tests/uC/test_resource_pool_scope_collection_includes_an_unnamed_visible_resource.sv)<br>[u13/test_component_default_automatic_config_calls_application_during_build](../tests/u13/test_component_default_automatic_config_calls_application_during_build.sv)<br>[uC/test_configuration_and_resources_remain_accessible_at_selected_positive_times](../tests/uC/test_configuration_and_resources_remain_accessible_at_selected_positive_times.sv) |
| 4 | [u14/test_sequence_start_orders_default_hooks](../tests/u14/test_sequence_start_orders_default_hooks.sv)<br>[u15/test_sequencer_execute_item_waits_for_driver_acknowledgement](../tests/u15/test_sequencer_execute_item_waits_for_driver_acknowledgement.sv)<br>[u14/test_sequence_lock_blocks_other_sequence_until_unlock](../tests/u14/test_sequence_lock_blocks_other_sequence_until_unlock.sv)<br>[u15/test_sequencer_try_next_item_returns_null_when_no_sequence_is_ready](../tests/u15/test_sequencer_try_next_item_returns_null_when_no_sequence_is_ready.sv)<br>[uB/test_sequence_macro_do_creates_randomizes_and_sends_item](../tests/uB/test_sequence_macro_do_creates_randomizes_and_sends_item.sv) |
| 5 | [u12/test_blocking_put_port_forwards_values_to_fifo](../tests/u12/test_blocking_put_port_forwards_values_to_fifo.sv)<br>[u12/test_tlm_fifo_blocking_get_waits_until_put](../tests/u12/test_tlm_fifo_blocking_get_waits_until_put.sv)<br>[u12/test_tlm_analysis_fifo_write_preserves_arrival_order](../tests/u12/test_tlm_analysis_fifo_write_preserves_arrival_order.sv)<br>[u12/test_tlm2_blocking_socket_forwards_payload_delay_and_read_result](../tests/u12/test_tlm2_blocking_socket_forwards_payload_delay_and_read_result.sv)<br>[uB/test_tlm_analysis_imp_decl_preserves_object_handles_and_selected_input](../tests/uB/test_tlm_analysis_imp_decl_preserves_object_handles_and_selected_input.sv) |
| 6 | [u18/test_reg_field_set_changes_desired_without_predicting_mirror](../tests/u18/test_reg_field_set_changes_desired_without_predicting_mirror.sv)<br>[u18/test_reg_field_hard_reset_restores_desired_and_mirror](../tests/u18/test_reg_field_hard_reset_restores_desired_and_mirror.sv)<br>[u18/test_reg_frontdoor_write_with_auto_predict_updates_bus_storage_and_mirror](../tests/u18/test_reg_frontdoor_write_with_auto_predict_updates_bus_storage_and_mirror.sv)<br>[u18/test_reg_frontdoor_read_with_auto_predict_returns_bus_data_and_updates_mirror](../tests/u18/test_reg_frontdoor_read_with_auto_predict_returns_bus_data_and_updates_mirror.sv)<br>[uE/test_hw_reset_sequence_detects_an_incorrect_storage_reset_value](../tests/uE/test_hw_reset_sequence_detects_an_incorrect_storage_reset_value.sv) |

The short sets print as test paths that [the kirimasim runner](testing.md#running-the-suite) accepts. Running the stages up to 1 and summarizing the result by stage looks like this:

```sh
python3 tools/kirimasim_stages.py short --upto 1
python3 tools/run_kirimasim.py --json out/kirimasim-stages.json $(python3 tools/kirimasim_stages.py short --upto 1)
python3 tools/kirimasim_stages.py summary --results out/kirimasim-stages.json
```

Measuring kirimasim requires a locally available kirimasim executable.

The stage summary shows how many passing fixtures matched at runtime and how many matched an expected compiler rejection. The JSON summary includes these counts in each stage's `pass_kinds`.

## Current kirimasim records by stage

### December 29, 2026 Nightly with kirimasim 0.7.5

[This run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595) used kirimasim `4e16e400`, suite `d70d4cfe` and Accellera UVM 2020.3.2 with the default seed, DPI disabled and a 900-second limit per test. The table groups the [individual results](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/latest/kirimasim.json) by [stage](../coverage/kirimasim_stages.json). Matches include both runtime matches and expected compiler rejections.

| Stage and feature | Tests | Matches | Runtime matches | Expected rejections | Failures | Unsupported |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 · `uvm_pkg` | 1 | 1 | 1 | 0 | 0 | 0 |
| 1 · `run_test` | 1,038 | 895 | 847 | 48 | 125 | 18 |
| 2 · factory | 103 | 94 | 91 | 3 | 8 | 1 |
| 3 · `config_db` | 114 | 96 | 65 | 31 | 15 | 3 |
| 4 · sequence | 340 | 278 | 274 | 4 | 61 | 1 |
| 5 · TLM | 252 | 232 | 229 | 3 | 20 | 0 |
| 6 · Register layer | 981 | 780 | 770 | 10 | 163 | 38 |
| Total | 2,829 | 2,376 | 2,277 | 99 | 392 | 61 |

On the same suite revision, only the [register width check](../tests/u17/test_register_global_configured_widths_match_public_type_declarations.sv) changed since the [previous run](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/latest/previous/kirimasim.json). It went from unsupported to a match. All 61 remaining unsupported tests were skipped because they require DPI. [Latest results by stage](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#by-kirimasim-bring-up-stage)

### December 4 development short sets

The kirimasim project measured Release build `82056b45` against this suite at `1b003efc` with pinned UVM 2020.3.1 and DPI disabled. All 31 representative tests matched at both seeds (1 and 73) with both tier settings (`vm` and `native`), for 124/124 runs. [Published short-set record](https://github.com/kurochan001/kirimasim/blob/26236f8bbf9692f1ac38ea1dd5207247dfb69624/docs/measurements/2026-12-04/p5-uvm-short-sets.json)

A local retest on `d9d77154` also matched all 124 expected outputs. It includes 32 source runs and 92 runs from verified SIR. The four stage-0 trials matched between source execution and SIR replay. The record includes the two Release binaries' hashes and identifies the binary for each trial. Local retest (`out/kirimasim-uvm-20261204/pinned/sir-replay/results.json`)

The follow-up build `f4010fe9` passed all 124 trials from source on suite revision `cf7a6fbb`. Every trial's input fingerprint, exit code and observation lines matched the corresponding `d9d77154` result. Source trials (local, `out/kirimasim-targeted-f4010fe9/short-sets/result.json`) · Trial comparison (local, `out/kirimasim-targeted-f4010fe9/short-sets/comparison.json`)

The 0.4.1 development build `10d5be86` passed all 124 source trials on suite revision `c1cfb798`. The input fingerprints, verdicts, exit codes and observation lines all matched `f4010fe9` at the corresponding seed and tier. [kirimasim revision](https://github.com/kurochan001/kirimasim/commit/10d5be86) · Short-set comparison (local, `out/kirimasim-targeted-10d5be86/short-sets/comparison-f4010fe9.json`)

The public main revision `56bf484f` also passed all 124 source trials on suite revision `37c5306e`. The input fingerprints, verdicts, exit codes and observation lines all matched `10d5be86` at the corresponding seed and tier. The executable was rebuilt in Release mode from an unmodified worktree, with every dependency checked against the version that kirimasim pins. [kirimasim revision](https://github.com/kurochan001/kirimasim/commit/56bf484f) · Build provenance (local, `out/kirimasim-main-56bf484f/binary.json`) · Short-set comparison (local, `out/kirimasim-targeted-56bf484f/short-sets/comparison-10d5be86.json`)

### December 4 source runs

The saved local executable reporting `d9d77154` ran suite revision `f074787f` with pinned UVM and DPI disabled. Its hash matches the executable built in a worktree with in-progress `randc` changes. The first 100 completed source runs covered all seven stages and yielded 79 runtime matches, one expected compiler rejection, and 20 failures. Fourteen failures matched Ghost's observations and exit code, and six were compile differences involving pinned UVM declarations. Build provenance (local, `out/kirimasim-randc-replay/provenance.json`) · 100-case checkpoint (local, `out/kirimasim-uvm-main-d9d77154/checkpoint-100.json`)

The first 250 completed inputs yielded 194 runtime matches, four expected compiler rejections, 45 failures, and seven unsupported cases. The failures are 43 known pinned UVM differences and two interpretation cases. Five unsupported cases use virtual-interface class properties, and two require DPI. Four factory inventory tests passed a replay on the same build and inputs after the runner began checking stdout followed by stderr. 250-case comparison (local, `out/kirimasim-uvm-main-d9d77154/comparison-250.json`) · Factory replays (local, `out/kirimasim-uvm-main-d9d77154/factory-streams-after.json`)

The first 500 completed inputs yielded 389 runtime matches, ten expected compiler rejections, 78 failures, and 23 unsupported cases. These counts include the four factory replays. Seventy-one failures involve the pinned library and seven involve interpretation of the standard. Fifteen unsupported cases use associative-array assignment patterns or custom defaults, six use virtual-interface class properties, and two require DPI. 500-case comparison (local, `out/kirimasim-uvm-main-d9d77154/comparison-500.json`)

The first 1,000 completed inputs yielded 735 runtime matches, 52 expected compiler rejections, 136 failures and 77 unsupported cases. The runtime matches include the four verified factory replays. The failures comprise 119 pinned-library differences and 17 interpretation cases. The first unsupported diagnostic involved associative-array patterns or defaults in 30 cases, `pre_randomize` calls in 28, dynamic-container expressions in nine, and virtual-interface class properties in six. Four inputs require DPI. 1,000-case comparison (local, `out/kirimasim-uvm-main-d9d77154/comparison-1000.json`)

![The same 1,000 inputs compared across development and release kirimasim builds, Ghost, and Verilator, with development results by bring-up stage.](images/kirimasim-source-checkpoint.svg)

All 2,824 inputs completed on December 4. Four of the 389 failures in the full record are the factory checks that passed when rerun on the same executable and inputs after the runner fix. With those replays, the run has 2,156 runtime matches, 99 expected compiler rejections, 385 failures and 184 unsupported results. There were no timeouts or abnormal exits. When the run resumed with a different worker count and again at completion, the executable, runner, pinned UVM and input fingerprints matched the starting conditions. Full record (local, `out/kirimasim-uvm-main-d9d77154/result.json`) · Stage summary (local, `out/kirimasim-uvm-main-d9d77154/summary.json`)

On the same development executable and library, two fixtures added after the frozen snapshot also ran from source. Three-word register prediction matched, and the RTL byte-mask fixture reached the unsupported virtual-interface class property. Two additional inputs (local, `out/kirimasim-uvm-main-d9d77154/two-new-inputs.json`)

The 15 sequence-library inputs all report the associative-array default first. Each compiler log also reports three unsupported constructs in `uvm_sequence_library`. They are a 16-bit `randc` member, a set bound calculated from `sequences.size()`, and `randomize(select_rand)` on one member. [Pinned declarations and constraint](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_library.svh#L191-L233) · [Random selection](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_library.svh#L718-L727)

#### Implicit randomization hooks and array arguments

Two standalone examples reproduce compiler diagnostics on both `d9d77154` and `90d23767`. Calling the implicit parent `pre_randomize()` through `super` reaches the class built-in diagnostic. Declaring empty parent hooks explicitly allows the child to run each callback once. Passing a fixed-size array of class handles to a dynamic-array input reaches the container diagnostic. Allocating the actual as a dynamic array preserves all three handles and passes. Ghost and Verilator 5.054 matched both original examples and their controls at seeds 1 and 73. [Implicit hooks](repro/2026-12-04/implicit_super_hooks.sv) · [Array argument](repro/2026-12-04/fixed_handle_array_argument.sv) · Trial results (local, `out/kirimasim-compile-controls/standalone-verified.json`)

Two UVM controls also matched their original expectations on `90d23767`. The allocation policy calls explicit parent hooks. The indirect-register fixture uses dynamic arrays for its two lists of target registers. [Allocation policy](../tests/u18/test_mam_policy_default_repeated_0_90.sv) · [Indirect register](../tests/u18/test_indirect_register_base_view_routes_selected_real_writes_and_reads.sv) · UVM control results (local, `out/kirimasim-compile-controls/uvm-controls.json`)

#### Completed factory and configuration stages

The source run completed all 102 factory inputs and all 114 configuration inputs in the frozen snapshot. Factory had 90 runtime matches, three expected compiler rejections, eight failures and one unsupported result. Configuration had 64 runtime matches, 31 expected compiler rejections, 15 failures and four unsupported results. On the same 216 inputs, release 0.4.0 had zero runtime matches and 34 expected rejections. Complete stage records and matched input fingerprints (local, `out/kirimasim-uvm-main-d9d77154/completed-stages-2-and-3.json`)

#### Map unregistration and associative-array traversal

Two register-block tests stopped on a null handle inside `unregister()`. The pinned library deletes entries from the associative array that `foreach` is traversing. In a standalone reproduction, kirimasim visited a missing key after deletion. Ghost and Verilator 5.054 visited the three original keys, and all three simulators visited the same keys when deletion followed traversal. The reproduction covers the array mutation discussed in IEEE 1800-2023 12.7.3. [Standalone reproduction](repro/2026-12-04/unregister_foreach_delete.sv) · [IEEE 1800-2023](https://ieeexplore.ieee.org/document/10458102)

Both fixtures matched on kirimasim when the isolated library copy collected keys first and deleted them afterward. The original library-mode fixtures also passed on the later Ghost build at seeds 1 and 73. [Register and memory fixture](../tests/u18/test_block_unregister_removes_one_maps_registers_and_memories_and_preserves_another_map.sv) · [Virtual register fixture](../tests/u18/test_block_unregister_removes_virtual_registers_backed_by_the_selected_maps_memory.sv) · Measured controls (local, `out/registration-foreach-delete/summary.json`)

The map-unregistration fixture reached the same null-handle access on `f4010fe9`. The same isolated copy passed the original observations for the removed map and its retained peer. [Map fixture](../tests/u18/test_map_unregister_disassociates_registers_memories_and_submaps_without_touching_a_peer.sv) · Map control (local, `out/registration-foreach-delete/map-f401.json`)

#### GREEDY allocation

The GREEDY low-history memory-allocation case ran at the same 28 seeds previously sampled in Verilator and Ghost. The placement preference differed at 13 seeds on `d9d77154`, with the independent allocation checks matching on all 224 requests. [Seed sweep](history.md#2026-11-28-greedy-allocation-history)

#### Packer payload capacity

On `f4010fe9`, both minimum-capacity fixtures matched Ghost's reports. The packer reported all requested bits as stored and consumed. Data recovered near the end differed. The pinned implementation uses a 32,768-bit vector and starts both iterators at bit 64, leaving room for 4,088 payload bytes. In the boundary control, byte 4,089 was the first mismatch. Compiling with `UVM_PACKER_MAX_BYTES=4104` gave both original fixtures enough space and restored their expected data. [Storage declaration](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_packer.svh#L52) · [Iterator initialization](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_packer.svh#L417-L428) · Four controls (local, `out/packer-capacity-f401/summary.json`)

#### Follow-up on kirimasim main

Build `90d23767` matched the results and diagnostics on six inputs from the source run. The package import and object comparison hook passed. Both map-unregistration cases reproduced the null handle. The sequence-library and RTL analysis FIFO cases retained their respective associative-array default and virtual-interface diagnostics. [kirimasim revision](https://github.com/kurochan001/kirimasim/commit/90d23767) · Matched input fingerprints and results (local, `out/kirimasim-targeted-90d23767/comparison.json`)

Build `f4010fe9` and `d9d77154` both passed four matched inputs at seed 1. The inputs cover package import, sequence item randomization through the macro and explicit rerandomization paths, and the allocation policy's `post_randomize()` callback. [kirimasim revision](https://github.com/kurochan001/kirimasim/commit/f4010fe9) · Four-input comparison (local, `out/kirimasim-targeted-f4010fe9/four-representatives.json`)

The first 500 inputs completed on `f4010fe9` had 390 runtime matches, ten expected compiler rejections, 78 failures and 22 unsupported results. Their input fingerprints and verdicts match the corresponding `d9d77154` results. Matched 500-input checkpoint (local, `out/kirimasim-targeted-f4010fe9/comparison-d9d77154-500.json`)

At 1,000 completed inputs, there were 736 runtime matches, 52 expected compiler rejections, 135 failures and 77 unsupported results. All 1,000 input fingerprints, verdicts and available observation lines matched the corresponding `d9d77154` records. Matched 1,000-input checkpoint (local, `out/kirimasim-targeted-f4010fe9/comparison-d9d77154-1000.json`)

An additional matched input exposed the difference between the builds. The saved local executable passed the UVM test that sends one item eight times, cycling its two-bit `randc` field through every value twice. `90d23767` and `f4010fe9` reported `randc` as unsupported. A standalone two-cycle example reproduced the difference at seeds 0, 1 and 73. It also passed on the separate build with newer `randc` work, while the `10d5be86` main executable still reported the unsupported construct. The Ghost library-mode UVM test passed at seeds 1 and 73. [UVM fixture](../tests/uB/test_rand_send_randc_item_cycles_118.sv) · [Standalone example](repro/2026-12-04/randc_two_cycles.sv) · Trial records (local, `out/kirimasim-randc-replay/standalone-verified.json`)

After both full runs completed, all 2,824 inputs with matching fingerprints were compared. The `randc` fixture was the only input whose verdict or saved observation lines differed. Full comparison (local, `out/kirimasim-targeted-f4010fe9/comparison-d9d77154.json`)

### kirimasim f4010fe9 full source run

The December 4 run completed all 2,826 fixtures at suite revision `cf7a6fbb`. It used pinned UVM 2020.3.1, DPI disabled, the default seed and 900 seconds per input. The 186 unsupported results include 61 fixtures that require DPI. Full result (local, `out/kirimasim-targeted-f4010fe9/result.json`)

| Stage | Inputs | Runtime match | Expected compiler rejection | Fail | Unsupported |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 1,036 | 822 | 48 | 125 | 41 |
| 2 | 102 | 90 | 3 | 8 | 1 |
| 3 | 114 | 64 | 31 | 15 | 4 |
| 4 | 340 | 224 | 4 | 50 | 62 |
| 5 | 252 | 226 | 3 | 20 | 3 |
| 6 | 981 | 729 | 10 | 167 | 75 |
| Total | 2,826 | 2,156 | 99 | 385 | 186 |

The `f4010fe9` comparison joined 2,824 shared input fingerprints with kirimasim 0.4.0, Verilator 5.054 and Ghost library mode. The two extra inputs in this source run are the passing 48-bit predictor and the RTL field-write fixture that hit an unsupported virtual interface property. A later revision allowing either observed diagnostic location in the callback arity fixture passed the same expected rejection on this executable. Archived fingerprint comparison (local, `out/kirimasim-targeted-f4010fe9/shared-input-comparison.json`) · Updated callback fixture (local, `out/callback-arity-location/kirimasim-default.json`)

The archived root-extension failure matched all three observation lines and exited with code 0. The runner flagged the printed `UVM/ROOT/MULTI` fatal because its declaration was missing. IEEE 1800.2-2020 F.7.2.1 requires the fatal. After recording it in the report ledger, the same fixture passed on `f4010fe9` with its default seed and seeds 1 and 73. Ghost still recorded exit code 2 for the expected fatal at both seeds. The table shows the original full run. [Root-extension fixture](../tests/uF/test_root_extension_construction_requires_fatal_88.sv) · [Report declarations](../coverage/uvm_reports.json) · Targeted comparison (local, `out/root-extension-report-f401/comparison.json`)

On the shared inputs, `f4010fe9` matched the runtime expectations in 12 cases with a known Verilator 5.054 difference. The recorded Verilator reproducers cover parameterized registry aliases, event waits, package class casts, termination after `$finish`, and dependent type defaults. [Verilator cause record](known-differences.md#causes-of-the-known-differences) · Twelve matched inputs (local, `out/kirimasim-targeted-f4010fe9/runtime-matches-with-verilator-known.json`)

The same `f4010fe9` run matched 76 of the 493 archived Ghost failures. Forty-eight passed on Ghost when strict diagnostics were enabled, 25 recorded Ghost's documented fatal or error exit, two reached the intended rejection at the macro definition, and one matched the pinned library's resource-waiter timing behavior. [Ghost failure audit](ghost-dual-handoff.md#library-mode-retests-from-november-30-to-december-4) · Matched input IDs (local, `out/kirimasim-targeted-f4010fe9/source-passes-with-ghost-failures.json`)

#### Unsupported constructs isolated from UVM

The 125 unsupported inputs outside the DPI group include the three groups below, each identified by its first diagnostic. The standalone fixtures reproduce those diagnostics on `f4010fe9` at seeds 1 and 73. Each build flag enables a control with the same expected `UT:` output. Ghost and Verilator 5.054 matched both variants at both seeds, and `f4010fe9` matched the controls. Per-input results (local, `out/kirimasim-targeted-f4010fe9/summary.json`)

- All 42 associative-array cases point to `seqs_distrib[string] = '{default:0}` in the sequence library. All 42 also report unsupported `randc` and a side-effecting member assignment. The standalone example reads the explicit default without inserting the missing key. The `EXPLICIT_LOOKUP` control returns the same value through an `exists()` check. [Pinned declaration](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_library.svh#L184-L205) · [Standalone example](repro/2026-12-04/class_assoc_default.sv)
- All 15 virtual-interface cases point to the `val` member in `uvm_resource#(T)` when `T` is a virtual interface. The standalone example writes to the selected interface of two through a class property. The `MODULE_PROPERTY` control holds the same virtual interface at module scope. [Pinned resource member](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_resource.svh#L52-L60) · [Standalone example](repro/2026-12-04/class_virtual_interface.sv)
- Two sequencer response-history fixtures pass queue properties by `ref` to a task that can wait. The standalone example appends one value before a delay and another after it. The `LOCAL_ACTUAL` control passes a local queue and copies the final values back. [Response-history fixture](../tests/u15/test_sequencer_response_history_shares_exact_handles_without_affecting_a_peer.sv) · [Standalone example](repro/2026-12-04/class_queue_ref_argument.sv)

### kirimasim 10d5be86 full source run

The December 4 run completed all 2,826 inputs at suite revision `c1cfb798` with pinned UVM 2020.3.1, the default seed, DPI disabled and 900 seconds per input. There were 2,157 runtime matches, 99 expected compiler rejections, 384 failures and 186 unsupported inputs. The run recorded zero timeouts or crashes. Full result (local, `out/kirimasim-targeted-10d5be86/result.json`)

The stage-1 runtime count rose from 822 to 823 after the expected root-extension fatal was declared in the suite. The other stage counts match the `f4010fe9` run. The callback and constant-field macro diagnostics use the revised test fingerprints. Targeted `f4010fe9` reruns on those inputs and with the root fatal declaration gave the basis for comparing all 2,826 current records. The resulting verdicts and available observation lines all agree. Comparison with the earlier build (local, `out/kirimasim-targeted-10d5be86/comparison.json`)

On the 2,822 matching inputs across the kirimasim release, Verilator and Ghost records, `10d5be86` yielded 2,156 runtime matches and 97 expected compiler rejections. [Shared inputs](results.md#comparison-on-2822-shared-inputs) · Matched inputs and stage counts (local, `out/kirimasim-targeted-10d5be86/shared-input-comparison.json`)

### kirimasim 56bf484f full source run

The December 4 run completed all 2,826 inputs at suite revision `37c5306e`, whose test inputs are the same as those of `c1cfb798` used for `10d5be86`. It used pinned UVM 2020.3.1, the default seed, DPI disabled and 900 seconds per input. There were 2,158 runtime matches, 99 expected compiler rejections, 384 failures and 185 unsupported inputs, including 61 that require DPI. The run recorded zero timeouts or crashes. Full result (local, `out/kirimasim-targeted-56bf484f/result.json`)

Compared with `10d5be86` across all inputs, the only verdict change was the stage-4 `randc` fixture. It moved from unsupported to a match: one item sent eight times cycled its two-bit value through every value twice. The other 2,825 inputs kept their verdicts and saved observation lines. The fixture also passed at seeds 1 and 73, and the standalone two-cycle example printed both cycles at seeds 0, 1 and 73. [UVM fixture](../tests/uB/test_rand_send_randc_item_cycles_118.sv) · [Standalone example](repro/2026-12-04/randc_two_cycles.sv) · Full comparison (local, `out/kirimasim-targeted-56bf484f/comparison.json`) · Standalone trials (local, `out/kirimasim-targeted-56bf484f/randc-standalone.json`)

On the 2,822 matching inputs across the kirimasim release, Verilator and Ghost records, `56bf484f` yielded 2,157 runtime matches and 97 expected compiler rejections. [Shared inputs](results.md#comparison-on-2822-shared-inputs) · Matched inputs and stage counts (local, `out/kirimasim-targeted-56bf484f/shared-input-comparison.json`)

### kirimasim 0.5.0 release full run

The December 5 run completed all 2,826 inputs of suite revision `2c0bff25`, whose test inputs are those of `37c5306e` used for `56bf484f`. The executable was built from the 0.5.0 release commit `f4013f2c` with the `release` preset on x86-64 Ubuntu 24.04 and reports `kirimasim 0.5.0 (commit f4013f2c6934), built with Clang 20.1.8`. The run used pinned UVM 2020.3.1, the default seed, DPI disabled and 900 seconds per input. 0.5.0 provides the DPI functions of the UVM library through `--uvm-dpi`, but the runner does not pass it, so the conditions are those of `56bf484f`. There were 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported inputs, including 61 that require DPI. The run recorded no timeouts or crashes. Full result (local, `out/issue1/kirimasim-0.5.0-full.json`)

| Stage | Inputs | Runtime match | Expected compiler rejection | Fail | Unsupported |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 1,036 | 823 | 48 | 124 | 41 |
| 2 | 102 | 90 | 3 | 8 | 1 |
| 3 | 114 | 65 | 31 | 15 | 3 |
| 4 | 340 | 225 | 4 | 50 | 61 |
| 5 | 252 | 227 | 3 | 20 | 2 |
| 6 | 981 | 740 | 10 | 169 | 62 |
| Total | 2,826 | 2,171 | 99 | 386 | 170 |

Of the 2,250 runtime tests recorded with Verilator 5.054, 2,151 match, 93 are unsupported and 6 fail. Three register tests in `tests/u18` that unregister maps or blocks stop with `null class handle access`, and three tests in `tests/uB` and `tests/uC` print other values. All 95 recorded compile rejections pass. Of the 476 spec-only runtime tests, 20 match: 7 of the 8 four-state tests and 13 whose difference the cause record attributes to Verilator. 379 fail, all with a recorded cause (316 library, 63 interpretation), and 77 are unsupported, 61 of them for DPI. Of the 5 spec-only rejection tests, 4 pass and 1 illegal design is accepted.

On the 2,822 shared inputs, 0.5.0 has 2,170 runtime matches, 97 expected compiler rejections, 385 failures and 170 unsupported. Compared with the counts of `56bf484f` over all inputs, runtime matches rose from 2,158 to 2,171 and failures from 384 to 386, and unsupported results fell from 185 to 170. The `56bf484f` record is not on the machine of this run, so the tests whose verdict changed are not listed. [Shared inputs](results.md#comparison-on-2822-shared-inputs)

### kirimasim 5fc42115 full source run

The December 6 run completed all 2,826 inputs of suite revision `27f6eee4`. Its test inputs, runner and pinned library are those of `37c5306e`, which the `56bf484f` and 0.5.0 runs used. The executable was built on the Mac from `5fc42115`, the head of kirimasim `main`, in a fresh clone with the `release` preset. The build fetched every dependency itself, at the commits of the `56bf484f` build, plus libffi 3.8.2 for DPI. It reports `kirimasim 0.5.0 (commit 5fc42115ccff), built with AppleClang 21.0.0.21000401`. The `v0.5.0` tag points to `ec31382c` on the branch `release/0.5.0-counts`, not to `f4013f2c`. The source changes of the tag after `f4013f2c` are on `main` as the same patches, so `5fc42115` contains them. The run used pinned UVM 2020.3.1, the default seed, DPI disabled and 900 seconds per input, and took 16 minutes with 4 at a time. There were 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported inputs, with no timeouts or crashes. Every stage has the counts of the 0.5.0 run in the table above. The 0.5.0 record is on the x86-64 machine, so the two runs were not compared test by test. Full result (local, `out/kirimasim-targeted-5fc42115/result.json`) · Build provenance (local, `out/kirimasim-main-5fc42115/binary.json`)

Compared with `56bf484f`, which ran on the same Mac, 15 tests changed verdict. All 15 had been unsupported because a class property of virtual interface type was not implemented. 13 now match and 2 fail:

- [`u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte`](../tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv) prints `mask 3` where `mask 2` is expected.
- [`uE/test_rtl_hw_reset_sequence_reads_the_register_file_through_the_adapter_134`](../tests/uE/test_rtl_hw_reset_sequence_reads_the_register_file_through_the_adapter_134.sv) prints `first reads 3 writes 0 by_address 1 1 0 1` where `first reads 4 writes 0 by_address 1 1 1 1` is expected.

The other 2,811 inputs kept their verdicts and observation lines. On the 2,822 shared inputs, `5fc42115` has 2,170 runtime matches, 97 expected compiler rejections, 385 failures and 170 unsupported, matching the counts for 0.5.0. Of the 15 changes, only the first failure above is outside those inputs. Comparison with 56bf484f (local, `out/kirimasim-targeted-5fc42115/comparison.json`) · Shared inputs (local, `out/kirimasim-targeted-5fc42115/shared-input-comparison.json`) · [Shared inputs](results.md#comparison-on-2822-shared-inputs)

### Full suite on the 0.4.0 release

The December 2 run combines the frozen 2,818-input suite with seven targeted measurements on the same release build (simulator commit `4133d0dffc11`). The targeted measurements include a replacement for the revised FIFO fixture. In the frozen snapshot, all 2,818 inputs with matching fingerprints had the same verdict and diagnostic as in 0.2.1. Full record (local, `out/predictor-failed-beat/kirimasim-current.json`)

The runner passes `--timescale=1ns/1ps` and macros with `-D`, checks exit codes and report declarations, and records fixtures requiring DPI as `unsupported` without invoking the simulator.

| Stage | Tests | `pass` | `unsupported` | `fail` |
| --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 1 | 0 |
| 1 | 1036 | 48 | 961 | 27 |
| 2 | 102 | 3 | 98 | 1 |
| 3 | 114 | 31 | 78 | 5 |
| 4 | 340 | 4 | 318 | 18 |
| 5 | 252 | 3 | 246 | 3 |
| 6 | 979 | 10 | 947 | 22 |
| Total | 2824 | 99 | 2649 | 76 |

The unsupported type `uvm_object_wrapper` occurs in every stage (2588 cases in total). The stage-0 test, which only imports uvm_pkg, stops there too. All 99 `pass` records are illegal designs rejected at their pattern; no simulation test runs. The 76 `fail` records are the tests that do not compile with the pinned library, the library entries of [the slang record](testing.md#slang-elaboration). All 31 short-set tests are `unsupported`. An earlier measurement showed that the runner's original `+define+` syntax truncated macro values containing a plus sign. The runner now uses `-D`.

#### First blocker in stage 0

![The package import reaches an associative-array declaration. A standalone integer associative array parses in kirimasim, while Verilator runs it and prints 41.](images/kirimasim-stage-zero.svg)

The full diagnostic points to `m_extensions` in `uvm_policy`. That class member is an associative array of object handles indexed by wrapper handles. With the same kirimasim build, `parse` accepted a standalone example with an integer-valued associative array, and simulation rejected both the class-member and module-scope versions of `int values[int]`. A fixed-size class array completed the same store and load. Verilator 5.054 printed `UT: stored 41` for both associative-array examples. [Pinned declaration](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_policy.svh#L51) · Local observations (`out/repository-continuation-20261202/kirimasim-040/array-control/scope-control.json`) · Additional controls (local, `out/repository-continuation-20261202/kirimasim-040/array-control/further-controls.json`)

Run the two sources independently from the repository root. Each should print `UT: stored 41`. [Class member](repro/2026-12-02/class_member_associative_array.sv) · [Module scope](repro/2026-12-02/module_scope_associative_array.sv)

```sh
kirimasim --timescale=1ns/1ps docs/repro/2026-12-02/class_member_associative_array.sv
kirimasim --timescale=1ns/1ps docs/repro/2026-12-02/module_scope_associative_array.sv
```

## SystemVerilog features by stage

Each stage needs the features of the earlier stages; the tables list what a stage adds. The third column names a place where [the pinned library](provenance.md#library-and-standards) uses the feature, linked at the commit of UVM 2020.3.1, the release pinned when the tables were written. The pinned UVM 2020.3.2 is published only as an archive; it has the same text in the same files, except that its `run_test` moved to `src/base/uvm_test_runner.svh`, which holds the `$cast` and the `#0` that the tables find in `uvm_root.svh`. The last column links tests of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests/tree/829671c22f7dcbcaced78b59b7fe14f721206c5b) at commit `829671c2` whose first 1800-2023 clause is the feature's clause; their oracles are in kirimasim-tests. Running them with kirimasim shows which language feature keeps a stage from passing.

### Stage 0: uvm_pkg only

| Feature | 1800-2023 | Where the pinned library uses it | kirimasim-tests |
| --- | --- | --- | --- |
| Packages, import and the scope resolution operator | 26.2, 26.3 | [`src/uvm_pkg.sv`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/uvm_pkg.sv): `package uvm_pkg` | [ch26/test_package_import_item_list](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch26/test_package_import_item_list.sv), [ch26/test_package_explicit_import_only_named](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch26/test_package_explicit_import_only_named.sv) |
| Include files, macros with arguments and conditional compilation | 22.4, 22.5.1, 22.6 | [`src/uvm_macros.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/uvm_macros.svh): include and ifndef directives | [ch22/test_include_nested](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch22/test_include_nested.sv), [ch22/test_macro_use_space_before_arguments](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch22/test_macro_use_space_before_arguments.sv), [ch22/test_ifdef_nested](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch22/test_ifdef_nested.sv) |
| Inheritance, virtual methods and abstract classes | 8.13, 8.20, 8.21 | [`src/base/uvm_object.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_object.svh): `virtual class uvm_object` | [ch8/test_class_inherit](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_inherit.sv), [ch8/test_virtual_method](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_virtual_method.sv), [ch8/test_abstract_class_basic](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_abstract_class_basic.sv) |
| Out-of-block declarations, typedef class, local and protected members | 8.24, 8.27, 8.18 | [`src/base/uvm_component.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_component.svh): 117 `extern` declarations | [ch8/test_class_extern](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_extern.sv), [ch8/test_forward_class_typedef_parameterized](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_forward_class_typedef_parameterized.sv), [ch8/test_class_local_protected_access_and_modifier_order](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_local_protected_access_and_modifier_order.sv) |
| Parameterized classes, with static members for each specialization | 8.25, 8.9, 8.10 | [`src/base/uvm_registry.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_registry.svh): `static this_type m_inst` | [ch8/test_parameterized_class_static_per_specialization](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_parameterized_class_static_per_specialization.sv), [ch8/test_class_static_method](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_static_method.sv) |
| Static initializers that run before any initial procedure | 6.8, 6.21 | [`src/base/uvm_registry.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_registry.svh): `local static bit m__initialized=__deferred_init()` | [ch6/test_class_static_init_order](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_class_static_init_order.sv), [ch6/test_static_initializer_runs_once](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_static_initializer_runs_once.sv) |
| Strings, dynamic arrays, queues and associative arrays | 6.16, 7.5, 7.10, 7.8 | [`src/base/uvm_globals.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_globals.svh): the `uvm_deferred_init` queue | [ch6/test_string_methods_3](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_string_methods_3.sv), [ch7/test_dynamic_array_ops](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_dynamic_array_ops.sv), [ch7/test_queue_push_pop](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_queue_push_pop.sv), [ch7/test_assoc_string_empty_and_reverse_order](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_assoc_string_empty_and_reverse_order.sv) |
| Enumerations and their methods | 6.19 | [`src/base/uvm_globals.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_globals.svh): `first()`, `next()` and `name()` in `uvm_enum_wrapper` | [ch6/test_enum_named_constants](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_enum_named_constants.sv), [ch6/test_enum_first_last](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_enum_first_last.sv) |

### Stage 1: minimal run_test

| Feature | 1800-2023 | Where the pinned library uses it | kirimasim-tests |
| --- | --- | --- | --- |
| fork with join_none, wait fork and disable fork | 9.3.2, 9.6.1, 9.6.3 | [`src/base/uvm_phase_hopper.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_phase_hopper.svh): `fork`, `disable fork`; [`src/base/uvm_objection.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_objection.svh): `wait fork` | [ch9/test_join_none_children_start_after_parent_blocks](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_join_none_children_start_after_parent_blocks.sv), [ch9/test_wait_fork_ignores_grandchildren](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_wait_fork_ignores_grandchildren.sv), [ch9/test_disable_fork_ends_loops_and_class_tasks](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_disable_fork_ends_loops_and_class_tasks.sv) |
| Process control: self, status, kill and await | 9.7 | [`src/base/uvm_phase.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_phase.svh): `kill()`; [`src/base/uvm_process_guard_base.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_process_guard_base.svh): `status()`, `kill()` | [ch9/test_process_self_status_kill](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_process_self_status_kill.sv), [ch9/test_process_class_control](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_process_class_control.sv) |
| Named events and level-sensitive waits | 15.5, 9.4.3 | [`src/base/uvm_event.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_event.svh): `->m_event`; [`src/base/uvm_objection.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_objection.svh): `wait (...)` | [ch15/test_event_triggered](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_event_triggered.sv), [ch15/test_event_wait_after_trigger](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_event_wait_after_trigger.sv), [ch9/test_ch9_extra_wait_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_ch9_extra_wait_forms.sv) |
| Parameterized mailboxes | 15.4 | [`src/base/uvm_phase.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_phase.svh): `mailbox #(uvm_phase) m_phase_hopper` | [ch15/test_mailbox_basic](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_mailbox_basic.sv), [ch15/test_mailbox_messages_between_processes](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_mailbox_messages_between_processes.sv) |
| $cast between class handles | 8.16 | [`src/base/uvm_root.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_root.svh): `$cast` | [ch8/test_cast_class](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_cast_class.sv) |
| Array locator and ordering methods with a with clause | 7.12.1, 7.12.2 | [`src/base/uvm_phase.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_phase.svh): `find_index(...) with (...)`; [`src/base/uvm_root.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_root.svh): `sort() with (...)` | [ch7/test_array_find_index](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_array_find_index.sv), [ch7/test_array_sort](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_array_sort.sv) |
| $value$plusargs | 21.6 | [`src/base/uvm_root.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_root.svh): `+UVM_TESTNAME`; [`src/base/uvm_cmdline_report.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_cmdline_report.svh): `+UVM_VERBOSITY` | [ch21/test_value_plusargs_first_match](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch21/test_value_plusargs_first_match.sv) |
| $sformatf, a zero delay and $finish | 21.3.3, 9.4.1, 20.2 | [`src/base/uvm_root.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_root.svh): `$sformatf`, `#0`, `$finish` | [ch21/test_sformatf](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch21/test_sformatf.sv), [ch9/test_fork_child_zero_delay](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_fork_child_zero_delay.sv), [ch20/test_finish_ends_simulation](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch20/test_finish_ends_simulation.sv) |

### Stage 2: factory

| Feature | 1800-2023 | Where the pinned library uses it | kirimasim-tests |
| --- | --- | --- | --- |
| Static methods called through the class scope of a parameterized class | 8.23, 8.25.1 | [`src/base/uvm_registry.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_registry.svh): `static function T create`, which `type_id::create` calls | [ch8/test_class_scope_nested_class_and_static_access](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_scope_nested_class_and_static_access.sv), [ch8/test_extern_method_class_scope_current_specialization](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_extern_method_class_scope_current_specialization.sv) |
| Associative arrays indexed by class handles and by strings | 7.8.3, 7.8.2 | [`src/base/uvm_factory.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_factory.svh): `m_types[uvm_object_wrapper]` | [ch7/test_assoc_class_key_order_is_stable](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_assoc_class_key_order_is_stable.sv), [ch7/test_assoc_string_empty_and_reverse_order](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_assoc_string_empty_and_reverse_order.sv) |

### Stage 3: config_db

| Feature | 1800-2023 | Where the pinned library uses it | kirimasim-tests |
| --- | --- | --- | --- |
| A parameterized class that extends a specialization of another, with its own static members | 8.25, 8.9 | [`src/base/uvm_config_db.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_config_db.svh): `class uvm_config_db#(type T=int) extends uvm_resource_db#(T)` | [ch8/test_param_class_extends_param_class](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_param_class_extends_param_class.sv), [ch8/test_parameterized_class_static_per_specialization](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_parameterized_class_static_per_specialization.sv) |
| A level-sensitive wait on a class property | 9.4.3 | [`src/base/uvm_resource_base.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_resource_base.svh): `wait (modified == 1)` | [ch9/test_ch9_extra_wait_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_ch9_extra_wait_forms.sv) |

### Stage 4: sequence

| Feature | 1800-2023 | Where the pinned library uses it | kirimasim-tests |
| --- | --- | --- | --- |
| randomize() with inline constraints | 18.7 | [`src/macros/uvm_sequence_defines.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/macros/uvm_sequence_defines.svh): `randomize() with` in the sequence macros | [ch18/test_randomize_call_argument_lists_and_with_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_randomize_call_argument_lists_and_with_forms.sv) |
| Random members and constraint blocks | 18.4, 18.5 | [`src/seq/uvm_sequence_library.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_library.svh): `rand int unsigned sequence_count` | [ch18/test_rand_constraints_hold](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_rand_constraints_hold.sv), [ch18/test_constraint_block_all_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_constraint_block_all_forms.sv) |
| Semaphores | 15.3 | [`src/seq/uvm_sequence_base.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_base.svh): `semaphore m_sequence_state_mutex` | [ch15/test_semaphore_basic](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_semaphore_basic.sv) |
| fork with join_any, followed by disable fork | 9.3.2, 9.6.3 | [`src/seq/uvm_sequencer_base.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequencer_base.svh): `join_any`, `disable fork` | [ch9/test_fork_join_block_timing](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_fork_join_block_timing.sv), [ch9/test_disable_fork_ends_loops_and_class_tasks](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_disable_fork_ends_loops_and_class_tasks.sv) |

### Stage 5: TLM

| Feature | 1800-2023 | Where the pinned library uses it | kirimasim-tests |
| --- | --- | --- | --- |
| Bounded mailboxes and their nonblocking methods | 15.4 | [`src/tlm1/uvm_tlm_fifos.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/tlm1/uvm_tlm_fifos.svh): `local mailbox #(T) m` | [ch15/test_mailbox_bounded_methods](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_mailbox_bounded_methods.sv) |
| Method calls through a handle whose type is a type parameter | 8.25 | [`src/tlm1/uvm_analysis_port.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/tlm1/uvm_analysis_port.svh): `m_imp.write (t)` in `uvm_analysis_imp #(type T=int, type IMP=int)` | None found; nearest: [ch8/test_class_typed_param](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_typed_param.sv) |
| Macros that paste a suffix into class names | 22.5.1 | [`src/macros/uvm_tlm_defines.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/macros/uvm_tlm_defines.svh): `uvm_blocking_put_imp` followed by the pasted `SFX` | [ch22/test_macro_quotes_escapes_and_paste](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch22/test_macro_quotes_escapes_and_paste.sv) |
| Arguments passed by reference | 13.5.2 | [`src/tlm2/uvm_tlm2_ifs.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/tlm2/uvm_tlm2_ifs.svh): `ref P p` | [ch13/test_ref_arg](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch13/test_ref_arg.sv) |

No simulation test of kirimasim-tests at `829671c2` calls a method through a member or argument whose type is a type parameter of its class, which is how an imp reaches its component; this is a candidate for kirimasim-tests. The search looked at every parameterized class in the simulation tests.

### Stage 6: register layer

| Feature | 1800-2023 | Where the pinned library uses it | kirimasim-tests |
| --- | --- | --- | --- |
| Streaming operators | 11.4.14 | [`src/reg/uvm_reg_map.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_map.svh): `{ >> {...}} = { << byte {...}}` | [ch11/test_streaming_pack_unpack](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch11/test_streaming_pack_unpack.sv) |
| Indexed part-selects | 11.5.1 | [`src/reg/uvm_reg_map.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_map.svh): `values[idx][8*i+:8]` | [ch11/test_part_select_variable_base](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch11/test_part_select_variable_base.sv) |
| Associative arrays indexed by class handles | 7.8.3 | [`src/reg/uvm_reg_map.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_map.svh): `m_regs_info[uvm_reg]` | [ch7/test_assoc_class_null_and_alias_keys](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_assoc_class_null_and_alias_keys.sv) |
| Constraint blocks with pre_randomize and post_randomize | 18.5, 18.6.2 | [`src/reg/uvm_reg_field.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_field.svh): `constraint uvm_reg_field_valid`, `pre_randomize()` | [ch18/test_constraint_block_all_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_constraint_block_all_forms.sv), [ch18/test_pre_post_randomize](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_pre_post_randomize.sv) |
| Semaphores held across a read-modify-write | 15.3 | [`src/reg/uvm_reg.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg.svh): `semaphore m_atomic` | [ch15/test_semaphore_keys_limit_concurrent_holders](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_semaphore_keys_limit_concurrent_holders.sv) |

HDL access (`uvm_hdl_*`) needs DPI and VPI, which the ordinary run does not link; [the HDL condition](testing.md#verilator-vpi-hdl-subset) measures it separately.

## Keeping the stages current

A new or changed test, or a changed helper, can change a stage. Check then fails until the record is rewritten:

```sh
python3 tools/kirimasim_stages.py update
python3 tools/kirimasim_stages.py check
```

`update` prints each added, removed or changed entry; review the change before committing it, and add an override with a reason when the markers place a test wrongly. A short set must keep tests of its own stage that are recorded with `verilator@5.054`.
