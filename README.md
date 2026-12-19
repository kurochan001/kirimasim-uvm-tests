# Nightly results of kirimasim-uvm-tests

[English](README.md) / [日本語](README.ja.md)

The [Nightly workflow](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml) of [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) writes this branch. Each night it builds the latest kirimasim, the latest iverilog-uvm and the latest Xezim from source, runs every test on `main` with the pinned UVM 2020.3.2 library and DPI disabled, adds the results to `history.json` and draws the charts below. Local runs can also be imported and are marked `local`.

The pinned library has been UVM 2020.3.2 since the run of 2026-12-14; earlier runs used UVM 2020.3.1, and a row measured with another release names it.

Latest run: 2026-12-19 21:05 UTC, suite commit [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4), 2829 tests, [workflow run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50532782627).

![Latest results of each simulator](charts/summary.svg?v=20261219T210526)

## Latest results per simulator

Each row uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results keep their own dates.

A green workflow does not mean every test matched, and a match is a check of the standard-derived expectation, not proof of conformance. Read [how to read a result](https://github.com/kurochan001/kirimasim-uvm-tests/blob/c033dfd97fdb4ce859d51c1c594e62e55d55aff4/docs/reading-guide.md#read-a-result) and [what each status means](https://github.com/kurochan001/kirimasim-uvm-tests/blob/c033dfd97fdb4ce859d51c1c594e62e55d55aff4/docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) before comparing totals. Runtime matches ran the design and printed the expected lines; rejections are tests of illegal designs that the compiler refused with the expected diagnostic. Unsupported counts tests that use features the simulator reports as unsupported and tests skipped because the runner provides no DPI backend. The number in parentheses counts only those skipped tests.

**Fail total** includes all three categories. Each row uses the suite's [cause record](https://github.com/kurochan001/kirimasim-uvm-tests/blob/c033dfd97fdb4ce859d51c1c594e62e55d55aff4/docs/known-differences.md#causes-of-the-known-differences) at the time of the run. Accellera UVM implementation (`library`) and spec interpretation (`interpretation`) count failing tests with those labels. Other failures include unclassified tests and may depend on the runner. These counts alone cannot establish a simulator bug. Legacy rows show the combined count where available. A dash means no separate count.

| Simulator | Build | Run (UTC) | Suite | Seeds | Match | Runtime / rejection | Fail total | Accellera UVM implementation | Spec interpretation | UVM + spec (legacy) | Other failures | Known differences | Unsupported (needs DPI) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.7.0 (commit 18b858aad742), built with GNU 13.3.0, [`18b858aad`](https://github.com/kurochan001/kirimasim/commit/18b858aad742d3d4e63481493ce061c53a5fa1f7) | 2026-12-19 21:05 | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | default | 1993 (70.4%) | 1894 / 99 | 668 | 313 | 67 | — | 288 | 0 | 168 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (069a43a4), [`069a43a4d`](https://github.com/dsellerbrock/iverilog-uvm/commit/069a43a4d1a47d405b7f91867685de3cdafbc317) | 2026-12-19 21:05 | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 1, 73 | 2251 (79.6%) | 2249 / 2 | 517 | 319 | 63 | — | 135 | 0 | 61 (61) |
| xezim | xezim version 0.11.8 (git 5067868), [`50678682c`](https://github.com/aionhw/xezim/commit/50678682cbc74c54781425c47a9d8290f502e483) | 2026-12-19 21:05 | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 1, 73 | 2245 (79.4%) | 2225 / 20 | 523 | 311 | 59 | — | 153 | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-14 12:04 | [`e68e039`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e68e039a4a84191bf6de0e63322f33d52fcf165b) | 1, 73 | 2350 (83.4%) | 2255 / 95 | 0 | 0 | 0 | — | 0 | 468 | 0 (0) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`2c0bff2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/2c0bff25f02b046063ad7de3e5e4014c26d1c67d) | default | 2359 (83.5%) | 2260 / 99 | 400 | — | — | 388 | 12 | 0 | 67 (61) |
| Ghost | private build 9907f8ca59de | 2026-12-16 12:59 (local) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 1, 73 | 2432 (86.1%) | 2333 / 99 | 394 | 327 | 65 | — | 2 | 0 | 0 (0) |

iverilog-uvm is a separate fork of Icarus Verilog that adds UVM support. A test matches only when it matches on both seeds 1 and 73.

A test of Xezim matches only when it matches on both seeds 1 and 73.

Tests that matched Verilator 5.054 carry its oracle tag, so its matches serve as a baseline. The weekly Regression and manual full runs test two-state cases with seeds 1 and 73. The row shows the latest full run imported into the history. If Nightly imports no new result, the previous row keeps its original date and suite commit. A spec-only test that differs is a known difference. The eight four-state tests are excluded.

The Nightly cannot run Lyra: it needs x86-64 Linux, and a run of every test took 4 hours 40 minutes with 16 tests at a time. Its results are those of a local run, marked local. Lyra has no option for the seed, so each test ran once with its default seed.

Ghost is an unreleased simulator that takes part under an alias; its executable cannot run on the Nightly's runners. Its results are those of a local run with the library pinned at the time of the run, marked local; a test matches only when it matches on both seeds 1 and 73.

![Tests that match their expected results](charts/overview.svg?v=20261219T210526)

![Share of the tests that match](charts/rate.svg?v=20261219T210526)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table of recent runs.

### kirimasim

Newly match (2): `uB/test_event_0_94`, `uB/test_event_1_94`

No longer match (288):

- `u01/test_boolean_return_lock_0_98`: differ — output differs (exit 3): line 1 is missing, expected 'UT: return98 lock 0 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_lock_1_98`: differ — output differs (exit 3): line 1 is missing, expected 'UT: return98 lock 1 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_memory_0_98`: differ — output differs (exit 3): line 1 is missing, expected 'UT: return98 memory 0 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_memory_1_98`: differ — output differs (exit 3): line 1 is missing, expected 'UT: return98 memory 1 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_register_0_98`: differ — output differs (exit 3): line 1 is missing, expected 'UT: return98 register 0 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_register_1_98`: differ — output differs (exit 3): line 1 is missing, expected 'UT: return98 register 1 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_virtual_0_98`: differ — output differs (exit 3): line 1 is missing, expected 'UT: return98 virtual 0 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_virtual_1_98`: differ — output differs (exit 3): line 1 is missing, expected 'UT: return98 virtual 1 initial selected 0 0 peer 0 0'
- `u01/test_case_sensitive_memory_0_101`: differ — output differs (exit 3): line 1 is missing, expected 'UT: case101 model 1 0 stage 0 names 1 missing 1 scope 1'
- `u01/test_case_sensitive_memory_1_101`: differ — output differs (exit 3): line 1 is missing, expected 'UT: case101 model 1 1 stage 0 names 1 missing 1 scope 1'
- `u01/test_case_sensitive_register_0_101`: differ — output differs (exit 3): line 1 is missing, expected 'UT: case101 model 0 0 stage 0 names 1 missing 1 scope 1'
- `u01/test_case_sensitive_register_1_101`: differ — output differs (exit 3): line 1 is missing, expected 'UT: case101 model 0 1 stage 0 names 1 missing 1 scope 1'
- `u18/test_block_absolute_hdl_root_overrides_ancestor_and_incremental_paths_for_one_kind`: differ — output differs (exit 3): line 1 is missing, expected 'UT: before paths 1 value dut.sub.leaf'
- `u18/test_block_arbitrary_hdl_kinds_preserve_duplicates_and_local_default_selection`: differ — output differs (exit 3): line 1 is missing, expected 'UT: hdl_kinds default_exact 1 duplicate_count 2 members 1'
- `u18/test_block_backdoor_selection_drives_real_register_poke_peek_with_debug_and_failure_controls`: differ — output differs (exit 3): line 1 is missing, expected 'UT: backdoor_access debug 0 status_and_data 1 roots 1 bra...'
- `u18/test_block_build_coverage_intersects_requested_models_with_exact_scope_inclusion`: differ — output differs (exit 3): line 1 is missing, expected 'UT: build_coverage scope 1 requested_subset 1'
- `u18/test_block_configure_records_parent_and_omits_flattened_intermediate_hdl_segments`: differ — output differs (exit 3): line 1 is missing, expected 'UT: configure parents root 1 flat 1 leaf 1 peer 1'
- `u18/test_block_constructor_add_coverage_unions_models_and_has_coverage_requires_all_bits`: differ — output differs (exit 3): line 1 is missing, expected 'UT: add_coverage original 1 added 1 union 1'
- `u18/test_block_constructor_preserves_names_object_identity_and_available_coverage_defaults`: differ — output differs (exit 3): line 1 is missing, expected 'UT: constructor unnamed 1 named 1 distinct 1'
- `u18/test_block_create_map_preserves_bus_width_endianness_base_and_address_units`: differ — output differs (exit 3): line 1 is missing, expected 'UT: word parent 1 name words base 256 width 4 big_endian ...'
- `u18/test_block_default_door_replacement_is_immediate_and_local_to_the_selected_block`: differ — output differs (exit 3): line 1 is missing, expected 'UT: first selected_backdoor 1 peer_frontdoor 1'
- `u18/test_block_field_enumeration_includes_each_local_and_descendant_field`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local count 3 members 7'
- `u18/test_block_field_name_lookup_finds_deep_fields_without_searching_ancestors`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local 1 regfile 1 deep 1'
- `u18/test_block_full_hdl_paths_expand_parent_duplicates_and_preserve_a_custom_separator`: differ — output differs (exit 3): line 1 is missing, expected 'UT: dotted paths 8 unique 8 combinations 1'
- `u18/test_block_get_backdoor_selects_nearest_explicit_override_and_distinguishes_noninherited_query`: differ — output differs (exit 3): line 1 is missing, expected 'UT: backdoor initial root_null 1 child_null 1'
- `u18/test_block_get_coverage_checks_all_requested_enabled_models_and_default_all_mask`: differ — output differs (exit 3): line 1 is missing, expected 'UT: get_coverage subset enabled 1 combined_off 1 default_...'
- `u18/test_block_glob_search_distinguishes_absolute_and_root_relative_names`: differ — output differs (exit 3): line 1 is missing, expected 'UT: absolute count 2 exact_membership 1 peer_excluded 1'
- `u18/test_block_hdl_clear_is_kind_local_and_preserves_sibling_incremental_paths`: differ — output differs (exit 3): line 1 is missing, expected 'UT: clear_rtl absent 1 default_present 1 paths 2 members 1'
- `u18/test_block_inherited_backdoor_queries_follow_later_ancestor_replacement_without_local_assignment`: differ — output differs (exit 3): line 1 is missing, expected 'UT: backdoor_replace first_child 1 first_deep 1'
- `u18/test_block_lock_model_recurses_and_builds_nested_address_lookups`: differ — output differs (exit 3): line 1 is missing, expected 'UT: before root 0 child 0'
- `u18/test_block_map_listing_is_local_and_default_selection_tracks_the_latest_explicit_map`: differ — output differs (exit 3): line 1 is missing, expected 'UT: initially_null 1'
- `u18/test_block_memory_enumeration_keeps_peer_roots_outside_recursive_results`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local count 1 members 1'
- `u18/test_block_memory_name_lookup_prefers_local_scope_and_finds_descendants`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local_precedence root 1 child 1'
- `u18/test_block_name_lookup_uses_simple_descendant_names_and_excludes_external_roots`: differ — output differs (exit 3): line 1 is missing, expected 'UT: descendants child 1 deep 1 nested 1'
- `u18/test_block_needs_update_aggregates_local_and_descendant_desired_state_without_changing_values`: differ — output differs (exit 3): line 1 is missing, expected 'UT: block_needs baseline root 0 child 0'
- `u18/test_block_register_enumeration_includes_regfiles_and_controls_recursion`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local count 2 members 3'
- `u18/test_block_register_name_lookup_prefers_local_scope_and_finds_descendants`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local_precedence root 1 child 1'
- `u18/test_block_root_listing_contains_independent_roots_and_excludes_descendants`: differ — output differs (exit 3): line 1 is missing, expected 'UT: roots_present 1 1 descendants_excluded 1 1'
- `u18/test_block_set_lock_changes_all_descendants_and_preserves_an_independent_root`: differ — output differs (exit 3): line 1 is missing, expected 'UT: enabled 1 1 1 peer 1'
- `u18/test_block_subblock_enumeration_distinguishes_direct_and_recursive_children`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local count 2 members 3'
- `u18/test_block_unlock_model_allows_structural_additions_before_rebuilding_lookups`: differ — output differs (exit 3): line 1 is missing, expected 'UT: initial locked 1 lookup 1'
- `u18/test_block_unregister_preserves_a_same_named_map_and_register_in_a_child_block`: differ — output differs (exit 3): line 1 is missing, expected 'UT: owner_maps 0 owner_registers 0 child_map_kept 1'
- `u18/test_block_unregister_removes_one_maps_registers_and_memories_and_preserves_another_map`: differ — output differs (exit 3): line 1 is missing, expected 'UT: maps count 1 exact_kept 1'
- `u18/test_block_unregister_removes_virtual_registers_backed_by_the_selected_maps_memory`: differ — output differs (exit 3): line 1 is missing, expected 'UT: before_count 2'
- `u18/test_block_virtual_field_listing_distinguishes_local_explicit_and_default_hierarchy`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local count 3 members 7'
- `u18/test_block_virtual_field_name_lookup_follows_local_precedence_and_descendant_scope`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local root 1 child 1'
- `u18/test_block_virtual_register_lookup_prefers_local_and_finds_unique_descendants`: differ — output differs (exit 3): line 1 is missing, expected 'UT: local root 1 child 1'
- `u18/test_block_wait_for_lock_blocks_before_locking_and_returns_for_a_locked_model`: differ — output differs (exit 3): line 1 is missing, expected 'UT: before_lock blocked 1'
- `u18/test_coverage_sample_values_recurses_only_through_the_selected_subtree`: differ — output differs (exit 3): line 1 is missing, expected 'UT: root_call root 1 child 1 grandchild 1 local 1 deep 1 ...'
- `u18/test_mam_broad_explicit_interior_high_89`: differ — output differs (exit 3): line 1 is missing, expected 'UT: mam89 mam_broad_explicit_interior_high trial 0 contro...'
- `u18/test_mam_broad_explicit_interior_low_89`: differ — output differs (exit 3): line 1 is missing, expected 'UT: mam89 mam_broad_explicit_interior_low trial 0 control...'
- `u18/test_mam_cfg_modes_forward_89`: differ — output differs (exit 3): line 1 is missing, expected 'UT: mam89 mam_cfg_modes_forward initial 1 previous 1 curr...'
- `u18/test_mam_cfg_modes_reverse_89`: differ — output differs (exit 3): line 1 is missing, expected 'UT: mam89 mam_cfg_modes_reverse initial 1 previous 1 curr...'
- `u18/test_mam_description_states_0_90`: differ — output differs (exit 3): line 1 is missing, expected 'UT: description90 mam_description_states_0 string_type 1 ...'
- `u18/test_mam_description_states_1_90`: differ — output differs (exit 3): line 1 is missing, expected 'UT: description90 mam_description_states_1 string_type 1 ...'
- `u18/test_mam_reconfigure_keeps_location_width`: differ — output differs (exit 3): line 1 is missing, expected 'UT: width 2 to 4 now 2 start 4 end 6 len 3 bytes 6'
- `u18/test_mam_reconfigure_switches_bounds_and_allocation_settings`: differ — output differs (exit 3): line 1 is missing, expected 'UT: shifted config previous 1 current 1 retained 1'
- `u18/test_mam_stale_descriptor_cannot_release_replacement`: differ — output differs (exit 3): line 1 is missing, expected 'UT: replacement distinct 1 start 8 end 11 length 4'
- `u18/test_mam_stale_request_manager_release_114`: differ — output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'
- `u18/test_mam_stale_request_region_release_114`: differ — output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'
- `u18/test_mam_stale_vreg_allocate_release_114`: differ — output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'
- `u18/test_mam_stale_vreg_implement_release_114`: differ — output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'
- `u18/test_map_clone_and_update_accepts_rights_and_preserves_the_original_map_contract`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_clone requested RO source_rights RW source_member...'
- `u18/test_map_direct_configure_sets_parent_base_address_bus_width_endianness_and_units`: differ — output differs (exit 3): line 1 is missing, expected 'UT: byte_map parent 1 base 1000 bytes 4 big 1 unit 1'
- `u18/test_map_endianness_queries_distinguish_local_settings_and_default_system_level`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_endian local_root 1 local_child 1 local_leaf 1'
- `u18/test_map_fields_enumeration_restricts_membership_to_selected_map_and_requested_hierarchy`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_fields local_count 2 local_members 3'
- `u18/test_map_memories_enumeration_restricts_membership_to_selected_map_and_requested_hierarchy`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_memories local_count 1 local_members 1'
- `u18/test_map_memory_lookup_byte_units_cover_interior_and_last_locations_and_exclude_gaps`: differ — output differs (exit 3): line 1 is missing, expected 'UT: mem_lookup_byte first 1 interior 1 last 1'
- `u18/test_map_memory_lookup_word_units_cover_interior_and_last_locations_and_exclude_gaps`: differ — output differs (exit 3): line 1 is missing, expected 'UT: mem_lookup_word first 1 interior 1 last 1'
- `u18/test_map_registers_enumeration_restricts_membership_to_selected_map_and_requested_hierarchy`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_registers local_count 1 local_members 1'
- `u18/test_map_sequencer_and_adapter_queries_keep_local_and_system_settings_distinct_after_replacement`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_bus local_sequence 1 local_adapter 1 omitted_adap...'
- `u18/test_map_submaps_enumeration_restricts_membership_to_selected_map_and_requested_hierarchy`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_submaps local_count 1 local_members 1'
- `u18/test_map_unregister_disassociates_registers_memories_and_submaps_without_touching_a_peer`: differ — output differs (exit 3): line 1 is missing, expected 'UT: removed registers 0 memories 0 submaps 0'
- `u18/test_map_virtual_fields_enumeration_restricts_membership_to_selected_map_and_hierarchy`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_virtual_fields local_count 1 local_members 1'
- `u18/test_map_virtual_registers_enumeration_restricts_membership_to_selected_map_and_hierarchy`: differ — output differs (exit 3): line 1 is missing, expected 'UT: map_virtual_registers local_count 1 local_members 1'
- `u18/test_mem_big_endian_wide_location_lists_addresses_in_data_order`: differ — output differs (exit 3): line 1 is missing, expected 'UT: transfer 2 count 2'
- `u18/test_mem_constructor_reports_location_count_rounded_width_and_parent`: differ — output differs (exit 3): line 1 is missing, expected 'UT: parent 1 size 5 bits 13 bytes 2'
- `u18/test_mem_hdl_path_default_kind_and_rtl_clear_preserve_the_other_abstraction`: differ — output differs (exit 3): line 1 is missing, expected 'UT: before default_present 1 paths 1 kinds 2 members 1'
- `u18/test_mem_set_offset_relocates_addresses_and_locked_lookup_range`: differ — output differs (exit 3): line 1 is missing, expected 'UT: before 12 lookup 1'
- `u18/test_mem_single_map_membership_preserves_the_registered_map_handle`: differ — output differs (exit 3): line 1 is missing, expected 'UT: count 1 listed 1 handle 1 member 1 other_member 0 nul...'
- `u18/test_mem_two_interface_maps_preserve_membership_addresses_and_rights`: differ — output differs (exit 3): line 1 is missing, expected 'UT: maps 2 listed 2 members 1 1 errors 0'
- `u18/test_mem_word_addressing_advances_one_bus_word_per_location`: differ — output differs (exit 3): line 1 is missing, expected 'UT: unit 4 transfer 4 count 1'
- `u18/test_memory_address_omitted_map_selects_the_sole_member_despite_another_parent_default`: differ — output differs (exit 3): line 1 is missing, expected 'UT: memory_sole default_other 1 one_member 1 explicit 1'
- `u18/test_memory_address_omitted_map_uses_the_parent_default_for_shared_storage`: differ — output differs (exit 3): line 1 is missing, expected 'UT: memory_shared explicit 1 default_selected 1 rights 1'
- `u18/test_memory_address_query_reports_a_warning_for_an_unrelated_map`: differ — output differs (exit 3): line 1 is missing, expected 'UT: valid_memory_map address 1'
- `u18/test_memory_addresses_query_reports_a_warning_for_an_unrelated_map`: differ — output differs (exit 3): line 1 is missing, expected 'UT: valid_memory_map address 1'
- `u18/test_memory_backdoor_read_only_write_preserves_storage_while_poke_deposits`: differ — output differs (exit 3): line 1 is missing, expected 'UT: rom_write unchanged 1 peer 1'
- `u18/test_memory_coverage_builder_intersects_requested_models_with_hierarchical_resource_selection`: differ — output differs (exit 3): line 1 is missing, expected 'UT: coverage_builder selected 1 intersection 1 excluded 1'
- `u18/test_memory_direct_construction_defaults_and_explicit_rom_keep_distinct_configuration`: differ — output differs (exit 3): line 1 is missing, expected 'UT: concrete name 1 object 1 parent 1'
- `u18/test_memory_explicit_access_policy_2_104`: differ — output differs (exit 3): line 1 is missing, expected 'UT: access104 2 stage 0 A access RO rights RO maps 2 defa...'
- `u18/test_memory_explicit_access_policy_3_104`: differ — output differs (exit 3): line 1 is missing, expected 'UT: access104 3 stage 0 A access WO rights WO maps 2 defa...'
- `u18/test_memory_explicit_access_policy_4_104`: differ — output differs (exit 3): line 1 is missing, expected 'UT: access104 4 stage 0 A access RO rights RW maps 1 defa...'
- `u18/test_memory_explicit_access_policy_5_104`: differ — output differs (exit 3): line 1 is missing, expected 'UT: access104 5 stage 0 A access RO rights RO maps 2 defa...'
- `u18/test_memory_full_hdl_paths_expand_ancestor_duplicates_and_custom_separators`: differ — output differs (exit 3): line 1 is missing, expected 'UT: full_paths count 4 cross_product 1 coordinates 1'
- `u18/test_memory_hdl_concatenations_keep_slice_coordinates_and_duplicate_implementations`: differ — output differs (exit 3): line 1 is missing, expected 'UT: concatenations paths 2 coordinates 1 duplicate 1'
- `u18/test_memory_manager_configuration_query_and_compatible_shrink_preserve_active_regions`: differ — output differs (exit 3): line 1 is missing, expected 'UT: config_query omitted 1 explicit_null 1 unchanged 1'
- `u18/test_memory_manager_default_policy_is_used_only_when_no_explicit_policy_is_supplied`: differ — output differs (exit 3): line 1 is missing, expected 'UT: starts 8 16 calls 1 1 default_retained 1'
- `u18/test_memory_manager_explicit_release_makes_the_same_range_available`: differ — output differs (exit 3): line 1 is missing, expected 'UT: available 1 active 1'
- `u18/test_memory_manager_failed_policy_and_oversize_requests_reserve_no_region`: differ — output differs (exit 3): line 1 is missing, expected 'UT: failed_request contradiction 1 empty 1'
- `u18/test_memory_manager_iteration_visits_each_region_once_without_assuming_order`: differ — output differs (exit 3): line 1 is missing, expected 'UT: count 3 visits 1 1 1 reset_nonnull 1'
- and 188 more


## By kirimasim bring-up stage

Every test has the [bring-up stage](https://github.com/kurochan001/kirimasim-uvm-tests/blob/c033dfd97fdb4ce859d51c1c594e62e55d55aff4/docs/kirimasim-stages.md) of the parts of UVM it uses, from 0 (uvm_pkg only) to 6 (register layer). Cells show matching tests / recorded results.

![Matching tests by kirimasim bring-up stage](charts/stages.svg?v=20261219T210526)

## By clause and annex

Each test directory holds the tests of one clause or annex of IEEE 1800.2-2020: u05 for clause 5, uB for annex B. Cells show matching tests / recorded results.

![Matching tests by clause and annex](charts/chapters.svg?v=20261219T210526)

## Most frequent reasons

The reasons that two or more tests share in each simulator's latest result, most frequent first. Failures classified as implementation or interpretation differences are covered in the cause record and omitted here. `latest/<simulator>.json` has the status of every test, and the job log of the workflow run has every reason.

### kirimasim

| Unsupported: reason | Tests |
| --- | ---: |
| `associative array assignment pattern or user-defined default (not implemented yet)` | 42 |
| `class built-in method 'pre_randomize' (not implemented yet)` | 28 |
| `comparison of these types (not implemented yet)` | 16 |
| `assignment of this unpacked array value (not implemented yet)` | 15 |
| `a class property as a ref argument of a task (not implemented yet)` | 2 |
| `aggregate assignment target (not implemented yet)` | 2 |

| Differ: reason | Tests |
| --- | ---: |
| `output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'` | 4 |
| `output differs (exit 3): line 1 is missing, expected 'UT: valid_memory_map address 1'` | 3 |
| `output differs (exit 3): line 1 is missing, expected 'UT: 1 w ok 1 desired 3c mirror 3c peer 69 assembled 693c'` | 2 |
| `output differs (exit 3): line 1 is missing, expected 'UT: before default_present 1 paths 1 kinds 2 members 1'` | 2 |
| `output differs (exit 3): line 1 is missing, expected 'UT: invalid_release_error 1'` | 2 |
| `output differs (exit 3): line 1 is missing, expected 'UT: local count 2 members 3'` | 2 |
| `output differs (exit 3): line 1 is missing, expected 'UT: local count 3 members 7'` | 2 |
| `output differs (exit 3): line 1 is missing, expected 'UT: local root 1 child 1'` | 2 |
| `output differs (exit 3): line 1 is missing, expected 'UT: local_precedence root 1 child 1'` | 2 |
| `output differs (exit 3): line 1 is missing, expected 'UT: memory_null 1 region_null 1 available 1 active 1'` | 2 |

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
| `output differs: line 2 is 'UT: responses \x01 \x01  reusable 1 empty 0', expected 'UT: responses alpha beta beta reusable 1 empty 1'` | 2 |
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

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261219T210526)

![iverilog-uvm: results by status](charts/status-iverilog-uvm.svg?v=20261219T210526)

![xezim: results by status](charts/status-xezim.svg?v=20261219T210526)

![Verilator: results by status](charts/status-verilator.svg?v=20261219T210526)

![lyra (UVM 2020.3.1): results by status](charts/status-lyra.svg?v=20261219T210526)

![Ghost: results by status](charts/status-ghost.svg?v=20261219T210526)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The build is shown when it changed.

| Run (UTC) | Suite | Tests | kirimasim | iverilog-uvm | xezim | Verilator | lyra (UVM 2020.3.1) | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-19 21:05](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50532782627) | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 2829 | 1993 (+2 −288) `18b858aad` | 2251 `069a43a4d` | 2245 `50678682c` | — | — | — |
| [2026-12-18 21:51](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50385446918) | [`faceee3`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/faceee3fbad9c7c352eefb7f5be4ff872934c396) | 2829 | 2279 `8fa0b9215` | 2251 `62db56b87` | 2245 (+0 −2) `58d6311f3` | — | — | — |
| [2026-12-17 22:13](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50154166168) | [`5ff2fa4`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/5ff2fa4d36bf9cef3b0718cf43512df27826a1f5) | 2829 | 2279 (+2 −0) `59af0d0bf` | 2251 (+2 −0) | 2247 (+3 −0) `6e22fbac6` | — | — | — |
| [2026-12-17 01:21](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49929483020) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 2826 | 2277 `00e538d1f` | 2249 `b69e63981` | 2244 `22973b49e` | — | — | — |
| 2026-12-16 12:59 (local) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 2826 | — | — | — | — | — | 2432 (+93 −0) `private build 9907f8ca59de` |
| [2026-12-16 10:24](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49746903541) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 2826 | 2277 `dd31846ae` | 2249 `284dde06c` | 2244 `779fd160c` | — | — | — |
| [2026-12-15 14:12](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49546171914) | [`c273b47`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c273b47a343df4da73cabe7c559d1aafb9a21bd1) | 2826 | 2277 (+3 −1) `0ded42c6a` | 2249 (+0 −1) `3573b1306` | 2244 (+21 −0) `8621a14fa` | — | — | — |
| [2026-12-14 12:04](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49132818743) | [`e68e039`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e68e039a4a84191bf6de0e63322f33d52fcf165b) | 2826 | — | — | — | 2350 `5.054` | — | — |
| [2026-12-14 09:00](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49229760166) | [`c273b47`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c273b47a343df4da73cabe7c559d1aafb9a21bd1) | 2826 | 2275 (+1 −0) `b88a32a61` | 2250 (+1 −0) | 2223 (+7 −2) `207f8d1f2` | — | — | — |
| [2026-12-14 01:18](https://github.com/kurochan001/kirimasim-uvm-tests/blob/fd7a0a5c78757fb9d444eba69faea14afe59e52c/docs/ghost-dual-handoff.md#december-14-full-sweep-with-uvm-202032) (local) | [`e68e039`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e68e039a4a84191bf6de0e63322f33d52fcf165b) | 2826 | — | — | — | — | — | 2339 (+7 −1) |
| [2026-12-13 08:02](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49077712605) | [`f36e809`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/f36e8093c2a0fea6399a54461ec7a6af761e9873) | 2826 | 2270 `2772e55f5` | 2246 | 2218 (+7 −0) `22a8ad2f6` | — | — | — |
| [2026-12-12 10:01](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48952383796) | [`ab13e12`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/ab13e1224b6e260735ca5f5c8461793b85ede85a) | 2826 | 2270 `331705983` | 2246 | 2211 `d79a26a4f` | — | — | — |
| [2026-12-12 00:28](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48892443600) | [`9472f45`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/9472f450c4bddac14cb8bcf24f2e627c90469178) | 2826 | 2270 `8d6274134` | 2246 | — | — | — | — |
| [2026-12-11 22:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48876882951) | [`88dbbd2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/88dbbd27f8ba21f3f9803faaa2cb9f3254fec9fb) | 2826 | 2270 `c52e6bc4a` | 2246 | — | — | — | — |
| [2026-12-11 14:20](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253) | [`0a3578d`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0a3578d9f34c565be4bfa74f276867cb07f9c2c9) | 2826 | 2270 `da750929b` | 2246 `a5c63134f` | — | — | — | — |
| [2026-12-05 13:27](https://github.com/kurochan001/kirimasim-uvm-tests/blob/b4be54af2b7ce94d29171859cce3498d44e3e8ea/docs/history.md#2026-12-05-lyra-over-every-input) (local) | [`2c0bff2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/2c0bff25f02b046063ad7de3e5e4014c26d1c67d) | 2826 | — | — | — | — | 2359 `3bdf49ae8` | — |
| [2026-12-04 07:57](https://github.com/kurochan001/kirimasim-uvm-tests/blob/b4be54af2b7ce94d29171859cce3498d44e3e8ea/docs/ghost-dual-handoff.md#december-4-full-library-mode-sweep) (local) | [`8c78e3b`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8c78e3b297b28f6fa6cf384655fb02f288077059) | 2826 | — | — | — | — | — | 2333 `private build bab5ba40edd9` |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status, by stage and by clause, its most frequent reasons, and the tests whose result changed.
- `latest/<simulator>.json`: the status of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above; `charts/summary.svg` is also shown in the README of `main`.
