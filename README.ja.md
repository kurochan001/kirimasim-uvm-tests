# kirimasim-uvm-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、最新の kirimasim、iverilog-uvm、Xezim をソースからビルドし、`main` の全テストを固定版の UVM 2020.3.2 ライブラリで、DPI を使わずに実行して、結果を `history.json` に追加し、以下の図を描きます。ローカル実行の結果も取り込むことができ、`local` と表示します。

固定版ライブラリは、2026-12-14 の実行から UVM 2020.3.2 です。それより前の実行は UVM 2020.3.1 を使いました。固定版と違う版で測った行には、その版を記します。

最新の実行: 2026-12-15 14:12 UTC、スイートのコミット [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da)、テスト2826件、[ワークフロー実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49546171914)。

![各シミュレータの最新結果](charts/summary.ja.svg?v=20261215T141230)

## シミュレータごとの最新結果

各行には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があり、古い結果の日時はそのまま保持します。

workflowが緑でも全テストが一致したわけではありません。また一致は、規格から導いた期待値との照合であり、規格適合の証明ではありません。件数を比べる前に[結果の読み方](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/reading-guide.ja.md#結果を読む)と[各ステータスの意味](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/faq.ja.md#q5-passfailknownunsupportedはどう違いますか)を読んでください。「実行」は設計を実行して期待どおりの行を出力した一致、「拒否」は不正な設計をコンパイラが期待どおりの診断で拒否した一致です。未対応には、シミュレータが未対応と報告した構文と、runnerがDPIを渡さないため実行しないDPI必須のテスト（括弧内）を数えます。不一致の括弧内は固定版ライブラリが原因の不一致で、[原因の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/known-differences.ja.md#既知差分の原因)で原因がlibraryまたはinterpretationのテストです。固定版UVM 2020.3.2そのものが、どのシミュレータでも期待値に届かないようにしているため、シミュレータの測定にはなりません。残りの不一致がシミュレータを測ります。

| シミュレータ | ビルド | 実行 (UTC) | スイート | seed | 一致 | 実行 / 拒否 | 不一致（うち固定版ライブラリが原因） | 既知の差異 | 未対応（うちDPIが必要） |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.6.1 (commit 0ded42c6a7b4), built with GNU 13.3.0, [`0ded42c6a`](https://github.com/kurochan001/kirimasim/commit/0ded42c6a7b468a0ccd0b77f33947da126d08c56) | 2026-12-15 14:12 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 既定 | 2277 (80.6%) | 2178 / 99 | 379 (378) | 0 | 170 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (3573b130), [`3573b1306`](https://github.com/dsellerbrock/iverilog-uvm/commit/3573b1306bc7074c67f22f496b6ed355ac856a69) | 2026-12-15 14:12 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 1, 73 | 2249 (79.6%) | 2247 / 2 | 516 (379) | 0 | 61 (61) |
| xezim | xezim version 0.11.7 (git 8621a14), [`8621a14fa`](https://github.com/aionhw/xezim/commit/8621a14fadd8a2324b434f22b18bdb474b2edbc5) | 2026-12-15 14:12 | [`244d3d8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/244d3d8f1e162b3d833046e7b0ecb387b97317da) | 1, 73 | 2244 (79.4%) | 2224 / 20 | 521 (367) | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-14 12:04 | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 1, 73 | 2350 (83.4%) | 2255 / 95 | 0 (0) | 468 | 0 (0) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`761b644`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/761b6441a1e37f4ff9e2feffbd5132a91df8e118) | 既定 | 2359 (83.5%) | 2260 / 99 | 400 (388) | 0 | 67 (61) |
| Ghost | private build bab5ba40edd9 | 2026-12-14 01:18 (local) | [`6f72b99`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/6f72b998c47ec72f12b3a610c6ecf1c701f73450) | 1, 73 | 2339 (82.8%) | 2288 / 51 | 487 (391) | 0 | 0 (0) |

iverilog-uvm は、Icarus Verilog に UVM 対応を加えた別のフォークです。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Xezim も、seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Verilator 5.054 は oracle のタグが指す固定版です。Verilator で一致したテストにタグを付けているので、その一致数は独立した測定ではなく基準です。結果は、毎週の Regression の最新の全体実行で 2 値のテストを seed 1 と 73 で実行したものです。一致しない spec のみのテストは既知の差異とし、4 値のテスト 8 件は実行しません。

Lyra は夜間実行では動かせません。x86-64 の Linux が必要で、全テストの実行には 16 件ずつ並行して 4 時間 40 分かかりました。結果はローカル実行のもので、local と表示します。Lyra にはシードを指定するオプションがないため、各テストを既定のシードで1 回実行しました。

Ghost は、別名で参加している未公開のシミュレータで、その実行ファイルは夜間実行の runner では動かせません。結果は、実行の時点の固定版ライブラリを使ったローカル実行のもので、local と表示します。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20261215T141230)

![一致したテストの割合](charts/rate.ja.svg?v=20261215T141230)

## 最新の実行での変化

同じシミュレータの前回の実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストは「最近の実行」の表で数えます。

### kirimasim

新たに一致（3件）: `u18/test_block_unregister_removes_one_maps_registers_and_memories_and_preserves_another_map`, `u18/test_block_unregister_removes_virtual_registers_backed_by_the_selected_maps_memory`, `u18/test_map_unregister_disassociates_registers_memories_and_submaps_without_touching_a_peer`

一致しなくなったテスト（1件）:

- `u18/test_mam_greedy_fresh_high_history_89`: 不一致 (fail) — output differs: line 3 is 'UT: mam89 mam_greedy_fresh_high_history trial 2 controls ...', expected 'UT: mam89 mam_greedy_fresh_high_history trial 2 controls ...'

### iverilog-uvm

一致しなくなったテスト（1件）:

- `u06/test_report_server_used_severity_set_replaces_caller_queue_without_order_assumptions`: 不一致 (fail) — crashed (signal 11)

### xezim

新たに一致（21件）: `u05/test_object_default_type_lookup_tracks_the_current_registered_type_name`, `u16/test_comparer_disabled_user_hook_finishes_history_and_unwinds_the_active_object`, `u16/test_comparer_field_user_and_finished_stages_follow_the_declared_order`, `u16/test_copier_disabled_user_hook_finishes_history_and_unwinds_the_active_object`, `u16/test_copier_field_user_and_finished_stages_follow_the_declared_order`, `u16/test_packer_pack_object_honors_disabled_user_hook`, `u16/test_packer_pack_object_orders_hooks_inside_active_stack`, `u16/test_packer_unpack_object_honors_disabled_user_hook`, `u16/test_packer_unpack_object_orders_hooks_inside_active_stack`, `u16/test_policy_active_object_stacks_are_independent`, `u16/test_policy_active_objects_form_a_lifo_stack`, `u16/test_policy_null_active_push_preserves_two_existing_stack_entries`, `u16/test_policy_null_active_push_reports_error_without_creating_an_entry`, `u16/test_printer_disabled_user_hook_still_finishes_history_and_unwinds_active_stack`, `u16/test_printer_object_print_orders_field_and_user_hooks_inside_active_stack`, `u16/test_recorder_default_object_hook_orders_field_user_history_and_active_pop`, `u16/test_recorder_disabled_user_hook_finishes_history_and_unwinds_the_active_object`, `u18/test_block_wait_for_lock_blocks_before_locking_and_returns_for_a_locked_model`, `u18/test_fifo_builtin_factory_exception_preserves_a_legally_registered_extension`, `u18/test_indirect_builtin_factory_exception_preserves_a_legally_registered_extension`, `u18/test_memory_builtin_factory_exception_preserves_a_legally_registered_extension`


## kirimasimの立ち上げ段階別

各テストには、使うUVMの部分に応じた[立ち上げ段階](https://github.com/kurochan001/kirimasim-uvm-tests/blob/244d3d8f1e162b3d833046e7b0ecb387b97317da/docs/kirimasim-stages.ja.md)（0：uvm_pkgだけ〜6：register層）があります。各セルは一致数／結果の件数です。

![kirimasimの立ち上げ段階別の一致テスト数](charts/stages.ja.svg?v=20261215T141230)

## 章・附属書別

テストのディレクトリは IEEE 1800.2-2020 の章または附属書ごとです（u05 は第5章、uB は附属書B）。各セルは一致数／結果の件数です。

![章・附属書別の一致テスト数](charts/chapters.ja.svg?v=20261215T141230)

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
| `exit code 2, expected 0` | 33 |
| `output differs` | 15 |

## シミュレータごとの推移

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20261215T141230)

![iverilog-uvm：ステータス別の結果](charts/status-iverilog-uvm.ja.svg?v=20261215T141230)

![xezim：ステータス別の結果](charts/status-xezim.ja.svg?v=20261215T141230)

![Verilator：ステータス別の結果](charts/status-verilator.ja.svg?v=20261215T141230)

![lyra (UVM 2020.3.1)：ステータス別の結果](charts/status-lyra.ja.svg?v=20261215T141230)

![Ghost：ステータス別の結果](charts/status-ghost.ja.svg?v=20261215T141230)

## 最近の実行

各シミュレータの一致したテスト数と、その前回の実行からの増減です。ビルドは変わったときに表示します。

| 実行 (UTC) | スイート | テスト数 | kirimasim | iverilog-uvm | xezim | Verilator | lyra (UVM 2020.3.1) | Ghost |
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

## ファイル

- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・段階別・章別の件数、多い理由、結果が変わったテストを保存します。
- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストのステータス。次回実行の比較元になります。
- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。
- `charts/*.svg`: 上記の図。日本語版は `.ja.svg` です。`charts/summary.ja.svg` は `main` の README.ja.md にも表示されます。
