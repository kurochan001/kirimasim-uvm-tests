# kirimasim-uvm-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、最新の kirimasim、iverilog-uvm、Xezim をソースからビルドし、`main` の全テストを固定版の UVM 2020.3.2 ライブラリで、DPI を使わずに実行して、結果を `history.json` に追加し、以下の図を描きます。ローカル実行の結果も取り込むことができ、`local` と表示します。

固定版ライブラリは、2026-12-14 の実行から UVM 2020.3.2 です。それより前の実行は UVM 2020.3.1 を使いました。固定版と違う版で測った行には、その版を記します。

最新の実行: 2026-12-19 21:05 UTC、スイートのコミット [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4)、テスト2829件、[ワークフロー実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50532782627)。

![各シミュレータの最新結果](charts/summary.ja.svg?v=20261219T210526)

## シミュレータごとの最新結果

各行には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があり、古い結果の日時はそのまま保持します。

workflowが緑でも全テストが一致したわけではありません。また一致は、規格から導いた期待値との照合であり、規格適合の証明ではありません。件数を比べる前に[結果の読み方](https://github.com/kurochan001/kirimasim-uvm-tests/blob/c033dfd97fdb4ce859d51c1c594e62e55d55aff4/docs/reading-guide.ja.md#結果を読む)と[各ステータスの意味](https://github.com/kurochan001/kirimasim-uvm-tests/blob/c033dfd97fdb4ce859d51c1c594e62e55d55aff4/docs/faq.ja.md#q5-passfailknownunsupportedはどう違いますか)を読んでください。「実行」は設計を実行して期待どおりの行を出力した一致、「拒否」は不正な設計をコンパイラが期待どおりの診断で拒否した一致です。「未対応」には、シミュレータが未対応と報告した機能を使うテストと、ランナーがDPIバックエンドを使えずに実行を見送ったテストを含めます。括弧内は後者の件数です。

**Fail 合計**には3区分すべてを含めます。各行の測定時点の[原因の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/c033dfd97fdb4ce859d51c1c594e62e55d55aff4/docs/known-differences.ja.md#既知差分の原因)に従い、失敗したテストを「Accellera UVM 実装」（`library`）、「規格解釈」（`interpretation`）、「その他の不一致」に分けます。その他には未分類や実行条件に依存するものも含まれ、件数だけでシミュレータの不具合とは判断できません。旧集計で実装と規格解釈の合算値だけが残る場合はその値を示します。「—」は個別の集計がないことを示します。

| シミュレータ | ビルド | 実行 (UTC) | スイート | seed | 一致 | 実行 / 拒否 | Fail 合計 | Accellera UVM 実装 | 規格解釈 | 実装＋解釈（旧集計） | その他の不一致 | 既知の差異 | 未対応（うちDPIが必要） |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.7.0 (commit 18b858aad742), built with GNU 13.3.0, [`18b858aad`](https://github.com/kurochan001/kirimasim/commit/18b858aad742d3d4e63481493ce061c53a5fa1f7) | 2026-12-19 21:05 | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 既定 | 1993 (70.4%) | 1894 / 99 | 668 | 313 | 67 | — | 288 | 0 | 168 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (069a43a4), [`069a43a4d`](https://github.com/dsellerbrock/iverilog-uvm/commit/069a43a4d1a47d405b7f91867685de3cdafbc317) | 2026-12-19 21:05 | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 1, 73 | 2251 (79.6%) | 2249 / 2 | 517 | 319 | 63 | — | 135 | 0 | 61 (61) |
| xezim | xezim version 0.11.8 (git 5067868), [`50678682c`](https://github.com/aionhw/xezim/commit/50678682cbc74c54781425c47a9d8290f502e483) | 2026-12-19 21:05 | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 1, 73 | 2245 (79.4%) | 2225 / 20 | 523 | 311 | 59 | — | 153 | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-14 12:04 | [`e68e039`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e68e039a4a84191bf6de0e63322f33d52fcf165b) | 1, 73 | 2350 (83.4%) | 2255 / 95 | 0 | 0 | 0 | — | 0 | 468 | 0 (0) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`2c0bff2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/2c0bff25f02b046063ad7de3e5e4014c26d1c67d) | 既定 | 2359 (83.5%) | 2260 / 99 | 400 | — | — | 388 | 12 | 0 | 67 (61) |
| Ghost | private build 9907f8ca59de | 2026-12-16 12:59 (local) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 1, 73 | 2432 (86.1%) | 2333 / 99 | 394 | 327 | 65 | — | 2 | 0 | 0 (0) |

iverilog-uvm は、Icarus Verilog に UVM 対応を加えた別のフォークです。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Xezim も、seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Verilator 5.054 で一致したテストにタグを付けているため、一致数は比較の基準です。週次または手動の Regression の全体実行で、2 値のテストをシード 1 と 73 で実行します。表には履歴に取り込んだ最新の全体実行を表示します。新たな取り込みがない日は、前回の行が元の測定日とスイートのコミットで残ります。一致しない spec のみのテストは既知の差異とし、4 値のテスト 8 件は実行しません。

Lyra は夜間実行では動かせません。x86-64 の Linux が必要で、全テストの実行には 16 件ずつ並行して 4 時間 40 分かかりました。結果はローカル実行のもので、local と表示します。Lyra にはシードを指定するオプションがないため、各テストを既定のシードで1 回実行しました。

Ghost は、別名で参加している未公開のシミュレータで、その実行ファイルは夜間実行の runner では動かせません。結果は、実行の時点の固定版ライブラリを使ったローカル実行のもので、local と表示します。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20261219T210526)

![一致したテストの割合](charts/rate.ja.svg?v=20261219T210526)

## 最新の実行での変化

同じシミュレータの前回の実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストは「最近の実行」の表で数えます。

### kirimasim

新たに一致（2件）: `uB/test_event_0_94`, `uB/test_event_1_94`

一致しなくなったテスト（288件）:

- `u01/test_boolean_return_lock_0_98`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: return98 lock 0 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_lock_1_98`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: return98 lock 1 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_memory_0_98`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: return98 memory 0 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_memory_1_98`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: return98 memory 1 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_register_0_98`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: return98 register 0 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_register_1_98`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: return98 register 1 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_virtual_0_98`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: return98 virtual 0 initial selected 0 0 peer 0 0'
- `u01/test_boolean_return_virtual_1_98`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: return98 virtual 1 initial selected 0 0 peer 0 0'
- `u01/test_case_sensitive_memory_0_101`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: case101 model 1 0 stage 0 names 1 missing 1 scope 1'
- `u01/test_case_sensitive_memory_1_101`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: case101 model 1 1 stage 0 names 1 missing 1 scope 1'
- `u01/test_case_sensitive_register_0_101`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: case101 model 0 0 stage 0 names 1 missing 1 scope 1'
- `u01/test_case_sensitive_register_1_101`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: case101 model 0 1 stage 0 names 1 missing 1 scope 1'
- `u18/test_block_absolute_hdl_root_overrides_ancestor_and_incremental_paths_for_one_kind`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: before paths 1 value dut.sub.leaf'
- `u18/test_block_arbitrary_hdl_kinds_preserve_duplicates_and_local_default_selection`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: hdl_kinds default_exact 1 duplicate_count 2 members 1'
- `u18/test_block_backdoor_selection_drives_real_register_poke_peek_with_debug_and_failure_controls`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: backdoor_access debug 0 status_and_data 1 roots 1 bra...'
- `u18/test_block_build_coverage_intersects_requested_models_with_exact_scope_inclusion`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: build_coverage scope 1 requested_subset 1'
- `u18/test_block_configure_records_parent_and_omits_flattened_intermediate_hdl_segments`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: configure parents root 1 flat 1 leaf 1 peer 1'
- `u18/test_block_constructor_add_coverage_unions_models_and_has_coverage_requires_all_bits`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: add_coverage original 1 added 1 union 1'
- `u18/test_block_constructor_preserves_names_object_identity_and_available_coverage_defaults`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: constructor unnamed 1 named 1 distinct 1'
- `u18/test_block_create_map_preserves_bus_width_endianness_base_and_address_units`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: word parent 1 name words base 256 width 4 big_endian ...'
- `u18/test_block_default_door_replacement_is_immediate_and_local_to_the_selected_block`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: first selected_backdoor 1 peer_frontdoor 1'
- `u18/test_block_field_enumeration_includes_each_local_and_descendant_field`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local count 3 members 7'
- `u18/test_block_field_name_lookup_finds_deep_fields_without_searching_ancestors`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local 1 regfile 1 deep 1'
- `u18/test_block_full_hdl_paths_expand_parent_duplicates_and_preserve_a_custom_separator`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: dotted paths 8 unique 8 combinations 1'
- `u18/test_block_get_backdoor_selects_nearest_explicit_override_and_distinguishes_noninherited_query`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: backdoor initial root_null 1 child_null 1'
- `u18/test_block_get_coverage_checks_all_requested_enabled_models_and_default_all_mask`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: get_coverage subset enabled 1 combined_off 1 default_...'
- `u18/test_block_glob_search_distinguishes_absolute_and_root_relative_names`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: absolute count 2 exact_membership 1 peer_excluded 1'
- `u18/test_block_hdl_clear_is_kind_local_and_preserves_sibling_incremental_paths`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: clear_rtl absent 1 default_present 1 paths 2 members 1'
- `u18/test_block_inherited_backdoor_queries_follow_later_ancestor_replacement_without_local_assignment`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: backdoor_replace first_child 1 first_deep 1'
- `u18/test_block_lock_model_recurses_and_builds_nested_address_lookups`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: before root 0 child 0'
- `u18/test_block_map_listing_is_local_and_default_selection_tracks_the_latest_explicit_map`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: initially_null 1'
- `u18/test_block_memory_enumeration_keeps_peer_roots_outside_recursive_results`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local count 1 members 1'
- `u18/test_block_memory_name_lookup_prefers_local_scope_and_finds_descendants`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local_precedence root 1 child 1'
- `u18/test_block_name_lookup_uses_simple_descendant_names_and_excludes_external_roots`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: descendants child 1 deep 1 nested 1'
- `u18/test_block_needs_update_aggregates_local_and_descendant_desired_state_without_changing_values`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: block_needs baseline root 0 child 0'
- `u18/test_block_register_enumeration_includes_regfiles_and_controls_recursion`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local count 2 members 3'
- `u18/test_block_register_name_lookup_prefers_local_scope_and_finds_descendants`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local_precedence root 1 child 1'
- `u18/test_block_root_listing_contains_independent_roots_and_excludes_descendants`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: roots_present 1 1 descendants_excluded 1 1'
- `u18/test_block_set_lock_changes_all_descendants_and_preserves_an_independent_root`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: enabled 1 1 1 peer 1'
- `u18/test_block_subblock_enumeration_distinguishes_direct_and_recursive_children`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local count 2 members 3'
- `u18/test_block_unlock_model_allows_structural_additions_before_rebuilding_lookups`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: initial locked 1 lookup 1'
- `u18/test_block_unregister_preserves_a_same_named_map_and_register_in_a_child_block`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: owner_maps 0 owner_registers 0 child_map_kept 1'
- `u18/test_block_unregister_removes_one_maps_registers_and_memories_and_preserves_another_map`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: maps count 1 exact_kept 1'
- `u18/test_block_unregister_removes_virtual_registers_backed_by_the_selected_maps_memory`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: before_count 2'
- `u18/test_block_virtual_field_listing_distinguishes_local_explicit_and_default_hierarchy`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local count 3 members 7'
- `u18/test_block_virtual_field_name_lookup_follows_local_precedence_and_descendant_scope`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local root 1 child 1'
- `u18/test_block_virtual_register_lookup_prefers_local_and_finds_unique_descendants`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: local root 1 child 1'
- `u18/test_block_wait_for_lock_blocks_before_locking_and_returns_for_a_locked_model`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: before_lock blocked 1'
- `u18/test_coverage_sample_values_recurses_only_through_the_selected_subtree`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: root_call root 1 child 1 grandchild 1 local 1 deep 1 ...'
- `u18/test_mam_broad_explicit_interior_high_89`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: mam89 mam_broad_explicit_interior_high trial 0 contro...'
- `u18/test_mam_broad_explicit_interior_low_89`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: mam89 mam_broad_explicit_interior_low trial 0 control...'
- `u18/test_mam_cfg_modes_forward_89`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: mam89 mam_cfg_modes_forward initial 1 previous 1 curr...'
- `u18/test_mam_cfg_modes_reverse_89`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: mam89 mam_cfg_modes_reverse initial 1 previous 1 curr...'
- `u18/test_mam_description_states_0_90`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: description90 mam_description_states_0 string_type 1 ...'
- `u18/test_mam_description_states_1_90`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: description90 mam_description_states_1 string_type 1 ...'
- `u18/test_mam_reconfigure_keeps_location_width`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: width 2 to 4 now 2 start 4 end 6 len 3 bytes 6'
- `u18/test_mam_reconfigure_switches_bounds_and_allocation_settings`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: shifted config previous 1 current 1 retained 1'
- `u18/test_mam_stale_descriptor_cannot_release_replacement`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: replacement distinct 1 start 8 end 11 length 4'
- `u18/test_mam_stale_request_manager_release_114`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'
- `u18/test_mam_stale_request_region_release_114`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'
- `u18/test_mam_stale_vreg_allocate_release_114`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'
- `u18/test_mam_stale_vreg_implement_release_114`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: setup members 1 distinct 1 descriptor 1'
- `u18/test_map_clone_and_update_accepts_rights_and_preserves_the_original_map_contract`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_clone requested RO source_rights RW source_member...'
- `u18/test_map_direct_configure_sets_parent_base_address_bus_width_endianness_and_units`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: byte_map parent 1 base 1000 bytes 4 big 1 unit 1'
- `u18/test_map_endianness_queries_distinguish_local_settings_and_default_system_level`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_endian local_root 1 local_child 1 local_leaf 1'
- `u18/test_map_fields_enumeration_restricts_membership_to_selected_map_and_requested_hierarchy`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_fields local_count 2 local_members 3'
- `u18/test_map_memories_enumeration_restricts_membership_to_selected_map_and_requested_hierarchy`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_memories local_count 1 local_members 1'
- `u18/test_map_memory_lookup_byte_units_cover_interior_and_last_locations_and_exclude_gaps`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: mem_lookup_byte first 1 interior 1 last 1'
- `u18/test_map_memory_lookup_word_units_cover_interior_and_last_locations_and_exclude_gaps`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: mem_lookup_word first 1 interior 1 last 1'
- `u18/test_map_registers_enumeration_restricts_membership_to_selected_map_and_requested_hierarchy`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_registers local_count 1 local_members 1'
- `u18/test_map_sequencer_and_adapter_queries_keep_local_and_system_settings_distinct_after_replacement`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_bus local_sequence 1 local_adapter 1 omitted_adap...'
- `u18/test_map_submaps_enumeration_restricts_membership_to_selected_map_and_requested_hierarchy`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_submaps local_count 1 local_members 1'
- `u18/test_map_unregister_disassociates_registers_memories_and_submaps_without_touching_a_peer`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: removed registers 0 memories 0 submaps 0'
- `u18/test_map_virtual_fields_enumeration_restricts_membership_to_selected_map_and_hierarchy`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_virtual_fields local_count 1 local_members 1'
- `u18/test_map_virtual_registers_enumeration_restricts_membership_to_selected_map_and_hierarchy`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: map_virtual_registers local_count 1 local_members 1'
- `u18/test_mem_big_endian_wide_location_lists_addresses_in_data_order`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: transfer 2 count 2'
- `u18/test_mem_constructor_reports_location_count_rounded_width_and_parent`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: parent 1 size 5 bits 13 bytes 2'
- `u18/test_mem_hdl_path_default_kind_and_rtl_clear_preserve_the_other_abstraction`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: before default_present 1 paths 1 kinds 2 members 1'
- `u18/test_mem_set_offset_relocates_addresses_and_locked_lookup_range`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: before 12 lookup 1'
- `u18/test_mem_single_map_membership_preserves_the_registered_map_handle`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: count 1 listed 1 handle 1 member 1 other_member 0 nul...'
- `u18/test_mem_two_interface_maps_preserve_membership_addresses_and_rights`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: maps 2 listed 2 members 1 1 errors 0'
- `u18/test_mem_word_addressing_advances_one_bus_word_per_location`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: unit 4 transfer 4 count 1'
- `u18/test_memory_address_omitted_map_selects_the_sole_member_despite_another_parent_default`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: memory_sole default_other 1 one_member 1 explicit 1'
- `u18/test_memory_address_omitted_map_uses_the_parent_default_for_shared_storage`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: memory_shared explicit 1 default_selected 1 rights 1'
- `u18/test_memory_address_query_reports_a_warning_for_an_unrelated_map`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: valid_memory_map address 1'
- `u18/test_memory_addresses_query_reports_a_warning_for_an_unrelated_map`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: valid_memory_map address 1'
- `u18/test_memory_backdoor_read_only_write_preserves_storage_while_poke_deposits`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: rom_write unchanged 1 peer 1'
- `u18/test_memory_coverage_builder_intersects_requested_models_with_hierarchical_resource_selection`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: coverage_builder selected 1 intersection 1 excluded 1'
- `u18/test_memory_direct_construction_defaults_and_explicit_rom_keep_distinct_configuration`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: concrete name 1 object 1 parent 1'
- `u18/test_memory_explicit_access_policy_2_104`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: access104 2 stage 0 A access RO rights RO maps 2 defa...'
- `u18/test_memory_explicit_access_policy_3_104`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: access104 3 stage 0 A access WO rights WO maps 2 defa...'
- `u18/test_memory_explicit_access_policy_4_104`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: access104 4 stage 0 A access RO rights RW maps 1 defa...'
- `u18/test_memory_explicit_access_policy_5_104`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: access104 5 stage 0 A access RO rights RO maps 2 defa...'
- `u18/test_memory_full_hdl_paths_expand_ancestor_duplicates_and_custom_separators`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: full_paths count 4 cross_product 1 coordinates 1'
- `u18/test_memory_hdl_concatenations_keep_slice_coordinates_and_duplicate_implementations`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: concatenations paths 2 coordinates 1 duplicate 1'
- `u18/test_memory_manager_configuration_query_and_compatible_shrink_preserve_active_regions`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: config_query omitted 1 explicit_null 1 unchanged 1'
- `u18/test_memory_manager_default_policy_is_used_only_when_no_explicit_policy_is_supplied`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: starts 8 16 calls 1 1 default_retained 1'
- `u18/test_memory_manager_explicit_release_makes_the_same_range_available`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: available 1 active 1'
- `u18/test_memory_manager_failed_policy_and_oversize_requests_reserve_no_region`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: failed_request contradiction 1 empty 1'
- `u18/test_memory_manager_iteration_visits_each_region_once_without_assuming_order`: 不一致 (fail) — output differs (exit 3): line 1 is missing, expected 'UT: count 3 visits 1 1 1 reset_nonnull 1'
- ほか188件


## kirimasimの立ち上げ段階別

各テストには、使うUVMの部分に応じた[立ち上げ段階](https://github.com/kurochan001/kirimasim-uvm-tests/blob/c033dfd97fdb4ce859d51c1c594e62e55d55aff4/docs/kirimasim-stages.ja.md)（0：uvm_pkgだけ〜6：register層）があります。各セルは一致数／結果の件数です。

![kirimasimの立ち上げ段階別の一致テスト数](charts/stages.ja.svg?v=20261219T210526)

## 章・附属書別

テストのディレクトリは IEEE 1800.2-2020 の章または附属書ごとです（u05 は第5章、uB は附属書B）。各セルは一致数／結果の件数です。

![章・附属書別の一致テスト数](charts/chapters.ja.svg?v=20261219T210526)

## 多い理由

各シミュレータの最新結果で、2件以上のテストに共通する理由を多い順に示します。実装と規格解釈の不一致は原因の記録で説明しているため、ここでは除きます。全テストのステータスは `latest/<simulator>.json` に、全理由はワークフロー実行のジョブログにあります。

### kirimasim

| 未対応 (unsupported)の理由 | テスト数 |
| --- | ---: |
| `associative array assignment pattern or user-defined default (not implemented yet)` | 42 |
| `class built-in method 'pre_randomize' (not implemented yet)` | 28 |
| `comparison of these types (not implemented yet)` | 16 |
| `assignment of this unpacked array value (not implemented yet)` | 15 |
| `a class property as a ref argument of a task (not implemented yet)` | 2 |
| `aggregate assignment target (not implemented yet)` | 2 |

| 不一致 (fail)の理由 | テスト数 |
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

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `compilation failed: tests/uB/helpers94_event/event_fixture94.svh:40: error: Class packet94 has no property active.` | 2 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 6 is 'UT: round 1 released survivor 0 victims 1 waiters 0 peer 1', expected 'UT: round 1 released survivor 1 victims 1 waiters 0 peer 1'` | 2 |
| `the design was accepted, but it is illegal` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### xezim

| 不一致 (fail)の理由 | テスト数 |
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

| 未対応 (unsupported)の理由 | テスト数 |
| --- | ---: |
| `the '%u' conversion is not yet supported` | 4 |
| `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` | 2 |

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `compilation failed: tests/u16/helpers93_table/table_fixture93.svh:31:23: error: cannot mix strings and integers in a concatenation (use a cast if this is desire` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### Ghost

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs` | 2 |

## シミュレータごとの推移

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20261219T210526)

![iverilog-uvm：ステータス別の結果](charts/status-iverilog-uvm.ja.svg?v=20261219T210526)

![xezim：ステータス別の結果](charts/status-xezim.ja.svg?v=20261219T210526)

![Verilator：ステータス別の結果](charts/status-verilator.ja.svg?v=20261219T210526)

![lyra (UVM 2020.3.1)：ステータス別の結果](charts/status-lyra.ja.svg?v=20261219T210526)

![Ghost：ステータス別の結果](charts/status-ghost.ja.svg?v=20261219T210526)

## 最近の実行

各シミュレータの一致したテスト数と、その前回の実行からの増減です。ビルドは変わったときに表示します。

| 実行 (UTC) | スイート | テスト数 | kirimasim | iverilog-uvm | xezim | Verilator | lyra (UVM 2020.3.1) | Ghost |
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

## ファイル

- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・段階別・章別の件数、多い理由、結果が変わったテストを保存します。
- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストのステータス。次回実行の比較元になります。
- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。
- `charts/*.svg`: 上記の図。日本語版は `.ja.svg` です。`charts/summary.ja.svg` は `main` の README.ja.md にも表示されます。
