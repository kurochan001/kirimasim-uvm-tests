# kirimasim-uvm-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、最新の kirimasim、iverilog-uvm、Xezim をソースからビルドし、`main` の全テストを固定版の UVM 2020.3.2 ライブラリで、DPI を使わずに実行して、結果を `history.json` に追加し、以下の図を描きます。ローカル実行の結果も取り込むことができ、`local` と表示します。

固定版ライブラリは、2026-12-14 の実行から UVM 2020.3.2 です。それより前の実行は UVM 2020.3.1 を使いました。固定版と違う版で測った行には、その版を記します。

最新の実行: 2026-12-22 22:40 UTC、スイートのコミット [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95)、テスト2829件、[ワークフロー実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51177184369)。

![各シミュレータの最新結果](charts/summary.ja.svg?v=20261222T224027)

## シミュレータごとの最新結果

各行には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があり、古い結果の日時はそのまま保持します。

workflowが緑でも全テストが一致したわけではありません。また一致は、規格から導いた期待値との照合であり、規格適合の証明ではありません。件数を比べる前に[結果の読み方](https://github.com/kurochan001/kirimasim-uvm-tests/blob/8af47fc776af383b0223c50a863c46a0d72d7f95/docs/reading-guide.ja.md#結果を読む)と[各ステータスの意味](https://github.com/kurochan001/kirimasim-uvm-tests/blob/8af47fc776af383b0223c50a863c46a0d72d7f95/docs/faq.ja.md#q5-passfailknownunsupportedはどう違いますか)を読んでください。「実行」は設計を実行して期待どおりの行を出力した一致、「拒否」は不正な設計をコンパイラが期待どおりの診断で拒否した一致です。「未対応」には、シミュレータが未対応と報告した機能を使うテストと、ランナーがDPIバックエンドを使えずに実行を見送ったテストを含めます。括弧内は後者の件数です。

**Fail 合計**には3区分すべてを含めます。各行の測定時点の[原因の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/8af47fc776af383b0223c50a863c46a0d72d7f95/docs/known-differences.ja.md#既知差分の原因)に従い、失敗したテストを「Accellera UVM 実装」（`library`）、「規格解釈」（`interpretation`）、「その他の不一致」に分けます。その他には未分類や実行条件に依存するものも含まれ、件数だけでシミュレータの不具合とは判断できません。旧集計で実装と規格解釈の合算値だけが残る場合はその値を示します。「—」は個別の集計がないことを示します。

| シミュレータ | ビルド | 実行 (UTC) | スイート | seed | 一致 | 実行 / 拒否 | Fail 合計 | Accellera UVM 実装 | 規格解釈 | 実装＋解釈（旧集計） | その他の不一致 | 既知の差異 | 未対応（うちDPIが必要） |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.7.1 (commit ab81fb45836b), built with GNU 13.3.0, [`ab81fb458`](https://github.com/kurochan001/kirimasim/commit/ab81fb45836b1c24fbe1833c84b2fa1a002344b8) | 2026-12-22 22:40 | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 既定 | 2316 (81.9%) | 2217 / 99 | 381 | 314 | 67 | — | 0 | 0 | 132 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (5ac6c071), [`5ac6c0717`](https://github.com/dsellerbrock/iverilog-uvm/commit/5ac6c0717d626f3ac2b331d60e264c9665169ed0) | 2026-12-22 22:40 | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 1, 73 | 2251 (79.6%) | 2249 / 2 | 517 | 319 | 63 | — | 135 | 0 | 61 (61) |
| xezim | xezim version 0.11.8 (git 81bced4), [`81bced4c2`](https://github.com/aionhw/xezim/commit/81bced4c26faa1919accdccb25bee52a44942006) | 2026-12-22 22:40 | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 1, 73 | 2256 (79.7%) | 2236 / 20 | 512 | 311 | 59 | — | 142 | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-20 11:44 | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 1, 73 | 2351 (83.3%) | 2256 / 95 | 0 | 0 | 0 | — | 0 | 470 | 0 (0) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`2c0bff2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/2c0bff25f02b046063ad7de3e5e4014c26d1c67d) | 既定 | 2359 (83.5%) | 2260 / 99 | 400 | — | — | 388 | 12 | 0 | 67 (61) |
| Ghost | private build 9907f8ca59de | 2026-12-16 12:59 (local) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 1, 73 | 2432 (86.1%) | 2333 / 99 | 394 | 327 | 65 | — | 2 | 0 | 0 (0) |

iverilog-uvm は、Icarus Verilog に UVM 対応を加えた別のフォークです。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Xezim も、seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

Verilator 5.054 で一致したテストにタグを付けているため、一致数は比較の基準です。週次または手動の Regression の全体実行で、2 値のテストをシード 1 と 73 で実行します。表には履歴に取り込んだ最新の全体実行を表示します。新たな取り込みがない日は、前回の行が元の測定日とスイートのコミットで残ります。一致しない spec のみのテストは既知の差異とし、4 値のテスト 8 件は実行しません。

Lyra は夜間実行では動かせません。x86-64 の Linux が必要で、全テストの実行には 16 件ずつ並行して 4 時間 40 分かかりました。結果はローカル実行のもので、local と表示します。Lyra にはシードを指定するオプションがないため、各テストを既定のシードで1 回実行しました。

Ghost は、別名で参加している未公開のシミュレータで、その実行ファイルは夜間実行の runner では動かせません。結果は、実行の時点の固定版ライブラリを使ったローカル実行のもので、local と表示します。seed 1 と 73 の両方で一致したときだけ、テストを一致と数えます。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20261222T224027)

![一致したテストの割合](charts/rate.ja.svg?v=20261222T224027)

## 最新の実行での変化

同じシミュレータの前回の実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストは「最近の実行」の表で数えます。

### xezim

新たに一致（23件）: `u12/test_blocking_master_imp_delegates_requests_and_responses_to_distinct_siblings`, `u12/test_blocking_slave_imp_delegates_requests_and_responses_to_distinct_siblings`, `u12/test_nonblocking_slave_imp_routes_request_availability_and_response_capacity`, `u12/test_nonblocking_transport_can_complete_after_a_failed_call_is_retired`, `u12/test_nonblocking_transport_channels_keep_immediate_responses_independent`, `u12/test_nonblocking_transport_combined_port_returns_analysis_generated_response`, `u12/test_nonblocking_transport_nonblocking_port_returns_analysis_generated_response`, `u12/test_nonblocking_transport_reuses_request_and_response_slots`, `u12/test_request_response_channel_analysis_ports_publish_accepted_writes`, `u12/test_request_response_channel_capacities_are_independent`, `u12/test_request_response_channel_full_request_put_waits_for_request_space_only`, `u12/test_request_response_channel_full_response_put_waits_for_response_space_only`, `u12/test_request_response_channel_master_get_ignores_request_arrivals_until_a_response`, `u12/test_request_response_channel_master_slave_interfaces_route_both_directions`, `u12/test_request_response_channel_peeks_retain_both_fifo_heads`, `u12/test_request_response_channel_slave_peek_waits_for_a_request_and_preserves_its_head`, `u12/test_request_response_channel_zero_sizes_allow_unbounded_queues`, `u12/test_slave_combined_imp_routes_mixed_operations_to_split_implementations`, `u12/test_slave_export_routes_mixed_operations_to_split_implementations`, `u12/test_transport_channel_reuses_storage_for_sequential_transactions`, `u12/test_transport_channel_waits_for_matching_response`, `uB/test_field_macro_aa_integral_object_int_copies_and_compares_values`, `uB/test_field_macro_aa_string_object_string_copies_and_compares_values`

一致しなくなったテスト（4件）:

- `u13/test_agent_activity_uses_independent_enum_configuration`: 不一致 (fail) — output differs: line 1 is 'UT: first_passive 0 second_active 1', expected 'UT: first_passive 1 second_active 1'
- `uC/test_config_int_alias_matches_bitstream_type_and_preserves_high_selected_bits`: 不一致 (fail) — output differs: line 1 is 'UT: config_int exact_type 0 high_bits 1', expected 'UT: config_int exact_type 1 high_bits 1'
- `uC/test_fourstate_config_db_values_117`: 不一致 (fail) — output differs: line 1 is 'UT: narrow found 0 same 0', expected 'UT: narrow found 1 same 1'
- `uC/test_resource_read_only_failure_does_not_notify_a_pending_modification_waiter`: 不一致 (fail) — output differs (exit 1): line 1 is missing, expected 'UT: read_only_notify error 1 unchanged 1 still_waiting 1'


## kirimasimの立ち上げ段階別

各テストには、使うUVMの部分に応じた[立ち上げ段階](https://github.com/kurochan001/kirimasim-uvm-tests/blob/8af47fc776af383b0223c50a863c46a0d72d7f95/docs/kirimasim-stages.ja.md)（0：uvm_pkgだけ〜6：register層）があります。各セルは一致数／結果の件数です。

![kirimasimの立ち上げ段階別の一致テスト数](charts/stages.ja.svg?v=20261222T224027)

## 章・附属書別

テストのディレクトリは IEEE 1800.2-2020 の章または附属書ごとです（u05 は第5章、uB は附属書B）。各セルは一致数／結果の件数です。

![章・附属書別の一致テスト数](charts/chapters.ja.svg?v=20261222T224027)

## 多い理由

各シミュレータの最新結果で、2件以上のテストに共通する理由を多い順に示します。実装と規格解釈の不一致は原因の記録で説明しているため、ここでは除きます。全テストのステータスは `latest/<simulator>.json` に、全理由はワークフロー実行のジョブログにあります。

### kirimasim

| 未対応 (unsupported)の理由 | テスト数 |
| --- | ---: |
| `associative array assignment pattern or user-defined default (not implemented yet)` | 42 |
| `class built-in method 'pre_randomize' (not implemented yet)` | 28 |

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
| `exit code 1, expected 0` | 8 |
| `the design was accepted, but it is illegal` | 5 |
| `output differs (exit 1): line 8 is missing, expected 'UT: round 2 nba_queued pending 1'` | 4 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 1 is 'UT: paths79 cartesian 0', expected 'UT: paths79 cartesian 1'` | 2 |
| `output differs: line 2 is 'UT: responses alpha beta  reusable 1 empty 0', expected 'UT: responses alpha beta beta reusable 1 empty 1'` | 2 |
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

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20261222T224027)

![iverilog-uvm：ステータス別の結果](charts/status-iverilog-uvm.ja.svg?v=20261222T224027)

![xezim：ステータス別の結果](charts/status-xezim.ja.svg?v=20261222T224027)

![Verilator：ステータス別の結果](charts/status-verilator.ja.svg?v=20261222T224027)

![lyra (UVM 2020.3.1)：ステータス別の結果](charts/status-lyra.ja.svg?v=20261222T224027)

![Ghost：ステータス別の結果](charts/status-ghost.ja.svg?v=20261222T224027)

## 最近の実行

各シミュレータの一致したテスト数と、その前回の実行からの増減です。ビルドは変わったときに表示します。

| 実行 (UTC) | スイート | テスト数 | kirimasim | iverilog-uvm | xezim | Verilator | lyra (UVM 2020.3.1) | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-22 22:40](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51177184369) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 `ab81fb458` | 2251 | 2256 (+23 −4) `81bced4c2` | — | — | — |
| [2026-12-22 00:47](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50923120389) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 `f830f1f46` | 2251 `5ac6c0717` | 2237 (+0 −8) `b82321cd0` | — | — | — |
| [2026-12-20 22:06](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50674933615) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 (+323 −0) `1e2a3d396` | 2251 | 2245 `5b13f0493` | — | — | — |
| [2026-12-20 11:44](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50535444208) | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 2829 | — | — | — | 2351 (+2 −1) | — | — |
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
