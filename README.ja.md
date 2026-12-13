# kirimasim-uvm-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、最新の kirimasim、iverilog-uvm、Xezim をソースからビルドし、`main` の全テストを固定版の UVM 2020.3.1 ライブラリで、DPI を使わずに実行して、結果を `history.json` に追加し、以下の図を描きます。ローカル実行の結果も取り込むことができ、`local` と表示します。

最新の実行: 2026-12-13 08:02 UTC、スイートのコミット [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd)、テスト2826件、[ワークフロー実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49077712605)。

![各シミュレータの最新結果](charts/summary.ja.svg?v=20261213T080228)

## シミュレータごとの最新結果

各行には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があり、古い結果の日時はそのまま保持します。

workflowが緑でも全テストが一致したわけではありません。また一致は、規格から導いた期待値との照合であり、規格適合の証明ではありません。件数を比べる前に[結果の読み方](https://github.com/kurochan001/kirimasim-uvm-tests/blob/69202e8ead5ca5eac90b30481bd1e756230bbadd/docs/reading-guide.ja.md#結果を読む)と[各ステータスの意味](https://github.com/kurochan001/kirimasim-uvm-tests/blob/69202e8ead5ca5eac90b30481bd1e756230bbadd/docs/faq.ja.md#q5-passfailknownunsupportedはどう違いますか)を読んでください。「実行」は設計を実行して期待どおりの行を出力した一致、「拒否」は不正な設計をコンパイラが期待どおりの診断で拒否した一致です。未対応には、シミュレータが未対応と報告した構文と、runnerがDPIを渡さないため実行しないDPI必須のテスト（括弧内）を数えます。不一致の括弧内は固定版ライブラリが原因の不一致で、[原因の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/69202e8ead5ca5eac90b30481bd1e756230bbadd/docs/known-differences.ja.md#既知差分の原因)で原因がlibraryまたはinterpretationのテストです。固定版UVM 2020.3.1そのものが、どのシミュレータでも期待値に届かないようにしているため、シミュレータの測定にはなりません。残りの不一致がシミュレータを測ります。

| シミュレータ | ビルド | 実行 (UTC) | スイート | seed | 一致 | 実行 / 拒否 | 不一致（うち固定版ライブラリが原因） | 未対応（うちDPIが必要） |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.6.1 (commit 2772e55f5980), built with GNU 13.3.0, [`2772e55f5`](https://github.com/kurochan001/kirimasim/commit/2772e55f59805d366c3e7621301860683f3605ea) | 2026-12-13 08:02 | [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd) | 既定 | 2270 (80.3%) | 2171 / 99 | 386 (382) | 170 (61) |
| kirimasim (UVM 2020.3.2) | kirimasim 0.6.1 (commit 2772e55f5980), built with GNU 13.3.0, [`2772e55f5`](https://github.com/kurochan001/kirimasim/commit/2772e55f59805d366c3e7621301860683f3605ea) | 2026-12-13 08:02 | [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd) | 既定 | 2274 (80.5%) | 2175 / 99 | 382 (0) | 170 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (a5c63134), [`a5c63134f`](https://github.com/dsellerbrock/iverilog-uvm/commit/a5c63134f3101c1d8a5047322c424a7243c5f24c) | 2026-12-13 08:02 | [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd) | 1, 73 | 2246 (79.5%) | 2244 / 2 | 519 (383) | 61 (61) |
| iverilog-uvm (UVM 2020.3.2) | Icarus Verilog version 13.0 (devel) (a5c63134), [`a5c63134f`](https://github.com/dsellerbrock/iverilog-uvm/commit/a5c63134f3101c1d8a5047322c424a7243c5f24c) | 2026-12-13 08:02 | [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd) | 1, 73 | 2249 (79.6%) | 2247 / 2 | 516 (0) | 61 (61) |
| xezim | xezim version 0.11.7 (git 22a8ad2), [`22a8ad2f6`](https://github.com/aionhw/xezim/commit/22a8ad2f6ca8a3b83fd0f1bd8e95ef6363cade7b) | 2026-12-13 08:02 | [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd) | 1, 73 | 2218 (78.5%) | 2198 / 20 | 547 (371) | 61 (61) |
| lyra | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | 既定 | 2359 (83.5%) | 2260 / 99 | 400 (388) | 67 (61) |
| Ghost | private build bab5ba40edd9 | 2026-12-04 07:57 (local) | [`10bdfbb`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/10bdfbbe3ab98a34d7036bd93a5d24da64068dcd) | 1, 73 | 2333 (82.6%) | 2283 / 50 | 493 (393) | 0 (0) |

（UVM 2020.3.2）と付いた行は、同じテストを固定版の2020.3.1ではなくUVM 2020.3.2で実行した結果です（tools/run_with_uvm.py）。期待値と原因の記録は固定版のものなので、不一致を原因で分けていません。版による違いは[下の比較](#uvm-202032と固定版の比較)にあります。

iverilog-uvm は、Icarus Verilog に UVM 対応を加えた別のフォークです。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Xezim も、seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Lyra は夜間実行では動かせません。x86-64 の Linux が必要で、全テストの実行には 16 件ずつ並行して 4 時間 40 分かかりました。結果はローカル実行のもので、local と表示します。Lyra にはシードを指定するオプションがないため、各テストを既定のシードで1 回実行しました。

Ghost は、別名で参加している未公開のシミュレータで、その実行ファイルは夜間実行の runner では動かせません。結果は固定版ライブラリを使ったローカル実行のもので、local と表示します。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20261213T080228)

![一致したテストの割合](charts/rate.ja.svg?v=20261213T080228)

## 最新の実行での変化

同じシミュレータの前回の実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストは「最近の実行」の表で数えます。

### xezim

新たに一致（7件）: `u14/test_create_item_rejects_calls_from_external_module_scope`, `u18/test_reg_coverage_add_coverage_protected_external_80`, `u18/test_reg_coverage_build_coverage_protected_external_80`, `uB/test_field_macro_constant_property_is_not_a_legal_data_operation_argument`, `uE/test_builtin_bit_bash_protected_child_rejects_external_access`, `uE/test_builtin_memory_walk_protected_child_rejects_external_access`, `uF/test_root_direct_construction_is_nonpublic_88`

## UVM 2020.3.2と固定版の比較

同じ夜（2026-12-13）に、同じテストを固定版のUVM 2020.3.1とUVM 2020.3.2で実行した結果の比較です。期待値は規格から導いたもので、版によりません。最後の列は、原因の記録で固定版が原因とされる不一致のうち、UVM 2020.3.2では一致したテストの数です。

| シミュレータ | テスト数 | 両方で一致 | 2020.3.2だけで一致 | 2020.3.1だけで一致 | どちらでも不一致 | 固定版が原因の不一致のうち2020.3.2で一致 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | 2826 | 2267 | 7 | 3 | 549 | 7 / 382 |
| iverilog-uvm | 2826 | 2243 | 6 | 3 | 574 | 6 / 383 |

kirimasim、2020.3.2だけで一致（7件）: `u01/test_case_sensitive_register_0_101`, `u01/test_case_sensitive_register_1_101`, `u18/test_block_name_lookup_uses_simple_descendant_names_and_excludes_external_roots`, `u18/test_block_register_name_lookup_prefers_local_scope_and_finds_descendants`, `u18/test_mam_greedy_fresh_high_history_89`, `uF/test_run_test_callbacks_bracket_real_phasing_and_observe_core_lifecycle_states`, `uF/test_run_test_callbacks_without_deletion_observe_each_registered_hook_and_core_states`

kirimasim、2020.3.1だけで一致（3件）: `u05/test_field_op_rejects_combined_pack_unpack_flags`, `uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods`, `uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state`

iverilog-uvm、2020.3.2だけで一致（6件）: `u01/test_case_sensitive_register_0_101`, `u01/test_case_sensitive_register_1_101`, `u18/test_block_name_lookup_uses_simple_descendant_names_and_excludes_external_roots`, `u18/test_block_register_name_lookup_prefers_local_scope_and_finds_descendants`, `uF/test_run_test_callbacks_bracket_real_phasing_and_observe_core_lifecycle_states`, `uF/test_run_test_callbacks_without_deletion_observe_each_registered_hook_and_core_states`

iverilog-uvm、2020.3.1だけで一致（3件）: `u05/test_field_op_rejects_combined_pack_unpack_flags`, `uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods`, `uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state`


## kirimasimの立ち上げ段階別

各テストには、使うUVMの部分に応じた[立ち上げ段階](https://github.com/kurochan001/kirimasim-uvm-tests/blob/69202e8ead5ca5eac90b30481bd1e756230bbadd/docs/kirimasim-stages.ja.md)（0：uvm_pkgだけ〜6：register層）があります。各セルは一致数／結果の件数です。

![kirimasimの立ち上げ段階別の一致テスト数](charts/stages.ja.svg?v=20261213T080228)

## 章・附属書別

テストのディレクトリは IEEE 1800.2-2020 の章または附属書ごとです（u05 は第5章、uB は附属書B）。各セルは一致数／結果の件数です。

![章・附属書別の一致テスト数](charts/chapters.ja.svg?v=20261213T080228)

## 多い理由

各シミュレータの最新結果で、2件以上のテストに共通する理由を多い順に示します。全テストのステータスは `latest/<simulator>.json` に、全理由はワークフロー実行のジョブログにあります。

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

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs (exit 2): error: null class handle access [uvm_pkg @ 0ps]` | 3 |

### kirimasim (UVM 2020.3.2)

| 未対応 (unsupported)の理由 | テスト数 |
| --- | ---: |
| `associative array assignment pattern or user-defined default (not implemented yet)` | 42 |
| `class built-in method 'pre_randomize' (not implemented yet)` | 28 |
| `comparison of these types (not implemented yet)` | 18 |
| `dynamic container value of this expression kind (not implemented yet)` | 9 |
| `assignment of this unpacked array value (not implemented yet)` | 6 |
| `a class property as a ref argument of a task (not implemented yet)` | 2 |
| `aggregate assignment target (not implemented yet)` | 2 |

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs (exit 2): error: null class handle access [uvm_pkg @ 0ps]` | 14 |
| `output differs: line 2 is 'UT: wide_first transfer 0 count 2', expected 'UT: wide_first transfer 4 count 2'` | 12 |
| `output differs (exit 2): error: null class handle access [uvm_pkg @ 2000ps]` | 10 |
| `output differs (exit 2): error: no member named 'get_slices' in 'uvm_hdl_path_concat'` | 9 |
| `output differs (exit 2): error: no member named 'set_selection_mode' in 'library92'` | 8 |
| `output differs (exit 2): error: too many arguments provided to function-like macro` | 6 |
| `output differs: line 2 is 'UT: recorder_link_error present 0', expected 'UT: recorder_link_error present 1'` | 6 |
| `output differs (exit 2): error: value of type 'T' (aka 'uvm_sequence_item') cannot be assigned to type 'BUSTYPE' (aka 'packet88')` | 4 |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `output differs: line 1 is 'UT: p75_peer name 1 type 0 size 0', expected 'UT: p75_peer name 1 type 1 size 1'` | 4 |

### iverilog-uvm

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `compilation failed: tests/uB/helpers94_event/event_fixture94.svh:40: error: Class packet94 has no property active.` | 2 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 6 is 'UT: round 1 released survivor 0 victims 1 waiters 0 peer 1', expected 'UT: round 1 released survivor 1 victims 1 waiters 0 peer 1'` | 2 |
| `the design was accepted, but it is illegal` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### iverilog-uvm (UVM 2020.3.2)

| 不一致 (fail)の理由 | テスト数 |
| --- | ---: |
| `output differs: line 2 is 'UT: wide_first transfer 0 count 2', expected 'UT: wide_first transfer 4 count 2'` | 12 |
| `compilation failed: tests/u18/helpers79/hdl_views79.svh:12: error: Can't find task get_slices in class uvm_hdl_path_concat` | 8 |
| `compilation failed: tests/uF/helpers92_library/library_fixture92.svh:104: error: Can't find task set_selection_mode in class library92` | 8 |
| `output differs: line 2 is 'UT: recorder_link_error present 0', expected 'UT: recorder_link_error present 1'` | 6 |
| `compilation failed: third_party/uvm/2020.3.2/src/reg/uvm_reg_predictor.svh:142: error: class value is not assignment-compatible with the context type.` | 4 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `output differs: line 1 is 'UT: failed 1 preserved 0 used 0', expected 'UT: failed 1 preserved 1 used 0'` | 4 |
| `output differs: line 1 is 'UT: p75_peer name 1 type 0 size 0', expected 'UT: p75_peer name 1 type 1 size 1'` | 4 |
| `output differs: line 1 is 'UT: recording_interval error 0', expected 'UT: recording_interval error 1'` | 4 |
| `crashed (signal 6)` | 3 |

### xezim

| 不一致 (fail)の理由 | テスト数 |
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

### lyra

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
| `exit code 2, expected 0` | 34 |
| `output differs` | 17 |

## シミュレータごとの推移

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20261213T080228)

![kirimasim (UVM 2020.3.2)：ステータス別の結果](charts/status-kirimasim@2020.3.2.ja.svg?v=20261213T080228)

![iverilog-uvm：ステータス別の結果](charts/status-iverilog-uvm.ja.svg?v=20261213T080228)

![iverilog-uvm (UVM 2020.3.2)：ステータス別の結果](charts/status-iverilog-uvm@2020.3.2.ja.svg?v=20261213T080228)

![xezim：ステータス別の結果](charts/status-xezim.ja.svg?v=20261213T080228)

![lyra：ステータス別の結果](charts/status-lyra.ja.svg?v=20261213T080228)

![Ghost：ステータス別の結果](charts/status-ghost.ja.svg?v=20261213T080228)

## 最近の実行

各シミュレータの一致したテスト数と、その前回の実行からの増減です。ビルドは変わったときに表示します。

| 実行 (UTC) | スイート | テスト数 | kirimasim | kirimasim (UVM 2020.3.2) | iverilog-uvm | iverilog-uvm (UVM 2020.3.2) | xezim | lyra | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-13 08:02](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49077712605) | [`69202e8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/69202e8ead5ca5eac90b30481bd1e756230bbadd) | 2826 | 2270 `2772e55f5` | 2274 `2772e55f5` | 2246 | 2249 | 2218 (+7 −0) `22a8ad2f6` | — | — |
| [2026-12-12 10:01](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48952383796) | [`4babfa4`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/4babfa4e343e33d5d35cb3632587baf74fe38256) | 2826 | 2270 `331705983` | 2274 (+2175 −0) `331705983` | 2246 | 2249 | 2211 `d79a26a4f` | — | — |
| [2026-12-12 00:28](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48892443600) | [`8b89d2c`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8b89d2c8e3bcd16bc772f0b623cd678f8f4713e7) | 2826 | 2270 `8d6274134` | 99 `8d6274134` | 2246 | 2249 | — | — | — |
| [2026-12-11 22:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48876882951) | [`14e47d7`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/14e47d79b432c8e836e29e750f1063698dfd4a3a) | 2826 | 2270 `c52e6bc4a` | — | 2246 | 2249 `a5c63134f` | — | — | — |
| [2026-12-11 14:20](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253) | [`43d790d`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/43d790dfab6e1e6986fcd8f37f21ad3c036defbf) | 2826 | 2270 `da750929b` | — | 2246 `a5c63134f` | — | — | — | — |
| [2026-12-05 13:27](https://github.com/kurochan001/kirimasim-uvm-tests/blob/46da1e344c7ea394b001d0b6705bf8dfebef8f0d/docs/history.md#2026-12-05-lyra-over-every-input) (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | 2826 | — | — | — | — | — | 2359 `3bdf49ae8` | — |
| [2026-12-04 07:57](https://github.com/kurochan001/kirimasim-uvm-tests/blob/46da1e344c7ea394b001d0b6705bf8dfebef8f0d/docs/ghost-dual-handoff.md#december-4-full-library-mode-sweep) (local) | [`10bdfbb`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/10bdfbbe3ab98a34d7036bd93a5d24da64068dcd) | 2826 | — | — | — | — | — | — | 2333 `private build bab5ba40edd9` |

## ファイル

- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・段階別・章別の件数、多い理由、結果が変わったテストを保存します。
- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストのステータス。次回実行の比較元になります。
- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。
- `charts/*.svg`: 上記の図。日本語版は `.ja.svg` です。`charts/summary.ja.svg` は `main` の README.ja.md にも表示されます。
