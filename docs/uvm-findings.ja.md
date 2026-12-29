# Accellera UVM リファレンス実装で発見した問題

[English](uvm-findings.md) · [README](../README.ja.md) · [未報告の候補](#未報告の候補) · [判断を保留した事例](#判断を保留した事例) · [調査範囲と再現方法](#調査範囲と再現方法)

2026年12月29日時点で、このプロジェクトから Accellera に報告した3件はすべて Open です。**この3件のうち、2020.3.2 で新たに観測したのは #42 の順序逆転です。#43 と #44 は 2020.3.1 でも再現しました。** 以下では IEEE 1800.2-2020 の条項とテストの観測値を対応付けています。報告先での原因確定や修正の有無は各 Issue で確認できます。

## Accellera に報告した3件

| Issue と影響 | 期待値 | UVM 2020.3.1 | UVM 2020.3.2 |
| --- | --- | --- | --- |
| [#42 終了時の診断が更新前の値を読む](https://github.com/accellera-official/uvm-core/issues/42) | コンポーネントの処理後にコールバックが実行される | 処理済み `1` | 処理前 `0` |
| [#43 上位バイトへの書き込みで下位バイトが消える](https://github.com/accellera-official/uvm-core/issues/43) | マスク（2進数）`10`、読み戻し `0x435D` | `11`、`0x4300` | `11`、`0x4300` |
| [#44 パッカーが末尾のデータを保持できない](https://github.com/accellera-official/uvm-core/issues/44) | バイト配列を渡して 4,096 バイトすべてを復元 | 末尾 8 バイトが不一致 | 末尾 8 バイトが不一致 |

この表の結果は、Verilator 5.054、kirimasim 0.6.1（`0ded42c6`、slang `ee345d42`）、Xezim 0.11.7（`e349bf4e`、独自の `sv-parser`）、iverilog-uvm 13.0 devel（`3573b130`）で共通です。#42 の投稿時に使ったのは Verilator と kirimasim で、残る2種は投稿後に同じ最小例で追試しました。#43 と #44 は4種ともシード 1・73 で確認しました。商用シミュレータはライセンスを保有していないため未確認です。

### #42　終了処理の順序

[階層を含むテスト](../tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv) は F.7.3.2 の順に、状態遷移、子から親への `uvm_component::pre_abort()`、登録済みの `uvm_run_test_callback::pre_abort()` を確認します。[最小例](https://github.com/accellera-official/uvm-core/issues/42) ではコンポーネントが `component_done` を立て、コールバックがその値を読みます。

2020.3.2 の `uvm_test_runner.svh` では、`die()` が状態を `UVM_CORE_PRE_ABORT` に変えた時点でコールバックに通知します。その後に `top.m_do_pre_abort()` が走るため、両方が1回ずつ呼ばれてもコールバックには古い値が見えます。

### #43　書き込み成功と実データの食い違い

[16 ビットの RTL レジスタを使うテスト](../tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv) で、初期値 `0xAB5D` の上位フィールドに `0x43` を書きます。フィールドは上位の1バイトを専有し、アダプターはバイトイネーブルに対応しています（18.5.5.9、18.5.5.16）。`is_indv_accessible()` は `1` を返します。

`uvm_reg_map::do_bus_access()` はデータを8ビットずらす際に下位レーンも有効にします。読み書きのステータスはともに `UVM_IS_OK`、上位フィールドのミラーも `0x43` です。**バスのマスクと、モデルに含めていない下位バイトを含む RTL 全体の読み戻し**で初めて上書きを検出できます。

### #44　パッカーの容量と復元経路

[バイト配列経由の最小例](https://github.com/accellera-official/uvm-core/issues/44) では、`get_packed_bytes()` の出力を別のパッカーの `set_packed_bytes()` に渡します。両版とも 4,088 バイトまでは一致し、4,089 バイトで1バイト、4,096 バイトで8バイトが不一致になりました。4,096 バイトのとき、復元前のサイズは 32,768 ビット、復元後の残量は 0 ビットと表示されます。

| シミュレータ | 同じパッカーから直接復元した不一致数 | バイト配列経由の不一致数 | バイト配列経由で復元した末尾 8 バイト |
| --- | ---: | ---: | --- |
| Verilator | 0 | 8 | `40 80 00 00 40 00 00 00` |
| kirimasim | 8 | 8 | すべて `00` |
| Xezim | 8 | 8 | すべて `xx` |
| iverilog-uvm | 8 | 8 | すべて `00` |

期待する末尾は `5D 5C 5F 5E 59 58 5B 5A` です。表の単位はバイトで、両版で同じ結果です。既存の [8 ビット幅](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv)・[64 ビット幅](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv) のテストは直接復元です。Verilator では [UVM を使わない対照試験](repro/2026-12-12/wide_vector_out_of_range_index.sv) でも範囲外への書き込みが先頭に現れました。直接復元で問題が見えなくなる一因と考えられます。

`uvm_packer::flush()` は先頭 64 ビットを管理用に残します。既定の 32,768 ビットのうちデータ領域は 32,704 ビットです。`UVM_PACKER_MAX_BYTES=4104` でライブラリとテストを再コンパイルすると、今回の全条件で 4,096 バイトを復元できました。これはこの入力に対する回避例です。B.6.3 の最小容量に管理領域を含めるかは 16.5.3.2 と合わせて解釈が分かれ、[原因台帳](../coverage/known_causes.json) は直接復元の2件を `interpretation` に分類しています。

## 報告した3件の回帰テスト

[12月29日の Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595) では、#42 の終了順序、#43 の RTL 書き込み、#44 のバイト配列経由の復元を検査する3件が、kirimasim、iverilog-uvm、Xezim ですべて `fail` でした。[12月27日の Verilator 全体回帰](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) では同じ3件が `known` でした。[判定名の違い](faq.ja.md#q5-passfailknownunsupportedはどう違いますか)

Verilator 5.054 と固定版 UVM 2020.3.2 で次の3件を実行すると、いずれも `known` になります。期待値ファイルには、引用した条項から導いた値を残しています。

```sh
python3 tools/run_verilator.py --all --seed 1 \
  tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv \
  tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv \
  tests/uB/test_packer_byte_snapshot_preserves_payload_at_minimum_capacity.sv
```

通常の実行では最初の不一致で止まるため、別途 Verilator、kirimasim、Xezim、iverilog-uvm でシード 1・73 を個別に実行しました。2020.3.2 では4種類とも次の結果でした。

- [#42](../tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv)　子が `A5` を保存し、親が `5A` を付け加えます。親の最終値は `A55A` ですが、コールバックの開始時にコピーした値は `0000` でした。kirimasim で 2020.3.1 に切り替えると、コールバックも `A55A` を読み取れました。
- [#43](../tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv)　DUT が書き込みを受け付けるクロックの立ち上がりで、バスのマスクは `11`、全体の読み戻しは `4300` でした。期待値はそれぞれ `10` と `435D` です。kirimasim で下位バイトに元の値 `5D` を出して両方を有効にした対照試験では、読み戻しが一致してもバスの検査が余分なイネーブルを捉えました。
- [#44](../tests/uB/test_packer_byte_snapshot_preserves_payload_at_minimum_capacity.sv)　4,087〜4,096 バイトの各長さで、別のパッカーにバイト配列を渡して全バイトを比較します。最初の2通りは一致し、以降は先頭を1として4,089バイト目から末尾まで不一致でした。`UVM_PACKER_MAX_BYTES=4104` で再コンパイルすると、4種類とも10通りすべて一致しました。新しいテストも直接復元の2件と同じ `interpretation` に分類しました。

## 未報告の候補

ここでの「未報告」は当プロジェクトから Accellera に個別の Issue を出していないという意味です。ほかの報告者や作業部会の追跡状況は含みません。代表例の再確認には UVM 2020.3.2、kirimasim、Xezim を使いました。[22テストの結果](repro/2026-12-16/library-checks.tsv) には対照と判断保留のケースも含みます。

### 2020.3.2 でエラーを見落とす組み合わせ

[`uvm_field_op::set(UVM_PACK | UVM_UNPACK)`](../tests/u05/test_field_op_rejects_combined_pack_unpack_flags.sv) は、予約された操作を複数指定したときのエラーを検査します（5.7.2.2）。2020.3.1 ではエラー数が増え、2020.3.2 では増えません。kirimasim、Xezim、iverilog-uvm で両シードともこの差が出ました。[版移行時の検証](history.ja.md#2026-12-13-uvm-202032の規格との2つの違い)でも Verilator で同じ変化を確認しています。

`uvm_field_op.svh` の条件 `flag_check & !$onehot(flag_check)` は、1ビットの否定結果とビット単位の AND を取るため、最下位ビットだけが判定に効きます。最下位ビットを含む [`UVM_COPY | UVM_COMPARE`](../tests/u05/test_field_op_rejects_combined_copy_compare_flags.sv) ならエラーを検出できます。#44 の容量とは別の問題です。

### レジスタとメモリ

| テストと条項 | 観測した症状と影響 |
| --- | --- |
| [使用中の仮想レジスタ領域の解放](../tests/u18/test_mam_cannot_release_active_virtual_register_region.sv)（18.9.1.1.5–6） | `uvm_mem_mam::release_region()` が予約を外します。仮想レジスタが領域を保持したまま、同じ範囲を再予約できます。仮想レジスタ自身から解放する経路も別モデルで検査します。 |
| [GREEDY](../tests/u18/test_mam_greedy_fresh_high_history_89.sv)・[THRIFTY](../tests/u18/test_mam_thrifty_reuses_released_space_after_reconfiguration.sv)・[NEARBY](../tests/u18/test_mam_nearby_uses_adjacent_space_after_reconfiguration.sv)（18.12.2.1–2） | 既定の割り当て方針は解放履歴や配置設定を使いません。GREEDY では未使用範囲が残っていても解放済み範囲を再利用することがあります。結果はシードに依存します。上の使用中領域の再予約とは条件が異なります。 |
| [複数回に分けた書き込みの予測](../tests/u19/test_reg_predictor_wide_write_preserves_per_beat_byte_enables.sv)（19.3.2.1） | 最後の転送のバイトマスクを結合後の値に適用します。下位から送った例で期待するミラー `0xDD2233AA` が `0x1122BB44` になりました。#43 の RTL 書き込みとは別にミラー更新を調べています。 |
| [ビッグエンディアンの読み出し](../tests/u18/test_reg_frontdoor_big_endian_wide_read_preserves_returned_bus_words.sv)（17.2.2.4、18.4.4.10） | 2回の転送は成功扱いですが、読み出し値とミラーがともに 0 になります。期待値は `0x3C3C3C3C` です。 |
| [転送順を変更した読み出し](../tests/u18/test_reg_order_policy_little_endian_read_uses_requested_bus_order.sv)（18.4.2.4、18.2.5.5） | アドレスの順序は指定どおりです。転送順に値を連結するため、`0x12345678` が `0x78563412` になります。 |
| [バックドアの符号化](../tests/u18/test_user_backdoor_encode_single_propagates_all_value_elements.sv)・[復号](../tests/u18/test_user_backdoor_decode_single_propagates_all_value_elements.sv)（18.11.2.7–8） | コールバックの結果がどこにも保存されません。`0x13` を `0x0C` に符号化しても `0x13` のまま書き込まれ、`post_read()` には復号前の値が見えます。[符号化](../tests/u18/test_user_backdoor_encode_chain_propagates_all_value_elements.sv)や[復号](../tests/u18/test_user_backdoor_decode_chain_propagates_all_value_elements.sv)のコールバックを複数登録した場合も、それぞれが元の値から処理を始めるため、前の変更は失われます。 |
| [フィールドとレジスタの書き込み前処理](../tests/u18/test_field_write_callbacks_follow_the_containing_register_and_reverse_post_hook_order.sv)（18.4.8.1） | フィールド側が先に動きます。呼び出し回数とステータスが合っても、処理順が変わります。 |
| [FIFO レジスタの予測](../tests/u18/test_register_fifo_predict_updates_the_abstract_queue_for_selected_write_and_read_kinds.sv)（18.8） | 固定版は独自の `build()` で値フィールドを作ります。呼ばない場合、kirimasim は null 参照を報告し、Xezim も期待した順序を返しません。[`build()` を呼ぶ書き込み試験](../tests/u18/test_pinned_fifo_build_control_auto_predicted_transfer.sv) では別に `Needs Update` が発生します。 |

### 通知・エラー処理・API

| テストと条項 | 観測した症状と影響 |
| --- | --- |
| [リソースプールの仮想呼び出し](../tests/uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle.sv)（C.2.4.4.7–8） | 基底型の `lookup_regex` と `lookup_scope` に `virtual` がなく、派生クラスの検索に届きません。[このリポジトリの #2](https://github.com/kurochan001/kirimasim-uvm-tests/issues/2) で修正したのは検査方法です。[基底側に `virtual` を加えた対照](known-differences.ja.md#リソースプールの仮想メソッド)では両方とも派生側に届きました。 |
| [1つの変更を待つ2つのプロセス](../tests/uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write.sv)（C.2.3.4、C.2.5.4.2） | `wait_modified()` は、1つのプロセスが再開するとすぐに共有フラグを消すため、もう1つが待ち続けることがあります。kirimasim と Verilator では両方が再開し、Xezim と iverilog-uvm では再開しませんでした。[原因と対照実験](known-differences.ja.md#1つのリソースを待つ2つのプロセス) |
| [elaboration 終了時のエラー](../tests/uF/test_root_guard_error_in_end_of_elaboration_88.sv)（F.7.3.6） | `uvm_root` がフェーズ開始時に件数を調べるため、その途中で増えたエラーを見落とし、シミュレーション開始まで進みます。[build 中のエラー](../tests/uF/test_root_guard_error_in_build_88.sv)では逆に早く停止します。 |
| [空キューの取り出し](../tests/u11/test_queue_empty_pop_back_warns_returns_default_and_allows_refill.sv)（11.3.2.8–9） | `pop_back()` の既定値は正しくても、期待する UVM 警告がありません。 |
| [未登録のコールバックの削除](../tests/uB/test_callback_macro_unregistered_delete_instance_82.sv)（B.4.1） | 対象のオブジェクトにコールバックのキューがないと、必要な警告を出す前に、null のハンドルで `size()` を呼びます。IEEE 1800-2023 の 8.4 はこの呼び出しの結果を不定としているため、シミュレータによって結果が変わります。Xezim は処理を続けて警告を出し、kirimasim と Verilator は null 参照で止まりました。 |
| [HDL パスのスライス](../tests/u17/test_hdl_concat_standard_get_slices_returns_the_appended_most_to_least_order.sv)（17.2.3.3） | `uvm_hdl_path_concat` に `get_slices()` がなく、標準 API を使うテストがコンパイルできません。 |
| [コアサービスの拡張](../tests/uF/test_core_service_all_declared_methods_dispatch_through_the_abstract_base_view.sv)（F.4.1） | 規格のメソッドを実装しても、固定版独自の純粋仮想メソッド `get_phase_hopper`、`get_test_runner`、`set_core_state`、`initialize` が必要です。 |
| [組み込みシーケンスの直接生成](../tests/uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction.sv)（E.8.1） | `uvm_reg_mem_built_in_seq` の宣言に `virtual` がなく、拒否を期待する直接生成が受理されます。 |
| [パッカーの最小容量マクロ](../tests/uB/test_size_version_packer_minimum_define_83.sv)（B.6.3） | `UVM_PACKER_MIN_BITS` が未定義で、参照するだけでビルドが止まります。#44 はマクロを使わずに実行したデータ保持の問題です。 |

## 判断を保留した事例

- **規格の解釈**　[分割読み出しの最終転送だけが失敗する例](../tests/u19/test_reg_predictor_wide_read_preserves_mirror_after_failed_beat.sv) で、両シミュレータともミラーが `0x11223344` から `0xCF77A53C` に変わりました。テストは元の値の保持を期待します。19.3.2.1 では転送ごとのステータスのまとめ方が明確でなく、台帳は `interpretation` に分類しています。

## 公表済みの差異と旧版からの改善

- [`get_local_map(null)`](../tests/u18/test_register_local_map_null_uses_parent_default_even_with_one_registered_map.sv) は親ブロックの既定マップと異なる結果を返し得ます。Accellera は 2020.3.2 配布物の `DEVIATIONS.md` にこの件（[Mantis 7091](https://accellera.mantishub.io/view.php?id=7091)）、複数の親マップへの登録（[Mantis 4009](https://accellera.mantishub.io/view.php?id=4009)）、`apply_config_settings` の検索範囲を明記しています。
- [メッセージ ID ごとの重大度の変更](../tests/u06/test_report_handler_reset_clears_pair_severity_override.sv)は、`reset_report_handler()` を呼んでも残ります。6.3.8.3 では解除されるはずの設定です。ほかの利用者が [#15](https://github.com/accellera-official/uvm-core/issues/15) で報告済みで、Accellera は2024年8月に Issue を閉じ、[Mantis 8478](https://accellera.mantishub.io/view.php?id=8478) で追跡しています。2020.3.2 でも直っていません。
- [2020.3.2 への移行記録](history.ja.md#2026-12-13-固定版のuvmを202032へ移す)では、ロック前のレジスタ名検索、子孫ブロックの検索、コールバックの削除、`pre_run_test` が観測する状態に関する6テストが一致するようになりました。このうちブロックの検索は [#21](https://github.com/accellera-official/uvm-core/issues/21)、コールバックの削除は [#26](https://github.com/accellera-official/uvm-core/issues/26) で公開されていた問題です。改善した6テストは現在の候補から外しています。

## 調査範囲と再現方法

このスイートの [`91962288`](https://github.com/kurochan001/kirimasim-uvm-tests/tree/91962288360244d44cee23b177bf49097ecba3d0) 時点の[原因台帳](../coverage/known_causes.json)では、`library` が **330入力**（実行時259、ビルド時69、不正な入力の受理1、静的調査1）、`interpretation` が **67入力**です。複数の入力が同じ原因を調べます。件数は独立したバグ数を表しません。#42 と #43 は `library`、#44 の3入力は `interpretation` に含まれます。分類は AI による照合段階です。[既知差分](known-differences.ja.md#既知差分の原因)に根拠と分類方法があります。

台帳は、`UVM_NO_DPI` で DPI を無効にした通常の実行を対象にしています。2026年12月19日に、ライブラリのコマンドラインと正規表現の DPI を有効にして、4つのテストを Verilator 5.054 のシード 1・73 で測り直しました。

- **330入力のうち3つは、DPI を有効にすると一致します。** コマンドライン引数の取得が2つ（[一致なしと繰り返し](../tests/uG/test_command_arg_values_clear_on_no_match_and_repeat_without_appending.sv)、[複数の一致](../tests/uG/test_command_arg_values_collect_matching_suffixes_without_stale_entries.sv)）と、[名前のパターンの `+`](../tests/uF/test_is_match_plus_requires_at_least_one_character.sv) です。DPI がないと、ライブラリは引数を返さず、`+` を文字どおりに扱います。
- [リソースの検索](../tests/uC/test_resource_pool_regex_alternation_filters_names_and_scopes_without_queue_order.sv)の1つは、正規表現を `/` で囲まずに渡しています。C.2.4.4.7 は引数を正規表現と呼ぶだけで、`/` には触れていません。ライブラリは、F.3.3.1 が `uvm_is_match` について定める規則に従い、`/` で囲まない文字列を簡易表記として扱います。DPI を有効にし、`/` で囲んだ写しを実行すると一致しました。条項はどちらの読み方もできるため、このテストは `interpretation` に移しました。

<details>
<summary>ライブラリに起因すると分類した330入力の内訳と、各分野のテスト例</summary>

| テストの所在 | 入力数 | 調べている問題の例 |
| --- | ---: | --- |
| [u01](../tests/u01) | 4 | [ロック前のフィールド名検索とコンポーネントの改名](../tests/u01/test_case_sensitive_field_0_101.sv) |
| [u05](../tests/u05) | 22 | [時間単位の既定引数、フィールド操作、記録中の設定変更](../tests/u05/test_canonical_time_decrements_follow_declared_units_and_defaults.sv) |
| [u06](../tests/u06) | 6 | [レポートの取得とハンドラのリセット後に残る設定](../tests/u06/test_preformed_report_reuse_rebinds_origin_and_actions_for_each_reporter.sv) |
| [u07](../tests/u07) | 2 | [閉じたデータベースの暗黙のオープンとストリームの警告](../tests/u07/test_recording_database_ignores_stream_opens_until_connection_succeeds.sv) |
| [u08](../tests/u08) | 9 | [親がない抽象コンポーネントの生成エラーと factory の検索](../tests/u08/test_abstract_component_registry_without_override_reports_error_and_returns_null.sv) |
| [u09](../tests/u09) | 2 | [組み込みドメインの列挙とフェーズ検索](../tests/u09/test_domain_listing_contains_required_builtin_domains_and_retains_new_named_instances.sv) |
| [u10](../tests/u10) | 7 | [コールバック列挙の終端、イベントのリセットと待機者](../tests/u10/test_callback_static_next_exhausted_growth_local_103.sv) |
| [u11](../tests/u11) | 3 | [空キューの警告（4値の静的調査1件を含む）](../tests/u11/test_fourstate_queue_missing_entries_117.sv) |
| [u12](../tests/u12) | 7 | [既定の接続先の切り替えと TLM FIFO の peek 通知](../tests/u12/test_blocking_export_default_index_switches_the_selected_implementation_after_elaboration.sv) |
| [u13](../tests/u13) | 6 | [コンポーネントへの設定反映とフェーズのフック](../tests/u13/test_component_config_application_matches_scope_and_passes_exact_resource.sv) |
| [u14](../tests/u14) | 29 | [finish_item の委譲、応答キュー、シーケンスライブラリ](../tests/u14/test_sequence_finish_item_invokes_sequence_completion_wait_override.sv) |
| [u15](../tests/u15) | 12 | [既定シーケンスのエラー、ロックと調停](../tests/u15/test_default_sequence_rejects_object_wrapper_with_required_error.sv) |
| [u16](../tests/u16) | 28 | [浅い比較、コピー、印刷、記録とパッカーの引数検査](../tests/u16/test_comparer_field_automation_distinguishes_nested_recursion_and_alias_conditions.sv) |
| [u17](../tests/u17) | 5 | [HDL パスのスライス操作](../tests/u17/test_hdl_concat_standard_add_slice_appends_after_replacement_and_preserves_peer.sv) |
| [u18](../tests/u18) | 106 | [HDL パスの継承、レジスタとメモリのアクセス、配置とアドレス変換](../tests/u18/test_block_has_hdl_path_uses_nearest_explicit_ancestor_kind_without_changing_explicit_queries.sv) |
| [u19](../tests/u19) | 19 | [バスデータの組み立て、予測とアダプターのバイトマスク](../tests/u19/test_busop_access_memory_read_big_partial48.sv) |
| [uB](../tests/uB) | 20 | [コールバック、フィールド、記録の各マクロと容量の定義](../tests/uB/test_callback_macro_unregistered_delete_instance_82.sv) |
| [uC](../tests/uC) | 10 | [設定の正規表現照合、優先順位、待機するプロセスと仮想呼び出し](../tests/uC/test_regex_config_db_scope_and_field_119.sv) |
| [uE](../tests/uE) | 6 | [組み込みテストの生成と対象外ブロックの扱い](../tests/uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction.sv) |
| [uF](../tests/uF) | 24 | [フェーズの繰り返し上限、レポートと終了処理](../tests/uF/test_core_phase_default_limit_bounds_real_ready_to_end_reentry.sv) |
| [uG](../tests/uG) | 3 | [終了回数上限の再設定時に出ない警告](../tests/uG/test_command_max_quit_count_rejects_a_later_user_setting.sv)と、上に挙げた引数の取得2件 |

</details>

リポジトリのルートで、各テストの条項、根拠、原因の候補を一覧できます。`interpretation` の一覧には #44 以外にも判断保留の記録があります。

```sh
python3 tools/fetch_uvm.py
python3 tools/known_causes.py check
python3 tools/known_causes.py candidates --lang ja | grep -E '\[(library|interpretation)'
```

[補足調査の22入力](repro/2026-12-16/library-checks.tsv) は 2020.3.2、`UVM_NO_DPI`、シード 1・73 が対象です。両実行ファイルを `PATH` に置き、次のコマンドで再測定できます。`fail` は期待値との不一致で、原因は個々のログから判断します。各実行で22件中2件が一致しました。両者で一致したのは COPY と COMPARE の対照です。もう1件は Xezim が未登録コールバックの削除、kirimasim が変更通知の待機者でした。各コマンドは既知の差分を検出し、終了コード 1 を返しました。

```sh
cases=docs/repro/2026-12-16/library-checks.tsv
for seed in 1 73
do
  python3 tools/run_xezim.py --seed "$seed" -j 4 $(tail -n +2 "$cases" | cut -f1)
  python3 tools/run_kirimasim.py --seed "$seed" -j 4 $(tail -n +2 "$cases" | cut -f1)
done
```

[2020.3.1 の固定情報](../third_party/uvm-2020.3.1.lock) と [2020.3.2 の固定情報](../third_party/uvm.lock) は別です。上のコマンドは現在の固定版を使います。版を比べるときは #42–#44 の各 Issue にある最小例と手順で、版ごとに別のビルドディレクトリを使ってください。
