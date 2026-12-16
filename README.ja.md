# kirimasim-uvm-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、最新の kirimasim、iverilog-uvm、Xezim をソースからビルドし、`main` の全テストを固定版の UVM 2020.3.2 ライブラリで、DPI を使わずに実行して、結果を `history.json` に追加し、以下の図を描きます。ローカル実行の結果も取り込むことができ、`local` と表示します。

固定版ライブラリは、2026-12-14 の実行から UVM 2020.3.2 です。それより前の実行は UVM 2020.3.1 を使いました。固定版と違う版で測った行には、その版を記します。

最新の実行: 2026-12-16 12:59 UTC、スイートのコミット [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa)、テスト2826件。

![各シミュレータの最新結果](charts/summary.ja.svg?v=20261216T125944)

## シミュレータごとの最新結果

各行には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があり、古い結果の日時はそのまま保持します。

workflowが緑でも全テストが一致したわけではありません。また一致は、規格から導いた期待値との照合であり、規格適合の証明ではありません。件数を比べる前に[結果の読み方](https://github.com/kurochan001/kirimasim-uvm-tests/blob/6be5a233eff8d24d9d62998be8615f474d9c81aa/docs/reading-guide.ja.md#結果を読む)と[各ステータスの意味](https://github.com/kurochan001/kirimasim-uvm-tests/blob/6be5a233eff8d24d9d62998be8615f474d9c81aa/docs/faq.ja.md#q5-passfailknownunsupportedはどう違いますか)を読んでください。「実行」は設計を実行して期待どおりの行を出力した一致、「拒否」は不正な設計をコンパイラが期待どおりの診断で拒否した一致です。未対応には、シミュレータが未対応と報告した構文と、runnerがDPIを渡さないため実行しないDPI必須のテスト（括弧内）を数えます。

**Fail 合計**には3区分すべてを含めます。各行の測定時点の[原因の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/6be5a233eff8d24d9d62998be8615f474d9c81aa/docs/known-differences.ja.md#既知差分の原因)に従い、失敗したテストを「Accellera UVM 実装」（`library`）、「規格解釈」（`interpretation`）、「その他の不一致」に分けます。その他には未分類や実行条件に依存するものも含まれ、件数だけでシミュレータの不具合とは判断できません。旧集計で実装と規格解釈の合算値だけが残る場合はその値を示します。「—」は個別の集計がないことを示します。

| シミュレータ | ビルド | 実行 (UTC) | スイート | seed | 一致 | 実行 / 拒否 | Fail 合計 | Accellera UVM 実装 | 規格解釈 | 実装＋解釈（旧集計） | その他の不一致 | 既知の差異 | 未対応（うちDPIが必要） |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.6.2 (commit dd31846ae547), built with GNU 13.3.0, [`dd31846ae`](https://github.com/kurochan001/kirimasim/commit/dd31846ae5478205726ec67747fafb3d396b7a4b) | 2026-12-16 10:24 | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 既定 | 2277 (80.6%) | 2178 / 99 | 379 | 314 | 65 | — | 0 | 0 | 170 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (284dde06), [`284dde06c`](https://github.com/dsellerbrock/iverilog-uvm/commit/284dde06c902d540049e35bc21b4ebd0a2d2d0db) | 2026-12-16 10:24 | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 1, 73 | 2249 (79.6%) | 2247 / 2 | 516 | 319 | 61 | — | 136 | 0 | 61 (61) |
| xezim | xezim version 0.11.7 (git 779fd16), [`779fd160c`](https://github.com/aionhw/xezim/commit/779fd160cc0eaf274872bfc22d5ddafd8c8d49bd) | 2026-12-16 10:24 | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 1, 73 | 2244 (79.4%) | 2224 / 20 | 521 | 311 | 57 | — | 153 | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-14 12:04 | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 1, 73 | 2350 (83.4%) | 2255 / 95 | 0 | 0 | 0 | — | 0 | 468 | 0 (0) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | 既定 | 2359 (83.5%) | 2260 / 99 | 400 | — | — | 388 | 12 | 0 | 67 (61) |
| Ghost | private build 9907f8ca59de | 2026-12-16 12:59 (local) | [`6be5a23`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6be5a233eff8d24d9d62998be8615f474d9c81aa) | 1, 73 | 2432 (86.1%) | 2333 / 99 | 394 | 327 | 65 | — | 2 | 0 | 0 (0) |

iverilog-uvm は、Icarus Verilog に UVM 対応を加えた別のフォークです。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Xezim も、seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Verilator 5.054 は oracle のタグが指す固定版です。Verilator で一致したテストにタグを付けているので、その一致数は独立した測定ではなく基準です。結果は、毎週の Regression の最新の全体実行で 2 値のテストを seed 1 と 73 で実行したものです。一致しない spec のみのテストは既知の差異とし、4 値のテスト 8 件は実行しません。

Lyra は夜間実行では動かせません。x86-64 の Linux が必要で、全テストの実行には 16 件ずつ並行して 4 時間 40 分かかりました。結果はローカル実行のもので、local と表示します。Lyra にはシードを指定するオプションがないため、各テストを既定のシードで1 回実行しました。

Ghost は、別名で参加している未公開のシミュレータで、その実行ファイルは夜間実行の runner では動かせません。結果は、実行の時点の固定版ライブラリを使ったローカル実行のもので、local と表示します。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20261216T125944)

![一致したテストの割合](charts/rate.ja.svg?v=20261216T125944)

## 最新の実行での変化

同じシミュレータの前回の実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストは「最近の実行」の表で数えます。

### Ghost

新たに一致（93件）: `u05/test_field_op_rejects_combined_copy_compare_flags`, `u05/test_field_op_repeated_set_rejects_different_operation`, `u05/test_field_op_repeated_set_rejects_same_operation`, `u06/test_report_catcher_concrete_subclass_must_implement_catch`, `u06/test_report_catcher_error_helper_bypasses_both_catching_callbacks`, `u06/test_report_server_used_severity_set_replaces_caller_queue_without_order_assumptions`, `u07/test_database_concrete_subclass_must_implement_do_close_db`, `u07/test_database_concrete_subclass_must_implement_do_establish_link`, `u07/test_database_concrete_subclass_must_implement_do_open_db`, `u07/test_database_concrete_subclass_must_implement_do_open_stream`, `u07/test_link_concrete_subclass_must_implement_do_get_lhs`, `u07/test_link_concrete_subclass_must_implement_do_get_rhs`, `u07/test_link_concrete_subclass_must_implement_do_set_lhs`, `u07/test_link_concrete_subclass_must_implement_do_set_rhs`, `u09/test_function_phase_count_query_reports_error`, `u09/test_function_phase_rejects_raise_and_drop_objections`, `u09/test_run_phase_timeout_reports_fatal_at_the_locked_absolute_limit`, `u10/test_heartbeat_rejects_a_different_running_event_but_accepts_it_after_stop`, `u12/test_tlm2_blocking_target_socket_connect_reports_error_for_each_forbidden_call`, `u12/test_tlm2_nonblocking_target_socket_connect_reports_error_for_each_forbidden_call`, `u13/test_subscriber_concrete_subclass_must_implement_write`, `u14/test_sequence_response_queue_overflow_reports_error`, `u16/test_packer_unpack_object_rejects_nonnull_into_null`, `u16/test_packer_unpack_object_rejects_null_into_nonnull`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field_int`, `u16/test_recorder_concrete_subclass_must_implement_do_record_field_real`, `u16/test_recorder_concrete_subclass_must_implement_do_record_generic`, `u16/test_recorder_concrete_subclass_must_implement_do_record_string`, `u16/test_recorder_concrete_subclass_must_implement_do_record_time`, `u18/test_block_update_writes_changed_local_and_nested_registers_and_skips_clean_values`, `u18/test_mam_policy_contradiction_then_repair_0_90`, `u18/test_mam_policy_contradiction_then_repair_1_90`, `u18/test_mam_reconfigure_expand_request_115`, `u18/test_mam_reconfigure_expand_reserve_115`, `u18/test_mam_reconfigure_shrink_request_115`, `u18/test_mam_reconfigure_shrink_reserve_115`, `u18/test_memory_manager_rejects_overlap_and_accepts_an_adjacent_region`, `u18/test_memory_manager_rejects_reservations_outside_its_address_range`, `u18/test_reg_hdl_whole_vs_split_direct_read_16_79`, `u18/test_reg_hdl_whole_vs_split_direct_read_40_79`, `u18/test_reg_hdl_whole_vs_split_peek_control_16_79`, `u18/test_reg_hdl_whole_vs_split_peek_control_40_79`, `u18/test_vreg_allocate_cannot_replace_a_static_implementation`, `u18/test_vreg_allocate_returns_null_when_its_policy_has_no_free_start`, `u18/test_vreg_dynamic_implementation_rejects_an_overlapping_destination`, `u18/test_vreg_static_implementation_cannot_be_released_dynamically`, `u19/test_hdl_deposit_sets_only_the_selected_variable_and_reports_missing_paths`, `u19/test_hdl_force_time_default_time_delegates_to_deposit_without_force_or_release`, `u19/test_hdl_force_time_explicit_zero_time_delegates_to_deposit_without_force_or_release`, `u19/test_hdl_read_returns_actual_wide_storage_without_modifying_either_variable`, `u19/test_reg_adapter_concrete_subclass_must_implement_bus2reg`, `u19/test_reg_adapter_concrete_subclass_must_implement_reg2bus`, `uC/test_resource_base_concrete_extension_must_implement_the_pure_type_handle_hook`, `uE/test_hdl_path_sequence_accepts_an_accessible_default_abstraction_without_advancing_time`, `uE/test_hdl_path_sequence_uses_an_explicit_abstraction_instead_of_the_invalid_default`, `uE/test_hdl_path_sequence_uses_the_block_default_abstraction_when_the_list_is_empty`, `uF/test_core_service_concrete_extension_must_implement_get_component_visitor`, `uF/test_core_service_concrete_extension_must_implement_get_default_comparer`, `uF/test_core_service_concrete_extension_must_implement_get_default_copier`, `uF/test_core_service_concrete_extension_must_implement_get_default_packer`, `uF/test_core_service_concrete_extension_must_implement_get_default_printer`, `uF/test_core_service_concrete_extension_must_implement_get_default_tr_database`, `uF/test_core_service_concrete_extension_must_implement_get_factory`, `uF/test_core_service_concrete_extension_must_implement_get_global_seed`, `uF/test_core_service_concrete_extension_must_implement_get_phase_max_ready_to_end`, `uF/test_core_service_concrete_extension_must_implement_get_report_server`, `uF/test_core_service_concrete_extension_must_implement_get_resource_pool`, `uF/test_core_service_concrete_extension_must_implement_get_resource_pool_default_precedence`, `uF/test_core_service_concrete_extension_must_implement_get_root`, `uF/test_core_service_concrete_extension_must_implement_get_uvm_seeding`, `uF/test_core_service_concrete_extension_must_implement_set_component_visitor`, `uF/test_core_service_concrete_extension_must_implement_set_default_comparer`, `uF/test_core_service_concrete_extension_must_implement_set_default_copier`, `uF/test_core_service_concrete_extension_must_implement_set_default_packer`, `uF/test_core_service_concrete_extension_must_implement_set_default_printer`, `uF/test_core_service_concrete_extension_must_implement_set_default_tr_database`, `uF/test_core_service_concrete_extension_must_implement_set_factory`, `uF/test_core_service_concrete_extension_must_implement_set_phase_max_ready_to_end`, `uF/test_core_service_concrete_extension_must_implement_set_report_server`, `uF/test_core_service_concrete_extension_must_implement_set_resource_pool`, `uF/test_core_service_concrete_extension_must_implement_set_resource_pool_default_precedence`, `uF/test_core_service_concrete_extension_must_implement_set_uvm_seeding`, `uF/test_enum_state_error_count_continuation_84`, `uF/test_root_extension_construction_requires_fatal_88`, `uF/test_root_extension_fatal_positive_time_control_88`, `uF/test_root_guard_build_before_start_control_88`, `uF/test_traversal_decl_adapter_missing_accept_requires_compile_rejection`, `uF/test_traversal_decl_proxy_missing_children_requires_compile_rejection`, `uF/test_visitor_concrete_subclass_must_implement_visit`, `uG/test_command_vpi_plusargs_exclude_dash_arguments_and_replace_caller_contents`, `uG/test_command_vpi_singleton_and_all_arguments_preserve_supplied_membership`, `uG/test_command_vpi_uvm_arguments_accept_mixed_case_keywords_and_both_prefixes`


## kirimasimの立ち上げ段階別

各テストには、使うUVMの部分に応じた[立ち上げ段階](https://github.com/kurochan001/kirimasim-uvm-tests/blob/6be5a233eff8d24d9d62998be8615f474d9c81aa/docs/kirimasim-stages.ja.md)（0：uvm_pkgだけ〜6：register層）があります。各セルは一致数／結果の件数です。

![kirimasimの立ち上げ段階別の一致テスト数](charts/stages.ja.svg?v=20261216T125944)

## 章・附属書別

テストのディレクトリは IEEE 1800.2-2020 の章または附属書ごとです（u05 は第5章、uB は附属書B）。各セルは一致数／結果の件数です。

![章・附属書別の一致テスト数](charts/chapters.ja.svg?v=20261216T125944)

## 多い理由

各シミュレータの最新結果で、2件以上のテストに共通する理由を多い順に示します。実装と規格解釈の不一致は原因の記録で説明しているため、ここでは除きます。全テストのステータスは `latest/<simulator>.json` に、全理由はワークフロー実行のジョブログにあります。

### kirimasim

| 未対応 (unsupported)の理由 | テスト数 |
| --- | ---: |
| `associative array assignment pattern or user-defined default (not implemented yet)` | 42 |
| `class built-in method 'pre_randomize' (not implemented yet)` | 28 |
| `comparison of these types (not implemented yet)` | 18 |
| `dynamic container value of this expression kind (not implemented yet)` | 9 |
| `assignment of this unpacked array value (not implemented yet)` | 6 |
| `a class property as a ref argument of a task (not implemented yet)` | 2 |
| `aggregate assignment target (not implemented yet)` | 2 |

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
| `output differs: line 2 is 'UT: responses \x01 \x01 \x01 reusable 1 empty 1', expected 'UT: responses alpha beta beta reusable 1 empty 1'` | 2 |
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

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20261216T125944)

![iverilog-uvm：ステータス別の結果](charts/status-iverilog-uvm.ja.svg?v=20261216T125944)

![xezim：ステータス別の結果](charts/status-xezim.ja.svg?v=20261216T125944)

![Verilator：ステータス別の結果](charts/status-verilator.ja.svg?v=20261216T125944)

![lyra (UVM 2020.3.1)：ステータス別の結果](charts/status-lyra.ja.svg?v=20261216T125944)

![Ghost：ステータス別の結果](charts/status-ghost.ja.svg?v=20261216T125944)

## 最近の実行

各シミュレータの一致したテスト数と、その前回の実行からの増減です。ビルドは変わったときに表示します。

| 実行 (UTC) | スイート | テスト数 | kirimasim | iverilog-uvm | xezim | Verilator | lyra (UVM 2020.3.1) | Ghost |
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

## ファイル

- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・段階別・章別の件数、多い理由、結果が変わったテストを保存します。
- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストのステータス。次回実行の比較元になります。
- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。
- `charts/*.svg`: 上記の図。日本語版は `.ja.svg` です。`charts/summary.ja.svg` は `main` の README.ja.md にも表示されます。
