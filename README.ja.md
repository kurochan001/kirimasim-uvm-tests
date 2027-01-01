# kirimasim-uvm-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、最新の kirimasim、iverilog-uvm、Xezim をソースからビルドし、`main` の全テストを固定版の UVM 2020.3.2 ライブラリで、DPI を使わずに実行して、結果を `history.json` に追加し、以下の図を描きます。ローカル実行の結果も取り込むことができ、`local` と表示します。

固定版ライブラリは、2026-12-14 の実行から UVM 2020.3.2 です。それより前の実行は UVM 2020.3.1 を使いました。固定版と違う版で測った行には、その版を記します。

最新の実行: 2027-01-01 23:55 UTC、スイートのコミット [`801e229`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3)、テスト2829件、[ワークフロー実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53209349541)。

![各シミュレータの最新結果](charts/summary.ja.svg?v=20270101T235527)

## シミュレータごとの最新結果

各行には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があり、古い結果の日時はそのまま保持します。

workflowが緑でも全テストが一致したわけではありません。また一致は、規格から導いた期待値との照合であり、規格適合の証明ではありません。件数を比べる前に[結果の読み方](https://github.com/kurochan001/kirimasim-uvm-tests/blob/801e229d38be1baf1316bdf72c49604f139ee6c3/docs/reading-guide.ja.md#結果を読む)と[各ステータスの意味](https://github.com/kurochan001/kirimasim-uvm-tests/blob/801e229d38be1baf1316bdf72c49604f139ee6c3/docs/faq.ja.md#q5-passfailknownunsupportedはどう違いますか)を読んでください。「実行」は設計を実行して期待どおりの行を出力した一致、「拒否」は不正な設計をコンパイラが期待どおりの診断で拒否した一致です。「未対応」には、シミュレータが未対応と報告した機能を使うテストと、ランナーがDPIバックエンドを使えずに実行を見送ったテストを含めます。括弧内は後者の件数です。

**Fail 合計**には3区分すべてを含めます。各行の測定時点の[原因の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/801e229d38be1baf1316bdf72c49604f139ee6c3/docs/known-differences.ja.md#既知差分の原因)に従い、失敗したテストを「Accellera UVM 実装」（`library`）、「規格解釈」（`interpretation`）、「その他の不一致」に分けます。その他には未分類や実行条件に依存するものも含まれ、件数だけでシミュレータの不具合とは判断できません。旧集計で実装と規格解釈の合算値だけが残る場合はその値を示します。「—」は個別の集計がないことを示します。

| シミュレータ | ビルド | 実行 (UTC) | スイート | seed | 一致 | 実行 / 拒否 | Fail 合計 | Accellera UVM 実装 | 規格解釈 | その他の不一致 | 既知の差異 | 未対応（うちDPIが必要） |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.7.6 (commit cd0e5b533eec), built with GNU 13.3.0, [`cd0e5b533`](https://github.com/kurochan001/kirimasim/commit/cd0e5b533eec2fd082a2f1d857e7b1ff392b3110) | 2027-01-01 23:55 | [`801e229`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 既定 | 2376 (84.0%) | 2277 / 99 | 392 | 325 | 67 | 0 | 0 | 61 (61) |
| kirimasim + Kirima fix | kirimasim 0.7.6 (commit cd0e5b533eec), built with GNU 13.3.0, [`cd0e5b533`](https://github.com/kurochan001/kirimasim/commit/cd0e5b533eec2fd082a2f1d857e7b1ff392b3110) | 2027-01-01 23:55 | [`801e229`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 既定 | 2712 (95.9%) | 2612 / 100 | 56 | — | — | 56 | 0 | 61 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (d199cc16), [`d199cc160`](https://github.com/dsellerbrock/iverilog-uvm/commit/d199cc160b88755c3e49dcd7c99f38ce29fe9cbd) | 2027-01-01 23:55 | [`801e229`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 1, 73 | 2254 (79.7%) | 2252 / 2 | 514 | 318 | 63 | 133 | 0 | 61 (61) |
| iverilog-uvm + Kirima fix | Icarus Verilog version 13.0 (devel) (d199cc16), [`d199cc160`](https://github.com/dsellerbrock/iverilog-uvm/commit/d199cc160b88755c3e49dcd7c99f38ce29fe9cbd) | 2027-01-01 23:55 | [`801e229`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 1, 73 | 2576 (91.1%) | 2574 / 2 | 192 | — | — | 192 | 0 | 61 (61) |
| xezim | xezim version 0.12.0 (git f54a4ee), [`f54a4eea7`](https://github.com/aionhw/xezim/commit/f54a4eea7e3640a81b5c39bb45f7afb15831871e) | 2027-01-01 23:55 | [`801e229`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 1, 73 | 2366 (83.6%) | 2273 / 93 | 402 | 312 | 59 | 31 | 0 | 61 (61) |
| xezim + Kirima fix | xezim version 0.12.0 (git f54a4ee), [`f54a4eea7`](https://github.com/aionhw/xezim/commit/f54a4eea7e3640a81b5c39bb45f7afb15831871e) | 2027-01-01 23:55 | [`801e229`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 1, 73 | 2673 (94.5%) | 2579 / 94 | 95 | — | — | 95 | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-31 16:17 | [`e5451ef`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e5451ef473791c5dfa7a38ee934cad70ab0dfea0) | 1, 73 | 2351 (83.3%) | 2256 / 95 | 0 | 0 | 0 | 0 | 470 | 0 (0) |
| Verilator + Kirima fix (v2020.3.2-1) | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-31 16:17 | [`e5451ef`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e5451ef473791c5dfa7a38ee934cad70ab0dfea0) | 1, 73 | 2678 (94.9%) | 2582 / 96 | 0 | 0 | 0 | 0 | 143 | 0 (0) |
| lyra | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-31 03:05 (manual) | [`857cbde`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/857cbdec50f2084643b059c23b6097ab7274f50f) | 既定 | 2367 (83.7%) | 2268 / 99 | 395 | 324 | 65 | 6 | 0 | 67 (61) |
| lyra + Kirima fix (v2020.3.2-1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-31 03:05 (manual) | [`857cbde`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/857cbdec50f2084643b059c23b6097ab7274f50f) | 既定 | 2702 (95.5%) | 2602 / 100 | 60 | — | — | 60 | 0 | 67 (61) |

**+ Kirima fix** の行は [Kirima UVM v2020.3.2-2](https://github.com/kurochan001/kirima-uvm/releases/tag/v2020.3.2-2) の `KIRIMA_UVM_FIX_ALL` を有効にした結果です。各組でシミュレータのビルド、シード、入力、期待値は共通です。原因台帳は固定版だけに適用します。[ライブラリ別の比較](#kirima-uvm-修正版と-accellera-uvm-の比較)。前の配布版（[Kirima UVM v2020.3.2-1](https://github.com/kurochan001/kirima-uvm/releases/tag/v2020.3.2-1)）を名前に付けた行は、まだ v2020.3.2-2 で実行していません。

iverilog-uvm は、Icarus Verilog に UVM 対応を加えた別のフォークです。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Xezim も、seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Verilator 5.054 で一致したテストにタグを付けているため、一致数は比較の基準です。週次または手動の Regression の全体実行で、2 値のテストをシード 1 と 73 で実行します。表には履歴に取り込んだ最新の全体実行を表示します。新たな取り込みがない日は、前回の行が元の測定日とスイートのコミットで残ります。一致しない spec のみのテストは既知の差異とし、4 値のテスト 8 件は実行しません。

Lyra は x86-64 Linux で別に測定します。各ライブラリで既定シードを使って各テストを1回実行します。手動の比較は manual、過去のローカル実行は local と表示します。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20270101T235527)

![一致したテストの割合](charts/rate.ja.svg?v=20270101T235527)

## 最新の実行での変化

同じシミュレータの前回の実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストは「最近の実行」の表で数えます。

### xezim

新たに一致（76件）: `u01/test_random_stability_object_0_97`, `u01/test_random_stability_object_1_97`, `u05/test_object_virtual_base_rejects_direct_construction`, `u05/test_port_base_virtual_declaration_rejects_direct_construction`, `u05/test_uvm_transaction_abstract_declaration_rejects_direct_construction`, `u05/test_void_virtual_base_rejects_direct_construction`, `u06/test_report_catcher_concrete_subclass_must_implement_catch`, `u06/test_report_server_abstract_declaration_rejects_direct_construction`, `u06/test_uvm_report_catcher_abstract_declaration_rejects_direct_construction`, `u07/test_database_concrete_subclass_must_implement_do_close_db`, `u07/test_database_concrete_subclass_must_implement_do_establish_link`, `u07/test_database_concrete_subclass_must_implement_do_open_db`, `u07/test_database_concrete_subclass_must_implement_do_open_stream`, `u07/test_link_concrete_subclass_must_implement_do_get_lhs`, `u07/test_link_concrete_subclass_must_implement_do_get_rhs`, `u07/test_link_concrete_subclass_must_implement_do_set_lhs`, `u07/test_link_concrete_subclass_must_implement_do_set_rhs`, `u08/test_pkg_type_id_create_builds_a_hierarchy_from_other_packages_120`, `u08/test_uvm_factory_virtual_declaration_rejects_direct_construction`, `u08/test_uvm_object_wrapper_abstract_declaration_rejects_direct_construction`, `u09/test_uvm_bottomup_phase_virtual_declaration_rejects_direct_construction`, `u09/test_uvm_task_phase_virtual_declaration_rejects_direct_construction`, `u09/test_uvm_topdown_phase_virtual_declaration_rejects_direct_construction`, `u12/test_uvm_tlm_extension_base_abstract_declaration_rejects_direct_construction`, `u13/test_subscriber_concrete_subclass_must_implement_write`, `u13/test_uvm_component_abstract_declaration_rejects_direct_construction`, `u14/test_uvm_sequence_abstract_declaration_rejects_direct_construction`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field_int`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field_real`, `u16/test_recorder_concrete_subclass_must_implement_do_record_generic`, `u16/test_recorder_concrete_subclass_must_implement_do_record_string`, `u16/test_recorder_concrete_subclass_must_implement_do_record_time`, `u16/test_uvm_policy_abstract_declaration_rejects_direct_construction`, `u16/test_uvm_printer_abstract_declaration_rejects_direct_construction`, `u16/test_uvm_recorder_abstract_declaration_rejects_direct_construction`, `u18/test_vreg_callback_decl_field_virtual_86`, `u19/test_reg_adapter_concrete_subclass_must_implement_bus2reg`, `u19/test_reg_adapter_concrete_subclass_must_implement_reg2bus`, `u19/test_uvm_reg_backdoor_abstract_declaration_rejects_direct_construction`, `u19/test_uvm_reg_frontdoor_abstract_declaration_rejects_direct_construction`, `uC/test_resource_base_concrete_extension_must_implement_the_pure_type_handle_hook`, `uC/test_resource_virtual_base_rejects_direct_construction`, `uF/test_core_service_concrete_extension_must_implement_get_component_visitor`, `uF/test_core_service_concrete_extension_must_implement_get_default_comparer`, `uF/test_core_service_concrete_extension_must_implement_get_default_copier`, `uF/test_core_service_concrete_extension_must_implement_get_default_packer`, `uF/test_core_service_concrete_extension_must_implement_get_default_printer`, `uF/test_core_service_concrete_extension_must_implement_get_default_tr_database`, `uF/test_core_service_concrete_extension_must_implement_get_factory`, `uF/test_core_service_concrete_extension_must_implement_get_global_seed`, `uF/test_core_service_concrete_extension_must_implement_get_phase_max_ready_to_end`, `uF/test_core_service_concrete_extension_must_implement_get_report_server`, `uF/test_core_service_concrete_extension_must_implement_get_resource_pool`, `uF/test_core_service_concrete_extension_must_implement_get_resource_pool_default_precedence`, `uF/test_core_service_concrete_extension_must_implement_get_root`, `uF/test_core_service_concrete_extension_must_implement_get_uvm_seeding`, `uF/test_core_service_concrete_extension_must_implement_set_component_visitor`, `uF/test_core_service_concrete_extension_must_implement_set_default_comparer`, `uF/test_core_service_concrete_extension_must_implement_set_default_copier`, `uF/test_core_service_concrete_extension_must_implement_set_default_packer`, `uF/test_core_service_concrete_extension_must_implement_set_default_printer`, `uF/test_core_service_concrete_extension_must_implement_set_default_tr_database`, `uF/test_core_service_concrete_extension_must_implement_set_factory`, `uF/test_core_service_concrete_extension_must_implement_set_phase_max_ready_to_end`, `uF/test_core_service_concrete_extension_must_implement_set_report_server`, `uF/test_core_service_concrete_extension_must_implement_set_resource_pool`, `uF/test_core_service_concrete_extension_must_implement_set_resource_pool_default_precedence`, `uF/test_core_service_concrete_extension_must_implement_set_uvm_seeding`, `uF/test_core_service_virtual_base_rejects_direct_construction`, `uF/test_run_test_callback_virtual_base_rejects_direct_construction`, `uF/test_traversal_decl_adapter_missing_accept_requires_compile_rejection`, `uF/test_traversal_decl_proxy_missing_children_requires_compile_rejection`, `uF/test_traversal_decl_proxy_virtual_requires_compile_rejection`, `uF/test_traversal_decl_visitor_virtual_requires_compile_rejection`, `uF/test_visitor_concrete_subclass_must_implement_visit`

一致しなくなったテスト（6件）:

- `u18/test_mam_nearby_uses_adjacent_space_after_reconfiguration`: 不一致 (fail) — seed 1: output differs: line 2 is 'UT: choices config 8 valid 8 preferred 5 retained 8', expected 'UT: choices config 8 valid 8 preferred 8 retained 8'
- `u18/test_mam_thrifty_reuses_released_space_after_reconfiguration`: 不一致 (fail) — seed 1: output differs: line 2 is 'UT: choices config 8 valid 8 preferred 7 retained 8', expected 'UT: choices config 8 valid 8 preferred 8 retained 8'
- `uC/test_config_object_alias_returns_shared_handles_replacements_and_present_null`: 不一致 (fail) — output differs (exit 1): line 1 is missing, expected 'UT: config_object exact_type 1 handles 1 present_null 1'
- `uC/test_config_string_alias_shares_selected_updates_and_preserves_a_peer`: 不一致 (fail) — output differs (exit 1): line 1 is missing, expected 'UT: config_string exact_type 1 shared_empty 1 peer 1'
- `uC/test_config_wrapper_alias_preserves_live_factory_proxy_handles_and_replacement`: 不一致 (fail) — output differs (exit 1): line 1 is missing, expected 'UT: config_wrapper exact_type 1 handles 1 distinct 1'
- `uC/test_fourstate_config_db_values_117`: 不一致 (fail) — output differs (exit 1): line 1 is missing, expected 'UT: narrow found 1 same 1'

## Kirima UVM 修正版と Accellera UVM の比較

各行は Accellera UVM 2020.3.2 と Kirima UVM v2020.3.2-2 (fix) で同じテストを測定した最新の組です。期待値は規格から導いたもので、版によりません。最後の列は、固定版で「Accellera UVM 実装」または「規格解釈」に分類した不一致のうち、UVM v2020.3.2-2 (fix)では一致したテストの数です。前の配布版を付けたシミュレータは、まだ v2020.3.2-2 (fix) で実行していません。

| 実行 (UTC) | シミュレータ | テスト数 | 両方で一致 | v2020.3.2-2 (fix)だけで一致 | 2020.3.2だけで一致 | どちらでも不一致 | 実装・規格解釈の不一致のうちv2020.3.2-2 (fix)で一致 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [2027-01-01 23:55](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53209349541) | kirimasim | 2829 | 2376 | 336 | 0 | 117 | 336 / 392 |
| [2027-01-01 23:55](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53209349541) | iverilog-uvm | 2829 | 2254 | 322 | 0 | 253 | 322 / 381 |
| [2027-01-01 23:55](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53209349541) | xezim | 2829 | 2366 | 307 | 0 | 156 | 307 / 371 |
| [2026-12-31 16:17](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52739868815) | verilator (v2020.3.2-1) | 2821 | 2351 | 327 | 0 | 143 | 0 / 0 |
| [2026-12-31 03:05](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52752825865) | lyra (v2020.3.2-1) | 2829 | 2367 | 335 | 0 | 127 | 335 / 389 |

kirimasim、v2020.3.2-2 (fix)だけで一致（336件）: `u01/test_case_sensitive_field_0_101`, `u01/test_case_sensitive_field_1_101`, `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_port_relationship_checks_default_off_and_explicit_zero_allow_remote_providers`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin`、ほか306件

iverilog-uvm、v2020.3.2-2 (fix)だけで一致（322件）: `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_port_relationship_checks_default_off_and_explicit_zero_allow_remote_providers`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin`, `u06/test_report_catcher_message_handle_mutations_are_live_in_tail_and_caller`, `u06/test_report_handler_reset_clears_only_target_pair_action`、ほか292件

xezim、v2020.3.2-2 (fix)だけで一致（307件）: `u01/test_case_sensitive_field_0_101`, `u01/test_case_sensitive_field_1_101`, `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin`, `u06/test_report_catcher_message_handle_mutations_are_live_in_tail_and_caller`、ほか277件

verilator、v2020.3.2-1 (fix)だけで一致（327件）: `u01/test_case_sensitive_field_0_101`, `u01/test_case_sensitive_field_1_101`, `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_port_relationship_checks_default_off_and_explicit_zero_allow_remote_providers`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin`、ほか297件

lyra、v2020.3.2-1 (fix)だけで一致（335件）: `u01/test_case_sensitive_field_0_101`, `u01/test_case_sensitive_field_1_101`, `u01/test_case_sensitive_sequence_0_101`, `u01/test_case_sensitive_sequence_1_101`, `u01/test_inherited_api_component_0_99`, `u01/test_inherited_api_component_1_99`, `u05/test_canonical_time_decrements_follow_declared_units_and_defaults`, `u05/test_canonical_time_names_follow_declared_units_and_defaults`, `u05/test_field_op_accessors_report_errors_after_flush`, `u05/test_field_op_accessors_report_errors_before_set`, `u05/test_field_op_rejects_combined_pack_unpack_flags`, `u05/test_field_operation_hook_enabled_after_flush_before_next_set`, `u05/test_field_operation_hook_enabled_before_first_set`, `u05/test_object_active_policy_get_uses_the_standard_public_interface`, `u05/test_object_active_policy_lifo_uses_the_standard_public_interface`, `u05/test_object_active_policy_pop_uses_the_standard_public_interface`, `u05/test_object_active_policy_push_null_uses_the_standard_public_interface`, `u05/test_port_base_declared_default_and_explicit_interface_types_preserve_hierarchy`, `u05/test_port_base_preserves_names_parents_and_each_interface_role`, `u05/test_port_relationship_checks_default_off_and_explicit_zero_allow_remote_providers`, `u05/test_transaction_disable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_disable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_disabled_recording_returns_zero_before_during_and_after_execution`, `u05/test_transaction_enable_recording_reports_error_after_accept_before_end`, `u05/test_transaction_enable_recording_reports_error_after_begin_before_end`, `u05/test_transaction_explicit_deep_recording_links_the_selected_recorder_handle`, `u05/test_transaction_is_inactive_before_first_begin`, `u05/test_transaction_recording_handle_matches_the_open_recorder_and_clears_after_end`, `u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter`, `u06/test_report_catcher_exposes_the_supplied_preformed_message_and_current_origin`、ほか305件


## kirimasimの立ち上げ段階別

各テストには、使うUVMの部分に応じた[立ち上げ段階](https://github.com/kurochan001/kirimasim-uvm-tests/blob/801e229d38be1baf1316bdf72c49604f139ee6c3/docs/kirimasim-stages.ja.md)（0：uvm_pkgだけ〜6：register層）があります。各セルは一致数／結果の件数です。

![kirimasimの立ち上げ段階別の一致テスト数](charts/stages.ja.svg?v=20270101T235527)

## 章・附属書別

テストのディレクトリは IEEE 1800.2-2020 の章または附属書ごとです（u05 は第5章、uB は附属書B）。各セルは一致数／結果の件数です。

![章・附属書別の一致テスト数](charts/chapters.ja.svg?v=20270101T235527)

## 多い理由

各シミュレータの最新結果で、2件以上のテストに共通する理由を多い順に示します。実装と規格解釈の不一致は原因の記録で説明しているため、ここでは除きます。全テストのステータスは `latest/<simulator>.json` に、全理由はワークフロー実行のジョブログにあります。

### kirimasim + Kirima fix

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs (exit 2): error: too many arguments provided to function-like macro` | 6 |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `output differs: line 1 is 'UT: heartbeat92 disabled_selected 0', expected 'UT: heartbeat92 disabled_selected 1'` | 2 |
| `output differs: line 2 is 'UT: helper_override 1 correct 0', expected 'UT: helper_override 1 correct 1'` | 2 |
| `output differs: line 3 is missing, expected 'UT: fifo_external after_observation 1 one_transfer 1'` | 2 |
| `output differs: line 4 is 'UT: vcb86 present 1 pre_order 0 post_order 1', expected 'UT: vcb86 present 1 pre_order 1 post_order 1'` | 2 |

### iverilog-uvm

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `compilation failed: tests/uB/helpers94_event/event_fixture94.svh:40: error: Class packet94 has no property active.` | 2 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 6 is 'UT: round 1 released survivor 0 victims 1 waiters 0 peer 1', expected 'UT: round 1 released survivor 1 victims 1 waiters 0 peer 1'` | 2 |
| `the design was accepted, but it is illegal` | 2 |

### iverilog-uvm + Kirima fix

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `compilation failed: tests/uB/helpers94_event/event_fixture94.svh:40: error: Class packet94 has no property active.` | 2 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 1 is 'UT: heartbeat92 disabled_selected 0', expected 'UT: heartbeat92 disabled_selected 1'` | 2 |
| `output differs: line 2 is 'UT: helper_override 1 correct 0', expected 'UT: helper_override 1 correct 1'` | 2 |
| `output differs: line 3 is missing, expected 'UT: fifo_external after_observation 1 one_transfer 1'` | 2 |
| `output differs: line 4 is 'UT: vcb86 present 1 pre_order 0 post_order 1', expected 'UT: vcb86 present 1 pre_order 1 post_order 1'` | 2 |
| `output differs: line 6 is 'UT: round 1 released survivor 0 victims 1 waiters 0 peer 1', expected 'UT: round 1 released survivor 1 victims 1 waiters 0 peer 1'` | 2 |
| `the design was accepted, but it is illegal` | 2 |

### xezim

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `the design was accepted, but it is illegal` | 5 |
| `output differs: line 1 is 'UT: paths79 cartesian 0', expected 'UT: paths79 cartesian 1'` | 2 |
| `output differs: line 2 is 'UT: responses alpha beta  reusable 1 empty 0', expected 'UT: responses alpha beta beta reusable 1 empty 1'` | 2 |
| `output differs: line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...` | 2 |

### xezim + Kirima fix

| 不一致 (fail)の理由 | テスト数 |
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

| 未対応 (unsupported)の理由 | テスト数 |
| --- | ---: |
| `the '%u' conversion is not yet supported` | 4 |
| `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` | 2 |

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `compilation failed: tests/u16/helpers93_table/table_fixture93.svh:31:23: error: cannot mix strings and integers in a concatenation (use a cast if this is desire` | 2 |

### lyra + Kirima fix (v2020.3.2-1)

| 未対応 (unsupported)の理由 | テスト数 |
| --- | ---: |
| `the '%u' conversion is not yet supported` | 4 |
| `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` | 2 |

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `compilation failed: tests/u16/helpers93_table/table_fixture93.svh:31:23: error: cannot mix strings and integers in a concatenation (use a cast if this is desire` | 2 |
| `output differs: line 1 is 'UT: heartbeat92 disabled_selected 0', expected 'UT: heartbeat92 disabled_selected 1'` | 2 |
| `output differs: line 2 is 'UT: helper_override 1 correct 0', expected 'UT: helper_override 1 correct 1'` | 2 |
| `output differs: line 3 is missing, expected 'UT: fifo_external after_observation 1 one_transfer 1'` | 2 |
| `output differs: line 4 is 'UT: vcb86 present 1 pre_order 0 post_order 1', expected 'UT: vcb86 present 1 pre_order 1 post_order 1'` | 2 |

## シミュレータごとの推移

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20270101T235527)

![kirimasim + Kirima fix：ステータス別の結果](charts/status-kirimasim@2020.3.2-kirima-2-fix.ja.svg?v=20270101T235527)

![iverilog-uvm：ステータス別の結果](charts/status-iverilog-uvm.ja.svg?v=20270101T235527)

![iverilog-uvm + Kirima fix：ステータス別の結果](charts/status-iverilog-uvm@2020.3.2-kirima-2-fix.ja.svg?v=20270101T235527)

![xezim：ステータス別の結果](charts/status-xezim.ja.svg?v=20270101T235527)

![xezim + Kirima fix：ステータス別の結果](charts/status-xezim@2020.3.2-kirima-2-fix.ja.svg?v=20270101T235527)

![Verilator：ステータス別の結果](charts/status-verilator.ja.svg?v=20270101T235527)

![Verilator + Kirima fix (v2020.3.2-1)：ステータス別の結果](charts/status-verilator@2020.3.2-kirima-2-fix.ja.svg?v=20270101T235527)

![lyra：ステータス別の結果](charts/status-lyra.ja.svg?v=20270101T235527)

![lyra + Kirima fix (v2020.3.2-1)：ステータス別の結果](charts/status-lyra@2020.3.2-kirima-2-fix.ja.svg?v=20270101T235527)

## 最近の実行

各シミュレータの一致したテスト数と、その前回の実行からの増減です。ビルドは変わったときに表示します。

| 実行 (UTC) | スイート | テスト数 | kirimasim | kirimasim + Kirima fix | iverilog-uvm | iverilog-uvm + Kirima fix | xezim | xezim + Kirima fix | Verilator | Verilator + Kirima fix (v2020.3.2-1) | lyra | lyra + Kirima fix (v2020.3.2-1) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2027-01-01 23:55](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53209349541) | [`801e229`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 2829 | 2376 `cd0e5b533` | 2712 `cd0e5b533` | 2254 | 2576 | 2366 (+76 −6) `f54a4eea7` | 2673 `f54a4eea7` | — | — | — | — |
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

## ファイル

- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・段階別・章別の件数、多い理由、結果が変わったテストを保存します。
- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストのステータス。次回実行の比較元になります。
- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。
- `charts/*.svg`: 上記の図。日本語版は `.ja.svg` です。`charts/summary.ja.svg` は `main` の README.ja.md にも表示されます。
