# kirimasim-uvm-tests

[English](README.md) · [検証の引き継ぎ](HANDOFF.md)

[![Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/check.yml/badge.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/check.yml)
[![Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml/badge.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)
[![License: Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

Checkは自動検査の実行状態を示すバッジで、検査する対象は[CIの範囲](docs/results.ja.md#継続的インテグレーション)で確認できます。Nightlyは毎晩、最新のkirimasim、iverilog-uvm、Xezimで全テストを実行します。[その結果](#夜間実行の結果)は下にあります。

IEEE 1800.2-2020のUniversal Verification Methodology（UVM）を対象にした、シミュレータ向け適合性テストです。
[kirimasim](https://github.com/kurochan001/kirimasim)を対象とし、IEEE 1800-2023のSystemVerilog言語を検査する
[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests)と対になります。

UVMに不慣れな場合は、以下の件数を読む前に[読み方ガイド](docs/reading-guide.ja.md#このリポジトリが検査すること)でシミュレータ・ライブラリ・テストの関係を確認できます。

oracleは期待値の根拠を記録し、`spec`は規格、`verilator@5.054`は固定リリースでの再現も示します。
specのみの意味は[用語集の「規格と期待値」](docs/glossary.ja.md#規格と期待値)で説明しています。

> **状態：M4を進行中。** 22の章・付録directoryに全2826件（simulation 2726件・elaboration 100件）があります。
> oracle付きが2347件、specのみが479件で、うち8件は4値です。
> 全件が`:spec_check: ai`で、AIによる照合を記録する意味は[照合の用語](docs/glossary.ja.md#規格と期待値)で説明しています。人による照合は未記録で、M1〜M3の目標は未達です。
> M4はAIが照合した[観測可能な義務の案](docs/requirements.ja.md#計数単位と対象範囲の案)4217件、直接対応テスト2770件と全2826件の索引があります。
> 未対応テスト0件、直接テストのない要求案0件で、[memory-walkの歴史的解釈](docs/faq.ja.md#q134-memory-walk-algorithmをどう解釈していますか)は照合が必要です。
> 未評価0番号・部分2062番号・AI分類445番号で、[未評価0は完了を意味せず](docs/faq.ja.md#q390-未評価の識別子0件なら残作業も0件ですか)、範囲と分母は未承認です。

## 夜間実行の結果

[Nightlyワークフロー](.github/workflows/nightly.yml)は毎晩、[kirimasim](https://github.com/kurochan001/kirimasim)、UVM対応フォーク[iverilog-uvm](https://github.com/dsellerbrock/iverilog-uvm)、[Xezim](https://github.com/aionhw/xezim)の最新の`main`をソースからビルドし、`main`の全テストを固定版UVM 2020.3.2ライブラリ・DPI無効で実行します。kirimasimは既定のシードで、iverilog-uvmとXezimはシード1と73で実行し、この2つは両方で一致したテストだけを一致と数えます。Xezimは12月12日に加えました。下の図は実行のたびに描き直すので、常に最新の夜の結果を示します。

[![最新の夜間実行の結果：各シミュレータの一致・不一致・未対応のテスト数](https://raw.githubusercontent.com/kurochan001/kirimasim-uvm-tests/results/charts/summary.ja.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)

固定版ライブラリが原因で、どのシミュレータでも避けられない不一致は、シミュレータを測る不一致と分けて表示します。固定版ライブラリは、2026年12月13日からUVM 2020.3.2です（[理由と手順](docs/history.ja.md#2026-12-13-固定版のuvmを202032へ移す)）。それまでは2020.3.1で、Nightlyはkirimasimとiverilog-uvmを2020.3.2でも実行していました。別の版で測った行には、その版を記します。kirimasimは、12月12日のNightlyが実行したビルド`33170598`から2020.3.2をコンパイルできます。それより前は、2020.3.2でのkirimasimの全テストが未対応でした（[kirimasim#203](https://github.com/kurochan001/kirimasim/issues/203)）。Nightlyでは実行できないLyraとGhostは、ローカル実行の日付（Ghostは12月14日で2020.3.2、Lyraは12月5日で、測り直すまでは2020.3.1）を付けて載せます。Verilator 5.054は、毎週のRegressionの最新の全体実行の日付を付けて載せます。[`results`ブランチのレポート](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)（[English](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#readme)）には、毎晩の推移、結果が変わったテスト、kirimasimの立ち上げ段階別・章別の結果、多い理由があります。読み方は[夜間実行のガイド](docs/results.ja.md#夜間実行)で説明しています。一致は規格から導いた期待値との照合であり、規格適合の証明ではありません。また夜間実行の結果は、CheckとRegressionが行う固定リリースVerilator 5.054の検査に代わるものではありません。

## UVM対応の進捗

![kirimasimのパッケージ読み込みテストの推移と、UVM 2020.3.1でのVerilator、Ghost、kirimasim、iverilog-uvm、Lyraの結果を示す積み上げ棒グラフ](docs/images/uvm-bringup-progress.ja.svg)

上段は同じ段階0のテストを使った2026年12月3〜4日の推移です。12月4日の開発版 `56bf484f`（0.4.1）では、代表31件がシード1・73と `vm`・`native` の全設定で通過しました。全124試行を固定版UVM・DPI無効でソースから実行し、前の `10d5be86` と観測行が一致しました。 [段階0のテスト](tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv) · [短いセットの測定記録](docs/kirimasim-stages.ja.md#12月4日の開発ビルドと短いセット)

下段は、当時の固定版のUVM 2020.3.1で、入力指紋が一致する2,822件の比較です。kirimasimの開発版 `5fc42115`（リリース版0.5.0の後、12月6日の測定時点で `main` の先頭だったcommit）では、リリース版0.4.0と同数の97件がコンパイル時に期待どおり拒否され、実行時観測2,170件が一致し、385件が失敗し、170件が未対応でした。未対応のうち61件は、runnerがDPIを渡さないためです。この行は、リリース版0.5.0のcommit `f4013f2c` の行を置き換えたもので、件数は同じです。全2,826入力でも、2つの測定は段階ごとの件数まで同じでした。同じ入力で12月4日の開発版 `56bf484f` と比べると、virtual interface型のクラスのプロパティのために未対応だった13件が一致に、1件が失敗に変わりました。kirimasimの測定はいずれもDPI無効です。 [結果と測定方法](docs/results.ja.md#現在のスナップショット) · [5fc42115の全件測定](docs/kirimasim-stages.ja.md#kirimasim-5fc42115のソースからの全件測定)

12月5日に、同じ2,822件でiverilog-uvmとLyraの行を加えました。UVM対応フォークのiverilog-uvm `ab8fcba0` は、シード1・73の両方で実行時観測2,243件が一致し、期待したコンパイル拒否は2件でした。拒否を期待するほかのテストのうち80件は、テストのファイルの中で期待した語を含むエラーを出しましたが、診断に列番号がないため期待の書式に一致しません。公式のIcarus Verilogは、master `df626f7b` が固定版UVMのパッケージを未対応の構文として、13.0が構文エラーとして止め、どちらもテストのコードに達しないため、図には載せていません。`bazel build -c opt //:lyra` でビルドしたLyra `3bdf49ae` は、既定シードの1回の実行で実行時観測2,259件が一致し、kirimasim 0.5.0と同じ97件をコンパイル時に期待どおり拒否し、399件が失敗し、67件が未対応でした。未対応のうち61件は、runnerがDPIを渡さないためです。 [比較測定の詳細](docs/results.ja.md#icarus-verilogとlyraの比較測定) · [Issue #1](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1)

`d9d77154` を表示するローカルビルドでは、全2,824入力のソース測定が完了し、実行時の一致2,156件と期待したコンパイル拒否99件でした。後続の `f4010fe9` と判定が異なったのは、このビルドに含まれる開発中の `randc` 対応で通過した1件だけです。 [ビルドの由来と全件の比較](docs/kirimasim-stages.ja.md#12月4日のソース測定)

## 目次

`unassessed`は条項の評価が未記録の件数、`known`は実測した差分を表し、2種類の残作業の意味は[進捗のガイド](docs/reading-guide.ja.md#対応状況と進捗を読む)と[結果の定義](docs/faq.ja.md#q5-passfailknownunsupportedはどう違いますか)で確認できます。

- [夜間実行の結果](#夜間実行の結果)
- [現在の対象範囲](#現在の対象範囲)
- [スイートの実行](#スイートの実行)
- [現在の実行結果](#現在の実行結果)
- [ドキュメント](#ドキュメント)
- [進め方](#進め方)・[変更や質問の報告](#変更質問の報告)・[ライセンス](#ライセンス)

## 現在の対象範囲

factoryはオブジェクトの生成、phaseは実行段階、TLMはcomponent間のtransactionの受け渡しを扱い、以下の対象一覧に出てくる語は[UVMの構成要素](docs/glossary.ja.md#uvmの構成要素)と[TLMの用語](docs/glossary.ja.md#transaction単位の通信)で確認できます。

- **M1：1207件（simulation 1126・elaboration 81）。** objectとpolicy、reporting、factory、階層、phase、同期、configuration、
  recording、core service、[static callback iteratorを含む型付きutility](docs/faq.ja.md#q397-主引用の追加でiterator条項は完了しますか)、[objectionの取消し](docs/faq.ja.md#q405-drain中の再raiseから何を追加しましたか)と[eventのdelta待機](docs/faq.ja.md#q419-eventのdelta-profileは何を追加しますか)・[取消しと再利用](docs/faq.ja.md#q422-4件の取消しprofileは何を追加しますか)。
- **M2：649件（simulation 641・elaboration 8）。** sequenceとsequencer、request／responseのlifecycle、callback、[記録の制御](docs/faq.ja.md#q413-recording無効化profileはflag-queryに何を追加しますか)、[propertyの記録](docs/faq.ja.md#q416-property-profileはtransaction-markに何を追加しますか)、[payloadのunpack](docs/faq.ja.md#q425-独立したunpack-streamは何を検査しますか)、
  TLM 1のchannel、[入れ子のinput／ref経路](docs/faq.ja.md#q402-delayのreferenceはendpointがcallerのhandleを置換できる意味ですか)を含む一部のTLM 2 transport。uFのF.2.3 port役割、F.2.4.2 state、F.2.4.3 sequence-library検査系は[段階の分類](docs/glossary.ja.md#範囲とカバレッジ)ではM2に数えます。
- **M3：970件（simulation 959・elaboration 11）。** register／field／block／memory／virtual registerのモデル、access path、prediction、
  callback、coverage、割り当て、組み込みtest sequence。uD内のD.3とu01内のmodel API profileは[機能対象の分類](docs/faq.ja.md#q381-同じu01-directory内のprofileを3つのmilestoneへ数える理由は)でM3に数えます。

主引用でM1〜M3に数えるRTL結合テスト14件は、小さな独自のRTL設計でUVMコンポーネントを動かします。5件はレジスタファイルにclocking block、設定データベースの仮想インターフェース、アダプタと予測器付きのレジスタモデル、analysis FIFO経由のscoreboardを接続します。ほかの5件は、activeとpassiveのエージェント、パラメーター付きの仮想インターフェース、独立したクロック、リセットとフェーズジャンプ、組み込みレジスタシーケンスを検査します。 [レジスタファイルの検査](docs/faq.ja.md#q434-rtl結合profileは何を検査しますか) · [テストベンチ構成の検査](docs/faq.ja.md#q455-3回目のレビューのtestbench形のテストは何を検査しますか)

残る4件は、不要な書き込みの抑制、ミラー比較の再有効化、逆順のRTL応答と再試行、フィールド書き込み時にモデル化していないバイトが保持されるかを検査します。 [11月24日の追加テスト](docs/history.ja.md#2026-11-24-状態変更と未完了要求) · [RTLフロントドアのバイトマスク](docs/history.ja.md#2026-12-04-rtlワードへのフロントドア書き込みとバイトマスク)
4値のテスト8件（`:fourstate: yes`）は、型付きイベント、configuration、resource、TLM FIFO、pool、queue、記録、field macroのcopyでXとZの値を検査します。2値のoracleはXやZを表せないためspecのみで、規格が定めていない経路は[4値の節](docs/testing.ja.md#4値の経路)に一覧しています。Ghostのライブラリ方式では、12月4日の2020.3.1でも12月14日の2020.3.2でも両シードで7件が一致し、範囲外のキュー参照ではどちらの版でも固定版UVMの既知差分を確認しました。
乱数化のテスト5件は、作成後のconstraint_modeとrand_mode、inline制約とその名前の範囲、呼出し順、randcの周期という性質で、macroによる乱数化を判定します。[Q438](docs/faq.ja.md#q438-乱数化の性質profileは何を検査しますか)で説明しています。
ユーザーpackageのテスト5件は、agent、sequence、environment、extensionのclassを別ファイルからcompileする4 packageに置き、factoryの静的登録、名前による生成、type_id::create、overrideがpackageの境界を越えて働くことを確かめます。[Q442](docs/faq.ja.md#q442-ユーザーpackageのprofileは何を検査しますか)で説明しています。
段階0のテスト1件は、uvm_pkgをimportして1つのenum値を名指しするだけで、UVM objectを作らず、run_testも呼びません。各テストに0（uvm_pkgだけ）から6（register層）までの段階を与える[kirimasimの立ち上げ段階](docs/kirimasim-stages.ja.md)の最初の段階です。

frontdoorとbackdoorはアクセス経路の名前で、それぞれの役割と実際のHDLアクセスとの違いは[レジスタの用語](docs/glossary.ja.md#レジスタモデル)で説明しています。
組み込みfrontdoorはテストベンチのadapter／sequencer／driverを接続します。
custom frontdoorはsequence本体で記憶域をモデル化し、passive predictorは別の検査系から観測値を入力します。
ユーザー定義backdoorは`uvm_reg_backdoor`の派生クラスでモデル化します。別のHDL検査系38件は独自VPI backendを通じて実際の公開変数を使い、必要な実装のlinkは[HDLの準備](docs/testing.ja.md#verilatorのvpi-hdl部分集合)で説明しています。
command-line 23検査系は、別のVPI引数bridgeと固定UVM regex DPIを明示選択します。
20件が両seed一致、1件は診断severityの差分、2件は正規表現の差分を保持し、bridgeを供給する[command-line runner](docs/testing.ja.md#verilatorのcommand-line部分集合)と、linkしない通常runnerは別の条件です。通常の検査系26件も、[regex-DPI runner](docs/testing.ja.md#verilatorのregex-dpi変種)でこのDPI条件により再実行します。

期待値は引用した規格に基づき、シミュレータとライブラリの組み合わせで差があっても、
規格の期待値を保持します。SystemVerilog言語そのものの検査はkirimasim-testsで扱います。

件数や条項の引用数は、レビュー済みの要求カバレッジの割合ではありません。
M4で主引用の棚卸しと明示的な要求の対応付けを始めましたが、規範的義務の分解と分母の承認は未完です。
[要求台帳のガイド](docs/requirements.ja.md)と[FAQ](docs/faq.ja.md)を参照してください。

## スイートの実行

まず通常runnerで1件を動かして環境を確認し、前提条件とseed指定は[初回実行の案内](docs/reading-guide.ja.md#最初の実行の前に)、別backendが必要な場合は[実行条件の選び方](docs/reading-guide.ja.md#実行条件を選ぶ)を参照してください。

Python 3.10以降が必要です。固定版のoracleにはVerilator 5.054、C++ツールチェーン、make、制約付きの乱数化でVerilatorのモデルが呼び出すz3 solverを使います。
リポジトリのrootから実行します。

```sh
python3 tools/fetch_uvm.py
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-smoke.json tests/u09/test_common_phases_run_in_order.sv
```

fetcherは固定したAccellera UVM 2020.3.2をaccellera.orgから取得して検査するもので、シミュレータとビルド用ツールは[環境のFAQ](docs/faq.ja.md#q2-必要な環境とuvmの取得元は何ですか)に従って別途用意します。スモークのコマンドは1件だけを選びます。
その1件が何を確かめるかは、ソースから期待出力、要求へ辿る[具体例](docs/reading-guide.ja.md#1件のテストをファイルで辿る)で確認できます。
保存したJSONにはケースごとの判定があり、読み方は[ファイルを開く具体例](docs/reading-guide.ja.md#結果jsonを開く)で確認できます。差分を報告した場合は、[差分を調べる](docs/reading-guide.ja.md#差分を調べる)の手順で、検査した期待値と実行条件を確認できます。

oracle付き2347件（runtime 2252・compile拒否95）をすべて実行する場合は、次のコマンドを使います。

```sh
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator.json
```

`--all`を付けると、specのみの471件を含め、すべての2値テストを実行します。
`known`ではコマンドを失敗させず、oracleタグ付きの回帰では失敗させます。
`-j`は並行するテスト数、`--build-jobs`は各ビルド内のC++ジョブ数で、ビルドに時間がかかる理由は[Q13](docs/faq.ja.md#q13-ビルドが重い理由と2種類の並列数の違いは何ですか)で説明しています。
runtimeの各モデルは一度ビルドし、seedごとに新しいプロセスで実行します。
Verilatorのモデルはすべて`--timescale 1ns/1ps`でbuildし、既定のreport serverが`UVM_ERROR`／`UVM_FATAL`を出してよいかは[時間単位とreportの宣言](docs/testing.ja.md#時間単位とreportの宣言)で説明しています。

kirimasimでは`/path/to/kirimasim`をインストール済みの実行ファイルのパスに置き換え、検査対象の選択と結果ファイルの扱いは[runnerのガイド](docs/testing.ja.md#スイートの実行)を参照してください。

```sh
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8 \
  --json out/kirimasim.json
```

kirimasimの進み具合を段階ごとに追うときは、代わりに`$(python3 tools/kirimasim_stages.py short --upto 1)`のように短いセットを渡します。各段階の代表は[短いセット](docs/kirimasim-stages.ja.md#短いセット)に一覧しています。

比較用に、Icarus Verilog系（UVM対応フォークのiverilog-uvmと公式版）には`tools/run_iverilog.py`、Lyraには`tools/run_lyra.py`、Xezimには`tools/run_xezim.py`があります。ビルドの指定、シード、判定は[Icarus Verilog](docs/testing.ja.md#icarus-verilog)と[Lyra](docs/testing.ja.md#lyra)で説明しています。

kirimasim、Ghost、Icarus Verilog、Lyra、Xezimのrunnerは既定で全件を選びます。ライブラリ／DPI設定、Ghostのprofile、テストのmetadata、判定規則、検査は
[テストと開発のガイド](docs/testing.ja.md#スイートの実行)を参照してください。
`out/`はGitの対象外で、ローカルの結果は自動公開しません。[Nightly](#夜間実行の結果)は自分の実行結果を`results`ブランチに公開します。

## 現在の実行結果

simulation一致とcompiler拒否は別の検査なので、以下のラベルと件数は[結果の読み方](docs/reading-guide.ja.md#結果を読む)を参照してください。

2026年12月5日（UTC）に始まった毎週の全体Regression（`2454c4c2`）は24ジョブすべて成功しました。Verilator 5.054でタグ付きの通常検査2,345件、コマンドラインDPI 20件、regex-DPI変種26件を確認しました。実行時のシードは1・73です。4値の8件はspecのみで、Ghostのライブラリ方式で測定しています。[全体Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/47581926426) · [記録の合算](docs/results.ja.md#記録の合算)

追加した48ビットレジスタ予測器の検査は、Verilator 5.054とGhostのライブラリ方式でシード1・73とも通過しました。 [3ワード読み出しの検証](docs/history.ja.md#2026-12-04-到着順を変えた3ワードのレジスタ読み出し)

RTLのフィールド書き込みでは、両シミュレータで固定版UVMのマスク差分を確認しました。ライブラリ側のマスクを変えた対照では隣のバイトが保持されました。 [RTLのバイトマスク検証](docs/history.ja.md#2026-12-04-rtlワードへのフロントドア書き込みとバイトマスク)

各行には、測ったUVMの版を記します。最初と最後の行はUVM 2020.3.2、Ghostの同梱UVMの行はその同梱ライブラリで、ほかの行は2026年12月13日までの固定版のUVM 2020.3.1で測りました。別条件の3行は、12月13日にMacのローカル実行で2020.3.2でも測り、一致したテストも違ったテストも同じでした。

| シミュレータとライブラリ | 観測結果 |
| --- | --- |
| Verilator 5.054・UVM 2020.3.2・通常runner・切り替えの前（WSL2、12月12〜13日、スイート`ad860155`の入力） | runtime 2254件がseed 1／73一致（切り替えた後のスイートでは、うち3件はタグなし）、期待compile拒否95件、既知差分466件、失敗3件。切り替えで、失敗のうち2件は2020.3.2の規格との違いとして記録し、残る1件は、2020.3.2が加えた3つのpure methodがhelperになかったもので、helperを補った後はローカル実行でseed 1／73とも一致しました。2020.3.2での全体のRegressionはまだ実行していません。[切り替え](docs/history.ja.md#2026-12-13-固定版のuvmを202032へ移す) |
| Verilator 5.054・UVM 2020.3.1（12月13日までの固定版）・通常runner | runtime 2250件がseed 1／73一致（うち2件はタグなし）、期待compile拒否95件、既知差分473件 |
| Verilator 5.054・UVM 2020.3.1と2020.3.2・独自VPI HDL backend | 別条件の部分集合38件で、37件が両seed一致、1件が差分 |
| Verilator 5.054・UVM 2020.3.1と2020.3.2・VPI command-line bridge・そのregex DPI | 別条件の23件で20件が両seed一致、3件は既知差分 |
| Verilator 5.054・UVM 2020.3.1と2020.3.2・regex DPIとcommand-line DPIで再実行する通常検査系 | 別条件の26件ですべて両seed一致 |
| kirimasim 開発ビルド `da750929`（0.6.1以降）・UVM 2020.3.1・[Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253)（12月11日、ubuntu-24.04） | スイート `43d790df` の2,826入力で、実行時一致2,171件、期待したコンパイル拒否99件、失敗386件、未対応170件 |
| kirimasim 開発ビルド `5fc42115`（0.5.0以降）・UVM 2020.3.1・ソースからの全件測定 | スイート `e80f62d1` の2,826入力で、実行時一致2,171件、期待したコンパイル拒否99件、失敗386件、未対応170件 |
| kirimasim リリース版0.5.0 `f4013f2c`（コミット「Release kirimasim 0.5.0」。タグ `v0.5.0` はその子孫の `ec31382c` を指す）・UVM 2020.3.1・ソースからの全件測定 | スイート `761b6441` の2,826入力で、実行時一致2,171件、期待したコンパイル拒否99件、失敗386件、未対応170件 |
| kirimasim 0.4.1 開発ビルド `56bf484f`・UVM 2020.3.1・ソースからの全件測定 | スイート `e8b18aee` の2,826入力で、実行時一致2,158件、期待したコンパイル拒否99件、失敗384件、未対応185件 |
| kirimasim リリース版0.4.0・UVM 2020.3.1・全体測定 | 全2824件の合算記録で、期待したコンパイル拒否99件、`unsupported` 2649件、`fail` 76件 |
| iverilog-uvm `a5c63134`・UVM 2020.3.1・[Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253)（12月11日、ubuntu-24.04） | スイート `43d790df` の2,826入力をシード1・73で測定し、両シードで実行時一致2,244件、期待したコンパイル拒否2件、失敗519件、未対応61件 |
| iverilog-uvm `ab8fcba0`・UVM 2020.3.1・全件測定 | スイート `761b6441` の2,826入力をシード1・73で測定し、両シードで実行時一致2,244件、期待したコンパイル拒否2件、失敗519件、未対応61件。 [比較測定](docs/results.ja.md#icarus-verilogとlyraの比較測定) |
| Icarus Verilog master `df626f7b`・UVM 2020.3.1・全件測定 | 同じ2,826入力で、未対応2,826件。UVM 2020.3.1のパッケージが未対応の構文で止まる |
| Icarus Verilog 13.0（`v13_0`）・UVM 2020.3.1・全件測定 | 同じ2,826入力で、失敗2,765件、未対応61件。UVM 2020.3.1のパッケージが構文エラーで止まる |
| Lyra `3bdf49ae`・UVM 2020.3.1・全件測定 | `bazel build -c opt //:lyra` で作ったビルドで、同じ2,826入力を既定シードで1回測定し、実行時一致2,260件、期待したコンパイル拒否99件、失敗400件、未対応67件。 [比較測定](docs/results.ja.md#icarus-verilogとlyraの比較測定) |
| Ghost・同梱UVMの過去の記録 | 1077件で各seed一致205件・不一致872件、1749入力は未測定 |
| Ghost・UVM 2020.3.1（12月13日までの固定版） | 12月4日の2,826入力で、各シード2,334件通過、492件失敗。診断の期待を更新した1件は個別再測定を反映。 [ライブラリ方式の結果](docs/ghost-dual-handoff.ja.md#12月4日のライブラリ方式の全件再測定) |
| Ghost・UVM 2020.3.2 | 12月14日に`6f72b998`の2,826入力で、各シード2,339件通過、487件失敗。失敗のうち391件は固定版ライブラリが原因。 [ライブラリ方式の結果](docs/ghost-dual-handoff.ja.md#12月14日のuvm-202032での全件測定) |

iverilog-uvmと13.0の行の未対応61件は `:uvm_dpi: yes` のテストで、masterの2,826件にも含まれます。`run_iverilog.py` はこれらを実行せず、未対応と報告します。

通常条件での測定では、実行時差分327件（seed 1で326件、追加シードで1件）、simulation build 141件、実行せずに不正な設計が受理されたケース5件を記録しています。
API／宣言、macro、DPIの内訳と限定した前提は[詳しい内訳](docs/results.ja.md#結果の解釈)で説明し、VPIの行は通常条件にも含まれるケースを別条件で測定したもので、スイート総数へ加算しない理由は[測定範囲](docs/results.ja.md#現在のスナップショット)で確認できます。

既知差分にはそれぞれ1件ずつ[原因の記録](coverage/known_causes.json)があり、`tools/known_causes.py`で検査します。すべての記録に原因があり、library 328件、interpretation 65件、simulator 21件、DPIの実行条件57件です。そのうちpackerの容量の2件は、VerilatorがIEEE 1800-2023と異なる動作によってだけ一致するため、タグを付けていません。interpretationの記録は読み方の根拠も持ちます。10件は、規格の別の箇所が誤植と示す宣言や名前を印刷どおりに読むもの、1件はlibraryが印刷に従うもの、54件は文言が二通りに読めるものです。4値のテスト1件にも、固定版libraryでは満たせないため記録があります。kirimasimについては、2428入力が規格の期待値でsimulatorを測る入力で、398入力は固定版libraryのためにどのsimulatorでも期待値に届きません。詳しくは[既知差分の原因](docs/known-differences.ja.md#既知差分の原因)を参照してください。

各テストには`coverage/kirimasim_stages.json`に記録した[kirimasimの立ち上げ段階](docs/kirimasim-stages.ja.md)もあり、段階0が1件、段階1（最小のrun_test）が1036件、段階2（factory）が102件、段階3（config_db）が114件、段階4（sequence）が340件、段階5（TLM）が252件、段階6（register層）が981件です。リリース版0.4.0の全体測定では、すべての段階で`uvm_object_wrapper`が未対応で、実行に達したsimulationテストは0件でした。現在の段階別の結果は[段階別の内訳](docs/kirimasim-stages.ja.md#kirimasimの現在の記録の段階別の内訳)と、毎晩の[Nightlyのレポート](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md#kirimasimの立ち上げ段階別)にあります。

段階0のパッケージ読み込みとreport serverの件数検査の2件で、kirimasim `d9d77154` とVerilator 5.054の全出力が正規化後に一致しました。報告元ファイルの絶対パスと相対パスも同じ表記に揃えています。[全出力の比較](docs/results.ja.md#全出力の比較)

Checkは固定した `pyslang` リリースで全テストをelaborateします。例外91件にはそれぞれ理由を記録しています。APIの集計では未使用が1個、名前だけが29個です。[例外の記録](coverage/slang_frontend.json) · [slangでのelaboration](docs/testing.ja.md#slangでのelaboration) · [APIの集計](docs/requirements.ja.md#apiの集計)

各テストの先頭には、何を確かめるかと、期待出力を引用した条項からどう導いたかを書いたコメントがあります。helperは1行1文で、例外は`` `__LINE__ ``を使うため行の配置を保った`tests/uB/helpers81/report_macros81.svh`だけです。こうした編集がcodeを保つことの示し方は[読みやすさの編集](docs/testing.ja.md#読みやすさの編集)で説明しています。

`known`・`unsupported`は成功に数えません。未測定は、失敗にも一致にも数えません。Ghostの同梱UVMの結果は、固定版ライブラリでの結果を示すものではありません。

詳しい実行条件と記録の範囲は[実行結果と測定方法](docs/results.ja.md)、ライブラリの制約とspecのみのケースは
[既知差分](docs/known-differences.ja.md)にあります。[Check](.github/workflows/check.yml)はツール・metadata・ライブラリ・台帳・原因の記録・reportの宣言・立ち上げ段階の検査と、slangでのelaborationとAPIの集計を行い、
pushとpull requestごとに入力が変わった通常oracle付きVerilator検査と固定canary 1件を実行します。
[Regression](.github/workflows/regression.yml)は手動と毎週、タグ付き通常検査2347件と2値でspecのみの471件を20 shardで、明示command-line 20件とregex-DPI変種26件を別jobで実行します。手動の実行は`tests/`の下のdirectoryに絞れます。
両workflowの通常Verilator jobはタグ付きテストを選びます。Checkのslang jobはspecのみのテストもelaborateします。Ghost、HDL、公式のIcarus Verilog、Lyraのrunnerはローカルで測定します。kirimasimとiverilog-uvmはローカルでも測定し、毎晩[Nightly](.github/workflows/nightly.yml)でも実行します。NightlyはXezimも実行し、結果を`results`ブランチに公開します。CheckやRegressionとは別の手動のworkflowである[Compare](.github/workflows/compare.yml)は、iverilog-uvm `ab8fcba0` をソースからビルドし、代表31件をシード1・73で実行します。

## ドキュメント

各ガイドに全文を対応させた英語版と日本語版を用意し、各ページから対になる言語へ移動できます。
コマンドやAPI識別子の表記は変えません。

| 資料 | English | 日本語 |
| --- | --- | --- |
| 初めて読むときの順序と説明 | [Reading guide](docs/reading-guide.md) | [読み方ガイド](docs/reading-guide.ja.md) |
| 作業の再開と残課題 | [Handoff](docs/handoff.md) · [Claude Code](docs/claude-code-handoff.md) | [ハンドオフ](docs/handoff.ja.md) · [Claude Code](docs/claude-code-handoff.ja.md) |
| テスト形式・実行・変更時の規則 | [Testing guide](docs/testing.md) | [テストと開発のガイド](docs/testing.ja.md) |
| 現在の測定と測定方法 | [Results](docs/results.md) | [実行結果](docs/results.ja.md) |
| 対象範囲の案・要求の対応・カバレッジの棚卸し | [Requirement ledger](docs/requirements.md) | [要求台帳](docs/requirements.ja.md) |
| 用語 | [Glossary](docs/glossary.md) | [用語集](docs/glossary.ja.md) |
| 動作と検査系の範囲 | [FAQ](docs/faq.md) | [FAQ](docs/faq.ja.md) |
| ライブラリの制約とspecのみのケース | [Known differences](docs/known-differences.md) | [既知差分](docs/known-differences.ja.md) |
| kirimasimの立ち上げ段階、短いセット、各段階の言語機能 | [kirimasim stages](docs/kirimasim-stages.md) | [kirimasimの立ち上げ段階](docs/kirimasim-stages.ja.md) |
| 開発・測定の経緯 | [History](docs/history.md) | [開発履歴](docs/history.ja.md) |
| 関連リポジトリとソースの由来 | [Provenance](docs/provenance.md) | [出典](docs/provenance.ja.md) |

## 進め方

| 段階 | 範囲 | 現在の状態・目標 |
| --- | --- | --- |
| M0 | 取得・実行・metadataとツールの検査、Check、スモークテスト | 基盤を実装済み |
| M1 | 基本クラス・policy・factory・phase・objection・設定・reporting | 1207件。各条項2件以上という目標の棚卸しは未完 |
| M2 | sequence・sequencer・TLM・callback | 649件。目標は未達 |
| M3 | レジスタ層（17〜19、D.3、付録E）と共通のAPI規則 | 1.4.2／1.4.3のmodel API profileを含め970件。目標は未達 |
| M4 | 要求台帳とカバレッジ | 進行中。AI要求案4217件、4217要求を2770テストへ直接対応。分母は未承認 |

M1〜M3はUVMのテスト領域、M4は要求の対応付けを扱い、[段階の定義](docs/glossary.ja.md#範囲とカバレッジ)で役割を確認できます。各条項2件という目標の進捗は主引用ごとの棚卸しで追い、必須動作の独立した検査を確認するための追加レビューは[計数の説明](docs/requirements.ja.md#引用要求実行の証拠)で説明しています。

D.3の名前アクセス検査系は規約に従いuDに置き、register層のM3へ数えます。M1〜M3は未完で、M4の開始が前段階の完了を意味しない理由は[段階の用語](docs/glossary.ja.md#範囲とカバレッジ)で説明しています。sequenceの所有／lifecycle、default resource、callback、TLM 2のprotocol／timing／socketの組合せ、
registerの割当／lifecycle、memory packing／端数beat、error／policy／map／prediction／frontdoor／callback／HDL／annex Eの組合せが残ります。
library注釈は規格との照合が必要で、RTL protocolとtimingのcoverageは別作業です。

## 変更・質問の報告

商用シミュレータの結果・出力・診断は利用も受け付けも行わず、第三者のもの、匿名化した要約、添付・リンクも対象です。
[投稿方針](docs/faq.ja.md#商用シミュレータとissueの投稿方針)と日英の[Issueフォーム](.github/ISSUE_TEMPLATE/report.yml)を使い、
IEEE 1800.2-2020の条項と独立した再現例で期待する動作を説明してください。

## kirimasim シリーズ

このリポジトリは kirimasim シリーズの一つです。リポジトリどうしの関係は [kirimasim の README](https://github.com/kurochan001/kirimasim/blob/main/README.ja.md#関連リポジトリ)に、互いにどの版で動かしたかは[一緒に動かした版](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.ja.md)にあります。
シリーズのリポジトリのリビジョン、ビルド、横断レビューは[kirima-meta](https://github.com/kurochan001/kirima-meta)が管理し、このリポジトリもその対象です（[管理対象一覧](https://github.com/kurochan001/kirima-meta/blob/main/SPEC.md#21-管理対象一覧)）。組み合わせの基準は[lock](https://github.com/kurochan001/kirima-meta/blob/main/manifest.lock.json)に記録されています。

| リポジトリ | 内容 |
| --- | --- |
| [kirimasim](https://github.com/kurochan001/kirimasim) | SystemVerilog シミュレータ本体 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | シミュレータ向けの IEEE 1800-2023 の適合テスト |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | シミュレータ向けの IEEE 1800.2-2020（UVM）の適合テスト（このリポジトリ） |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | 検証計画からの回帰テストと Excel の報告書 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | 文書にした方法での SystemVerilog シミュレータの速度比較 |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | 姉妹プロジェクトの SPICE 回路シミュレータ |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | kirimaspice とのミックスドシグナル・シミュレーションの VPI ブリッジ |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | FMI 3 の連成シミュレーションのマスター |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | 実行できる例で kirimasim も確かめる LSI 検証のハンドブック |
| [kurochan001/slang](https://github.com/kurochan001/slang) | kirimasim がフロントエンドに使う slang のフォーク |
| [kirima-meta](https://github.com/kurochan001/kirima-meta) | シリーズのリビジョン、ビルド、横断レビューを管理するメタリポジトリ |

## ライセンス

Apache License 2.0 with LLVM Exceptions（`Apache-2.0 WITH LLVM-exception`）です。
[LICENSE](LICENSE)が原文で、[日本語参考訳](LICENSE.ja.md)は全文の非公式訳です。
ソースの由来と権利の扱いは[出典](docs/provenance.ja.md)と
[テストと開発のガイド](docs/testing.ja.md#権利と出典)を参照してください。
