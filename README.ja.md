# kirimasim-uvm-tests

本プロジェクトの開発に AI を利用しています。人が仕様と変更の採否を判断します。[AI 開発方針](AI_POLICY.ja.md)

[English](README.md)

[検証の引き継ぎ](HANDOFF.md) · [資料の読み方](docs/reading-guide.ja.md) · [FAQ](docs/faq.ja.md)

[![Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/check.yml/badge.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/check.yml)
[![Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml/badge.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)
[![License: Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

### 商用シミュレータおよびその他の商用EDAツールの取り扱い

商用製品のライセンス契約では、リバースエンジニアリング、競合製品の開発を目的とした利用、比較・評価結果の公開などが制限されている場合があります。

本プロジェクトでは、ライセンス契約への抵触を防ぎ、開発の独立性と検証の再現性を確保するため、個々の製品のライセンス条件にかかわらず、以下の行為を禁止します。

- 本プロジェクトの開発・調査・比較・検証を目的として、商用シミュレータやその他の商用EDAツールを実行すること
- これらの製品との動作・性能・実行結果の比較
- リバースエンジニアリングや内部動作の調査
- 上記の行為を第三者に依頼すること
- これらの製品の出力や診断情報を利用・投稿すること

第三者が取得した結果や、匿名化した抜粋・要約も禁止の対象です。ファイルの添付や外部リンクによる共有も禁止します。

実装や検証の根拠には、公開された規格・仕様、自作の最小再現例、解析解、独立した参照モデル、[プロジェクトが認めたオープンソースツール](docs/OPEN_SOURCE_TOOLS.ja.md)を使用してください。

## プロジェクトの概要

バッジはワークフローの実行状態を示します。[Check の検査範囲](#ciの検査範囲)と[シミュレータ別の一致数](#夜間実行の結果)をそれぞれ確認できます。

IEEE 1800.2-2020のUniversal Verification Methodology（UVM）を対象にした、シミュレータ向け適合性テストです。
[kirimasim](https://github.com/kurochan001/kirimasim)を対象とし、IEEE 1800-2023のSystemVerilog言語を検査する
[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests)と対になります。

本テストスイートは **Accellera UVM 2020.3.2** に対応しています。ローカル実行とCIで使う既定のバージョンは [`third_party/uvm.lock`](third_party/uvm.lock) で 2020.3.2 に固定しています。

[Kirima UVM の互換モード・修正モードとの比較](docs/results.ja.md#kirima-uvm-との比較)では、同じシミュレータでライブラリを切り替えたときの違いを確認できます。

**[Accellera UVM リファレンス実装で発見した問題](docs/uvm-findings.ja.md)** に、Accellera に報告した3件と未報告の候補をまとめました。UVM 2020.3.1 と 2020.3.2 の違い、シミュレータ別の実測値、再現テストを確認できます。

[Accellera uvm-tests PR #1 の27本との比較](docs/accellera-pr1.ja.md)に、既存テストとの対応と、追加した規格テスト2本・互換性検査・診断例・ランナーの単体テストをまとめました。

UVMに不慣れな場合は、以下の件数を読む前に[読み方ガイド](docs/reading-guide.ja.md#このリポジトリが検査すること)でシミュレータ・ライブラリ・テストの関係を確認できます。

各テストの `:oracle:` は期待値の根拠を示します。`spec` は規格の条項を、`verilator@5.054` は固定版でも期待値を再現できたことを示します。[規格と期待値](docs/glossary.ja.md#規格と期待値)

> **現在のスイートは2,829件です。** 22の章・付録に、シミュレーション2,729件と不正な設計の拒否を確認する100件があります。
> Verilator タグ付きが2,347件、`spec` のみが482件（2値474件、4値8件）です。
> [12月17日に追加した2件](docs/accellera-pr1.ja.md)は、初回の `uvm_init` で選ばれるサービスと、エラーの総数・ID別件数を検査します。[12月18日に追加した1件](tests/uB/test_packer_byte_snapshot_preserves_payload_at_minimum_capacity.sv)は、既定のパッカー容量まで、バイト配列から全バイトを復元できることを検査します。互換性検査と診断例は集計外です。

**M4 を進めています。** [要求案](docs/requirements.ja.md#計数単位と対象範囲の案)4,218件に2,773件のテストを直接対応付け、残る56件は対照実験として登録しました。全テストに AI による照合（`:spec_check: ai`）を記録しています。人による照合は未記録で、[memory-walk の解釈](docs/faq.ja.md#q134-memory-walk-algorithmをどう解釈していますか)も確認が必要です。識別子のうち2,062件は一部を分解し、445件は AI が分類しました。[未評価は0件](docs/faq.ja.md#q390-未評価の識別子0件なら残作業も0件ですか)ですが、範囲と分母は未承認で、M1〜M3 の目標も未達です。

## 夜間実行の結果

[Nightly](.github/workflows/nightly.yml) は毎晩、[kirimasim](https://github.com/kurochan001/kirimasim)、UVM 対応フォークの [iverilog-uvm](https://github.com/dsellerbrock/iverilog-uvm)、[Xezim](https://github.com/aionhw/xezim) の各 `main` をビルドし、UVM 2020.3.2・DPI 無効で規格テスト全件を対象にします。kirimasim は既定シードを使い、残る2つはシード1・73の両方で一致したテストを一致と数えます。DPI が必要な61件は実行を見送り、未対応に含めます。

**kirimasim、iverilog-uvm、Xezim は、同じビルドでライブラリを替えて全件を測定します。** シミュレータ名だけの行は Accellera UVM 2020.3.2、`+ Kirima fix` の行は [Kirima UVM v2020.3.2-2](https://github.com/kurochan001/kirima-uvm/releases/tag/v2020.3.2-2) の[修正版](third_party/kirima-uvm-fix.lock)（`KIRIMA_UVM_FIX_ALL`）です。v2020.3.2-2 に移る前に測った行には v2020.3.2-1 と記します。各組でシード、テスト、期待値、制限時間（1件900秒）をそろえます。[同じ実行で片方だけ一致したテスト](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md#kirima-uvm-修正版と-accellera-uvm-の比較)も確認できます。修正版の Fail は原因を分類せず「その他」に含めます。

[12月30日の比較](docs/results.ja.md#2026年12月30日の-nightly-での比較)では、Xezim は修正版だけで299件、公式版だけで10件が一致しました。iverilog-uvm と Kirima UVM v2020.3.2-1 の修正モードでは、実行対象2,768件がすべて[共通のパッケージのコンパイルエラー](docs/results.ja.md#iverilog-uvm-の共通コンパイルエラー)で停止しました。残り61件は DPI が必要です。

[1月1日の開発版の検証](https://github.com/kurochan001/kirima-uvm/blob/7fbe950cee3cd540babb88d8bf55af1569995469/checks/n5.ja.md)では、macOS 上でこのエラーが解消し、Xezim の10件も一致しました。下図は配布版の結果です。[次の配布版での確認手順](HANDOFF-claude.md)と[進捗状況](https://github.com/kurochan001/kirimasim-uvm-tests/issues/5)を参照してください。

[![各シミュレータの最新の一致数と対象件数、Fail 合計とその内訳、既知の差異、未対応の件数](https://raw.githubusercontent.com/kurochan001/kirimasim-uvm-tests/results/charts/summary.ja.svg?v=20261230-pairs)](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)

**図は各シミュレータの最新の公開記録を示します。** Verilator は[全体 Regression](.github/workflows/regression.yml) で2値の2,821件をシード1・73で比較します。Lyra は [x86-64 Linux の手動実行](.github/workflows/lyra-comparison.yml)で既定シードを使います。過去のローカル測定には `local` と表示します。実行日、スイートの版、対象件数は行ごとに異なる場合があります。図をクリックすると、[測定条件と推移](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)を確認できます。

「一致」は実行時の期待値との一致と、期待どおりのコンパイル拒否の合計です。「Fail 合計」は測定時点の[原因の記録](docs/known-differences.ja.md#既知差分の原因)に基づき、Accellera UVM 実装、規格解釈、その他に分けます。旧集計は実装と解釈を合算しています。その他には未分類や実行条件に起因する差も含みます。同じ[不具合](docs/uvm-findings.ja.md)で複数のテストが失敗することがあります。[結果の読み方](docs/results.ja.md#夜間実行)

## UVM対応の進捗

![12月4日に代表31件が通過し、12月29日は kirimasim 0.7.5 と UVM 2020.3.2 で2,829件中2,376件が一致](docs/images/uvm-bringup-progress.ja.svg)

2026年12月4日、kirimasim は[段階0のパッケージ読み込み](tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv)を含む[代表31件](docs/kirimasim-stages.ja.md#12月4日の開発ビルドと短いセット)を UVM 2020.3.1 で通過しました。シード1・73と `vm`・`native` を組み合わせた124試行です。[12月12日のビルド](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48952383796)では UVM 2020.3.2 でも実行できるようになり、[12月13日に固定版を切り替えました](docs/history.ja.md#2026-12-13-固定版のuvmを202032へ移す)。

[12月29日の Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595) では、**kirimasim 0.7.5 で2,829件中2,376件（84.0%）が一致**しました。内訳は実行時の一致2,277件と、期待どおりのコンパイル拒否99件です。失敗392件は原因台帳で UVM 実装325件、規格解釈67件に分類されています。未対応61件はすべて DPI が必要なため実行を見送ったテストです。[段階別の内訳](docs/kirimasim-stages.ja.md#kirimasimの現在の記録の段階別の内訳)

## 目次

`unassessed`は条項の評価が未記録の件数、`known`は実測した差分を表し、2種類の残作業の意味は[進捗のガイド](docs/reading-guide.ja.md#対応状況と進捗を読む)と[結果の定義](docs/faq.ja.md#q5-passfailknownunsupportedはどう違いますか)で確認できます。

- [夜間実行の結果](#夜間実行の結果)
- [UVM対応の進捗](#uvm対応の進捗)
- [現在の対象範囲](#現在の対象範囲)
- [スイートの実行](#スイートの実行)
- [現在の実行結果](#現在の実行結果)
- [CIの検査範囲](#ciの検査範囲)
- [ドキュメント](#ドキュメント)
- [進め方](#進め方)・[変更や質問の報告](#変更質問の報告)・[ライセンス](#ライセンス)

## 現在の対象範囲

factoryはオブジェクトの生成、phaseは実行段階、TLMはcomponent間のtransactionの受け渡しを扱い、以下の対象一覧に出てくる語は[UVMの構成要素](docs/glossary.ja.md#uvmの構成要素)と[TLMの用語](docs/glossary.ja.md#transaction単位の通信)で確認できます。

- **M1：1,210件（simulation 1,129・elaboration 81）。** objectとpolicy、reporting、factory、階層、phase、同期、configuration、
  recording、core service、[static callback iteratorを含む型付きutility](docs/faq.ja.md#q397-主引用の追加でiterator条項は完了しますか)、[objectionの取消し](docs/faq.ja.md#q405-drain中の再raiseから何を追加しましたか)と[eventのdelta待機](docs/faq.ja.md#q419-eventのdelta-profileは何を追加しますか)・[取消しと再利用](docs/faq.ja.md#q422-4件の取消しprofileは何を追加しますか)。
- **M2：649件（simulation 641・elaboration 8）。** sequenceとsequencer、request／responseのlifecycle、callback、[記録の制御](docs/faq.ja.md#q413-recording無効化profileはflag-queryに何を追加しますか)、[propertyの記録](docs/faq.ja.md#q416-property-profileはtransaction-markに何を追加しますか)、[payloadのunpack](docs/faq.ja.md#q425-独立したunpack-streamは何を検査しますか)、
  TLM 1のchannel、[入れ子のinput／ref経路](docs/faq.ja.md#q402-delayのreferenceはendpointがcallerのhandleを置換できる意味ですか)を含む一部のTLM 2 transport。uFのF.2.3 port役割、F.2.4.2 state、F.2.4.3 sequence-library検査系は[段階の分類](docs/glossary.ja.md#範囲とカバレッジ)ではM2に数えます。
- **M3：970件（simulation 959・elaboration 11）。** register／field／block／memory／virtual registerのモデル、access path、prediction、
  callback、coverage、割り当て、組み込みtest sequence。uD内のD.3とu01内のmodel API profileは[機能対象の分類](docs/faq.ja.md#q381-同じu01-directory内のprofileを3つのmilestoneへ数える理由は)でM3に数えます。

主引用でM1〜M3に数えるRTL結合テスト14件は、小さな独自のRTL設計でUVMコンポーネントを動かします。5件はレジスタファイルにclocking block、設定データベースの仮想インターフェース、アダプタと予測器付きのレジスタモデル、analysis FIFO経由のscoreboardを接続します。ほかの5件は、activeとpassiveのエージェント、パラメーター付きの仮想インターフェース、独立したクロック、リセットとフェーズジャンプ、組み込みレジスタシーケンスを検査します。 [レジスタファイルの検査](docs/faq.ja.md#q434-rtl結合profileは何を検査しますか) · [テストベンチ構成の検査](docs/faq.ja.md#q455-3回目のレビューのtestbench形のテストは何を検査しますか)

残る4件は、不要な書き込みの抑制、ミラー比較の再有効化、逆順のRTL応答と再試行、フィールド書き込み時にモデル化していないバイトが保持されるかを検査します。 [11月24日の追加テスト](docs/history.ja.md#2026-11-24-状態変更と未完了要求) · [RTLフロントドアのバイトマスク](docs/history.ja.md#2026-12-04-rtlワードへのフロントドア書き込みとバイトマスク)
4値のテスト8件（`:fourstate: yes`）は、型付きイベント、configuration、resource、TLM FIFO、pool、queue、記録、field macroのcopyでXとZの値を検査します。2値のoracleはXやZを表せないためspecのみで、規格が定めていない経路は[4値の節](docs/testing.ja.md#4値の経路)に一覧しています。
乱数化のテスト5件は、作成後のconstraint_modeとrand_mode、inline制約とその名前の範囲、呼出し順、randcの周期という性質で、macroによる乱数化を判定します。[Q438](docs/faq.ja.md#q438-乱数化の性質profileは何を検査しますか)で説明しています。
ユーザーpackageのテスト5件は、agent、sequence、environment、extensionのclassを別ファイルからcompileする4 packageに置き、factoryの静的登録、名前による生成、type_id::create、overrideがpackageの境界を越えて働くことを確かめます。[Q442](docs/faq.ja.md#q442-ユーザーpackageのprofileは何を検査しますか)で説明しています。
段階0のテスト1件は、uvm_pkgをimportして1つのenum値を名指しするだけで、UVM objectを作らず、run_testも呼びません。各テストに0（uvm_pkgだけ）から6（register層）までの段階を与える[kirimasimの立ち上げ段階](docs/kirimasim-stages.ja.md)の最初の段階です。

frontdoorとbackdoorはアクセス経路の名前で、それぞれの役割と実際のHDLアクセスとの違いは[レジスタの用語](docs/glossary.ja.md#レジスタモデル)で説明しています。
組み込みfrontdoorはテストベンチのadapter／sequencer／driverを接続します。
custom frontdoorはsequence本体で記憶域をモデル化し、passive predictorは別の検査系から観測値を入力します。
ユーザー定義backdoorは`uvm_reg_backdoor`の派生クラスでモデル化します。別のHDL検査系38件は独自VPI backendを通じて実際の公開変数を使い、必要な実装のlinkは[HDLの準備](docs/testing.ja.md#verilatorのvpi-hdl部分集合)で説明しています。
command-line 23検査系は、別のVPI引数bridgeと固定UVM regex DPIを明示選択します。
20件が両seed一致、1件は診断severityの差分、2件は正規表現の差分を保持し、bridgeを供給する[command-line runner](docs/testing.ja.md#verilatorのcommand-line部分集合)と、linkしない通常runnerは別の条件です。通常の検査系29件も、[regex-DPI runner](docs/testing.ja.md#verilatorのregex-dpi変種)でこのDPI条件により再実行します。

期待値は引用した規格に基づき、シミュレータとライブラリの組み合わせで差があっても、
規格の期待値を保持します。SystemVerilog言語そのものの検査はkirimasim-testsで扱います。

件数や条項の引用数は、レビュー済みの要求カバレッジの割合ではありません。
M4で主引用の棚卸しと明示的な要求の対応付けを始めましたが、規範的義務の分解と分母の承認は未完です。
[要求台帳のガイド](docs/requirements.ja.md)と[FAQ](docs/faq.ja.md)を参照してください。

## スイートの実行

まず通常runnerで1件を動かして環境を確認し、前提条件とseed指定は[初回実行の案内](docs/reading-guide.ja.md#最初の実行の前に)、別backendが必要な場合は[実行条件の選び方](docs/reading-guide.ja.md#実行条件を選ぶ)を参照してください。

Python 3.12以降が必要です。固定版のoracleにはVerilator 5.054、C++ツールチェーン、make、制約付きの乱数化でVerilatorのモデルが呼び出すz3 solverを使います。
リポジトリのrootから実行します。

```sh
python3 tools/fetch_uvm.py
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-smoke.json tests/u09/test_common_phases_run_in_order.sv
```

fetcherは固定したAccellera UVM 2020.3.2をaccellera.orgから取得して検査するもので、シミュレータとビルド用ツールは[環境のFAQ](docs/faq.ja.md#q2-必要な環境とuvmの取得元は何ですか)に従って別途用意します。スモークのコマンドは1件だけを選びます。
その1件が何を確かめるかは、ソースから期待出力、要求へ辿る[具体例](docs/reading-guide.ja.md#1件のテストをファイルで辿る)で確認できます。
保存したJSONにはケースごとの判定があり、読み方は[ファイルを開く具体例](docs/reading-guide.ja.md#結果jsonを開く)で確認できます。差分を報告した場合は、[差分を調べる](docs/reading-guide.ja.md#差分を調べる)の手順で、検査した期待値と実行条件を確認できます。

Verilator タグ付きの2,347件（実行時の検査2,252件、コンパイル拒否の検査95件）をすべて実行する場合は、次のコマンドを使います。

```sh
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator.json
```

`--all` を付けると、`spec` のみの474件を含む2値テスト全2,821件を実行します。
`spec` のみのテストの不一致は `known` として記録し、タグ付きテストの不一致はコマンドの失敗とします。
`-j`は並行するテスト数、`--build-jobs`は各ビルド内のC++ジョブ数で、ビルドに時間がかかる理由は[Q13](docs/faq.ja.md#q13-ビルドが重い理由と2種類の並列数の違いは何ですか)で説明しています。
runtimeの各モデルは一度ビルドし、seedごとに新しいプロセスで実行します。
Verilatorのモデルはすべて`--timescale 1ns/1ps`でbuildし、既定のreport serverが`UVM_ERROR`／`UVM_FATAL`を出してよいかは[時間単位とreportの宣言](docs/testing.ja.md#時間単位とreportの宣言)で説明しています。

kirimasim では `/path/to/kirimasim` を実行ファイルのパスに置き換えてください。次の例は Nightly と同じ既定シードで、コンパイルを含めて1件あたり900秒を上限にします。`--timeout` を省くと300秒です。[実行オプションと結果ファイル](docs/testing.ja.md#スイートの実行)

```sh
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim --timeout 900 -j 8 \
  --json out/kirimasim.json
```

全件実行では、失敗や未対応が1件でもあると終了コードは `1` になります。DPI 必須の61件も未対応に含まれます。実行後に次のコマンドで段階別の内訳を確認できます。

```sh
python3 tools/kirimasim_stages.py summary --results out/kirimasim.json
```

kirimasimの進み具合を段階ごとに追うときは、代わりに`$(python3 tools/kirimasim_stages.py short --upto 1)`のように短いセットを渡します。各段階の代表は[短いセット](docs/kirimasim-stages.ja.md#短いセット)に一覧しています。

比較用に、Icarus Verilog系（UVM対応フォークのiverilog-uvmと公式版）には`tools/run_iverilog.py`、Lyraには`tools/run_lyra.py`、Xezimには`tools/run_xezim.py`があります。ビルドの指定、シード、判定は[Icarus Verilog](docs/testing.ja.md#icarus-verilog)、[Lyra](docs/testing.ja.md#lyra)、[Xezim](docs/testing.ja.md#xezim)で説明しています。

kirimasim、Icarus Verilog、Lyra、Xezimのrunnerは既定で全件を選びます。ライブラリ／DPI設定、テストのmetadata、判定規則、検査は
[テストと開発のガイド](docs/testing.ja.md#スイートの実行)を参照してください。
`out/`はGitの対象外で、ローカルの結果は自動公開しません。[Nightly](#夜間実行の結果)は自分の実行結果を`results`ブランチに公開します。

## 現在の実行結果

### 2026年12月29日時点の測定記録

[この日のレポート](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/README.ja.md#シミュレータごとの最新結果)から、各シミュレータの直近の記録を抜粋しました。**同じ2,829件を対象としたのは先頭3行です。** 測定日と条件は行ごとに異なります。以後の結果は[夜間実行の図](#夜間実行の結果)で確認できます。

| シミュレータ | 測定日（UTC） | 対象 | 一致 | 実行／拒否 | 失敗 | 既知差分 | 未対応 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim 0.7.5 `4e16e400` | 12-29 | 2,829 | 2,376 | 2,277 / 99 | 392 | 0 | 61 |
| iverilog-uvm `998f5bd2` | 12-29 | 2,829 | 2,254 | 2,252 / 2 | 514 | 0 | 61 |
| Xezim 0.11.8 `8138069b` | 12-29 | 2,829 | 2,291 | 2,271 / 20 | 477 | 0 | 61 |
| Verilator 5.054 | 12-27 | 2,821 | 2,351 | 2,256 / 95 | 0 | 470 | 0 |
| Lyra `3bdf49ae` | 12-05 | 2,826 | 2,359 | 2,260 / 99 | 400 | 0 | 67 |

- **Nightly** はスイート `d70d4cfe`、Accellera UVM 2020.3.2、DPI 無効で実行しました。kirimasim は既定シード、iverilog-uvm と Xezim はシード1・73の両方での一致を数えます。
- **Verilator** の[全体 Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) は、[報告の許可条件](docs/testing.ja.md#時間単位とreportの宣言)を9件追加する前の `8af47fc7` で、4値の8件を除く2値テストを実行しました。UVM 2020.3.2、実行時シード1・73で、タグ付き2,347件と `spec` のみの4件が一致しました。[既知差分が470件になる理由](docs/results.ja.md#現在のスナップショット)
- **Lyra** は `2c0bff25`、UVM 2020.3.1、既定シードでのローカル測定です。[公式 Icarus Verilog との比較](docs/results.ja.md#icarus-verilogとlyraの比較測定)で使用した公式版と、表の iverilog-uvm フォークは別のビルドです。

`known` と `unsupported` は一致に含めません。未測定のテストは一致にも失敗にも数えません。一致率だけで規格への適合性は判断できません。[過去の測定と別条件での実行結果](docs/results.ja.md#現在のスナップショット)には VPI と DPI を使った検査もあります。同じテストを条件を変えて測っているため、総数には加算しません。

### 現在のテストと既知差分

[テストの分類図](docs/images/test-partition.ja.svg)は現在の2,829件を対象にしています。2値で `spec` のみの474件を[原因の記録](coverage/known_causes.json)で分類すると、固定版ライブラリ329件、規格解釈67件、シミュレータ21件、DPI の実行条件57件です。検査の種類別では実行時328件、ビルド失敗141件、不正な設計の受理5件です。 実行時の検査には[packer の容量を調べる3件](docs/uvm-findings.ja.md#報告した3件の回帰テスト)も含まれます。

4値の8件のうち1件にも固定版ライブラリの差分があります。`python3 tools/known_causes.py summary` は、ライブラリまたは規格解釈に関係する計397件と、シミュレータの動作を評価する2,432件を分けます。これはテストの分類で、各実行で失敗した件数はシミュレータや条件によって変わります。[既知差分の原因](docs/known-differences.ja.md#既知差分の原因)

[立ち上げ段階](docs/kirimasim-stages.ja.md#テストの段階の決め方)は、使う UVM 機能に応じて各テストに割り当てます。段階0（`uvm_pkg`）が1件、1（`run_test`）が1,038件、2（factory）が103件、3（`config_db`）が114件、4（sequence）が340件、5（TLM）が252件、6（レジスタ層）が981件です。[段階ごとの代表テスト](docs/kirimasim-stages.ja.md#短いセット) · [全出力の比較](docs/results.ja.md#全出力の比較)

## CIの検査範囲

[ワークフローの全体図](docs/images/ci-workflows.ja.svg) · [実行条件の詳細](docs/results.ja.md#継続的インテグレーション)

| ワークフロー | 実行条件 | 検査内容 |
| --- | --- | --- |
| [Check](.github/workflows/check.yml) | `main` への push、PR、手動 | ツール・台帳・メタデータ、slang による全件の elaboration、API 集計。Verilator では固定の確認用テスト1件に加え、タグ付き検査・互換性検査・診断例のうち入力に変更があったものを実行します。 |
| [Regression](.github/workflows/regression.yml) | 週次、手動 | 全体実行では2値の2,821件を20分割し、別ジョブでコマンドライン検査20件と regex-DPI 変種29件を実行します。手動でディレクトリを絞ると、通常検査はタグ付きが対象です。 |
| [Nightly](.github/workflows/nightly.yml) | 毎日、手動 | 3種類のシミュレータで規格テストを測定し、`results` ブランチにレポートと図を公開します。 |
| [Measure](.github/workflows/measure.yml) | 手動 | `tests/*/test_*.sv` に一致するパスを最大30件まで指定し、タグの有無にかかわらず Verilator で測定します。 |
| [Compare](.github/workflows/compare.yml) | 手動 | iverilog-uvm `ab8fcba0` で代表31件をシード1・73で実行します。 |

`tests/compat/` の2本を再実行する場合は、[ローカルの実行手順](docs/accellera-pr1.ja.md#追加分の実行方法)を使ってください。Regression で `directories=compat` を指定しても対象は0件で、Measure もこの2本のファイル名を受け付けません。

Check の Verilator による変更分の検査は、比較元が不明な場合、共通入力が変わった場合、対象が30件を超えた場合は固定の1件だけになります。[選択処理](tools/ci_select.py)を参照してください。slang は `spec` のみのテストも対象とし、[例外91件](coverage/slang_frontend.json)に理由を記録しています。[API の集計](docs/requirements.ja.md#apiの集計)では未使用の宣言が1件、名前だけ使う宣言が29件です。

## ドキュメント

[オープンソースツールと認められた用途](docs/OPEN_SOURCE_TOOLS.ja.md)

各ガイドに全文を対応させた英語版と日本語版を用意し、各ページから対になる言語へ移動できます。
コマンドやAPI識別子の表記は変えません。

| 資料 | English | 日本語 |
| --- | --- | --- |
| 初めて読むときの順序と説明 | [Reading guide](docs/reading-guide.md) | [読み方ガイド](docs/reading-guide.ja.md) |
| 作業の再開と残課題 | [Handoff](docs/handoff.md) · [Claude Code](docs/claude-code-handoff.md) | [ハンドオフ](docs/handoff.ja.md) · [Claude Code](docs/claude-code-handoff.ja.md) |
| テスト形式・実行・変更時の規則 | [Testing guide](docs/testing.md) | [テストと開発のガイド](docs/testing.ja.md) |
| 現在の測定と測定方法 | [Results](docs/results.md) | [実行結果](docs/results.ja.md) |
| Accellera への報告と未報告の候補 | [UVM library findings](docs/uvm-findings.md) | [UVM ライブラリで発見した問題](docs/uvm-findings.ja.md) |
| Accellera uvm-tests PR #1 の27本との対応 | [PR #1 comparison](docs/accellera-pr1.md) | [PR #1 との比較](docs/accellera-pr1.ja.md) |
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
| M1 | 基本クラス・policy・factory・phase・objection・設定・reporting | 1,210件。各条項2件以上という目標の棚卸しは未完 |
| M2 | sequence・sequencer・TLM・callback | 649件。目標は未達 |
| M3 | レジスタ層（17〜19、D.3、付録E）と共通のAPI規則 | 1.4.2／1.4.3のmodel API profileを含め970件。目標は未達 |
| M4 | 要求台帳とカバレッジ | 進行中。AI による要求案4,218件を2,773件のテストに直接対応付け。分母は未承認 |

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
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | Accellera UVM 2020.3.2 を基にしたライブラリ。このスイートで[互換・修正モードを比較](docs/results.ja.md#kirima-uvm-との比較) |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | 検証計画からの回帰テストと Excel の報告書 |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | kirimasim の実行結果とコードカバレッジから未達の点を調べるツール |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | InFormal をフォークした有界モデル検査器 |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | slang と Z3 を使った有界モデル検査器 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | 両検査器の共通テストと kirimasim での反例再生 |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | 検証環境の作成、実行、結果表示に使う VS Code 拡張 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | 文書にした方法での SystemVerilog シミュレータの速度比較 |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | 姉妹プロジェクトの SPICE 回路シミュレータ |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | kirimaspice とのミックスドシグナル・シミュレーションの VPI ブリッジ |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | FMI 3 の連成シミュレーションのマスター |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | 実行できる例で kirimasim も確かめる LSI 検証のハンドブック |
| [kurochan001/slang](https://github.com/kurochan001/slang) | kirimasim がフロントエンドに使う slang のフォーク |
| [kirima-meta](https://github.com/kurochan001/kirima-meta) | シリーズのリビジョン、ビルド、横断レビューを管理するメタリポジトリ |

管理対象の `kirimasim-uvm-template` は UVM 検証環境のひな型です。`kirimasim-uvm-builder` はブラウザーから、`kirimasim-vscode` はエディターからこのひな型を利用します。[シリーズ全体の構成と各リポジトリへのリンク](https://github.com/kurochan001/kirimasim/blob/main/README.ja.md#関連リポジトリ)

## ライセンス

Apache License 2.0 with LLVM Exceptions（`Apache-2.0 WITH LLVM-exception`）です。
[LICENSE](LICENSE)が原文で、[日本語参考訳](LICENSE.ja.md)は全文の非公式訳です。
ソースの由来と権利の扱いは[出典](docs/provenance.ja.md)と
[テストと開発のガイド](docs/testing.ja.md#権利と出典)を参照してください。
