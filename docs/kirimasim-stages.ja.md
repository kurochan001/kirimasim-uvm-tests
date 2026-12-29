# kirimasimの立ち上げ段階

[English](kirimasim-stages.md) · [README](../README.ja.md) · [実行結果](results.ja.md)

立ち上げ段階は、simulatorがlibraryを動かせるようになるまでに出会うUVMの部分を順に並べたものです。kirimasimの進み具合を段階ごとに測れるようにします。このページでは、各テストの段階の決め方、段階ごとの代表の短いセット、kirimasimの現在の記録の段階別の内訳、各段階で必要になるSystemVerilogの機能と、それに対応するkirimasim-testsのテストを説明します。

- [段階を設ける理由](#段階を設ける理由)
- [テストの段階の決め方](#テストの段階の決め方)
- [短いセット](#短いセット)
- [kirimasimの現在の記録の段階別の内訳](#kirimasimの現在の記録の段階別の内訳)
- [段階ごとのSystemVerilogの機能](#段階ごとのsystemverilogの機能)
- [段階を最新に保つ](#段階を最新に保つ)

## 段階を設ける理由

kirimasimのリリース版0.4.0では、2,824入力のうち2,588件で型`uvm_object_wrapper`が未対応でした。ほかにsimulationテスト76件は固定版ライブラリでコンパイルに失敗し、DPIを要求する61件はrunnerが実行を見送りました。この測定で実行時の観測に到達したsimulationテストは0件です。短いセットでは、開発ビルドを7段階にわたって確認でき、止まった段階の機能表から対応する言語のテストをたどれます。[全体測定の結果](results.ja.md#現在のスナップショット)

段階は、開発が扱う機能の主題でテストをまとめるmilestone M1〜M4（[milestoneのまとめ方](glossary.ja.md#範囲とカバレッジ)）とは別のものです。段階は期待値を変えず、metadataの項目も足しません。記録は別のfileなので、入力の指紋は変わりません。

## テストの段階の決め方

記録は[`coverage/kirimasim_stages.json`](../coverage/kirimasim_stages.json)で、[`tools/kirimasim_stages.py`](../tools/kirimasim_stages.py)が検査します。Check は `main` への push、プルリクエスト、手動実行でこの検査を行います。

段階2〜6は、それぞれのUVMの部分を使っていることを見つける正規表現（marker）を持ちます。toolは、テストと、テストが`tests/`の下から集めるfile（`:files:`と、そこからincludeするfile）を、commentとstring literalを除いてから探します。テストの段階は、markerが一致する最も高い段階で、どれも一致しなければ段階1です。analysis portにも書くdriverのように2つの段階のmarkerを持つテストは、simulatorが両方の部分を必要とするため、高い方の段階になります。

| 段階 | UVMの部分 | marker（例） | テスト | Verilator 5.054で記録済み | 短いセット |
| --- | --- | --- | --- | --- | --- |
| 0 | uvm_pkgだけ | なし。overrideで決める | 1 | 1 | 1 |
| 1 | 最小のrun_test | なし。既定の段階 | 1038 | 878 | 5 |
| 2 | factory | `::type_id`、`uvm_factory`、`uvm_object_wrapper`、override、`create_*_by_name`、`get_type()` | 103 | 94 | 5 |
| 3 | config_db | `uvm_config_db`、`uvm_resource*`、`apply_config_settings` | 114 | 93 | 5 |
| 4 | sequence | `uvm_sequence`、`uvm_sequencer`、`uvm_driver`、`start_item`、`` `uvm_do ``などのsequenceのmacro | 340 | 277 | 5 |
| 5 | TLM | port・export・imp、`uvm_analysis_*`、`uvm_tlm_*`、`` `uvm_*_imp_decl ``、`uvm_subscriber` | 252 | 226 | 5 |
| 6 | register層 | `uvm_reg*`、`uvm_mem*`、`uvm_vreg*`、`uvm_hdl_*`、register層のenum | 981 | 778 | 5 |
| 計 | | | 2829 | 2347 | 31 |

紛らわしいものは意図して除いています。sequence item（`uvm_sequence_item`）だけではテストは段階4にならず、`uvm_reg_data_t`などのtypedefだけでは段階6にならず、`` `uvm_do_callbacks ``はcallbackのmacroでsequenceのmacroではありません。toolの単体テストが、短いcodeの断片でこれらを確かめます。

markerで決められないテストの段階は、英語と日本語の理由を付けたoverrideで決めます。段階0になるのはこの方法だけです。[test_uvm_pkg_import_only_reaches_package_items](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv)はuvm_pkgをimportし、1つのenum値をimportとpackage名の両方から名指しするだけで、UVM objectを作らず、run_testも呼びません。期待値は1.4.5とF.2.2.4から導き、Verilator 5.054のseed 1と73で一致します。

どの段階でもuvm_pkg全体をcompileします。そのため、library内のどこかにsimulatorがcompileできない構文があれば、すべての段階が止まります。リリース版 0.4.0 の測定ではこの制約がありました。段階が表すのは、テストがpackageそのものに加えてelaborateし実行するもの、つまり特殊化するparameter付きclassと、実行するlibraryのcodeです。

## 短いセット

各段階は10件までの代表を持ちます。現在のセットは段階1〜6に各5件、段階0に1件です。代表は`verilator@5.054`で記録済みの実行テストで、固定版libraryでseed 1と73の期待値が一致し、DPIやback-endの条件も実行時引数も要りません。同じ段階の中では、その段階の主な題材を扱う小さなテストを選んでいます。

| 段階 | テスト |
| --- | --- |
| 0 | [u01/test_uvm_pkg_import_only_reaches_package_items](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv) |
| 1 | [u13/test_test_argument_selection_creates_the_registered_test_under_the_implicit_root](../tests/u13/test_test_argument_selection_creates_the_registered_test_under_the_implicit_root.sv)<br>[u09/test_common_phases_before_run_stay_at_zero_and_run_end_shares_the_final_time](../tests/u09/test_common_phases_before_run_stay_at_zero_and_run_end_shares_the_final_time.sv)<br>[u13/test_component_run_phase_return_does_not_end_an_objection_held_phase](../tests/u13/test_component_run_phase_return_does_not_end_an_objection_held_phase.sv)<br>[u06/test_report_server_counts_severity_and_id](../tests/u06/test_report_server_counts_severity_and_id.sv)<br>[u05/test_object_rename_updates_identity](../tests/u05/test_object_rename_updates_identity.sv) |
| 2 | [u08/test_factory_type_override_replaces_previous](../tests/u08/test_factory_type_override_replaces_previous.sv)<br>[u08/test_factory_instance_override_is_scoped](../tests/u08/test_factory_instance_override_is_scoped.sv)<br>[u08/test_factory_type_alias_creates_original_type](../tests/u08/test_factory_type_alias_creates_original_type.sv)<br>[u08/test_object_registry_create_uses_parent_context](../tests/u08/test_object_registry_create_uses_parent_context.sv)<br>[u05/test_object_wrapper_follows_dynamic_type](../tests/u05/test_object_wrapper_follows_dynamic_type.sv) |
| 3 | [uC/test_config_db_exists_checks_scope_and_field](../tests/uC/test_config_db_exists_checks_scope_and_field.sv)<br>[uC/test_config_db_omitted_type_matches_int_without_merging_string_settings](../tests/uC/test_config_db_omitted_type_matches_int_without_merging_string_settings.sv)<br>[uC/test_resource_pool_scope_collection_includes_an_unnamed_visible_resource](../tests/uC/test_resource_pool_scope_collection_includes_an_unnamed_visible_resource.sv)<br>[u13/test_component_default_automatic_config_calls_application_during_build](../tests/u13/test_component_default_automatic_config_calls_application_during_build.sv)<br>[uC/test_configuration_and_resources_remain_accessible_at_selected_positive_times](../tests/uC/test_configuration_and_resources_remain_accessible_at_selected_positive_times.sv) |
| 4 | [u14/test_sequence_start_orders_default_hooks](../tests/u14/test_sequence_start_orders_default_hooks.sv)<br>[u15/test_sequencer_execute_item_waits_for_driver_acknowledgement](../tests/u15/test_sequencer_execute_item_waits_for_driver_acknowledgement.sv)<br>[u14/test_sequence_lock_blocks_other_sequence_until_unlock](../tests/u14/test_sequence_lock_blocks_other_sequence_until_unlock.sv)<br>[u15/test_sequencer_try_next_item_returns_null_when_no_sequence_is_ready](../tests/u15/test_sequencer_try_next_item_returns_null_when_no_sequence_is_ready.sv)<br>[uB/test_sequence_macro_do_creates_randomizes_and_sends_item](../tests/uB/test_sequence_macro_do_creates_randomizes_and_sends_item.sv) |
| 5 | [u12/test_blocking_put_port_forwards_values_to_fifo](../tests/u12/test_blocking_put_port_forwards_values_to_fifo.sv)<br>[u12/test_tlm_fifo_blocking_get_waits_until_put](../tests/u12/test_tlm_fifo_blocking_get_waits_until_put.sv)<br>[u12/test_tlm_analysis_fifo_write_preserves_arrival_order](../tests/u12/test_tlm_analysis_fifo_write_preserves_arrival_order.sv)<br>[u12/test_tlm2_blocking_socket_forwards_payload_delay_and_read_result](../tests/u12/test_tlm2_blocking_socket_forwards_payload_delay_and_read_result.sv)<br>[uB/test_tlm_analysis_imp_decl_preserves_object_handles_and_selected_input](../tests/uB/test_tlm_analysis_imp_decl_preserves_object_handles_and_selected_input.sv) |
| 6 | [u18/test_reg_field_set_changes_desired_without_predicting_mirror](../tests/u18/test_reg_field_set_changes_desired_without_predicting_mirror.sv)<br>[u18/test_reg_field_hard_reset_restores_desired_and_mirror](../tests/u18/test_reg_field_hard_reset_restores_desired_and_mirror.sv)<br>[u18/test_reg_frontdoor_write_with_auto_predict_updates_bus_storage_and_mirror](../tests/u18/test_reg_frontdoor_write_with_auto_predict_updates_bus_storage_and_mirror.sv)<br>[u18/test_reg_frontdoor_read_with_auto_predict_returns_bus_data_and_updates_mirror](../tests/u18/test_reg_frontdoor_read_with_auto_predict_returns_bus_data_and_updates_mirror.sv)<br>[uE/test_hw_reset_sequence_detects_an_incorrect_storage_reset_value](../tests/uE/test_hw_reset_sequence_detects_an_incorrect_storage_reset_value.sv) |

短いセットは、[kirimasimのrunner](testing.ja.md#スイートの実行)にそのまま渡せるテストのpathとして出力されます。段階1までを実行し、結果を段階ごとにまとめる例です：

```sh
python3 tools/kirimasim_stages.py short --upto 1
python3 tools/run_kirimasim.py --json out/kirimasim-stages.json $(python3 tools/kirimasim_stages.py short --upto 1)
python3 tools/kirimasim_stages.py summary --results out/kirimasim-stages.json
```

kirimasimの測定には、ローカルで使える実行ファイルが必要です。

段階別の集計には、通過したテストのうち、実行時に一致した件数と期待どおりコンパイル時に拒否された件数が表示されます。JSONでも各段階の `pass_kinds` に記録します。

## kirimasimの現在の記録の段階別の内訳

### 2026年12月29日の Nightly（kirimasim 0.7.5）

[この回](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595)では、kirimasim `4e16e400`、スイート `d70d4cfe`、Accellera UVM 2020.3.2 を使いました。既定シード、DPI 無効、1件の上限は900秒です。[テストごとの判定](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/latest/kirimasim.json)を[段階の定義](../coverage/kirimasim_stages.json)で集計しました。一致は実行時の一致と期待どおりのコンパイル拒否の合計です。

| 段階と機能 | 対象 | 一致 | 実行時一致 | 期待どおりの拒否 | 失敗 | 未対応 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 · `uvm_pkg` | 1 | 1 | 1 | 0 | 0 | 0 |
| 1 · `run_test` | 1,038 | 895 | 847 | 48 | 125 | 18 |
| 2 · factory | 103 | 94 | 91 | 3 | 8 | 1 |
| 3 · `config_db` | 114 | 96 | 65 | 31 | 15 | 3 |
| 4 · sequence | 340 | 278 | 274 | 4 | 61 | 1 |
| 5 · TLM | 252 | 232 | 229 | 3 | 20 | 0 |
| 6 · レジスタ層 | 981 | 780 | 770 | 10 | 163 | 38 |
| 計 | 2,829 | 2,376 | 2,277 | 99 | 392 | 61 |

[前回](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/latest/previous/kirimasim.json)と同じスイートで、判定が変わったのは[レジスタの設定幅と公開型の照合](../tests/u17/test_register_global_configured_widths_match_public_type_declarations.sv)だけです。未対応から一致に変わり、未対応の残り61件はすべて DPI が必要なため実行を見送ったものです。[最新の段階別結果](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md#kirimasimの立ち上げ段階別)

### 12月4日の開発ビルドと短いセット

kirimasim本体でReleaseビルド `82056b45` を使い、このスイートの `1b003efc` を固定版UVM 2020.3.1・DPI無効で測定しました。7段階の代表31件が、シード1・73と `vm`・`native` の各設定ですべて期待値に一致しました。計124試行が通過しています。[公開測定記録](https://github.com/kurochan001/kirimasim/blob/26236f8bbf9692f1ac38ea1dd5207247dfb69624/docs/measurements/2026-12-04/p5-uvm-short-sets.json)

ローカルの `d9d77154` でも124試行すべてが期待値に一致しました。ソースからの実行32試行と、検証済みSIRからの実行92試行です。段階0はソースからの実行とSIRからの実行の両方で4設定すべてが一致しました。記録には2つのReleaseビルドの指紋と各試行で使ったビルドを残しています。ローカルの再測定（`out/kirimasim-uvm-20261204/pinned/sir-replay/results.json`）

後続の `f4010fe9` は、スイート `cf7a6fbb` の124試行をすべてソースから実行して通過しました。各試行の入力指紋、終了コード、観測行は `d9d77154` の対応する記録と一致しました。 ソースからの測定（ローカル、`out/kirimasim-targeted-f4010fe9/short-sets/result.json`） · 試行別の照合（ローカル、`out/kirimasim-targeted-f4010fe9/short-sets/comparison.json`）

0.4.1の開発ビルド `10d5be86` は、スイート `c1cfb798` の全124試行をソースから実行して通過しました。シードとtierが同じ `f4010fe9` の記録と照合し、入力指紋・判定・終了コード・観測行がすべて一致しました。 [kirimasimのコミット](https://github.com/kurochan001/kirimasim/commit/10d5be86) · 短いセットの照合（ローカル、`out/kirimasim-targeted-10d5be86/short-sets/comparison-f4010fe9.json`）

公開mainの `56bf484f` も、スイート `37c5306e` の全124試行をソースから実行して通過しました。シードとtierが同じ `10d5be86` の記録と照合し、入力指紋・判定・終了コード・観測行がすべて一致しました。測定に使った実行ファイルは、変更のない作業ツリーからReleaseで作り直したものです。依存ライブラリの版はkirimasimが固定した版と一致することを確かめています。 [kirimasimのコミット](https://github.com/kurochan001/kirimasim/commit/56bf484f) · ビルドの由来（ローカル、`out/kirimasim-main-56bf484f/binary.json`） · 短いセットの照合（ローカル、`out/kirimasim-targeted-56bf484f/short-sets/comparison-10d5be86.json`）

### 12月4日のソース測定

`d9d77154` を表示するローカル実行ファイルでスイート `f074787f` を固定版UVM・DPI無効で測定しました。実行ファイルの指紋は、開発中の `randc` 対応がある作業ツリーのビルドと一致しました。先に完了した100件は全7段階に分布し、実行時の一致79件、期待したコンパイル拒否1件、失敗20件でした。失敗20件のうち14件はGhostとの観測行と終了コードが一致し、6件は固定版UVMの宣言に関するコンパイル差分でした。 ビルドの由来（ローカル、`out/kirimasim-randc-replay/provenance.json`） · 100件時点の記録（ローカル、`out/kirimasim-uvm-main-d9d77154/checkpoint-100.json`）

先に完了した250件では、実行時の一致194件、期待したコンパイル拒否4件、失敗45件、未対応7件でした。失敗は固定版UVMの既知差43件と規格解釈2件です。未対応は仮想インターフェースのクラスプロパティ5件とDPIを必要とする2件です。ファクトリの一覧を調べる4件は、標準出力と標準エラーを連結して照合するランナー修正後に、同じビルドと入力で再実行して通過しました。 250件の比較（ローカル、`out/kirimasim-uvm-main-d9d77154/comparison-250.json`） · ファクトリ4件の再実行（ローカル、`out/kirimasim-uvm-main-d9d77154/factory-streams-after.json`）

先に完了した500件では、実行時の一致389件、期待したコンパイル拒否10件、失敗78件、未対応23件でした。ファクトリ4件の再実行を反映しています。失敗の内訳は固定版UVMに起因する71件と規格解釈の7件です。未対応は連想配列の代入パターンまたはユーザー指定の既定値15件、仮想インターフェースのクラスプロパティ6件、DPIを必要とする2件でした。 500件の比較（ローカル、`out/kirimasim-uvm-main-d9d77154/comparison-500.json`）

先に完了した1,000件では、実行時の一致735件、期待したコンパイル拒否52件、失敗136件、未対応77件でした。ファクトリ4件の再実行を反映しています。失敗は固定版UVMの差分119件と規格解釈17件です。未対応の最初の診断は、連想配列のパターンまたは既定値30件、`pre_randomize` の呼び出し28件、動的コンテナ式9件、仮想インターフェースのクラスプロパティ6件でした。残る4件はDPIが必要です。 1,000件の比較（ローカル、`out/kirimasim-uvm-main-d9d77154/comparison-1000.json`）

![同じ1,000入力についてkirimasim開発版とリリース版、Ghost、Verilatorの結果を比較し、開発版の結果を7段階で示す。](images/kirimasim-source-checkpoint.ja.svg)

全2,824件の測定は12月4日に完了しました。全件記録の失敗389件のうち4件は、ランナーの修正後に同じビルドと入力で再実行して通過したファクトリの検査です。これを反映すると、実行時の一致2,156件、期待したコンパイル拒否99件、失敗385件、未対応184件です。タイムアウトと異常終了は0件です。並列数を変えて再開したときと測定の終了時に、実行ファイル・ランナー・固定版UVM・入力の指紋が開始時の条件と一致することを確かめています。 全件記録（ローカル、`out/kirimasim-uvm-main-d9d77154/result.json`） · 段階別の集計（ローカル、`out/kirimasim-uvm-main-d9d77154/summary.json`）

固定スナップショットの後に追加した2件も、同じ開発ビルドとライブラリでソースから実行しました。3ワードのレジスタ予測は通過し、RTLバイトマスクのケースはクラス内の仮想インターフェースが未対応のため停止しました。 追加2件の結果（ローカル、`out/kirimasim-uvm-main-d9d77154/two-new-inputs.json`）

シーケンスライブラリの15件は、どれも連想配列の既定値を最初の診断に出しました。同じコンパイルログには、`uvm_sequence_library` の16ビット `randc`、`sequences.size()` を使う制約範囲、単一メンバーを対象にする `randomize(select_rand)` の3つも未対応と記録されています。 [固定版の宣言と制約](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_library.svh#L191-L233) · [ランダム選択](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_library.svh#L718-L727)

#### 暗黙の乱数化フックと配列引数

UVMを使わない2つの最小例で `d9d77154` と `90d23767` の診断を再現しました。暗黙の基底フックを `super.pre_randomize()` で呼ぶとクラス組み込みメソッドの診断になります。基底に空のフックを明示する対照では、派生側のフックがそれぞれ1回呼ばれます。クラスハンドルの固定長配列を動的配列の入力引数に渡すとコンテナの診断になり、渡す側を動的配列にすると3つのハンドルを保持して通過します。GhostとVerilator 5.054は、元の例と対照の両方にシード1・73で一致しました。 [暗黙のフック](repro/2026-12-04/implicit_super_hooks.sv) · [配列引数](repro/2026-12-04/fixed_handle_array_argument.sv) · 各試行の結果（ローカル、`out/kirimasim-compile-controls/standalone-verified.json`）

`90d23767` ではUVMの対照2件も元の期待値に一致しました。割り当てポリシーのケースは基底フックを明示し、間接レジスタのケースは2つの対象レジスタ一覧を動的配列にしました。 [割り当てポリシー](../tests/u18/test_mam_policy_default_repeated_0_90.sv) · [間接レジスタ](../tests/u18/test_indirect_register_base_view_routes_selected_real_writes_and_reads.sv) · UVMの対照結果（ローカル、`out/kirimasim-compile-controls/uvm-controls.json`）

#### ファクトリと設定の全件測定

固定スナップショットのファクトリ102件と設定114件は全件のソース測定が完了しました。ファクトリは実行時一致90件、期待したコンパイル拒否3件、失敗8件、未対応1件でした。設定は実行時一致64件、期待したコンパイル拒否31件、失敗15件、未対応4件でした。同じ216入力について公開版0.4.0は実行時一致0件、期待した拒否34件でした。 段階別の全件結果と入力指紋（ローカル、`out/kirimasim-uvm-main-d9d77154/completed-stages-2-and-3.json`）

#### マップの登録解除と連想配列の走査

レジスタブロックの2件は、`unregister()` 内でnullハンドルにアクセスして停止しました。固定版UVMは `foreach` で走査している連想配列から要素を削除します。最小例では削除後にkirimasimが存在しないキーを走査し、GhostとVerilator 5.054は元の3キーを走査しました。走査を終えてから削除する対照では、3つのシミュレータが同じキーを走査しました。走査中の配列サイズの変更はIEEE 1800-2023の12.7.3で扱われます。 [最小例](repro/2026-12-04/unregister_foreach_delete.sv) · [IEEE 1800-2023](https://ieeexplore.ieee.org/document/10458102)

隔離したUVMのコピーでキーを先に集め、走査後に削除するようにすると、kirimasimで2件とも期待値に一致しました。元の固定版ライブラリを使った後続Ghostビルドでも、2件ともシード1・73で通過しました。 [レジスタとメモリの検査](../tests/u18/test_block_unregister_removes_one_maps_registers_and_memories_and_preserves_another_map.sv) · [仮想レジスタの検査](../tests/u18/test_block_unregister_removes_virtual_registers_backed_by_the_selected_maps_memory.sv) · 対照実験（ローカル、`out/registration-foreach-delete/summary.json`）

`f4010fe9` のマップ登録解除テストでも、同じ箇所でnullハンドルへのアクセスを確認しました。同じ隔離ライブラリを使うと、解除したマップと保持した別マップの両方で元の期待値に一致しました。 [マップ登録解除の検査](../tests/u18/test_map_unregister_disassociates_registers_memories_and_submaps_without_touching_a_peer.sv) · 対照結果（ローカル、`out/registration-foreach-delete/map-f401.json`）

#### GREEDYの割り当て

GREEDYの下位履歴ケースは、VerilatorとGhostで先に調べた28シードを `d9d77154` でも測定しました。配置の期待値との差は13シードで生じ、配置以外の割り当て検査は全224要求で一致しました。 [シード別の再測定](history.ja.md#2026-11-28-greedyの割り当て履歴)

#### パッカーに保持できるデータ量

`f4010fe9` の最小容量テスト2件はGhostと同じ結果でした。パッカーは要求したビット数を数えて消費し、末尾のデータが不一致になりました。固定版の格納領域は32,768ビットで、2つのカーソルがビット64から始まるため、データに使える容量は4,088バイトです。境界の対照では4,089バイト目で初めて不一致になり、`UVM_PACKER_MAX_BYTES=4104` でコンパイルすると元の2件ともデータが期待値に一致しました。 [固定版の実装](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_packer.svh#L417-L428) · 対照4試行（ローカル、`out/packer-capacity-f401/summary.json`）

#### kirimasimのmainでの追試

`90d23767` でソース測定から6入力を再実行し、判定と診断がすべて一致しました。パッケージ読み込みとオブジェクト比較フックは通過し、登録解除の2件は同じnullハンドルへのアクセスを再現しました。シーケンスライブラリは連想配列の既定値、RTLのanalysis FIFOは仮想インターフェースの診断を再現しました。 [kirimasimのコミット](https://github.com/kurochan001/kirimasim/commit/90d23767) · 入力指紋と結果の照合（ローカル、`out/kirimasim-targeted-90d23767/comparison.json`）

`f4010fe9` と `d9d77154` では、シード1で同じ4入力がすべて通過しました。パッケージ読み込み、マクロと明示的な再乱数化によるシーケンスアイテムの検査、割り当てポリシーの `post_randomize()` が対象です。 [kirimasimのコミット](https://github.com/kurochan001/kirimasim/commit/f4010fe9) · 4件の比較（ローカル、`out/kirimasim-targeted-f4010fe9/four-representatives.json`）

`f4010fe9` で先に完了した500件は、実行時一致390件、期待したコンパイル拒否10件、失敗78件、未対応22件でした。対応する `d9d77154` の入力と指紋・判定がすべて一致しました。 同じ500入力の比較（ローカル、`out/kirimasim-targeted-f4010fe9/comparison-d9d77154-500.json`）

先に完了した1,000件は、実行時一致736件、期待したコンパイル拒否52件、失敗135件、未対応77件でした。対応する `d9d77154` の記録と、1,000件の入力指紋・判定・保存された観測行がすべて一致しました。 同じ1,000入力の比較（ローカル、`out/kirimasim-targeted-f4010fe9/comparison-d9d77154-1000.json`）

その後に照合した `randc` の検査では、保存済みのローカルビルドが同じアイテムを8回送り、2ビットの値が全種類を2巡しました。`90d23767` と `f4010fe9` は `randc` を未対応と報告しました。UVMを使わない2巡の最小例でも、シード0・1・73で同じ差が再現しました。別の `randc` 対応ビルドでは通過し、main `10d5be86` の実行ファイルでは未対応を確認しました。元のUVMテストはGhostのライブラリ方式でシード1・73とも通過しました。 [元のUVMテスト](../tests/uB/test_rand_send_randc_item_cycles_118.sv) · [単独例](repro/2026-12-04/randc_two_cycles.sv) · 試行別の記録（ローカル、`out/kirimasim-randc-replay/standalone-verified.json`）

両ビルドの全件測定が終わった後、入力指紋が一致する2,824件をすべて照合しました。判定または保存済みの観測行が異なったのは、この `randc` の検査1件だけでした。 全件の照合（ローカル、`out/kirimasim-targeted-f4010fe9/comparison-d9d77154.json`）

### kirimasim f4010fe9のソースからの全件測定

12月4日にスイート `cf7a6fbb` の全2,826入力の測定が完了しました。固定版UVM 2020.3.1・DPI無効・既定シードで、1入力の上限は900秒です。未対応186件にはDPIを要求する61件を含みます。 全件記録（ローカル、`out/kirimasim-targeted-f4010fe9/result.json`）

| 段階 | 入力 | 実行時一致 | 期待したコンパイル拒否 | 失敗 | 未対応 |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 1,036 | 822 | 48 | 125 | 41 |
| 2 | 102 | 90 | 3 | 8 | 1 |
| 3 | 114 | 64 | 31 | 15 | 4 |
| 4 | 340 | 224 | 4 | 50 | 62 |
| 5 | 252 | 226 | 3 | 20 | 3 |
| 6 | 981 | 729 | 10 | 167 | 75 |
| 計 | 2,826 | 2,156 | 99 | 385 | 186 |

`f4010fe9` の比較では、kirimasim 0.4.0、Verilator 5.054、Ghostのライブラリ方式と入力指紋が一致する2,824件を照合しました。このソース測定の残る2入力では、48ビットの予測器が通過し、RTLフィールド書き込みが仮想インターフェースプロパティの未対応に到達しました。その後に診断位置を更新したコールバックの引数個数テストも、同じ実行ファイルで期待した拒否を確認しました。 当時の入力指紋の照合（ローカル、`out/kirimasim-targeted-f4010fe9/shared-input-comparison.json`） · 更新後のコールバック検査（ローカル、`out/callback-arity-location/kirimasim-default.json`）

ルート拡張の失敗1件は、観測3行が一致し終了コードも0でした。ランナーは表示された `UVM/ROOT/MULTI` のfatalを未宣言として扱いました。IEEE 1800.2-2020 F.7.2.1が求めるfatalを台帳に登録した後、同じテストが `f4010fe9` の既定シード・シード1・73で通過しました。Ghostは期待したfatalの後に両シードで終了コード2を返しました。上表は先に完了した全件測定の値です。 [ルート拡張の検査](../tests/uF/test_root_extension_construction_requires_fatal_88.sv) · [報告の台帳](../coverage/uvm_reports.json) · 個別測定の比較（ローカル、`out/root-extension-report-f401/comparison.json`）

共通入力のうち、Verilator 5.054でシミュレータ起因の既知差分がある12件は `f4010fe9` の実行時観測が一致しました。Verilator側の再現例は、パラメーター付きレジストリの別名、イベントの待機、パッケージ内のクラスのキャスト、`$finish` 後の終了、先行する型引数を参照する既定型です。 [既知差分の原因](known-differences.ja.md#既知差分の原因) · 照合した12入力（ローカル、`out/kirimasim-targeted-f4010fe9/runtime-matches-with-verilator-known.json`）

同じ `f4010fe9` 測定では、Ghostの失敗記録493件のうち76件が期待値に一致しました。48件はGhostのstrict診断で通過し、25件はGhostの仕様どおりのエラー終了、2件はマクロ定義側での期待した拒否、1件は固定版UVMのリソース待機者の起床タイミングでした。 [Ghostの原因調査](ghost-dual-handoff.ja.md#11月30日から12月4日までのライブラリ方式の再検証) · 照合したテストID（ローカル、`out/kirimasim-targeted-f4010fe9/source-passes-with-ghost-failures.json`）

#### 未対応の構文をUVMから切り分けた例

DPIを要求しない未対応125件のうち、次の3グループを最初の診断から切り分けました。単独例でも `f4010fe9` のシード1・73でそれぞれの診断を再現しました。各マクロで有効にする対照と元の例が期待する `UT:` 出力は同じです。GhostとVerilator 5.054では元の例と対照が両シードで通過し、`f4010fe9` では対照が通過しました。 ケース別の全件記録（ローカル、`out/kirimasim-targeted-f4010fe9/summary.json`）

- 連想配列の42件はすべて、シーケンスライブラリの `seqs_distrib[string] = '{default:0}` に到達しました。42件とも追加で `randc` と副作用のあるメンバー代入の未対応を報告しました。単独例では、未登録のキーを追加せずに既定値を読み出します。`EXPLICIT_LOOKUP` の対照は `exists()` でキーを確認し、同じ値を返します。 [固定版の宣言](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_library.svh#L184-L205) · [単独例](repro/2026-12-04/class_assoc_default.sv)
- 仮想インターフェースの15件はすべて、`T` が仮想インターフェースの `uvm_resource#(T)` の `val` に到達しました。単独例では、クラスのプロパティを通して2つのインターフェースのうち選んだ方に書き込みます。`MODULE_PROPERTY` の対照では同じ仮想インターフェースをモジュール内に保持します。 [固定版のメンバー](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_resource.svh#L52-L60) · [単独例](repro/2026-12-04/class_virtual_interface.sv)
- シーケンサの応答履歴2件は、待機を含むタスクにクラスのキューを `ref` で渡します。単独例は遅延の前後に値を1個ずつ追加します。`LOCAL_ACTUAL` の対照はローカルのキューを渡し、終了後の値をクラスのキューに反映します。 [応答履歴の検査](../tests/u15/test_sequencer_response_history_shares_exact_handles_without_affecting_a_peer.sv) · [単独例](repro/2026-12-04/class_queue_ref_argument.sv)

### kirimasim 10d5be86のソースからの全件測定

12月4日にスイート `c1cfb798` の全2,826入力の測定が完了しました。固定版UVM 2020.3.1・既定シード・DPI無効で、1入力の上限は900秒です。実行時一致2,157件、期待したコンパイル拒否99件、失敗384件、未対応186件でした。タイムアウトと異常終了は0件です。 全件記録（ローカル、`out/kirimasim-targeted-10d5be86/result.json`）

ルート拡張に必要なfatalを台帳に登録したことで、段階1の実行時一致は822件から823件に増えました。他の段階の件数は `f4010fe9` と同じです。コールバックと定数フィールドのマクロ検査は診断の期待を更新した入力です。これら2件とルート拡張について `f4010fe9` の個別再実行も照合に用いると、現行スイートの全2,826件で判定と保存済みの観測行が一致しました。 以前のビルドとの照合（ローカル、`out/kirimasim-targeted-10d5be86/comparison.json`）

リリース版kirimasim、Verilator、Ghostの記録と入力指紋が一致する2,822件では、実行時一致2,156件、期待したコンパイル拒否97件でした。 [共通入力の比較](results.ja.md#共通2822入力の比較) · 入力指紋の照合と段階別結果（ローカル、`out/kirimasim-targeted-10d5be86/shared-input-comparison.json`）

### kirimasim 56bf484fのソースからの全件測定

12月4日にスイート `37c5306e` の全2,826入力の測定が完了しました。テストの入力は `10d5be86` の測定に使った `c1cfb798` と同じです。固定版UVM 2020.3.1・既定シード・DPI無効で、1入力の上限は900秒です。実行時一致2,158件、期待したコンパイル拒否99件、失敗384件、未対応185件でした。未対応にはDPIを要求する61件を含みます。タイムアウトと異常終了は0件です。 全件記録（ローカル、`out/kirimasim-targeted-56bf484f/result.json`）

`10d5be86` と全件を照合すると、判定が変わったのは段階4の `randc` の検査1件だけでした。未対応から通過に変わり、同じアイテムを8回送って2ビットの値が全種類を2巡しました。ほかの2,825件は判定と保存済みの観測行が一致しました。この検査はシード1・73でも通過しました。UVMを使わない2巡の単独例も、シード0・1・73で2巡を出力しました。 [元のUVMテスト](../tests/uB/test_rand_send_randc_item_cycles_118.sv) · [単独例](repro/2026-12-04/randc_two_cycles.sv) · 全件の照合（ローカル、`out/kirimasim-targeted-56bf484f/comparison.json`） · 単独例の試行（ローカル、`out/kirimasim-targeted-56bf484f/randc-standalone.json`）

リリース版kirimasim、Verilator、Ghostの記録と入力指紋が一致する2,822件では、実行時一致2,157件、期待したコンパイル拒否97件でした。 [共通入力の比較](results.ja.md#共通2822入力の比較) · 入力指紋の照合と段階別結果（ローカル、`out/kirimasim-targeted-56bf484f/shared-input-comparison.json`）

### kirimasim 0.5.0リリース版の全件測定

12月5日にスイート `2c0bff25` の全2,826入力の測定が完了しました。テストの入力は、`56bf484f` の測定に使った `37c5306e` と同じです。実行ファイルは、リリース版0.5.0のcommit `f4013f2c` から `release` presetでx86-64のUbuntu 24.04上にビルドし、`kirimasim 0.5.0 (commit f4013f2c6934), built with Clang 20.1.8` と表示します。固定版UVM 2020.3.1・既定シード・DPI無効で、1入力の上限は900秒です。0.5.0は `--uvm-dpi` でUVMライブラリのDPI関数を提供しますが、runnerはこれを渡さないため、条件は `56bf484f` と同じです。実行時一致2,171件、期待したコンパイル拒否99件、失敗386件、未対応170件でした。未対応にはDPIを要求する61件を含みます。タイムアウトと異常終了は0件です。 全件記録（ローカル、`out/issue1/kirimasim-0.5.0-full.json`）

| 段階 | 入力 | 実行時一致 | 期待したコンパイル拒否 | 失敗 | 未対応 |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 1,036 | 823 | 48 | 124 | 41 |
| 2 | 102 | 90 | 3 | 8 | 1 |
| 3 | 114 | 65 | 31 | 15 | 3 |
| 4 | 340 | 225 | 4 | 50 | 61 |
| 5 | 252 | 227 | 3 | 20 | 2 |
| 6 | 981 | 740 | 10 | 169 | 62 |
| 合計 | 2,826 | 2,171 | 99 | 386 | 170 |

Verilator 5.054で記録済みの実行時テスト2,250件では、2,151件が一致し、93件が未対応、6件が失敗でした。`tests/u18` でmapやblockの登録を解除するregisterのテスト3件は `null class handle access` で止まり、`tests/uB` と `tests/uC` の3件は別の値を出力します。記録済みのコンパイル拒否95件はすべて通過しました。specのみの実行時テスト476件では、20件が一致しました。4値のテスト8件のうちの7件と、差分の原因をVerilator側と記録している13件です。379件が失敗し、すべてに原因の記録があります（library 316件、interpretation 63件）。77件が未対応で、うち61件はDPIのためです。specのみのコンパイル拒否5件では、4件が通過し、1件は不正な設計が受理されました。

共通の2,822入力では、0.5.0は実行時一致2,170件、期待したコンパイル拒否97件、失敗385件、未対応170件です。`56bf484f` の全件の集計と比べると、実行時一致は2,158件から2,171件に、失敗は384件から386件に増え、未対応は185件から170件に減りました。`56bf484f` の記録はこの測定のマシンにないため、判定が変わったテストは挙げていません。 [共通入力の比較](results.ja.md#共通2822入力の比較)

### kirimasim 5fc42115のソースからの全件測定

12月6日にスイート `27f6eee4` の全2,826入力の測定が完了しました。テストの入力、runner、固定版ライブラリは、`56bf484f` と0.5.0の測定に使った `37c5306e` と同じです。実行ファイルは、kirimasimの `main` の先頭 `5fc42115` を新しく複製し、Mac上で `release` presetでビルドしました。依存ライブラリはビルドがすべて自分で取得し、`56bf484f` のビルドと同じcommitで、DPI用のlibffi 3.8.2が加わっています。表示は `kirimasim 0.5.0 (commit 5fc42115ccff), built with AppleClang 21.0.0.21000401` です。`v0.5.0` のタグは `f4013f2c` ではなく、ブランチ `release/0.5.0-counts` の `ec31382c` を指しています。`f4013f2c` より後のタグのソースの変更は、同じパッチとして `main` にあり、`5fc42115` に含まれます。固定版UVM 2020.3.1・既定シード・DPI無効・1入力900秒の条件で、4並列で16分でした。実行時一致2,171件、期待したコンパイル拒否99件、失敗386件、未対応170件で、タイムアウトと異常終了はありませんでした。段階ごとの件数は、上の0.5.0の表とすべて同じです。0.5.0の記録はx86-64のマシンにあるため、テストごとの照合はしていません。 全件記録（ローカル、`out/kirimasim-targeted-5fc42115/result.json`） · ビルドの由来（ローカル、`out/kirimasim-main-5fc42115/binary.json`）

同じMacで測った `56bf484f` と比べると、15件の判定が変わりました。15件とも、virtual interface型のクラスのプロパティが未実装のため未対応だったテストです。13件が一致に、2件が失敗に変わりました。

- [`u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte`](../tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv) は、`mask 2` を期待する箇所で `mask 3` を出力します。
- [`uE/test_rtl_hw_reset_sequence_reads_the_register_file_through_the_adapter_134`](../tests/uE/test_rtl_hw_reset_sequence_reads_the_register_file_through_the_adapter_134.sv) は、`first reads 4 writes 0 by_address 1 1 1 1` を期待する箇所で `first reads 3 writes 0 by_address 1 1 0 1` を出力します。

ほかの2,811入力は、判定と観測行が変わりませんでした。共通の2,822入力では、`5fc42115` は実行時一致2,170件、期待したコンパイル拒否97件、失敗385件、未対応170件で、0.5.0と同じ件数です。15件の変化のうち、共通入力に含まれないのは上の1件目だけです。 `56bf484f` との照合（ローカル、`out/kirimasim-targeted-5fc42115/comparison.json`） · 共通入力（ローカル、`out/kirimasim-targeted-5fc42115/shared-input-comparison.json`） · [共通入力の比較](results.ja.md#共通2822入力の比較)

### リリース版0.4.0の全体測定

以下はkirimasim 0.4.0（simulatorのcommit `4133d0dffc11`、release build）の現行記録です。12月2日の固定スナップショット2,818件と、同じビルドで個別測定した7件を段階別に集計しました。個別測定には変更したFIFOテスト1件の差し替えを含みます。固定スナップショットの2,818件では、同じ入力指紋を持つ0.2.1の判定・診断とすべて一致しました。 全件記録（ローカル、`out/predictor-failed-beat/kirimasim-current.json`）

runnerは `--timescale=1ns/1ps` で時間単位を指定し、`-D` でmacroを渡し、終了コードとreportの宣言を検査します。DPIを要求するテストはsimulatorを起動せずに `unsupported` と記録します。

| 段階 | テスト | `pass` | `unsupported` | `fail` |
| --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 1 | 0 |
| 1 | 1036 | 48 | 961 | 27 |
| 2 | 102 | 3 | 98 | 1 |
| 3 | 114 | 31 | 78 | 5 |
| 4 | 340 | 4 | 318 | 18 |
| 5 | 252 | 3 | 246 | 3 |
| 6 | 979 | 10 | 947 | 22 |
| 計 | 2824 | 99 | 2649 | 76 |

型 `uvm_object_wrapper` の未対応はすべての段階で観測され、計2588件です。uvm_pkgをimportするだけの段階0のテストも、ここで止まります。`pass`の99件はすべて、patternどおりに拒否された不正designで、実行できたsimulationテストはありません。`fail`の76件は、固定版libraryではcompileできないテストで、[slangの記録](testing.ja.md#slangでのelaboration)のlibraryの記録と一致します。短いセットの31件は、すべてunsupportedです。以前の測定で、kirimasimのrunnerがmacroを`+define+`で渡していた誤りが見つかりました。値に`+`を含むmacroが途中で切れていたので、`-D`に直しています。

#### 段階0で最初に止まる箇所

![パッケージの読み込みが連想配列の宣言に達する。整数だけを使う最小例はkirimasimで構文解析を通過し、Verilatorでは実行して41を出力する。](images/kirimasim-stage-zero.ja.svg)

診断には `uvm_policy` の `m_extensions` が現れます。オブジェクトハンドルを値、ラッパーハンドルを添字にしたクラスメンバーの連想配列です。同じkirimasimビルドは、整数だけを使う単独例の `parse` を通過しました。シミュレーションでは、クラス内とモジュール内のどちらの `int values[int]` も未対応でした。クラス内の固定長配列では同じ書き込みと読み出しを完了しました。Verilator 5.054は両方の連想配列で `UT: stored 41` を出力しました。 [固定版の宣言](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_policy.svh#L51) · 観測記録（ローカル、`out/repository-continuation-20261202/kirimasim-040/array-control/scope-control.json`） · 追加の対照（ローカル、`out/repository-continuation-20261202/kirimasim-040/array-control/further-controls.json`）

リポジトリのルートから各ソースを個別に実行します。期待出力はどちらも `UT: stored 41` です。 [クラスメンバー](repro/2026-12-02/class_member_associative_array.sv) · [モジュールスコープ](repro/2026-12-02/module_scope_associative_array.sv)

```sh
kirimasim --timescale=1ns/1ps docs/repro/2026-12-02/class_member_associative_array.sv
kirimasim --timescale=1ns/1ps docs/repro/2026-12-02/module_scope_associative_array.sv
```

## 段階ごとのSystemVerilogの機能

各段階は、それより前の段階の機能も必要とします。表には、その段階で新たに加わるものを載せています。3列目は[固定版library](provenance.ja.md#ライブラリと規格)でその機能を使う箇所で、表を書いた時点の固定版、UVM 2020.3.1のcommitへlinkしています。固定版のUVM 2020.3.2はアーカイブだけで公開されています。同じファイルに同じ記述がありますが、`run_test`は`src/base/uvm_test_runner.svh`へ移ったので、表が`uvm_root.svh`に挙げる`$cast`と`#0`はそちらにあります。最後の列は、最初の1800-2023の条項がその機能の条項である[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests/tree/829671c22f7dcbcaced78b59b7fe14f721206c5b)のテストで、commit `829671c2`へlinkしています。それらのoracleはkirimasim-testsにあります。これらをkirimasimで実行すれば、どの言語機能が段階の通過を妨げているかが分かります。

### 段階0：uvm_pkgだけ

| 機能 | 1800-2023 | 固定版libraryで使う箇所 | kirimasim-tests |
| --- | --- | --- | --- |
| package、import、scope解決演算子 | 26.2, 26.3 | [`src/uvm_pkg.sv`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/uvm_pkg.sv): `package uvm_pkg` | [ch26/test_package_import_item_list](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch26/test_package_import_item_list.sv), [ch26/test_package_explicit_import_only_named](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch26/test_package_explicit_import_only_named.sv) |
| fileのinclude、引数付きmacro、条件付きcompile | 22.4, 22.5.1, 22.6 | [`src/uvm_macros.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/uvm_macros.svh): includeとifndefの指示子 | [ch22/test_include_nested](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch22/test_include_nested.sv), [ch22/test_macro_use_space_before_arguments](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch22/test_macro_use_space_before_arguments.sv), [ch22/test_ifdef_nested](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch22/test_ifdef_nested.sv) |
| 継承、virtual method、抽象class | 8.13, 8.20, 8.21 | [`src/base/uvm_object.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_object.svh): `virtual class uvm_object` | [ch8/test_class_inherit](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_inherit.sv), [ch8/test_virtual_method](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_virtual_method.sv), [ch8/test_abstract_class_basic](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_abstract_class_basic.sv) |
| class外の宣言、typedef class、localとprotectedのmember | 8.24, 8.27, 8.18 | [`src/base/uvm_component.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_component.svh): `extern`宣言117個 | [ch8/test_class_extern](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_extern.sv), [ch8/test_forward_class_typedef_parameterized](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_forward_class_typedef_parameterized.sv), [ch8/test_class_local_protected_access_and_modifier_order](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_local_protected_access_and_modifier_order.sv) |
| parameter付きclassと、特殊化ごとのstatic member | 8.25, 8.9, 8.10 | [`src/base/uvm_registry.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_registry.svh): `static this_type m_inst` | [ch8/test_parameterized_class_static_per_specialization](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_parameterized_class_static_per_specialization.sv), [ch8/test_class_static_method](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_static_method.sv) |
| initial procedureより前に実行するstaticの初期化 | 6.8, 6.21 | [`src/base/uvm_registry.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_registry.svh): `local static bit m__initialized=__deferred_init()` | [ch6/test_class_static_init_order](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_class_static_init_order.sv), [ch6/test_static_initializer_runs_once](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_static_initializer_runs_once.sv) |
| string、動的配列、queue、連想配列 | 6.16, 7.5, 7.10, 7.8 | [`src/base/uvm_globals.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_globals.svh): queueの`uvm_deferred_init` | [ch6/test_string_methods_3](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_string_methods_3.sv), [ch7/test_dynamic_array_ops](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_dynamic_array_ops.sv), [ch7/test_queue_push_pop](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_queue_push_pop.sv), [ch7/test_assoc_string_empty_and_reverse_order](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_assoc_string_empty_and_reverse_order.sv) |
| enumとそのmethod | 6.19 | [`src/base/uvm_globals.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_globals.svh): `uvm_enum_wrapper`の`first()`、`next()`、`name()` | [ch6/test_enum_named_constants](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_enum_named_constants.sv), [ch6/test_enum_first_last](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch6/test_enum_first_last.sv) |

### 段階1：最小のrun_test

| 機能 | 1800-2023 | 固定版libraryで使う箇所 | kirimasim-tests |
| --- | --- | --- | --- |
| join_noneのfork、wait fork、disable fork | 9.3.2, 9.6.1, 9.6.3 | [`src/base/uvm_phase_hopper.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_phase_hopper.svh): `fork`、`disable fork`; [`src/base/uvm_objection.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_objection.svh): `wait fork` | [ch9/test_join_none_children_start_after_parent_blocks](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_join_none_children_start_after_parent_blocks.sv), [ch9/test_wait_fork_ignores_grandchildren](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_wait_fork_ignores_grandchildren.sv), [ch9/test_disable_fork_ends_loops_and_class_tasks](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_disable_fork_ends_loops_and_class_tasks.sv) |
| processの制御：self、status、kill、await | 9.7 | [`src/base/uvm_phase.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_phase.svh): `kill()`; [`src/base/uvm_process_guard_base.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_process_guard_base.svh): `status()`、`kill()` | [ch9/test_process_self_status_kill](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_process_self_status_kill.sv), [ch9/test_process_class_control](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_process_class_control.sv) |
| 名前付きeventと、levelで待つwait | 15.5, 9.4.3 | [`src/base/uvm_event.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_event.svh): `->m_event`; [`src/base/uvm_objection.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_objection.svh): `wait (...)` | [ch15/test_event_triggered](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_event_triggered.sv), [ch15/test_event_wait_after_trigger](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_event_wait_after_trigger.sv), [ch9/test_ch9_extra_wait_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_ch9_extra_wait_forms.sv) |
| parameter付きmailbox | 15.4 | [`src/base/uvm_phase.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_phase.svh): `mailbox #(uvm_phase) m_phase_hopper` | [ch15/test_mailbox_basic](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_mailbox_basic.sv), [ch15/test_mailbox_messages_between_processes](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_mailbox_messages_between_processes.sv) |
| class handle間の$cast | 8.16 | [`src/base/uvm_root.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_root.svh): `$cast` | [ch8/test_cast_class](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_cast_class.sv) |
| with節付きの配列の検索と並べ替えのmethod | 7.12.1, 7.12.2 | [`src/base/uvm_phase.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_phase.svh): `find_index(...) with (...)`; [`src/base/uvm_root.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_root.svh): `sort() with (...)` | [ch7/test_array_find_index](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_array_find_index.sv), [ch7/test_array_sort](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_array_sort.sv) |
| $value$plusargs | 21.6 | [`src/base/uvm_root.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_root.svh): `+UVM_TESTNAME`; [`src/base/uvm_cmdline_report.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_cmdline_report.svh): `+UVM_VERBOSITY` | [ch21/test_value_plusargs_first_match](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch21/test_value_plusargs_first_match.sv) |
| $sformatf、0の遅延、$finish | 21.3.3, 9.4.1, 20.2 | [`src/base/uvm_root.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_root.svh): `$sformatf`、`#0`、`$finish` | [ch21/test_sformatf](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch21/test_sformatf.sv), [ch9/test_fork_child_zero_delay](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_fork_child_zero_delay.sv), [ch20/test_finish_ends_simulation](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch20/test_finish_ends_simulation.sv) |

### 段階2：factory

| 機能 | 1800-2023 | 固定版libraryで使う箇所 | kirimasim-tests |
| --- | --- | --- | --- |
| parameter付きclassのclass scopeを通したstatic methodの呼出し | 8.23, 8.25.1 | [`src/base/uvm_registry.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_registry.svh): `type_id::create`が呼ぶ`static function T create` | [ch8/test_class_scope_nested_class_and_static_access](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_scope_nested_class_and_static_access.sv), [ch8/test_extern_method_class_scope_current_specialization](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_extern_method_class_scope_current_specialization.sv) |
| class handleとstringを添字とする連想配列 | 7.8.3, 7.8.2 | [`src/base/uvm_factory.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_factory.svh): `m_types[uvm_object_wrapper]` | [ch7/test_assoc_class_key_order_is_stable](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_assoc_class_key_order_is_stable.sv), [ch7/test_assoc_string_empty_and_reverse_order](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_assoc_string_empty_and_reverse_order.sv) |

### 段階3：config_db

| 機能 | 1800-2023 | 固定版libraryで使う箇所 | kirimasim-tests |
| --- | --- | --- | --- |
| 別のclassの特殊化を継承するparameter付きclassと、そのstatic member | 8.25, 8.9 | [`src/base/uvm_config_db.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_config_db.svh): `class uvm_config_db#(type T=int) extends uvm_resource_db#(T)` | [ch8/test_param_class_extends_param_class](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_param_class_extends_param_class.sv), [ch8/test_parameterized_class_static_per_specialization](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_parameterized_class_static_per_specialization.sv) |
| class propertyをlevelで待つwait | 9.4.3 | [`src/base/uvm_resource_base.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_resource_base.svh): `wait (modified == 1)` | [ch9/test_ch9_extra_wait_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_ch9_extra_wait_forms.sv) |

### 段階4：sequence

| 機能 | 1800-2023 | 固定版libraryで使う箇所 | kirimasim-tests |
| --- | --- | --- | --- |
| inline制約付きのrandomize() | 18.7 | [`src/macros/uvm_sequence_defines.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/macros/uvm_sequence_defines.svh): sequenceのmacroの`randomize() with` | [ch18/test_randomize_call_argument_lists_and_with_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_randomize_call_argument_lists_and_with_forms.sv) |
| random memberと制約block | 18.4, 18.5 | [`src/seq/uvm_sequence_library.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_library.svh): `rand int unsigned sequence_count` | [ch18/test_rand_constraints_hold](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_rand_constraints_hold.sv), [ch18/test_constraint_block_all_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_constraint_block_all_forms.sv) |
| semaphore | 15.3 | [`src/seq/uvm_sequence_base.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequence_base.svh): `semaphore m_sequence_state_mutex` | [ch15/test_semaphore_basic](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_semaphore_basic.sv) |
| join_anyのforkと、その後のdisable fork | 9.3.2, 9.6.3 | [`src/seq/uvm_sequencer_base.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/seq/uvm_sequencer_base.svh): `join_any`、`disable fork` | [ch9/test_fork_join_block_timing](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_fork_join_block_timing.sv), [ch9/test_disable_fork_ends_loops_and_class_tasks](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch9/test_disable_fork_ends_loops_and_class_tasks.sv) |

### 段階5：TLM

| 機能 | 1800-2023 | 固定版libraryで使う箇所 | kirimasim-tests |
| --- | --- | --- | --- |
| 大きさを決めたmailboxと、そのnonblockingのmethod | 15.4 | [`src/tlm1/uvm_tlm_fifos.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/tlm1/uvm_tlm_fifos.svh): `local mailbox #(T) m` | [ch15/test_mailbox_bounded_methods](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_mailbox_bounded_methods.sv) |
| 型parameterを型とするhandleを通したmethodの呼出し | 8.25 | [`src/tlm1/uvm_analysis_port.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/tlm1/uvm_analysis_port.svh): `uvm_analysis_imp #(type T=int, type IMP=int)`の`m_imp.write (t)` | 見つからない。近いもの：[ch8/test_class_typed_param](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch8/test_class_typed_param.sv) |
| class名に接尾辞を連結するmacro | 22.5.1 | [`src/macros/uvm_tlm_defines.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/macros/uvm_tlm_defines.svh): `uvm_blocking_put_imp`に`SFX`を連結 | [ch22/test_macro_quotes_escapes_and_paste](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch22/test_macro_quotes_escapes_and_paste.sv) |
| 参照渡しの引数 | 13.5.2 | [`src/tlm2/uvm_tlm2_ifs.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/tlm2/uvm_tlm2_ifs.svh): `ref P p` | [ch13/test_ref_arg](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch13/test_ref_arg.sv) |

commit `829671c2`のkirimasim-testsには、classの型parameterを型とするmemberや引数を通してmethodを呼ぶ実行テストがありません。impはこの形でcomponentに届くため、kirimasim-testsに加える候補です。実行テストにあるparameter付きclassをすべて調べました。

### 段階6：register層

| 機能 | 1800-2023 | 固定版libraryで使う箇所 | kirimasim-tests |
| --- | --- | --- | --- |
| streaming演算子 | 11.4.14 | [`src/reg/uvm_reg_map.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_map.svh): `{ >> {...}} = { << byte {...}}` | [ch11/test_streaming_pack_unpack](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch11/test_streaming_pack_unpack.sv) |
| 添字付きのpart-select | 11.5.1 | [`src/reg/uvm_reg_map.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_map.svh): `values[idx][8*i+:8]` | [ch11/test_part_select_variable_base](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch11/test_part_select_variable_base.sv) |
| class handleを添字とする連想配列 | 7.8.3 | [`src/reg/uvm_reg_map.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_map.svh): `m_regs_info[uvm_reg]` | [ch7/test_assoc_class_null_and_alias_keys](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch7/test_assoc_class_null_and_alias_keys.sv) |
| 制約blockと、pre_randomize・post_randomize | 18.5, 18.6.2 | [`src/reg/uvm_reg_field.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_field.svh): `constraint uvm_reg_field_valid`、`pre_randomize()` | [ch18/test_constraint_block_all_forms](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_constraint_block_all_forms.sv), [ch18/test_pre_post_randomize](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch18/test_pre_post_randomize.sv) |
| read-modify-writeの間に保持するsemaphore | 15.3 | [`src/reg/uvm_reg.svh`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg.svh): `semaphore m_atomic` | [ch15/test_semaphore_keys_limit_concurrent_holders](https://github.com/kurochan001/kirimasim-tests/blob/829671c22f7dcbcaced78b59b7fe14f721206c5b/tests/ch15/test_semaphore_keys_limit_concurrent_holders.sv) |

HDL access（`uvm_hdl_*`）はDPIとVPIを必要とし、通常の実行ではlinkしません。[HDLの条件](testing.ja.md#verilatorのvpi-hdl部分集合)で別に測ります。

## 段階を最新に保つ

テストの追加や変更、helperの変更で、段階が変わることがあります。そのときは、記録を書き直すまでCheckが失敗します：

```sh
python3 tools/kirimasim_stages.py update
python3 tools/kirimasim_stages.py check
```

`update`は追加・削除・変更した項目を1件ずつ出力します。commitの前に変更を見直し、markerが誤った段階に置くテストには理由を付けたoverrideを加えてください。短いセットは、`verilator@5.054`で記録済みの、自分の段階のテストを保つ必要があります。
