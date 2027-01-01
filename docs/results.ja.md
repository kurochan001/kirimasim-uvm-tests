# 現在の実行結果と測定方法

[English](results.md) · [README](../README.ja.md) · [既知差分](known-differences.ja.md)

## 現在のスナップショット

### 2026年12月29日の Nightly

[この日の実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595)では、スイート `d70d4cfe` と Accellera UVM 2020.3.2 を使いました。2,829件のうち2,768件を実行し、DPI 必須の61件は3種類のシミュレータすべてで `unsupported` と記録しました。kirimasim は既定シード、iverilog-uvm と Xezim はシード1・73での一致を求めます。[測定時点の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/README.ja.md) · [最新の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)

| シミュレータ | 一致 | 失敗 | UVM 実装 | 規格解釈 | その他 |
| --- | ---: | ---: | ---: | ---: | ---: |
| kirimasim 0.7.5 `4e16e400` | 2,376 | 392 | 325 | 67 | 0 |
| iverilog-uvm `998f5bd2` | 2,254 | 514 | 318 | 63 | 133 |
| Xezim 0.11.8 `8138069b` | 2,291 | 477 | 310 | 59 | 108 |

右の3列は[原因台帳](known-differences.ja.md#既知差分の原因)に基づく失敗の内訳です。kirimasim の一致には実行時の一致2,277件と期待どおりのコンパイル拒否99件が含まれます。[立ち上げ段階別の集計](kirimasim-stages.ja.md#kirimasimの現在の記録の段階別の内訳)で機能別に確認できます。

### 2026年12月27日の Verilator 全体回帰

[Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) は `8af47fc7` の2値テスト2,821件を Verilator 5.054 と UVM 2020.3.2 で測定しました。実行時シードは1・73です。[判定の記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/latest/verilator.json)では実行時一致2,256件、期待どおりの拒否95件、`known` 470件、`fail` 0件でした。

**タグ付き2,347件に加え、`spec` のみの474件のうち4件が一致**しました。内訳は [GREEDY の割り当て](../tests/u18/test_mam_greedy_fresh_low_history_89.sv)、パッカーの直接復元（[8ビット](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv)・[64ビット](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv)）、[リソースの変更を待つ2プロセス](known-differences.ja.md#1つのリソースを待つ2つのプロセス)です。シード、範囲外の書き込み、プロセスの実行順によって差が表れない場合があり、この測定だけでタグは変わりません。

同日の [Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52051291157) は[報告の許可条件を9件追加](testing.ja.md#時間単位とreportの宣言)した後の `d70d4cfe` を検査しました。共通の判定ファイルが変わったため、Verilator のタグ付き検査は固定の確認用テスト1件だけです。上記の全体回帰は変更前の結果です。

### Kirima UVM との比較

[12月27日のローカル測定](history.ja.md#2026-12-27-kirima-uvmの二つのモードでの全件実行)では、macOS arm64 の kirimasim 0.7.4 で全2,829件をライブラリごとに測定しました。いずれも既定シード、DPI 無効、1件あたり900秒です。

| ライブラリ | 一致 | うち期待どおりの拒否 | 失敗 | 未対応 |
| --- | ---: | ---: | ---: | ---: |
| Accellera UVM 2020.3.2 | 2,373 | 99 | 394 | 62 |
| Kirima UVM v2020.3.2-1 互換モード | 2,373 | 99 | 394 | 62 |
| Kirima UVM v2020.3.2-1 修正モード | 2,702 | 100 | 65 | 62 |

互換モードは公式版と全件の判定と記録された理由が同じでした。修正モードでは失敗329件が一致に変わり、一致から失敗に変わったテストはありません。表は報告の許可条件を変更する前の実測値です。[変更後の再実行](history.ja.md#2026-12-27-割り当てポリシーのテスト2件の宣言)は一部のテストが対象です。

#### 2026年12月30日の Nightly での比較

[同じ実行での比較表](https://github.com/kurochan001/kirimasim-uvm-tests/blob/2078d7a05144aa2e98ac4f6f0ad0d25e1e10fbc4/README.ja.md#kirima-uvm-修正版と-accellera-uvm-の比較)では、各組とも2,829件を測定しました。未対応の61件はすべて DPI が必要なテストです。

| シミュレータ | 公式版で一致 | 修正版で一致 | 修正版だけで一致 | 公式版だけで一致 |
| --- | ---: | ---: | ---: | ---: |
| kirimasim `9f103dfb` | 2,376 | 2,712 | 336 | 0 |
| iverilog-uvm `d199cc16` | 2,254 | 0 | 0 | 2,254 |
| Xezim `51ef8736` | 2,291 | 2,580 | 299 | 10 |

Xezim で公式版だけが一致した10件は、レジスタの TLM アダプタ8件、レジスタを移動した後の予測1件、シーケンスライブラリの `randc` 1件です。[実行ログ](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938/job/163226132356)に各テストの観測値と期待値があります。10件の再実行手順と調査状況は [kirima-uvm #3](https://github.com/kurochan001/kirima-uvm/issues/3) にまとめています。

#### iverilog-uvm の共通コンパイルエラー

[12月30日の Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938) で [iverilog-uvm `d199cc16`](https://github.com/dsellerbrock/iverilog-uvm/commit/d199cc160b88755c3e49dcd7c99f38ce29fe9cbd) と Kirima UVM v2020.3.2-1 修正モードを組み合わせると、[シード1](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938/job/163230041270)と[シード73](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938/job/163230041355)の両方で、実行対象2,768件の最初の診断がすべて `uvm_vreg.svh:647: syntax error` でした。DPI が必要な61件は未対応です。テストごとの挙動を比較する前に共通のパッケージで停止しています。

手元の `3573b130` では、クラスのメンバーへの代入 `(this.r).owner = 1;` は拒否され、`this.r.owner = 1;` は受理されました。切り分け用のコピーで `fix_vreg_region.svh` の代入先 `(REGION).XvregX` から括弧を外すと、次に `uvm_reg_adapter.svh:273` でエラーになりました。`fix_tlm_bus2reg_bytes.svh` 内の `(GP).` を `GP.` にすると、[パッケージの読み込み](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv)は期待値と一致しました。これは1件の切り分けで、変更したコピーの結果は集計に含めていません。最小再現例と調査状況は [kirima-uvm #2](https://github.com/kurochan001/kirima-uvm/issues/2) にまとめています。

### 測定範囲と過去の記録

runtime一致、compiler拒否、未測定入力は実行条件が異なるため、件数を併せて読む方法は[結果を読む](reading-guide.ja.md#結果を読む)を参照してください。

2026-11-21の移行で、固定リリースを5.052から5.054へ変え、2値の全2771入力を5.054のlocal全件測定（seed 1／73）で測り直しました。tagを`verilator@5.054`に付け替えた2312件はこの測定で一致したもので、既知差分の459件は一致しなかったもので、原因は原因の記録に整理し直しました。DPI条件の3つの部分集合も5.054で測り直し、状態は5.052の記録と同じです。hostedのRegression（[run 44905474705](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44905474705)）は2ae19a1bでtag付き2312件をVerilator 5.054で実行し、24 jobすべて成功した。結果を履歴とこの文書に記録した。4値の7件にはVerilatorの記録がありません。2026-11-23には修正後の実行テスト4件が両seedで一致し、不正設計3件が期待した診断で拒否されました。残る修正1件は4値の設定値を検査します。kirimasim 0.1.3（simulatorのcommit 21ee5a43）のrunnerで2026-11-23に当時の全2778入力を再測定し、`out/kirimasim-20261123-doc-review.json` の各入力の指紋とrunnerの指紋を作業ツリーと照合しました。
11月24日に追加した14件の2値シミュレーションはVerilatorの両シードで一致し、protectedメソッドの外部呼出しはコンパイル時に拒否されました。[追加テストの詳細](history.ja.md#2026-11-24-状態変更と未完了要求)

スイートは22 directoryの2829件で、simulation 2729件とelaboration 100件です。
milestoneはM1 1210件（1129／81）、M2 649件（641／8）、M3 970件（959／11）で、括弧内はruntime／elaborationです。
全件が`spec_check: ai`で、人のレビューは記録していません。DPIなし2768件のうち100件は不正elaboration検査であり、HDL-DPI 38件とcommand-line／regex-DPI runtime 23件は別です。

backendの行は通常条件にも含まれる入力を条件を変えて測定した記録であり、結果を別に数える理由は[実行環境の説明](testing.ja.md#uvmライブラリ)で確認できます。

seed 1／73で一致しても検査系は1件と数え、設定で指定したseedも最初の不一致後には実行されない場合があるため、実行範囲の列の読み方は[seed件数の説明](faq.ja.md#q201-全2778テストを2-seedで実行しましたか)で確認できます。

以下の表は測定時のライブラリと実行条件ごとの記録です。2026年12月13日に[固定版を 2020.3.1 から 2020.3.2 に変更](history.ja.md#2026-12-13-固定版のuvmを202032へ移す)しました。

| シミュレータとライブラリ | 観測結果 | 実行範囲 |
| --- | --- | --- |
| Verilator 5.054・UVM 2020.3.2・[12月14日の全体Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49132818743) | `pass` 2,350件（実行時一致2,255件、期待したコンパイル拒否95件）、`known` 468件、`fail` 0件 | `e68e039a` の2値2,818件、シード1・73。[リソースプールの検査](known-differences.ja.md#リソースプールの仮想メソッド)を変更する前の測定。 |
| Verilator 5.054・UVM 2020.3.2・切り替えの前 | `pass` 2349件：runtime 2254＋compile拒否95、`known` 466件、`fail` 3件。失敗のうち2件は2020.3.2の規格との違いとして記録し、残る1件は、2020.3.2が加えた3つのpure methodがhelperになかったもので、補った後はローカル実行でseed 1／73とも一致 | 12月12〜13日にWSL2で、切り替えの前の`67fe0f57`の入力をseed 1／73で測定。 |
| Verilator 5.054・UVM 2020.3.1（12月13日までの固定版） | `pass` 2345件：runtime 2250（うち2件はタグなし）＋compile拒否95、`known` 473件 | runtime一致はseed 1／73。期待compiler拒否は実行時seedを実行しない |
| Verilator 5.054・UVM 2020.3.1と2020.3.2・独自VPI HDL backend | `pass` 37件、`fail` 1件 | 重複する38件の別条件。一致はseed 1／73、差分はseed 1 |
| Verilator 5.054・UVM 2020.3.1と2020.3.2・独自command-line VPI bridge・そのregex DPI | `pass` 20件、`known` 3件 | 重複する23件の別条件。一致はseed 1／73、差分はseed 1 |
| Verilator 5.054・UVM 2020.3.1と2020.3.2・regex DPIとcommand-line DPIで再実行する通常検査系 | `pass` 29件 | `coverage/regex_dpi_variants.txt`による重複する29件の別条件。一致はseed 1／73。12月19日に加えた3件は2020.3.2だけで測定 |
| kirimasim 0.4.0（commit 4133d0dffc11）・UVM 2020.3.1 | 期待したコンパイル拒否99件、unsupported 2649件、fail 76件 | 12月2日の固定スナップショットと、変更後のFIFOテストを含む個別測定7件 |
| kirimasim 開発ビルド `5fc42115`・UVM 2020.3.1 | 実行時一致2171件、期待したコンパイル拒否99件、失敗386件、未対応170件 | 12月6日に `27f6eee4` の2826入力をソースから測定。既定シード・DPI無効・1入力900秒 |
| kirimasim リリース版0.5.0（commit `f4013f2c`）・UVM 2020.3.1 | 実行時一致2171件、期待したコンパイル拒否99件、失敗386件、未対応170件 | 12月5日に `2c0bff25` の2826入力をソースから測定。既定シード・DPI無効・1入力900秒 |
| kirimasim 0.4.1 開発ビルド `56bf484f`・UVM 2020.3.1 | 実行時一致2158件、期待したコンパイル拒否99件、失敗384件、未対応185件 | 12月4日に `37c5306e` の2826入力をソースから測定。既定シード・DPI無効・1入力900秒 |
| kirimasim 0.4.1 開発ビルド `10d5be86`・UVM 2020.3.1 | 実行時一致2157件、期待したコンパイル拒否99件、失敗384件、未対応186件 | 12月4日に `c1cfb798` の2826入力をソースから測定。既定シード・DPI無効・1入力900秒 |
| kirimasim 開発ビルド `f4010fe9`・UVM 2020.3.1 | 実行時一致2156件、期待したコンパイル拒否99件、失敗385件、未対応186件 | 12月4日に `cf7a6fbb` の2826入力をソースから測定。既定シード・DPI無効・1入力900秒 |
| iverilog-uvm `ab8fcba0`・UVM 2020.3.1 | 実行時一致2244件、期待したコンパイル拒否2件、失敗519件、未対応61件 | 12月5日に `2c0bff25` の2826入力をシード1・73で測定し、両シードで一致したものだけを一致に数えた。DPI無効・1入力900秒 |
| Icarus Verilog master `df626f7b`・UVM 2020.3.1 | 未対応2826件 | 12月5日に同じ2826入力を既定シードで1回測定。UVM 2020.3.1のパッケージが未対応の構文で止まる |
| Icarus Verilog 13.0（`v13_0`）・UVM 2020.3.1 | 失敗2765件、未対応61件 | 12月5日に同じ2826入力を既定シードで1回測定。UVM 2020.3.1のパッケージが構文エラーで止まる |
| Lyra `3bdf49ae`・UVM 2020.3.1 | 実行時一致2260件、期待したコンパイル拒否99件、失敗400件、未対応67件 | 12月5日に同じ2826入力を、`bazel build -c opt //:lyra` で作ったビルドにより既定シードで1回測定。DPI無効・1入力3600秒 |

固定ライブラリは、Accelleraがアーカイブだけで公開するUVM 2020.3.2で、339ファイルを
[lock](../third_party/uvm.lock)と照合します。2026年12月13日までは、UVM 2020.3.1（コミット`78c06547a2a0`、326ファイル）でした。

### 共通2,822入力の比較

2026年12月4〜6日の比較では、当時の固定版UVM 2020.3.1を使い、各測定で入力指紋が一致した2,822件を集計しました。全2,826件のうち、追加した2件と診断の期待を変更した2件を除いています。最新の全件比較は[夜間実行の結果](../README.ja.md#夜間実行の結果)にあります。

| シミュレータ | 実行時一致 | 期待した拒否 | 既知差分 | 失敗 | 未対応 | 未測定 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Verilator 5.054 | 2,249 | 93 | 472 | — | — | 8 |
| kirimasim `5fc42115` | 2,170 | 97 | — | 385 | 170 | — |
| iverilog-uvm `ab8fcba0` | 2,243 | 2 | — | 516 | 61 | — |
| Lyra `3bdf49ae` | 2,259 | 97 | — | 399 | 67 | — |

iverilog-uvmはシード1・73の両方で一致したテストを一致に数え、Lyraは既定シードで1回実行しました。kirimasimはDPI無効で実行しました。

12月6日のkirimasim開発版 [`5fc42115`](kirimasim-stages.ja.md#kirimasim-5fc42115のソースからの全件測定) と12月5日の[リリース版0.5.0](kirimasim-stages.ja.md#kirimasim-050リリース版の全件測定)（`f4013f2c`）は、共通入力での件数が同じでした。両測定のスイート `27f6eee4` と `2c0bff25` のテスト入力は、開発版 `56bf484f` の測定に使った `37c5306e` と同じです。

`56bf484f` のソース測定には、48ビット予測器とRTLフィールド書き込みの追加2件、および診断の期待を更新したマクロの検査2件も含みます。`10d5be86` の全件集計からの変化は、`randc` の検査1件が未対応から通過に変わったことだけで、ほかの2,825件は判定と保存済みの観測行が一致しました。その前の `f4010fe9` から `10d5be86` への変化は、ルート拡張のfatalを台帳に登録して通過した1件です。期待を更新したケースは `f4010fe9` でも個別に再実行し、その判定を用いて照合すると `10d5be86` の全件で判定と保存済みの観測行が一致しました。代表31件は別にシードとtierの4設定で測定しています。 [56bf484fのソースからの全件測定](kirimasim-stages.ja.md#kirimasim-56bf484fのソースからの全件測定) · [短いセットの測定記録](kirimasim-stages.ja.md#12月4日の開発ビルドと短いセット)

### Icarus VerilogとLyraの比較測定

12月5日に、スイート `2c0bff25` の全2,826入力を、Icarus Verilog系の3つのビルドとLyraで測定しました。テストの入力は `56bf484f` の測定に使った `37c5306e` と同じです。条件は当時の固定版のUVM 2020.3.1・`UVM_NO_DPI`・時間単位 `1ns/1ps` で、Icarus Verilog系には言語の世代 `-g2012` も指定しました。どのビルドもUbuntu 24.04（x86-64）でソースからビルドし、Icarus Verilog系の実装のソースは読んでいません。 [Issue #1](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1) · [Icarus Verilogのrunner](testing.ja.md#icarus-verilog) · [Lyraのrunner](testing.ja.md#lyra)

| ビルド | 由来 | 版の表示 | 全2,826入力の結果 |
| --- | --- | --- | --- |
| iverilog-uvm | dsellerbrock/iverilog-uvm `ab8fcba08ac9`。`./configure --enable-libveriuser`、Z3 4.8.12 | `Icarus Verilog version 13.0 (devel) (ab8fcba08)` | 両シードで実行時一致2,244件、期待したコンパイル拒否2件、失敗519件、未対応61件 |
| Icarus Verilog master | steveicarus/iverilog `df626f7be8b8`。`./configure` に引数なし | `Icarus Verilog version 14.0 (devel) (s20260301-1375-gdf626f7be)` | 未対応2,826件 |
| Icarus Verilog 13.0 | steveicarus/iverilog のタグ `v13_0`（`dfeee909ed9f`）。`./configure` に引数なし | `Icarus Verilog version 13.0 (stable) (v13_0)` | 失敗2,765件、未対応61件 |
| Lyra | hankhsu1996/lyra `3bdf49ae8016`。`bazel build -c opt //:lyra` | なし。実行ファイルのSHA-256の先頭は `118168e2a235` | 既定シードの1回で実行時一致2,260件、期待したコンパイル拒否99件、失敗400件、未対応67件 |

各ビルドの `./configure` には、導入先を指す `--prefix` も渡しました。13.0は、`autoconf.sh` が追跡対象の `configure` を作り直すため、そのままでは版の表示が `v13_0-dirty` になります。`configure` の実行後に追跡対象の内容へ戻してからビルドし、`v13_0` と表示するものを測りました。

**iverilog-uvm。** シード1は `pass` 2,247件、シード73は `pass` 2,246件で、どちらも未対応は61件です。判定がシードで変わったのは1件だけで、シード1では一致し、シード73では観測行が一致しませんでした。別の3件は両シードとも失敗で、一致しない行だけが異なります。未対応の61件は `:uvm_dpi: yes` のテストで、runnerがDPIのバックエンドを渡さないため実行していません。時間切れは0件です。フォークの `+ntb_random_seed` は、このビルドでもシード1と73で `$urandom` と `randomize()` の値を変え、同じシードでは同じ値を返しました。段階0のコンパイルが読んだファイルは、固定版UVMの165件、テスト1件、時間単位のファイル1件だけで、フォークが同梱するUVMは読んでいません。 [シードで判定が変わったテスト](../tests/u18/test_mam_thrifty_reuses_released_space_after_reconfiguration.sv) · シード1の記録（ローカル、`out/issue1/iverilog-uvm-full-seed-1.json`） · シード73の記録（ローカル、`out/issue1/iverilog-uvm-full-seed-73.json`）

| 段階 | テスト | 実行時一致 | 期待した拒否 | 失敗 | 未対応 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0（uvm_pkgだけ） | 1 | 1 | 0 | 0 | 0 |
| 1（最小のrun_test） | 1,036 | 829 | 0 | 189 | 18 |
| 2（factory） | 102 | 88 | 0 | 13 | 1 |
| 3（config_db） | 114 | 61 | 0 | 50 | 3 |
| 4（sequence） | 340 | 272 | 2 | 65 | 1 |
| 5（TLM） | 252 | 225 | 0 | 27 | 0 |
| 6（register層） | 981 | 768 | 0 | 175 | 38 |

シード1の失敗518件の内訳は、観測行の不一致324件、コンパイル拒否を期待するテスト98件、コンパイルの失敗90件、異常終了4件、宣言のない `UVM_ERROR`／`UVM_FATAL` 2件です。これらの差分の原因は調べていません。規格、固定版UVM、シミュレータのどれによるものかは、この測定からは分かりません。

コンパイル拒否を期待する100件のうち、runnerの判定で一致したのは2件です。残りの98件を、保存した診断で分けました。期待値は変えていません。

| 件数 | コンパイルの結果 |
| ---: | --- |
| 2 | `:expected_stderr_regex:` が指す位置のエラーで拒否した（一致） |
| 80 | テストのファイルの中で、正規表現が求める語を含むエラーを出したが、診断が `ファイル:行:` の形で列を持たない。正規表現の `ファイル:行:列:` から列を外せば一致する |
| 14 | テストのファイルの中でエラーを出したが、列を外しても正規表現に一致しない。診断の文言や引用符が、正規表現の求める形と異なる |
| 1 | 拒否したが、テストのファイルを指すエラーの行がない |
| 3 | 設計を受理した |

異常終了の4件は両シードで同じです。u14の3件では `vvp` がメモリを使い続けます。上限なしでは70 GBを超えてkernelに終了させられたため、全件の測定では各プロセスのアドレス空間を8 GBに制限し、この3件は上限に達して異常終了しました。上限なしで途中まで測った記録と比べると、シード1の900件とシード73の750件で、判定と理由が違ったのはこの3件の終了のしかただけでした。u18の1件はsignal 11で終わり、上限を64 GBに広げても同じでした。 [メモリを使い続ける3件の1つ](../tests/u14/test_sequence_finish_item_null_input_reports_error_before_mid_do.sv) · [signal 11で終わるテスト](../tests/u18/test_coverage_sample_values_recurses_only_through_the_selected_subtree.sv)

**テストの種類ごとの結果。** 両シードの判定を、tag付きのテスト（Verilator 5.054と固定版UVMで期待値を再現したと記録しているもの）とspecのみのテストに分けました。一致の列は、実行時テストでは両シードの実行時一致、コンパイル拒否では期待した拒否です。

| テストの種類 | テスト | 一致 | 失敗 | 未対応 |
| --- | ---: | ---: | ---: | ---: |
| tag付きの実行時テスト | 2,250 | 2,213 | 37 | 0 |
| tag付きのコンパイル拒否 | 95 | 2 | 93 | 0 |
| specのみの実行時テスト | 476 | 31 | 384 | 61 |
| specのみのコンパイル拒否 | 5 | 0 | 5 | 0 |

specのみの実行時テストで失敗した384件は、[原因の記録](known-differences.ja.md#既知差分の原因)では、library 321件、interpretation 59件、simulator 4件です。一致した31件は、4値のテスト8件のうちの7件、原因がsimulatorの13件、libraryの7件、interpretationの4件です。原因がlibraryやinterpretationの11件が一致するのは、原因の記録が挙げる箇所を、iverilog-uvmが止まらずに通るためです。10件では、固定版UVMがnullのhandleを通してmethodを呼ぶか、memberに書き込みます。Verilator 5.054はそこで `Null pointer dereferenced` を出して実行を止めます。iverilog-uvmはnullのhandleについて何も表示せず、最後まで実行します。残る1件では、テストが、constructorを宣言していない固定版のclassに引数つきの `new` を渡します。Verilator 5.054はbuildで拒否し、iverilog-uvmは引数を無視するという警告を出して受理します。UVMを使わない小さなプログラムでも、2つのシミュレータは同じ動作でした。iverilog-uvmでは、nullのhandleを通した呼び出しが型の既定値を返しました。原因の記録は変えていません。コンパイル拒否の表で設計を受理した3件は、tag付きのテスト2件と、原因がlibraryのspecのみのテスト1件です。

tag付きの実行時テストで一致しなかった37件は、観測行の不一致23件、コンパイルの失敗13件、異常終了1件で、記録した理由は両シードで同じです。異常終了は上のu18の1件です。コンパイルの失敗13件が記録した診断は、テストのファイルの `syntax error` が7件、テストのファイルの代入の型についてのエラーが5件（`the type of the variable … doesn't match the context type` 4件、`class value is not assignment-compatible with the context type` 1件）、固定版UVMのファイルを指す `Enumeration name UVM_CVR_ALL has a negative value` が1件です。観測行の不一致23件のうち12件は `tests/u10` にあります。

コンパイルの失敗13件と、記録した診断の位置：

- [`u11/test_pool_constructor_names_and_default_type_keep_local_instances_independent`](../tests/u11/test_pool_constructor_names_and_default_type_keep_local_instances_independent.sv)（48行）
- [`u12/test_request_response_channel_defaults_preserve_component_constructor_identity`](../tests/u12/test_request_response_channel_defaults_preserve_component_constructor_identity.sv)（64行）
- [`u12/test_tlm2_interface_default_and_request_only_types_preserve_virtual_blocking_dispatch`](../tests/u12/test_tlm2_interface_default_and_request_only_types_preserve_virtual_blocking_dispatch.sv)（72行）
- [`u12/test_tlm_interface_base_defaults_and_distinct_type_parameters_dispatch_virtual_transport`](../tests/u12/test_tlm_interface_base_defaults_and_distinct_type_parameters_dispatch_virtual_transport.sv)（68行）
- [`u15/test_pull_port_custom_transaction_events_gate_address_and_data_completion`](../tests/u15/test_pull_port_custom_transaction_events_gate_address_and_data_completion.sv)（62行）
- [`u15/test_pull_port_manual_recording_end_event_gates_pipelined_completion`](../tests/u15/test_pull_port_manual_recording_end_event_gates_pipelined_completion.sv)（63行）
- [`u17/test_register_global_configured_widths_match_public_type_declarations`](../tests/u17/test_register_global_configured_widths_match_public_type_declarations.sv)（固定版UVMの `reg/uvm_reg_model.svh:295`）
- [`uB/test_component_abstract_utils_create_the_overriding_concrete_components`](../tests/uB/test_component_abstract_utils_create_the_overriding_concrete_components.sv)（124行）
- [`uB/test_object_abstract_utils_create_the_overriding_concrete_types_with_fields`](../tests/uB/test_object_abstract_utils_create_the_overriding_concrete_types_with_fields.sv)（126行）
- [`uB/test_object_param_utils_register_each_specialization_with_its_own_proxy`](../tests/uB/test_object_param_utils_register_each_specialization_with_its_own_proxy.sv)（94行）
- [`uC/test_resource_db_default_and_explicit_rsrc_aliases_represent_the_required_container_types`](../tests/uC/test_resource_db_default_and_explicit_rsrc_aliases_represent_the_required_container_types.sv)（39行）
- [`uC/test_resource_db_named_default_and_anonymous_entries_retain_typed_values_and_lookup_identity`](../tests/uC/test_resource_db_named_default_and_anonymous_entries_retain_typed_values_and_lookup_identity.sv)（55行）
- [`uC/test_rtl_parameterized_agents_get_their_own_virtual_interface_136`](../tests/uC/test_rtl_parameterized_agents_get_their_own_virtual_interface_136.sv)（127行）

観測行の不一致23件：

- [`u01/test_random_stability_enum_0_97`](../tests/u01/test_random_stability_enum_0_97.sv)
- [`u10/test_event_cancel_reuse_off_111`](../tests/u10/test_event_cancel_reuse_off_111.sv)
- [`u10/test_event_cancel_reuse_on_111`](../tests/u10/test_event_cancel_reuse_on_111.sv)
- [`u10/test_event_on_off_waits_follow_reset_and_a_second_trigger`](../tests/u10/test_event_on_off_waits_follow_reset_and_a_second_trigger.sv)
- [`u10/test_event_persistent_trigger_data_is_immediate_only_in_the_triggering_time_slice`](../tests/u10/test_event_persistent_trigger_data_is_immediate_only_in_the_triggering_time_slice.sv)
- [`u10/test_event_raw_persistent_wait_is_immediate_in_slice_but_waits_in_a_later_slice`](../tests/u10/test_event_raw_persistent_wait_is_immediate_in_slice_but_waits_in_a_later_slice.sv)
- [`u10/test_event_wait_off_delta_omitted_110`](../tests/u10/test_event_wait_off_delta_omitted_110.sv)
- [`u10/test_event_wait_off_delta_one_110`](../tests/u10/test_event_wait_off_delta_one_110.sv)
- [`u10/test_event_wait_off_delta_zero_110`](../tests/u10/test_event_wait_off_delta_zero_110.sv)
- [`u10/test_event_wait_on_delta_omitted_110`](../tests/u10/test_event_wait_on_delta_omitted_110.sv)
- [`u10/test_event_wait_on_delta_one_110`](../tests/u10/test_event_wait_on_delta_one_110.sv)
- [`u10/test_event_wait_on_delta_zero_110`](../tests/u10/test_event_wait_on_delta_zero_110.sv)
- [`u10/test_pool_global_event_returned_handle_shares_real_synchronization`](../tests/u10/test_pool_global_event_returned_handle_shares_real_synchronization.sv)
- [`u18/test_mam_description_states_0_90`](../tests/u18/test_mam_description_states_0_90.sv)
- [`u18/test_mam_description_states_1_90`](../tests/u18/test_mam_description_states_1_90.sv)
- [`u18/test_vreg_allocate_exposes_the_selected_array_element_external_address`](../tests/u18/test_vreg_allocate_exposes_the_selected_array_element_external_address.sv)
- [`u18/test_vreg_allocate_relocation_releases_its_previous_region`](../tests/u18/test_vreg_allocate_relocation_releases_its_previous_region.sv)
- [`uB/test_callback_macro_unregistered_add_typewide_82`](../tests/uB/test_callback_macro_unregistered_add_typewide_82.sv)
- [`uB/test_size_version_packer_minimum_capacity_64_83`](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv)
- [`uB/test_size_version_packer_minimum_capacity_8_83`](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv)
- [`uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write`](../tests/uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write.sv)
- [`uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle`](../tests/uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle.sv)
- [`uC/test_typed_resource_scalar_string_queue_values_preserve_copy_semantics_accessor_invariance`](../tests/uC/test_typed_resource_scalar_string_queue_values_preserve_copy_semantics_accessor_invariance.sv)

**公式のIcarus Verilog。** masterは、`:uvm_dpi: yes` の61件を除く2,765件すべてが、最初の診断 `sorry: Unpacked structs not supported.` で未対応になりました。runnerはこの形の診断を未対応と数えます。診断の位置まで保存した段階0のテストと、コンパイル拒否を期待する100件では、固定版UVMの `uvm_object_globals.svh:707` でした。段階0のテストは `-g2017` と `-g2023` でも同じでした。13.0は、同じ2,765件すべてが固定版UVMの `dpi/uvm_svcmd_dpi.svh:81` の構文エラーで止まりました。どちらもテストのコードに達する前に固定版UVMのパッケージで止まるので、この結果は個々のテストの内容を測ったものではありません。公式版にはシードを指定するoptionの記載がないため、既定のシードで1回だけ測りました。 masterの記録（ローカル、`out/issue1/icarus-master-full.json`） · 13.0の記録（ローカル、`out/issue1/icarus-v13_0-full.json`）

**Lyra。** 測った実行ファイルは `bazel build -c opt //:lyra` でビルドしたものです。LyraのREADMEにあるビルドの手順は `bazel build //:lyra` で、Bazelの既定のコンパイルモード `fastbuild` になります。同じ負荷の下で続けて測ると、段階0のテストのビルドは、`fastbuild` の実行ファイルで510秒、`-c opt` の実行ファイルで95秒でした。`-c opt` の実行ファイルは、`lyra.runfiles` ディレクトリと `lyra.repo_mapping` とともにBazelの出力ディレクトリから写し、runnerはその写しを実行しました。`fastbuild` の実行ファイルで始めた全件の測定は912件で止めました。その912件では、判定も記録した理由も `-c opt` の実行ファイルと同じです。`-c opt` の測定は `pass` 2,359件、`fail` 400件、未対応67件で、時間切れは0件です。Lyraにはシードを指定するoptionの記載がないため、どのテストも既定のシードで1回だけ実行しました。 段階0の記録（ローカル、`out/issue1/lyra-opt-stage0.json`） · 代表31件の記録（ローカル、`out/issue1/lyra-opt-short.json`） · 全件の記録（ローカル、`out/issue1/lyra-opt-full.json`）

| 段階 | テスト | 実行時一致 | 期待した拒否 | 失敗 | 未対応 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0（uvm_pkgだけ） | 1 | 1 | 0 | 0 | 0 |
| 1（最小のrun_test） | 1,036 | 842 | 48 | 122 | 24 |
| 2（factory） | 102 | 90 | 3 | 8 | 1 |
| 3（config_db） | 114 | 64 | 31 | 16 | 3 |
| 4（sequence） | 340 | 274 | 4 | 61 | 1 |
| 5（TLM） | 252 | 225 | 3 | 24 | 0 |
| 6（register層） | 981 | 764 | 10 | 169 | 38 |

失敗400件は、観測行の不一致319件、コンパイルの失敗78件、宣言していない `UVM_ERROR` の報告2件、設計の受理1件です。観測行の不一致のうち26件ではプログラムが終了コード1で終わり、そのうち7件で記録した理由は、固定版UVMの行を指す実行時のエラー `a member reached through a null object handle` です。コンパイルの失敗の最初のエラーは、71件がテストのファイル、7件が固定版UVMのファイルにあります。未対応67件のうち61件は `:uvm_dpi: yes` のテストで、実行していません。残る6件は `tests/uF` にあり、最初のエラーは、4件が `the '%u' conversion is not yet supported`、2件が `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` です。失敗の原因は調べていません。

コンパイル拒否を期待する100件のうち99件が一致し、リリース版kirimasim 0.5.0で一致した99件と同じテストでした。残る1件の [`uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction`](../tests/uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction.sv) は、kirimasim 0.5.0と同じく設計が受理されました。

テストの種類ごとの判定を、iverilog-uvmと同じ分け方で示します。

| テストの種類 | テスト | 一致 | 失敗 | 未対応 |
| --- | ---: | ---: | ---: | ---: |
| tag付きの実行時テスト | 2,250 | 2,242 | 6 | 2 |
| tag付きのコンパイル拒否 | 95 | 95 | 0 | 0 |
| specのみの実行時テスト | 476 | 18 | 393 | 65 |
| specのみのコンパイル拒否 | 5 | 4 | 1 | 0 |

specのみの実行時テストで失敗した393件は、[原因の記録](known-differences.ja.md#既知差分の原因)では、library 326件、interpretation 61件、simulator 6件です。一致した18件は、4値のテスト8件のうちの7件と、原因がsimulatorの11件です。原因の記録も期待値も変えていません。tag付きの実行時テストで一致しなかった8件は次のとおりです。

- [`u16/test_table_rows_0_93`](../tests/u16/test_table_rows_0_93.sv) と [`u16/test_table_rows_1_93`](../tests/u16/test_table_rows_1_93.sv) は、[`helpers93_table/table_fixture93.svh`](../tests/u16/helpers93_table/table_fixture93.svh) の31行目の `cannot mix strings and integers in a concatenation (use a cast if this is desired) [-Wstring-int-concat]` でコンパイルに失敗します。
- [`uF/test_radix_numeric_0_93`](../tests/uF/test_radix_numeric_0_93.sv) と [`uF/test_radix_numeric_1_93`](../tests/uF/test_radix_numeric_1_93.sv) は、`the '%u' conversion is not yet supported` で未対応です。
- [`uB/test_size_version_packer_minimum_capacity_64_83`](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv)、[`uB/test_size_version_packer_minimum_capacity_8_83`](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv)、[`uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle`](../tests/uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle.sv) は、観測行が一致しません。記録した最初の不一致は、リリース版kirimasim 0.5.0とも、両シードのiverilog-uvmとも同じです。
- [`uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write`](../tests/uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write.sv) は観測行が一致せず、記録した最初の不一致は両シードのiverilog-uvmと同じです。リリース版kirimasim 0.5.0では一致します。

[共通2,822入力の比較](#共通2822入力の比較)では、公式のIcarus Verilogはmasterが未対応2,822件、13.0が失敗2,761件・未対応61件です。どちらも固定版UVMのパッケージで止まるため、比較表から除いています。

**測定の方法。** 全件は、Icarus Verilog系では150件ずつ、Lyraでは48件ずつに分けて測り、1つの記録に合算しました。合算の前に、runnerの指紋、ビルドの指紋、設定がすべての区分で同じこと、実行中に入力が変わっていないこと、全2,826入力が1回ずつ現れることを検査しました。Icarus Verilog系の全件は、同時に4テスト、1入力900秒で測りました。Lyraの全件は、同時に16テスト、1入力3,600秒、プロセスごとのアドレス空間の上限16 GBで測り、4時間40分かかりました。iverilog-uvmとLyraの段階0と代表31件は、全件の前に同じrunnerで測り、どちらも31件が一致しました。iverilog-uvmは両シードで一致しました。

## 結果の解釈

1つのテストに複数の観測がある場合、他の行が一致しても必須の観測に差分があれば全体の成功にはならず、その分類は[判定規則](faq.ja.md#q5-passfailknownunsupportedはどう違いますか)で確認できます。

個別の記録を調べるときは、[差分を調べる](reading-guide.ja.md#差分を調べる)の手順で、結果JSONからソース、期待する観測、runnerの条件を辿れます。

識別子に不慣れな場合は、結果ID、ソースのfile名、UVMクラス、要求IDの関係を[スモークテストの具体例](reading-guide.ja.md#1件のテストをファイルで辿る)で確認できます。

runtimeの出力差分では`reason`が最初に異なる選択行を示すため、指定した期待行の列との比較方法は[観測の規則](testing.ja.md#何を観測するか)で確認してください。

ビルド失敗はシミュレーション開始前の停止、runtime差分はモデル実行中の不一致を表し、それぞれにどのseedの結果があるかは[Q14](faq.ja.md#q14-seedを2つ変えれば決定性や4値の動作も証明できますか)で説明しています。

正当なnegative期待95件は宣言したfixture／type／memberの診断によるcompiler拒否で一致します。
不正design 5件はsubscriberのwrite、visitorのvisit、proxyのget_immediate_children、adapterのacceptの欠落、印字virtual builtin dispatcherの直接生成を受理し、拒否oracleを既知差分として保持します。
受理されてもruntimeは実行せず、simulationの予期しないbuild 141件は別です。passには宣言した期待との一致が必要です。

これらの差分の原因は、下の症状の分類とは別に[原因の記録](known-differences.ja.md#既知差分の原因)で割り当てます。library 329件、interpretation 67件、simulator 21件、DPIの実行条件57件で、未分類の記録はありません。

測定した2値でspecのみの474件は規格由来の出力またはcompile診断期待を保持し（4値のspecのみ8件にはVerilatorの記録がありません）、不正compiler受理5件とsimulation 469件です。simulationのうち2件は、VerilatorがIEEE 1800-2023と異なる動作によってだけ一致し、[1件](known-differences.ja.md#1つのリソースを待つ2つのプロセス)はプロセスの実行順によって一致します。
実行時の検査328件とビルド失敗141件がsimulationの内訳です。[リソースプールの仮想メソッド](known-differences.ja.md#リソースプールの仮想メソッド)の修正後は、固定版で両シードの不一致を確認しました。レポートハンドラのリセット、シーケンサなしのライブラリ起動、繰り返しのバイトイネーブル、空のバイトイネーブル、転送長を短くした読み出し、取消後のポーリング、広幅レジスタ予測でのバイトイネーブル、仮想レジスタが使用中の領域の解放、再設定後のTHRIFTYとNEARBY、メモリ領域の直後の位置へのアクセス、広幅レジスタの最終ビート失敗後のミラー更新、RTLワードの個別にアクセスできるフィールドへの書き込みのバイトマスクは両シードで不一致です。下位履歴のGREEDYテストはseed 1・73で一致し、同じ条件のseed 2で不一致でした。 [レポートハンドラのリセット](history.ja.md#2026-11-28-レポートハンドラのリセットと重要度id別アクション) · [シーケンサなしでの起動](history.ja.md#2026-11-29-シーケンサなしでのライブラリ起動) · [繰り返しバイトイネーブル](history.ja.md#2026-11-29-繰り返しバイトイネーブルの読み出し変換) · [空のバイトイネーブル](history.ja.md#2026-11-29-空のバイトイネーブルの読み出し変換) · [読み出しの転送長](history.ja.md#2026-11-29-読み出しの転送長と配列容量) · [取消後のポーリング](history.ja.md#2026-11-29-取消後のポーリング再開) · [広幅レジスタ予測のバイトイネーブル](history.ja.md#2026-11-29-広幅レジスタ予測のバイトイネーブル) · [広幅レジスタ読み出しの失敗ビート](history.ja.md#2026-12-02-広幅レジスタ読み出しの失敗ビート) · [RTLワードのバイトマスク](history.ja.md#2026-12-04-rtlワードへのフロントドア書き込みとバイトマスク) · [GREEDYの再測定](history.ja.md#2026-11-28-greedyの割り当て履歴) · [仮想レジスタ配列が使用中の領域の保護](history.ja.md#2026-11-29-仮想レジスタ配列が使用中の領域の保護)

API／型名欠落build 43件はtime API 1、sequence-library API 14、HDL slice-view 12、named-concat constructor 1、object active-policy API 5、catcher message-handle 3、印刷されたbase記録状態getter 1、印刷report callback typedef 1、built-in type_id 2、typed resource-DB helper 3です。

time減算build 1件は省略可と印刷されたsecs引数を要求します。
宣言build 2件は既定型の不一致で、別の2件は印刷all_dropped function／taskとclone暗黙scalar／map返却の食違いを保持します。
3件は継承したtype_id registry特殊化の非互換で、1件は5.054の内部エラーです。1件はmemory backdoor_readのprotected access差分で、2件は記載外pure hookを要求する合法resource-base／記載methodだけの完全core-service拡張です。ほか61件はDPI未linkでHDL 38・command-line 23です。
追加の合法build 3件は字面のenum-collection T解釈を使います。
ほか7 buildは厳密なattribute定義6件と印刷enum-unpackの引数を保持します。
さらに3 buildは独自STRUCTUREの依存visitor既定値を保持します。
限定したvirtual抽象overview基底型の2入力は文言の食違いを保持し、明示class基底のcontrolは別に一致します。
ほか3件は印刷返却型の食違いで、専用poolの2件はpool／itemの食違いを保持し、phaseのget_scheduleの1件は、印刷されたstringの引数にclassのhandleを渡す呼び出しを5.054がbuild時に拒否する差分です。
これらのsimulation build 141件にはruntime結果がなく、別command-line条件は20一致、quit-warning差分1件、正規表現の差分2件を保持します。

印刷上は具象のuvm_vreg_cbsの合法構築1入力は、固定版のvirtual宣言でabstractとして拒否され、期待を保持してruntimeはありません。

追加の未登録packetのsimulation build 4件は、predictor型名生成に使うfactory返却型で停止し、runtimeの証拠はありません。IEEEの必須登録前提は作りません。

追加のsimulation build 1件は、大きいflag拡張でのUVM_PACKER_MIN_BITS未定義であり、runtime結果はありません。もう1件だった大きいflag拡張のenum method未対応は、5.054で一致してtagを付けました。

共有handler resetではseverity／ID verbosity値が残り、general／ID値とaction／fileは既定へ戻ります。
期待するresetと後続の境界配送は変更せず、runtimeの既知fixtureが1件増えます。以前のseverity override reset差分も保持します。

別VPI条件は38検査系で、37件が両seed一致です。memory 3入力は実array cellの継承task、分割bank、ROM writeとpokeを扱い、wrapperは別の公開read宣言の制限を保持します。
primitive force／release 9入力は実公開8／40-bit reg／wireと即時release/read動作を検査します。

新規の正時間force_time 8入力は期間5／13、期間内のforce保持、満了後のreg／wire状態、後続更新、未使用target／peer分離を観測します。
共通コンパイル既定時間単位で逐次呼出し、満了瞬間の順序、復帰時刻／戻り値、重なる引数の動作は主張しません。
backendと両runnerは未変更です。実register 6入力は16／40-bit whole変数と合法な2変数split referenceで公開backdoor_read、peek、pokeを観測します。現在のHDL 38記録は今回も未変更で保持します。

E.7の利用できないpathのsequenceは、保持するwarning／転送なし期待に対しseed 1でERRORとread試行の差分を保持し、seed 73結果はありません。
一般型／select／array、時間単位の変換／丸め、重なる時間付き呼出し、失敗／中止、4値は未完です。
重複する一致を通常合計へ加えず、[HDLの準備](testing.ja.md#verilatorのvpi-hdl部分集合)と[既知差分](known-differences.ja.md)を参照してください。

kirimasimのリリース版0.4.0では、2,588件で未対応の型 `uvm_object_wrapper` に到達しました。DPIが必要な61件はrunnerが実行を見送り、未対応と記録しました。失敗76件は、slangの記録で固定版ライブラリが原因のものに一致します。不正設計の検査100件のうち99件は期待した診断で拒否され、残る1件は固定版ライブラリでは合法になって未対応の型に到達しました。[リリース版の段階別結果](kirimasim-stages.ja.md#リリース版040の全体測定) · [slangでのelaboration](testing.ja.md#slangでのelaboration)
いずれも、その障害より後のUVM動作を実行できた証拠ではありません。
`known`・`unsupported`は成功に数えません。コマンドの終了コードだけではスイートの一致件数は分からないため、
[FAQ](faq.ja.md#結果の読み方)の分類と終了規則も確認します。2つのseedでは、決定性や4値の正しさは証明できません。

追加のsimulation build 2件はB.4の方向を限定した型controlで、代入箇所の型不一致とruntimeなしを保持し、必須継承やlibraryだけの原因を主張しない理由は[Q392](faq.ja.md#q392-型関係のcontrolでb4の基底の記述は解決しますか)で説明しています。

## 記録の合算

この節は既存記録を合算してスナップショットの根拠にする条件を説明するもので、初めて手元で測定する場合は[1件を実行するコマンド](faq.ja.md#q3-まず1件だけ動かすにはどうしますか)と[JSONを読む具体例](reading-guide.ja.md#結果jsonを開く)から始められます。

指紋は再利用する記録の正確な入力を識別するため、変更後に古い一致を使えない理由は[実行と結果](glossary.ja.md#実行と結果)を参照してください。

ここでの未測定入力は、以前の版を実行していても現在と互換な記録がない入力を指し、再利用前の確認は[Q15](faq.ja.md#q15-過去の結果を現在も使えるかどう確認しますか)で説明しています。

124回目の拡充時点のsnapshotは[9601387](https://github.com/kurochan001/kirimasim-uvm-tests/commit/960138734ce23d521c36a645315044e070487cfa)から2値のVerilator記録2755件を引き継ぎ、2026-11-09 JSTに段階0の入力1件（M1）を追加しました。4値の7入力にVerilatorの記録はありませんでした。

以下のprofileは記載した条件だけを検査し、別の前提の一致で元の差分を成功へ読み替えない理由と台帳のdirect／controlの役割は[要求対応のガイド](requirements.ja.md#引用要求実行の証拠)で説明しています。

124回目は、外部レビューの7番目の項目であるkirimasimの立ち上げ段階を扱います。[`coverage/kirimasim_stages.json`](../coverage/kirimasim_stages.json)は、テスト自身のsourceにあるUVMの各部分のmarkerから、各テストに0（uvm_pkgだけ）から6（register層）までの段階を割り当て、段階ごとに代表の短いセットを持ちます。
`tools/kirimasim_stages.py`がCheckでこれを検査し、kirimasimのrunnerに渡す短いセットを出力します。124回目の拡充時点での段階別件数は1、1030、95、111、326、250、950件でした。
現在の段階別件数と結果、規則、短いセット、必要なSystemVerilogの機能とkirimasim-testsのテストとの対応は[段階のガイド](kirimasim-stages.ja.md)で説明しています。テストのheaderは変えないため、入力の指紋は変わりません。

u01の新しい段階0の入力1件は、uvm_pkgをimportし、UVM_LOWをimportとpackage名の両方から名指しするだけで、UVM objectを作らず、run_testも呼びません。最初の凍結のまま、tag付けの前後でseed 1／73が一致し、新しい義務1件で扱います。
AI義務は4151件で、旧要求4150件と分類445件はすべて同一です。直接対応は2707テスト、control対応は158テスト、controlのみは56テストです。元の通常2755記録と旧既知463入力は全て維持します。新しい入力はM1に数えます。

12月4日に追加した2件を含め、UVM 2020.3.1でのVerilatorの測定は4値の8入力を除く全2826テスト（simulation 2726／elaboration 100）を覆います。タグ付きの通常一致は2343件で、runtime両seed 2248入力とcompiler拒否95件です。タグのないruntime 2入力も一致します。
既知は473入力で、runtime差分327件、simulation build 141件、runtimeのない不正design受理5件です。specのみは、一致するタグなしの2入力と4値の8入力を含めて483件です。
command-line条件は23検査系（pass 20、known 3）、regex-DPI変種の条件は26件（すべてpass）のままで、どちらも通常の総数へ加算しません。

主引用がある番号は1329で、candidateは0件1158／目標未満763／2件以上561です。
部分2062番号、実際に残る条件、元の段階目標、人の照合、範囲／分母承認は未完で、条件の一致で完了にならない理由は[進捗のガイド](reading-guide.ja.md#対応状況と進捗を読む)で説明しています。

TLM2の同種接続を検査するテストのセットアップを直し、同じkirimasim 0.2.1ビルドで引き続きunsupported、Verilatorでは記録済みの解釈差分になることを確認しました。 [11月28日の再確認](history.ja.md#2026-11-28-tlm2終端ソケットのテストの修正)

バリアの起床なしリセットのテストは、固定版UVMを使ったVerilator 5.054で、シード1・73とも修正後の期待値に一致しました。同じkirimasim 0.2.1ビルドでは引き続きunsupportedです。 [バリアの再確認](history.ja.md#2026-11-28-バリアの起床なしリセット)

商用シミュレータの結果は[投稿方針](faq.ja.md#商用シミュレータとissueの投稿方針)に従って除外します。

このworkspaceで最後に組み立てた証拠の範囲は`out/thin-one-hundred-twenty-sixth-a-evidence-scope.json`です。127回目と128回目の測定は別のsessionで行われ、そのfileはこのworkspaceにありません。129回目以降に足したテストは、測定ごとのbatch fileが`out/`にあり、それらを含む合算の記録はまだありません。

指紋ごとに、識別する入力が異なります。

SHA-256は記録した内容から計算する識別値であり、1つの識別値の一致だけでは実行条件の同一性を示さない理由は[指紋の用語説明](glossary.ja.md#実行と結果)で確認できます。

要求文だけの編集では棚卸しを再生成し、テストのヘッダーの編集ではテスト入力の指紋が変わり互換な実行の証拠が必要になるため、両方の手順は[更新方法](requirements.ja.md#テストや対応付けの更新)を参照してください。

| 識別子 | 識別する内容 | 使い方 |
| --- | --- | --- |
| `inputs_sha256` | テストsource、期待値file、収集したhelper／data、library lock | 各記録を現在のテスト入力と照合する |
| `runner_sha256` | 選択したrunner、`suite_results.py`、`uvm_common.py` | batch間で一致し、`runner_changed`がfalseであることを確認する |
| `uvm_reports` | `coverage/uvm_reports.json`のSHA-256 | 宣言の内容が記録時と同じであることを確認する |
| `dpi_backend_sha256` | コンパイルするregex-DPIとcommand-line VPIのソース、互換ヘッダー | regex-DPIの実行記録を合算する前に照合する |
| `ledger_inputs_sha256` | 正本の範囲、要求、分類、テスト索引、条項catalog | simulationの証拠と別に、生成したinventory／backlogを識別する |

[台帳の識別子](requirements.ja.md#生成レポートの識別)は、生成したレビュー資料のものです。
入力／runnerのhashが一致しても、実行記録を再利用する前にシミュレータ、configuration、libraryの同一性を確認します。

合算する前に、次を確認します。

- Verilatorの記録は現在の2値の全入力を、kirimasimの全件測定は全2,829入力を覆うこと。
- 各記録の`inputs_sha256`が、ランナーの集めた現在のソース、期待出力、関連入力、ライブラリのlockと一致すること。
- batch間でシミュレータの版、configuration、`runner_sha256`が一致し、`runner_changed`がfalseであること。
- Verilator タグ付きの全件が `pass` であること。2値のタグなしテストは `pass` と `known` を分けて集計します。12月27日の全体回帰ではそれぞれ4件と470件でした。

これは現在の入力に対する互換な実行記録の合算であり、全件を単一のコマンドで再実行したという主張ではありません。
追加時の件数と測定、過去のスモーク、build変更の詳細は[開発履歴](history.ja.md)に残します。
更新した記録で以前の記録を置き換える場合も、現在の入力の指紋を先に確認します。

編集がcommentと改行の追加だけのときは、[codeの同一性の検査](testing.ja.md#読みやすさの編集)で、編集した入力が字句、metadataの項目、directive、metacomment、`` `__LINE__ ``を使うファイルでの絶対行番号を保つことを示します。そのような記録は新しい指紋へ持ち越し、古い指紋を`carried_from`に残し、新しい測定とは扱いません。編集した入力のVerilatorの結果は測り直します。

読みやすさ（項目8）は、22のdirectoryすべてで終えました。各directoryの入力と、そのfileを集める他のdirectoryの入力は、seed 1／73で測り直してすべての状態が変わらず、指紋は`tools/code_identity.py`で持ち越し、guestの記録も持ち越しました。絞ったRegressionのrunは次のとおりです。括弧の中は、directoryごとに測り直した入力の数です。

| directory（入力） | Regressionのrun | 結果 |
| --- | --- | --- |
| u17（11） | [42619611363](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42619611363) | tag付き検査6件が一致 |
| u11（20） | [42663897873](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42663897873) | 成功 |
| uG（23） | [42677380895](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42677380895) | 成功 |
| uD（28）、u07（35）、u01（38）、u13（58）、u09（63）、u06（68）、u08（69）、uC（72）、uE（88）、u05（100）、u15（125） | [42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) | 成功 |
| u10（144） | [43024352324](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43024352324) | 成功 |
| u14（147） | [43055148276](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43055148276) | 成功 |
| u19（170） | [43076690673](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43076690673) | 成功 |
| u16（188） | [43099407618](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43099407618) | 成功 |
| u12（205）、uF（214）、uB（241）、u18（652） | [43119845864](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43119845864) | 成功 |

[要求台帳の案](requirements.ja.md)はAI義務4218件と未評価0番号、部分2062／分類445です。
第10章は87／29／0、第18章は393／63／0で、部分契約と元の目標は未完です。
直接対応2773テスト、他の56テストはcontrol専用です。
範囲と分母は未承認です。

## 全出力の比較

runnerは、規格が定める`UT: `行でテストを判定します。reportの書式、printerの表、topologyの表示など、それ以外の出力は規格が定めておらず、判定していません。それでも、同じlibraryと同じテストなら、2つのsimulatorの間でのその出力の違いはsimulatorによるものなので、規格適合とは別の証拠として残します。[`tools/full_output.py`](../tools/full_output.py)は、各テストの標準出力の全体を保存し、保存した2組を比べます。期待値、oracle、判定は変えず、そのfileはrunnerの記録ではありません。

```sh
python3 tools/full_output.py capture --simulator verilator --seed 1 -j 2 --build-jobs 2 --output out/full-verilator
python3 tools/full_output.py capture --simulator kirimasim --kirimasim /path/to/kirimasim --seed 1 -j 8 --output out/full-kirimasim
python3 tools/full_output.py compare out/full-verilator out/full-kirimasim --json out/full-compare.json
```

`capture` は各シミュレータのrunnerで実行し、テストごとの入力指紋を記録します。実行時の作業ディレクトリからの相対パスも含め、リポジトリと一時ディレクトリのパスを置換し、Verilatorの実行情報を除きます。kirimasimの全出力を保存するときは、実行ファイル、UVM、runnerの設定も記録し、保存前にもう一度照合します。`compare` はその設定を比較結果にも残し、指紋が一致する入力の最初の差分行を報告します。指紋の不一致は `inputs differ`、確認できない場合は `inputs unverified` と表示します。

両方の `capture` に `--seed` を付けると、各シミュレータにシードを指定して記録できます。省略時、Verilatorはシード1、kirimasimはシミュレータの既定値を使います。後者は索引のシード欄が `null` になります。

以前のVerilator 5.054の4件では、シード1での再実行とシード1・73の間で全出力が一致しました。12月4日は、段階0のパッケージ読み込みとreport serverの重要度・ID件数の2件で、正規化後の全出力が一致しました。Verilator 5.054はシード1、kirimasim `d9d77154` はrunnerの既定条件で実行しました。報告元ファイルの絶対パスと相対パスは、同じ表記に正規化しています。ローカルの比較結果（`out/kirimasim-uvm-20261204/full-output/comparison-d9d77154.json`）

段階0のパッケージ読み込みは、両方のシミュレータにシード73を指定した場合も、正規化後の全出力が一致しました。 シード73の比較（ローカル、`out/kirimasim-seed-check/comparison-73.json`）

## 再現と結果の保存

同じ`--json`のパスを指定するとそのファイルを上書きするため、[実行コマンド](testing.ja.md#スイートの実行)を使って以前の実行も残す場合は別のファイル名を選びます。

ケースを再実行すると手元の新しい測定が得られ、実行ごとの保存先JSONの指定は[結果を保存するガイド](testing.ja.md#スイートの実行)で確認できます。

1つのJSONに項目がないケースはそのファイルから判定できないため、判定の場所と選択した入力の確認方法は[JSONを読む具体例](reading-guide.ja.md#結果jsonを開く)で説明しています。

一覧の差分を1件だけ調べるときは、記録と同じライブラリ／backend条件を保ち、[1件を実行するコマンド](faq.ja.md#q3-まず1件だけ動かすにはどうしますか)にそのソースのパスを指定します。

JSON出力は選択した実行のローカル記録であり、公開されるCheckバッジとの関係は[Q10](faq.ja.md#q10-nightlyや公開の結果ダッシュボードはどこにありますか)で説明しています。

過去の`out/`ファイルは新規cloneに含まれない場合があるため、[ローカル資料の案内](handoff.ja.md#ファイルとローカル資料)で、再現に使う版管理されたコマンドと任意の測定資料を区別しています。

結果のテストIDは`tests/`より下のパスから`.sv`を除いた形なので、JSONの項目からソースとその期待値ファイルを探すときは[配置の案内](testing.ja.md#ディレクトリ構成)を参照してください。

コマンド、ライブラリの設定は[テストと開発のガイド](testing.ja.md#スイートの実行)で説明します。
`--json out/<name>.json`を指定すると、分類、理由、configuration、指紋を保存します。
`out/`はGitの対象外で、Checkはこのローカル記録を公開しません。
入力、ランナー、実行ファイル、ライブラリが異なる結果は、別の実行条件です。

## 夜間実行

![毎日、最新のmainからビルドしたkirimasim、iverilog-uvm、Xezimで全テストを実行する。3つとも Accellera 公式版と Kirima UVM 修正版を比較する。kirimasim は公式版で前夜の一致を失うとジョブが失敗する。publishジョブは2つのシードを合わせて両方で一致したテストだけを一致とし、Verilatorの最新の全体のRegressionの記録を1回だけ加え、results_history.pyがresultsブランチにレポートを描く。mainのREADMEはその要約の図を表示する。Lyra の手動比較も取り込む。](images/nightly-flow.ja.svg)

[Nightly](../.github/workflows/nightly.yml)は毎晩16:47 UTC（日本時間1:47）と手動の実行で、`main`に対して動きます。kirimasim-testsのNightlyにならい、kirimasim、UVM対応フォークiverilog-uvm、[Xezim](https://github.com/aionhw/xezim)の最新の`main`を、その実行で決めたcommitでソースからビルドし、全テストを固定版UVM 2020.3.2ライブラリ・DPI無効で実行して、結果を`results`ブランチの履歴に加えます。条件は上のローカルの全件測定と同じで、テストごとの制限時間は900秒、kirimasimは既定のシード、iverilog-uvm はライブラリとシード（1、73）の組ごとに1ジョブ、Xezim は両ライブラリ・両シードを1ジョブで実行します。2つのシードの結果は[`tools/merge_seeds.py`](../tools/merge_seeds.py)がまとめ、両方で一致したテストだけを一致とします。Xezimは12月12日に加え、Xezim自身のCIと同じ方法でビルドします。runnerと事前に確かめた内容は[テストのガイド](testing.ja.md#xezim)で説明しています。公式のIcarus Verilogは固定版UVMのパッケージで止まり、Lyraはビルドと実行に何時間もかかるため、Nightlyでは実行しません。固定リリースVerilator 5.054の検査はCheckとRegressionで行います。

3つのシミュレータはそれぞれ同じ実行ファイルで [Kirima UVM v2020.3.2-2 の修正モード](testing.ja.md#kirima-uvm-との比較を再現する)も測定します。手動の `kirimasim_only` を選ぶと、kirimasim の2回だけを実行します。公式版と修正版でテスト・期待値・実行条件を照合したうえで、[同じ実行での比較](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md#kirima-uvm-修正版と-accellera-uvm-の比較)を公開します。修正版の履歴は、v2020.3.2-1 なら `kirimasim@2020.3.2-kirima-1-fix` のように、配布版とシミュレータごとに分けます。レポートでは修正版をシミュレータごとに1行で示します。lock の配布版でまだ実行していないシミュレータは、前の配布版での最新の結果を、その配布版のタグを付けて示します。比較表にはシミュレータごとに両方の測定がそろった最新の組を、日時と実行へのリンク付きで残します。公式版用の原因台帳は適用せず、修正版の失敗は「その他の不一致」に含めます。

[`tools/results_history.py`](../tools/results_history.py)が履歴を保ち、`results`ブランチに[レポート](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)（[English](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#readme)）と図を書きます。`main`のREADMEはその要約図`charts/summary.ja.svg`を表示するので、`main`にcommitしなくても最新の夜の結果がREADMEに出ます。レポートには、各シミュレータの最新結果について次の内容があります。

- 一致（実行して一致した件数と、期待どおりのコンパイル拒否の件数に分けて表示）、不一致、未対応。未対応の括弧内は、DPIバックエンドを使えずに実行を見送った件数です。
- **Fail 合計**とその内訳。測定したスイートの[原因の記録](known-differences.ja.md#既知差分の原因)と `fail` のテストを照合します。分類によってテストの判定や CI の合否は変わりません。
  - **Accellera UVM 実装**（`library`）はリファレンス実装と期待値の差です。[報告した問題](uvm-findings.ja.md)の #42 と #43 が該当します。
  - **規格解釈**（`interpretation`）は規格の読み方で期待値が変わるケースです。現在のスイートでは #44 の直接テスト2件と[バイト配列の回帰テスト](uvm-findings.ja.md#報告した3件の回帰テスト)が該当します。
  - **その他の不一致**は上記以外の失敗です。未分類や実行条件による失敗も含むため、シミュレータの不具合かどうかは個別に調べます。
- 前の夜から新たに一致したテストと、一致しなくなったテスト
- [kirimasimの立ち上げ段階](kirimasim-stages.ja.md)別と、テストのディレクトリ（IEEE 1800.2-2020の章または附属書）別の結果
- 2件以上のテストに共通する理由（多い順）。実装と規格解釈の不一致は、原因の記録で説明しているため除きます。
- 毎晩の件数の図と表

Nightlyのkirimasim、iverilog-uvm、XezimとLyraは、`:uvm_dpi: yes`の61件をすべて`unsupported`として実行を見送ります。ほかのrunnerはそれぞれの実行条件で判定します。12月27日の Verilator の通常の Regression（`8af47fc7`）では61件すべてが`known`でした。

各区分は失敗したテストの数です。原因の記録は AI による分類で、各実行で同じ原因の失敗が起きたと断定するものではありません。`history.json` の `library_fails` は従来どおり実装と規格解釈の合計で、新たに規格解釈の件数を `interpretation_fails` に記録します。内訳が残っていない行は「旧集計」として合算値を表示します。「—」は個別の集計がないことを示します。

[Lyra comparison](../.github/workflows/lyra-comparison.yml) は手動実行です。Lyra `3bdf49ae` を一度ビルドし、20分割したテストを同じ実行ファイルで両ライブラリに対して実行します。Nightly が `main` の最新の全件記録 `lyra-comparison` を取り込み、`manual` と表示します。過去のローカル測定には `local` と表示します。Lyra は x86-64 Linux を必要とし、12月5日にスイート `2c0bff25` と UVM 2020.3.1 で既定シードを使い1回実行しました。ローカル実行の取り込み時は、測定に使ったスイートの版をチェックアウトし、その版のテスト数、段階、原因台帳を使います。

```sh
git worktree add --detach ../suite-2c0bff25 2c0bff25
python3 tools/results_history.py update --history ../results --source local \
  --suite ../suite-2c0bff25 --time 2026-12-05T13:27:45Z \
  --build lyra=3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d out/lyra.json
```

新しいローカル実行も、同じ方法で行を置き換えます。

[Regression](../.github/workflows/regression.yml) の全体実行では、両ライブラリとも同じ2値テスト2,821件を20分割し、シード1と73で測定します。Verilator タグの検証には公式版の結果だけを使います。`spec` のみのテストの不一致は両方とも `known` とします。コマンドラインと正規表現の DPI 検査には公式版を使い、4値のテスト8件はどちらの集計からも除きます。

Verilator 5.054の結果には、`main`での[Regression](#継続的インテグレーション)の全体実行を使います。Nightlyが確認するのは、このブランチで保存期限内の最新の成果物`verilator-regression`だけです。履歴に未登録で、固定版のUVMを使った実行なら、Regressionが使ったcommitでテストを数え、測定日と実行へのリンクを残します。

成果物がない場合、登録済みの場合、UVMの版が異なる場合は、古い成果物を探さずに取り込みを見送ります。取り込みに失敗してもNightlyは続行します。いずれの場合も、レポートには前回のVerilatorの行が元の測定日とスイートのcommitで残ります。初めて取り込みに成功したときに行が表示されます。

`verilator@5.054`のタグはVerilator 5.054で一致したテストに付けているため、一致数は比較の基準です。一致しないspecのみのテストは既知の差異とし、4値のテスト8件は実行しません。

2026年12月13日にUVM 2020.3.2が固定版になるまで、Nightlyは、kirimasimとiverilog-uvmで全テストを、固定版の2020.3.1に加えて2020.3.2でも実行していました。[`tools/run_with_uvm.py`](../tools/run_with_uvm.py)がrunnerに別の版を使わせ、runnerとその指紋は変えません。履歴はそれらの実行を`kirimasim@2020.3.2`と`iverilog-uvm@2020.3.2`として保ちますが、レポートはもう表示しません。また、固定版と違う版で測った行には、測り直すまでのLyraの行のように、その版を記します。固定版は、accellera.orgから一度だけ取得し、その後はダイジェストをキーにActionsのキャッシュに保ちます（[`fetch-uvm-release`](../.github/actions/fetch-uvm-release/action.yml)）。12月12日のNightlyが実行したビルド`33170598`より前のkirimasimはUVM 2020.3.2をコンパイルできず、2020.3.2でのkirimasimの全テストが未対応でした。2020.3.2の`uvm_reg_bus_op`はメンバーに既定値を持ち、`uvm_reg_map`がそのキューを持つためで、これは[kirimasim#203](https://github.com/kurochan001/kirimasim/issues/203)で依頼した機能です。そのビルドで実行した12月12日のNightlyでは、kirimasimは2020.3.2で2274件のテストに一致しました。

kirimasim のジョブは、Accellera 固定版で前夜に一致したテストが不一致または未対応に変わると失敗します（[`tools/results_ratchet.py`](../tools/results_ratchet.py)、kirimasim-testsからの複製）。その場合も結果は公開します。固定版が変わった最初の夜は、jobとレポートの変わったテストの節は、前の夜に`kirimasim@<版>`として残した新しい固定版の結果と比べます。版の変化をkirimasimの変化と数えないためです。一致しないテストがあるだけではjobは失敗しないため、Nightlyが緑でも全テストが一致したとは限りません。結果を出さずに終わったシミュレータはその夜の記録から外れ、レポートは以前の結果をその日付のまま残します。全テストのステータスはブランチの`latest/<simulator>.json`に、全理由はワークフロー実行のジョブログにあります。

夜間実行の結果は、[現在のスナップショット](#現在のスナップショット)のローカル測定と同じく、記録に書かれたcommitについての証拠です。READMEでは[夜間実行の結果](../README.ja.md#夜間実行の結果)の図だけを自動更新します。[kirimasimの進捗図](../README.ja.md#uvm対応の進捗)は12月3日から29日までの主な測定結果を示します。

## 継続的インテグレーション

![Checkはpush・PR・手動、Regressionは週次・手動でタグ付き検査とDPI条件の検査を、全体の実行ではspecのみのテストも実行して記録を残す。Nightlyは毎日・手動でkirimasim、iverilog-uvm、Xezimを実行してresultsブランチに公開し、MeasureとCompareは手動で動く。](images/ci-workflows.ja.svg)

コミットはリポジトリの版を識別するため、リンク先のworkflow実行を手元のファイルと比べる前に対象コミットを確認し、作業の基点を確かめる方法は[引継ぎ時点の説明](handoff.ja.md#引継ぎ時点と目的)を参照してください。

shardは選んだテストを重複なく分担する単位で、最後のgateは全shardの成功を要求し、検査範囲との関係は[Q268](faq.ja.md#q268-checkをshardへ分割すると必要なテスト範囲は減りますか)で説明しています。

[Check](../.github/workflows/check.yml)は`main`へのpush、pull request、手動実行で動きます。
tools jobは、固定ライブラリの整合性、`tools/` 配下で検出したすべてのPython単体テスト、metadata 2829件、要求台帳の案／テスト索引、既知差分の原因の記録、[reportの宣言](testing.ja.md#時間単位とreportの宣言)、[kirimasimの立ち上げ段階](kirimasim-stages.ja.md)を検査します。slang jobは、[全テストをslangでelaborate](testing.ja.md#slangでのelaboration)し、[APIの集計](requirements.ja.md#apiの集計)をテストと照合します。所要は8分ほどです。
Verilator jobは、基点の版から記録入力が変わった通常oracle付き検査、入力が変わった[互換性検査とルートの診断例](accellera-pr1.ja.md)、canaryの`tests/u09/test_common_phases_run_in_order.sv`を、runtimeはseed 1／73で実行します（[選択ツール](../tools/ci_select.py)）。
pushの比較基準には、`main` 上で検証済みの最新の祖先コミットを使います。影響する検査をすべて実行して成功したpushのCheckと、成功した全体Regressionが基準を更新します。手動Check、対象を絞ったRegression、canaryへの切り替えでは更新しません。検証済みの基準がない場合、共通入力が変わった場合、影響する検査が30件を超える場合はcanaryを実行し、全体Regressionを求める警告を出します。検証済みの印を導入した後は、最初に成功した全体Regressionが初回の基準を設定します。別のDPI条件でしか動かないfileが変わったときは、Checkが実行しないfileとして、別の警告で名前を挙げます。準備用actionは、復元またはbuildしたVerilatorが5.054と報告しなければ止まります。Verilator jobは、原因の記録にある再現例10個もbuildし直します。Checkの成功は選んだ検査だけの成功です。

[Regression](../.github/workflows/regression.yml)は手動実行と毎週（土曜17:23 UTC）に動きます。
タグ付き通常検査2347件（seed 1／73のruntime 2252・実行時seedなしのcompiler拒否95）と2値でspecのみの474件を重複しない20 shard（142件が1、141件が19）へ分け、Checkや他のrepositoryがhostedのjob枠を使えるよう同時実行は最大4、各job上限は360分です。
別条件の明示command-line 20件とregex-DPI変種29件はそれぞれ別jobで実行し、gateは3つすべての成功を要求します。新しい要求は実行中のrunを取り消さずに待ちます。待てる要求は1つだけなので、さらに要求が来ると、待っていた要求が置き換わります。手動の実行は`tests/`の下のdirectoryに絞れます（入力`directories`）。そのときは計画のjobが、指定directoryのファイルを使うタグ付きの通常検査を選び、115件ごとに1 shard（端数切り上げ、上限20）を割り当てます。command-lineとregex-DPIのjobにも同じ条件を適用し、共有helperを使う他のdirectoryのテストも対象にします。`directories=compat`では対象が0件になるため、[互換性検査と診断例はローカルで実行](accellera-pr1.ja.md#追加分の実行方法)します。毎週の実行は絞りません。

Regressionの計画のjobは、固定版のVerilatorを[Verilatorのリポジトリ](https://github.com/verilator/verilator)の正式版のtagとも比べます（[`tools/verilator_release.py`](../tools/verilator_release.py)）。新しい正式版があれば、runのページに警告を出します。警告が出てもrunは失敗せず、固定版も変わりません。開発版は対象外です。

全体の実行は、[`tools/ci_select.py --all`](../tools/ci_select.py)で`run_verilator.py --all`と同じ選択をして、specのみのテストも選びます。runnerは、一致しないspecのみのテストを`known`と報告し、shardを失敗させるのは一致しないタグ付き検査だけです。4値のテスト8件は、Verilatorが2値のシミュレータなので実行しません。絞った実行はタグ付き検査だけを選びます。全体の実行では、タグ付き検査が失敗しても各shardが記録を残し、最後のjobが[`tools/merge_parts.py`](../tools/merge_parts.py)で20個の記録を1つにまとめて、成果物`verilator-regression`として90日間保ちます。`merge_parts.py`は、選んだテストがちょうど1回ずつ含まれることを求めます。specのみのテストは12月12日に加えました。それまでの全体の実行は約11.5時間で、加えたテストで各shardは約2割長くなります。

以前の単一Checkはpushごとに全選択を実行していました。分割前の[実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/41976785278)は150分のjob上限を超え、その後の8 shard版も完了していません。
新しいpushで置き換えられなかった唯一の[実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42121591333)では8 shardすべてが150分の上限に達し、2026-10-31より後の他の実行は新しいpushで取り消されました。
この分割でもseed 1／73、compiler拒否の判定規則、固定依存関係、runner指紋は変わらず、選択ツールはrunner指紋に含まれません。
shard数はlocalのbuild時間から見積もったもので、local検証でhostedのRegression成功は立証しません。

最初のRegression起動である42d03abの[run 42359747603](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42359747603)は、command-line jobと20 shardのうち3 shardが完了した時点で取り消しました。
command-line jobは成功し、3 shardは342検査のうち334件が一致しました。8件の差分はすべて制約付きの乱数化に依存する検査で、hostedのimageにはpath上のSMT solverがなく、`randomize()`が失敗していました。
各検査はz3のあるlocalでは一致し、localのpathからz3を外すと、確かめた4件で同じseed 1の値を含む差分を再現しました。以前に成功したCheckは、乱数化する検査を選んでいません。
[準備用action](../.github/actions/setup-verilator/action.yml)はすべてのjobでz3を導入するようになり、取り消したrunはどのcommitのRegression結果でもありません。

修正後のdb06513での[run 42372122368](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42372122368)は、20 shardでタグ付き検査2273件すべてがseed 1／73で一致し、command-line 17件も成功しました。各shardは113〜199分で、360分の上限内でした。hostedのRegressionで初めて全件がそろったこの結果の対象はそのcommitで、後のcommitにはそれぞれのCheckまたはRegressionが必要です。

その後の2回のRegressionは、それぞれのcommitのtag付き検査をすべて対象にしました。読みやすさの編集の後に起動したa3956ceでの[run 43216444797](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43216444797)と、73a73adでの毎週の[run 43643757165](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43643757165)で、どちらも24 jobすべてが成功しました。runnerが時間単位を渡し、reportの宣言を検査するようになった後にe37fb89で起動した[run 44729525874](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44729525874)は、2026-11-21に24 jobすべてが成功しました。これで、現在のrunnerと、そのcommitでtag付きだった検査すべてを、Verilator 5.052のRegressionが対象にしています。e37fb89の後に足した15件のうち、tag付きの14件は、公開したpushのCheckがVerilator 5.052で実行しました。143回目で変更した6件は、[Measureのrun 44848496017](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44848496017)がVerilator 5.052のseed 1／73で実行しました。tag付きの5件は一致し、specのみの1件は記録のとおりに違います。これらの実行は5.052期のsuiteを覆うものです。146回目の移行の[run 44905474705](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44905474705)は、tag付き2312件、command-line 20件とregex-DPI変種26件を5.054で実行し、2026-11-22に24 jobすべてが成功しました（shardは89〜151分、run全体は約11時間半）。結果は[履歴](history.ja.md)に記録しています。

全体のRegressionでは通常のVerilator jobが2値でspecのみのテストも実行します。Checkではslang jobでこれらのテストをelaborateします。HDLの測定値はローカル実行によるもので、kirimasimの測定値はローカル実行と[Nightly](#夜間実行)によるものです。手動のworkflowである[Measure](../.github/workflows/measure.yml)は、指定した`tests/*/test_*.sv`を最大30件まで、tagの有無にかかわらず固定版のVerilator 5.054で実行し、状態を出力します。記録は変えません。もう1つの手動のworkflowである[Compare](../.github/workflows/compare.yml)は、iverilog-uvm `ab8fcba0` をソースからビルドし、立ち上げ段階の代表31件をシード1・73で実行します。代表のどれかが両シードで一致しなければjobは失敗し、記録は変えません。最初の実行である`2e58271a`での[run 47492798698](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/47492798698)では、31件すべてが両シードで一致しました。ビルドはrunnerのimageのg++ 13.3で約5分、代表の実行は約1分でした。全件の比較はローカルで測定します。READMEのバッジは現在のCheckの状態で、このローカル測定とは別です。
CheckやRegressionが成功しても、UVMの完全な適合性や全シミュレータの成功を示しません。結果を自動で公開するのは[Nightly](#夜間実行)だけで、公開先は`results`ブランチです。
