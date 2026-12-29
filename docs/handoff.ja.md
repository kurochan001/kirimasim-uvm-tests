# 開発ハンドオフ

[English](handoff.md) · [README](../README.ja.md) · [要求台帳](requirements.ja.md)

[2026年12月29日の実測結果](results.ja.md#現在のスナップショット)で、シミュレータごとの測定日とスイートの版を確認できます。[Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595) は `d70d4cfe`、[Verilator の全体 Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) は報告の宣言を9件追加する前の `8af47fc7` です。

このページは開発の再開を支える資料なので、最初のテストを動かしたり理解したりしたい場合は[読み方ガイド](reading-guide.ja.md)から始めてください。

## 引継ぎ時点と目的

以下の基点コミットは記載した作業の出発点を示すため、保存済みの結果を現在のファイルの証拠にする前に未コミットの変更を確認し、互換性のレビューは[入力の更新手順](requirements.ja.md#テストや対応付けの更新)に従います。

11月24日の追加作業は `main` の `5f360944` を基点とします。Verilator 5.054の基準は11月21日の移行時に測定しました。 [11月28日のアイテム配送のテスト](history.ja.md#2026-11-28-シーケンスライブラリの子からのアイテム配送)

IEEE 1800.2-2020のUVM適合を検査し、kirimasimを対象とするプロジェクトです。
SystemVerilog言語だけのreproducerは、
[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests)で扱います。
M1〜M4の薄い領域を引き続き補強します。M4は進行中で、未対応テスト0件は、どの段階の完了も意味しません。

| 領域 | 現在の状態 |
| --- | --- |
| M1 | 1210件（runtime 1129・elaboration 81）：core object、policy、reporting、階層、factory、phase、同期、recording、utility |
| M2 | 649件（runtime 641・elaboration 8）：sequence、sequencer、callback、TLM |
| M3 | レジスタ・メモリ層と付録Eの970件（runtime 959・elaboration 11） |
| 全体 | 章・付録22ディレクトリに2829件（simulation 2729・elaboration 100）。全件にAIの照合を記録 |
| M4 | AI要求案4218件を2773テストへ直接対応。残る56テストは対照実験として対応 |
| 規範的棚卸し | 2,507識別子のうち2062件を一部分解、445件を明示的に分類。0件は未評価。直接テストのない要求案0件 |

`scope_status`は提案、`normative_inventory_complete`はfalse、
`approved_denominator`／`coverage_percentage`はnullです。主引用テストがある22 rootすべてで未対応テスト0件ですが、
規範的な分解と人のレビューは未完です。

## 維持する方針

Ghostの設定が必要なのは非公開guestの測定を行う場合で、その設定を使わずに始めるときは[通常のrunnerのコマンド](testing.ja.md#スイートの実行)を参照してください。

- 最初に現在のworkspaceの指示を読みます。このsessionでユーザーが指定したagent向けの指示は
  `RTK.md`を参照しているため、現在の環境で解決してから続けます。
- 期待値は、ユーザーが配置したIEEE規格から定めます。独自の検査系と日英の言い換えを使い、規格の本文・図・例を
  コピーしません。固定Apache-2.0 UVMのsourceは差分の説明に使えますが、oracleは規格に基づきます。
  [出典](provenance.ja.md)を参照してください。
- GPL／LGPLシミュレータの実装sourceは読みません。許可された実行ファイルの実行とテスト出力の確認は可能です。
- 商用シミュレータの結果・出力・診断は、第三者経由や匿名化を含めて利用しません。
  [投稿方針](faq.ja.md#商用シミュレータとissueの投稿方針)と[Issueフォーム](../.github/ISSUE_TEMPLATE/report.yml)に従います。
- Ghostは公開aliasで扱う、許可された非公開guestです。実際の識別情報、版、実行ファイル／profileのパス、
  profile内容、生の診断を公開しません。許可されたlocal設定は別途確保し、版管理する資料には記載しません。
- 全ガイドを完全な日英両対応にします。READMEは現状、追加作業の経緯は[履歴](history.ja.md)へ記載します。
  実際の人による照合までは、`spec_check: ai`と要求のAI照合状態を維持します。
- 不一致時は、検査系と引用条項を先に見直します。検査系の誤りは修正し、有効な規範的期待はspec-onlyとして残して
  差分を記録します。観測出力をコピーして一致させません。

## ファイルとローカル資料

正本はGitで版管理して維持する入力、生成レポートはその入力を集計した資料であり、レビューや更新の対象となるファイルは[版管理するデータと生成する棚卸し](requirements.ja.md#版管理するデータと生成する棚卸し)で説明しています。

- [テストガイド](testing.ja.md)：metadata、コンパイル、runner option、変更時の方針。
  [実行結果](results.ja.md)：evidenceの解釈と集約方法。
  [既知差分](known-differences.ja.md)：spec-only全482件。
- [要求ガイド](requirements.ja.md)、[範囲](../coverage/scope.json)、[台帳](../coverage/requirements.json)、[分類](../coverage/assessments.json)、
  [テスト索引](../coverage/test_index.json)：M4の正規の状態です。生成inventoryはレビューの補助資料で、
  版管理する入力の代わりではありません。
- [library lock](../third_party/uvm.lock)：2026年12月13日からAccellera UVM 2020.3.2（accellera.orgのアーカイブ、339ファイル）。[以前のlock](../third_party/uvm-2020.3.1.lock)はUVM 2020.3.1、`78c06547a2a0`、326ファイル。
  版管理するtoolで取得し、library本体はコミットしません。2768検査系は`UVM_NO_DPI`を使い、38件は独自VPI HDL backendを明示要求します。
- ユーザーがrepository rootへ`IEEE_Std_1800.2-2020.pdf`と
  `IEEE_Std_1800-2023_SystemVerilog.pdf`を配置済みです。Git対象外のlocalファイルで、
  新規cloneにはなく、再配布しません。`out/`内の抽出済みtextはlocalでGit対象外です。`/tmp`は消える場合があります。
- `out/`の結果はGit対象外のlocal資料です。`out/thin-one-hundred-*-*.py`の一時helperは、
  あれば使える補助で、保守対象の入口ではありません。台帳／履歴へ追記するものがあり、無条件に再実行しません。
  不在なら版管理するtoolから必要な処理を組み立てます。

最初に動かす[スモークのコマンド](faq.ja.md#q3-まず1件だけ動かすにはどうしますか)は版管理した検査系と取得したライブラリを使い、ローカルPDFは規格の照合、Ghost設定はguest測定で使います。

## 再開と基本確認

作業ツリーに変更がある場合は未完の入力変更も含み得るため、保存済みの証拠を現在の結果として使う前に[入力と対応付けの更新手順](requirements.ja.md#テストや対応付けの更新)を確認してください。

以下の検証コマンドはツールと保守する入力を確認するもので、シミュレータのモデルを実行する検査との違いは[検査のガイド](testing.ja.md#検査)で確認できます。

Python 3.10以降を使います。Verilator実測は5.054固定で、C++ toolchain、make、path上のz3 solverが必要です。
repository rootで実行します。

```sh
git status --short --branch
python3 tools/fetch_uvm.py
python3 -m unittest discover -s tools -p 'test_*.py'
python3 tools/lint_metadata.py
python3 tools/requirements.py check
python3 tools/known_causes.py check
python3 tools/uvm_reports.py check
python3 tools/kirimasim_stages.py check
python3 tools/slang_elaborate.py check
python3 tools/api_census.py check
python3 tools/requirements.py inventory --json out/requirements-inventory.json
python3 tools/requirements.py backlog --json out/requirements-backlog.json --lang ja
```

slangの2つのcommandには、[slangでのelaborationの検査](testing.ja.md#slangでのelaboration)の固定版`pyslang`が要ります。これらのコマンドで、ツールのPython単体テスト、全2829件（simulation 2729件・elaboration 100件）のmetadata、台帳／索引、原因の記録、reportの宣言、段階、slangでのelaboration、APIの集計、library整合性、現在の入力の指紋を確認します。資料だけの変更では、全シミュレーションを再buildせず、[ドキュメントの更新手順](testing.ja.md#ドキュメントの更新)に従って日英の対応とリンクを確認します。
Ghostの互換記録と除外した入力は[記録の合算](results.ja.md#記録の合算)に示します。実行のsmoke確認は次のとおりです。

```sh
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-smoke.json tests/u09/test_common_phases_run_in_order.sv
```

[Check](../.github/workflows/check.yml) はツール、台帳、固定ライブラリ、メタデータ、既知差分、報告の宣言、段階を検査し、slang で全テストの elaboration と API 集計を行います。Verilator では固定の確認用テストに加え、タグ付き検査と [`tests/compat/` の2本](accellera-pr1.ja.md#追加分の実行方法)から入力が変わったものを選びます。

[12月27日の Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52051291157) は `d70d4cfe` で3ジョブとも成功しました。[報告の宣言](testing.ja.md#時間単位とreportの宣言)が全件共通の設定なので、[Verilator ジョブ](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52051291157/job/160942710446) がタグ付き2,347件から選んだのは固定の1件だけです。更新した宣言で2値の全件を確認するには、同じ宣言を使った全体 Regression の結果が必要です。

- [Regression](../.github/workflows/regression.yml) は週次と手動で、全体実行時は2値2,821件に加え、コマンドライン検査20件と regex-DPI 変種29件を別に実行します。手動でディレクトリを絞ると、通常検査はタグ付きだけが対象です。
- [Nightly](results.ja.md#夜間実行) は毎晩 kirimasim、iverilog-uvm、Xezim で全2,829件を選択し、DPI が必要な61件は実行せず未対応とします。自動で結果を `results` ブランチに公開するのは Nightly だけです。Ghost、Lyra、公式 Icarus Verilog、Verilator の HDL バックエンドの測定はローカルで行います。
- 手動の [Measure](../.github/workflows/measure.yml) は `tests/*/test_*.sv` に一致するテストを最大30件まで Verilator 5.054 で実行します。手動の [Compare](../.github/workflows/compare.yml) は iverilog-uvm `ab8fcba0` で段階の代表31件をシード1・73で実行します。どちらも記録を変えません。

## 実測記録と直近の差分

上のスモークのコマンドは手元でのケースごとの記録を保存し、このスナップショットと比較する前に中身を確認する方法は[結果JSONを開く](reading-guide.ja.md#結果jsonを開く)で説明しています。

以下の章別の3つの件数は部分分解・明示分類・未評価の順で、それぞれの状態は[root別の表](requirements.ja.md#レビュー用の未整理項目とroot別集計)で確認できます。

同じテストが通常条件とbackend条件の両方で測定される場合があり、合計を比較する前に[測定範囲](results.ja.md#現在のスナップショット)で行同士の重複を確認してください。

| シミュレータ／library | 記録した結果 |
| --- | --- |
| kirimasim 0.7.5 `4e16e400`／UVM 2020.3.2・[12月29日の Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595) | `d70d4cfe` の2,829件中2,376件一致（実行時2,277件、期待したコンパイル拒否99件）、失敗392件、未対応61件 |
| Verilator 5.054／UVM 2020.3.2・[12月27日の全体 Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) | `8af47fc7` の2値2,821件中2,351件一致（実行時2,256件、期待したコンパイル拒否95件）、既知差分470件、失敗0件 |
| Verilator 5.054／UVM 2020.3.2・[12月14日の全体Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49132818743) | `e68e039a` で2,350件一致、既知差分468件、失敗0件。リソースプールの検査を変更する前の測定。 |
| Verilator 5.054／UVM 2020.3.2・切り替えの前（WSL2、12月12〜13日） | runtime pass 2254件（seed 1／73）・期待compile拒否95件・known 466件・fail 3件。切り替えで、2件はlibraryの原因、1件はhelperを補って解消。 |
| Verilator 5.054／UVM 2020.3.1（12月13日までの固定版） | runtime pass 2250件（seed 1／73、うち2件はタグなし）・期待compile拒否95件・known 473件 |
| Verilator 5.054／独自VPI HDL backend | 別条件の38件：37件が両seed pass、1件はseed 1でfail |
| Verilator 5.054／command-line VPI・固定regex DPI | 別条件の23件で20件は両seed一致、3件はseed 1の既知差分 |
| Verilator 5.054／regex DPIとcommand-line DPIで再実行する通常検査系 | 別条件の29件：すべて両seed pass |
| kirimasim `5fc42115`（0.5.0以降）／UVM 2020.3.1 | 12月6日に全2826入力をソースから測定し、実行時一致2171件、期待したコンパイル拒否99件、失敗386件、未対応170件。リリース版0.5.0のcommit `f4013f2c` と同じ件数 |
| Ghost／同梱UVM | 未変更1077件で各seed pass 205件・fail 872件。1749入力は未測定 |
| Ghost／UVM 2020.3.2 | [12月16日の再測定](ghost-dual-handoff.ja.md#12月16日のライブラリ方式の再測定)では、`0ba1ef88` の全2,826入力でシード1・73ともに2,432件通過、394件不一致。実行条件と終了コードの判定を見直し、12月14日から通過が93件増加 |
| Ghost／UVM 2020.3.1（12月13日までの固定版） | 12月4日に全2826入力を測定し、各シード2334件通過、492件不一致 |
| iverilog-uvm `ab8fcba0`／UVM 2020.3.1 | 12月5日に全2826入力をシード1・73で測定し、実行時一致2244件、期待したコンパイル拒否2件、失敗519件、未対応61件 |
| Icarus Verilog master `df626f7b`・13.0／UVM 2020.3.1 | 12月5日に全2826入力を測定し、masterは未対応2826件、13.0は失敗2765件・未対応61件。どちらもテストのコードに達しない |
| Lyra `3bdf49ae`／UVM 2020.3.1 | 12月5日に全2826入力を既定シードで1回測定し、実行時一致2260件、期待したコンパイル拒否99件、失敗400件、未対応67件 |

2値の既知差分474件の内訳は、実行時の検査328件（[リソースプールの検査](known-differences.ja.md#リソースプールの仮想メソッド)、Verilatorで一致するpackerの2件と[2つのプロセスが待つテスト](known-differences.ja.md#1つのリソースを待つ2つのプロセス)を含む）、simulationテストのビルド失敗141件、不正設計の受理5件です。ビルド失敗には、未登録のpacket型を使うpredictorの4件と `UVM_PACKER_MIN_BITS` の未定義1件が含まれます。field flagのenum拡張は5.054で一致しました。 [実行条件別の内訳](results.ja.md#結果の解釈) · [GREEDYの再測定](history.ja.md#2026-11-28-greedyの割り当て履歴)

129〜137回目は、0da235aを対象とし、2026-11-20に示された3回目のレビューを実装しました。kirimasimのrunnerは`--timescale=1ns/1ps`を渡し、書かれた終了codeを求め、`:uvm_dpi: yes`の61件をunsupportedと報告します。simulationテストはすべて`:expected_exit:`を書きます（129回目）。Checkは、全テストをslangでelaborateして[`coverage/slang_frontend.json`](../coverage/slang_frontend.json)（記録91件）と照合し（130回目）、[`coverage/api_census.json`](../coverage/api_census.json)をテストと照合します（131回目）。どのテストも使っていなかった宣言を10件のテストが使い（132回目）、小さな参照先を直し（133回目）、testbench形のテスト5件がRTLの上で動きます（134〜137回目）。そのうちreset sequenceの1件は、libraryの新しい差分です。新しい15件に、義務31件が対応します。未実施のものは次のとおりです。`run_verilator.py`、`suite_results.py`、`uvm_common.py`のdocstringに残る古いREADMEへの参照は、次に指紋を動かす変更まで待ちます。kirimasim-testsにない構文へのテストの追加は、ユーザーの判断を待っています。[`tools/full_output.py`](../tools/full_output.py)は、判定とは別に、出力の全体を保存して比べます（140回目）。各回の内容は[履歴](history.ja.md#129回目の拡充kirimasimのrunnerと終了code3回目の外部レビュー項目1)にあります。

127回目は、2回目のレビューの残りのうち、原因の記録の形式だけを変える2点を、ユーザーが2026-11-20に承認した案のとおりに実装します。[原因の記録](../coverage/known_causes.json)はschema 2になり、interpretationの60件は読み方の根拠を持ち（`printed` 10件、`printed-by-library` 1件、`ambiguity` 49件）、固定版libraryでは満たせない4値のqueueのテストは種別`static`の記録を持ちます。kirimasimの目標は測れる2383、固定版libraryのために届かない380で、照合の候補は407件です。4値の7件すべてをlibraryのsourceで診断する中で、[記録のテスト](../tests/u16/test_fourstate_record_field_values_117.sv)の検査系の誤りを直しました。recorderの`do_record_object`を空の本体でoverrideしていたため、16.4.7.7の既定の実装が行うfield macroの記録が動きませんでした。期待値は変えていません。時間単位と、宣言のないUVM_ERROR／UVM_FATALの検出は、runnerを変える1回の変更にまとめ、全件の出力を集める診断から始めます。根拠は[履歴](history.ja.md#127回目の拡充原因の記録のschema-22回目の外部レビューb)にあります。

126回目は、slangで全テストをelaborateした2回目のレビューの指摘を、テストの形式を変えずに直しました。virtual methodのoverrideの引数名（73件）、virtualな`uvm_object`の生成（2件）、linkのaccessorの可視性（1件）、`uvm_macros.svh`のincludeの不足（5件）、拒否のpattern 2件です。影響する81入力は、seed 1／73で状態が変わりません。時間単位、宣言のないUVM_ERRORの検出、4値のqueueのテスト、誤植の区別は、案を待っています。各指摘の根拠は[履歴](history.ja.md#126回目の拡充slangでのelaborationによる修正2回目の外部レビューa)にあります。

125回目は、ユーザーが承認したとおりに8番目の項目である読みやすさを実装します。directoryごとに、helperを1行1文に整え、各テストに何を確かめるかと期待値をどの条項からどう導いたかのコメントを足し、動作は変えません。最初に基盤を用意します。`tools/code_identity.py`は編集がcodeを保つことを示して指紋を持ち越し、guestの記録はこの規則で持ち越し（G1）、手動のRegressionはdirectoryに絞れます。各directoryはVerilatorのseed 1／73で測り直し、絞ったRegressionで確かめてから次へ進みます。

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

項目8は完了しました。すべてのテストにコメントがあり、helperは1行1文です。例外は`` `__LINE__ ``を使うため行の配置を保った`tests/uB/helpers81/report_macros81.svh`だけです。前後の件数と2回のCI障害は[履歴](history.ja.md#125回目の拡充読みやすさ外部レビューの項目8)に記録しています。

124回目は、7番目の項目であるkirimasimの立ち上げ段階を実装します。各テストは`coverage/kirimasim_stages.json`に、テスト自身のsourceのmarkerで決まる0〜6の段階を持ち、各段階にはtag付きの代表の短いセットがあり、`tools/kirimasim_stages.py short`がkirimasimのrunnerに渡せる形で出力します。Checkは`tools/kirimasim_stages.py check`を実行します。新しい段階0の入力[`tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv`](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv)は、tag付けの前後でseed 1／73が一致しました。[段階のガイド](kirimasim-stages.ja.md)は各段階のSystemVerilogの機能をkirimasim-testsに対応付けます。段階5のTLMのimpが必要とする、型parameterを型とするhandleを通したmethodの呼出しを行う実行テストは、kirimasim-testsにありません。

123回目は、6番目の項目の3番目で最後のbatchです。保存したseed 1の出力の違う行をすべて確かめて、残るruntime差分264件（u05、u12、u14〜u16、u18、u19、uB、uC、uE、uF）を分類し、DPIの実行条件の下でも違いが残る4件は、それぞれのrunnerで実行して全出力を保存してから分類しました。library 214件、interpretation 41件、simulator 13件と、UVMを使わない再現例6つを加えました。記録は完成し、library 320、interpretation 60、simulator 27、condition 57、未分類0で、kirimasimの目標は測れる2384、固定版libraryのために期待値に届かない379です。テスト、期待値、保存した記録、義務はどれも変わりません。

122回目は、6番目の項目の2番目のbatchです。seed 1で診断用に実行して全出力を`out/`に保存し、runtime差分54件（u01、u06〜u11、u13、uD、uGのすべてと、uCとuEの3件ずつ）を分類しました。6件はsimulatorが原因で、UVMを使わない再現例を3つ加えました。kill()がforkした子processを動かし続ける例（phaseの終了の4入力）と、classのmemberのeventで起動が失われる2つの形（各1入力）です。39件はlibrary、9件はinterpretationです。合計はlibrary 105、interpretation 19、simulator 14、condition 57、未分類268で、kirimasimの目標は測れる2370、固定版libraryのために期待値に届かない124です。テスト、期待値、記録、義務はどれも変わりません。

121回目は、外部レビューの6番目の項目の最初のbatchです。ユーザーが案を承認し、libraryの出力値は記録しない（A1）と決めました。[原因の記録](../coverage/known_causes.json)は既知の463入力それぞれに1件ずつ、種別、DPIの実行条件、原因、根拠、説明を持ちます。`tools/known_causes.py`は、記録をテストと入力の指紋に照らして検査し、kirimasimの目標件数をまとめ、人による照合の候補を一覧にします。Checkはこの検査を実行し、simulatorが原因のものの再現例3つをbuildし直します。build 140件と不正designの受理5件を分類し、原因はlibrary 66件、interpretation 10件、simulator 8件、DPIの実行条件57件です。runtime差分318件と、DPIの実行条件の下でも違いが残る4件は未分類で、directoryごとに診断します。[既知差分の原因](known-differences.ja.md#既知差分の原因)を参照してください。テスト、期待値、記録、義務はどれも変わりません。

124回目は、外部レビューの7番目の項目であるkirimasimの立ち上げ段階を扱います。[`coverage/kirimasim_stages.json`](../coverage/kirimasim_stages.json)は、テスト自身のsourceにあるUVMの各部分のmarkerから、各テストに0（uvm_pkgだけ）から6（register層）までの段階を割り当て、段階ごとに代表の短いセットを持ちます。
`tools/kirimasim_stages.py`がCheckでこれを検査し、kirimasimのrunnerに渡す短いセットを出力します。124回目の拡充時点での段階別件数は1、1030、95、111、326、250、950件でした。
現在の段階別件数と結果、規則、短いセット、必要なSystemVerilogの機能とkirimasim-testsのテストとの対応は[段階のガイド](kirimasim-stages.ja.md)で説明しています。テストのheaderは変えないため、入力の指紋は変わりません。

u01の新しい段階0の入力1件は、uvm_pkgをimportし、UVM_LOWをimportとpackage名の両方から名指しするだけで、UVM objectを作らず、run_testも呼びません。最初の凍結のまま、tag付けの前後でseed 1／73が一致し、新しい義務1件で扱います。
AI義務は4151件で、旧要求4150件と分類445件はすべて同一です。直接対応は2707テスト、control対応は158テスト、controlのみは56テストです。元の通常2755記録と旧既知463入力は全て維持します。新しい入力はM1に数えます。

全体は2829テスト（simulation 2729／elaboration 100）で、タグ付きは2347件、specのみは482件（うち4値8件）です。12月13日までの固定版UVM 2020.3.1では、タグ付きの通常一致は2343件で、runtime両seed 2248入力とcompiler拒否95件です。タグのないruntime 2入力も一致します。
既知は473入力で、runtime差分327件、simulation build 141件、runtimeのない不正design受理5件です。specのみは、一致するタグなしの2入力と4値の8入力を含めて483件です。
当時のcommand-line条件は23検査系（pass 20、known 3）、regex-DPI変種は26件（すべてpass）でした。現在のregex-DPI変種は29件です。どちらも通常の総数へ加算しません。Ghostの互換記録と除外した入力は[記録の合算](results.ja.md#記録の合算)に示します。

主引用がある番号は1329で、candidateは0件1158／目標未満763／2件以上561です。
部分2062番号、実際に残る条件、元の段階目標、人の照合、範囲／分母承認は未完で、条件の一致で完了にならない理由は[進捗のガイド](reading-guide.ja.md#対応状況と進捗を読む)で説明しています。

全2829件（simulation 2729／elaboration 100）、M1 1210（1129／81）、M2 649（641／8）、M3 970（959／11）です。
UVM 2020.3.1では、通常passは2345（runtime 2250（うち2件はタグなし）／拒否95）、knownは473（runtime 327／build 141／不正受理5）です。
Ghostは両seedで互換な1077入力の記録を保持しています。

以前の単一Checkは、2026-10-31より後に全選択を完了していません。新しいpushで置き換えられなかった唯一の[実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42121591333)では、8 shardすべてが150分の上限に達しました。
現在のCheckは入力が変わったタグ付き検査とcanaryを実行し、[Regression](../.github/workflows/regression.yml)は全タグ付き2347検査と2値でspecのみの474件を重複しない20 shardで、command-line 20検査、regex-DPI変種29件と合わせて実行します。上限は[CIの節](results.ja.md#継続的インテグレーション)で説明しています。
seed 1／73とcompiler拒否の判定規則は未変更です。146回目の移行でrunner指紋は変わりました。runnerは`RELEASE`定数に固定版のリリースを持ち、`verilator --version`を確かめます。別リリースでの調査測定は`--any-release`で明示します。Checkがcanaryだけと報告した変更の後はRegressionを手動実行し、現在のcommitの結果を確認します。local検証でhosted workflowの成功は立証しません。
最初の起動でhostedのimageに制約solverがないことが分かり、取り消したrunと修正は[CIの節](results.ja.md#継続的インテグレーション)に記録しています。修正後のdb06513でのRegression run 42372122368は、タグ付き検査とcommand-line検査がすべて一致しました。

集約した記録は、過去の未変更入力を保持し、再測定した記録だけを置換します。1回の呼出しで全件を再実行したものではありません。
現在のhostでは、互換なlocal記録は次にあります。

```text
out/thin-one-hundred-twenty-fifth-uG-verilator-combined.json
out/thin-one-hundred-twenty-fifth-uG-ghost-1.json
out/thin-one-hundred-twenty-fifth-uG-ghost-73.json
out/thin-one-hundred-twenty-fifth-uG-kirimasim.json
out/thin-one-hundred-twenty-fourth-inventory.json
out/thin-one-hundred-twenty-fourth-backlog.json
out/thin-one-hundred-twenty-fifth-uG-evidence-scope.json
out/thin-one-hundred-twenty-fifth-uE-hdl-combined.json
out/thin-one-hundred-twenty-fifth-uG-cmdline-combined.json
```

再利用前に、宣言した全件／部分の対象ごとのtest ID集合の完全一致、現在の`inputs_sha256`、simulatorの版／設定／libraryの同一性、
`runner_sha256`の一致、`runner_changed`がfalseであることを確認します。互換でない記録を合算しません。
Git対象外のファイルなので別hostにはない場合があり、許可された設定と版管理するrunnerで再測定します。
[記録の集約](results.ja.md#記録の合算)も参照してください。

以前のfield-configuration filterは互換1083記録を1082へ絞りました。その後のreraise主引用のfilterで1082件から1081件へ減りました。今回は新たなfilterやguest再実行をせず、その記録を保持します。[入力同一性の説明](faq.ja.md#q408-引用の修正でguestの結果が改善したり条項coverageを証明したりしますか)と[証拠の合算](results.ja.md#記録の合算)で両段階を区別します。

## 継続goalと完了監査

完了監査では残る義務と条件を元のM1〜M4目標に照らして確認し、生成した3つのqueueを空にすることが途中の確認にとどまる理由は[Q390](faq.ja.md#q390-未評価の識別子0件なら残作業も0件ですか)で説明しています。

未評価件数と部分的な義務は別の残作業を数えるため、件数が減るだけではgoalを完了できない理由は[対応状況と進捗を読む](reading-guide.ja.md#対応状況と進捗を読む)を参照してください。

ユーザーはM1〜M4の未対応0件まで続けるgoalを依頼しました。開始時は未評価1,463番号、未対応テスト0件、直接テストのない要求0件でした。
96反復目も未評価0を保持し、有効化以降の減少は1463です。ユーザーは2026-11-07に一時停止中のgoalを再開しました。113〜115反復目はCIを分割し、hostedのrunnerにないz3 solverを導入し、M3のmemory manager入力12件を追加しました。2026-11-08にユーザーは8項目の外部レビューを示し、116〜118反復目はRTL結合、4値、乱数化の性質の入力を追加し、119反復目はregex-DPI変種の条件と正規表現の5検査系を追加し、120反復目は両seedで一致するユーザーpackageの入力5件を追加し、121〜123反復目は既知差分の原因を3つのbatchで義務を変えずに記録し、124反復目はkirimasimの立ち上げ段階と、両seedで一致する段階0の入力1件を追加します。新規義務1件で4151義務となり、旧要求4150件はすべて同一です。元の通常2755記録、旧既知463入力、分類445件を保持します。guestは互換1081／未測定1682入力です。部分2062番号、適用条件、元の段階目標、人の照合、範囲／分母承認は未完で、goalは完了していません。

以前の12.2.9.2の再分類は未評価件数を減らしません。最終監査の前にgoalを完了扱いにせず、第12章の未評価0を部分分解169番号や明示milestone目標の完了へ置き換えません。
最終監査は元の範囲、実際の規範的義務、有意な条件、互換な実行evidenceを確認します。限定解釈、既知差分、guest未測定を保持し、架空の承認やpass化を行いません。

日英資料を維持し、検証した追加をmainへ反映します。goal本体の状態は会話が管理し、この記録はgoalを置き換えない引継ぎです。

## 残作業と優先候補

対応付けqueueが空でも一部分解した義務は残るため、[棚卸しの状態](requirements.ja.md#版管理するデータと生成する棚卸し)で、残るレビューとテストlinkの不足を区別してください。

第15章は未評価0番号・部分67番号です。選択relevance上限と実pull-port記録eventに直接検査ができましたが、正時刻上限とinterface継承の解釈は限定して残します。
新しい継承oracleを導く前にclass宣言を合わせて読み、wait_for_sequencesの待機動作は即時tryと分けます。
connectorの既定／不正型、priority、他の記録経路、phase／default連携、完全なprotocol履歴などの条件は残ります。

第7／13章の未評価はありませんが、部分50／89番号を監査します。recording活動／handle、event pool、transaction順序、設定、非同期domain、全error条件が残ります。
error／event backend timestampは限定解釈で、application全体へ1つのtoken／string encodingを課しません。
all_dropped function／task、create_object等価callの引数数、report_db／report_cb名の食違いを未解決に保持します。
付録Dの未評価はありませんが、部分39番号を保持します。名前wrapperには欠落名／path／mapや全status／protocol監査が残り、library結果から未規定のnull-target診断を導かないでください。
第18章の未評価は0ですが、部分393番号とmap／register-fileの適用条件は未完了です。
clone提供／source保持には直接観測ができましたが、新map内容／rightsと印刷scalar／map返却の食違いは未完了です。handle返却／登録契約を作って隠さないでください。
有効幅、限定word単位、単一mapのnull既定値、lock前field名の差分を保持します。register frontdoor／backdoor、coverage、field／memory宣言、adapter／predictor callback、寿命／並行アクセス条件を続けます。

次の候補は優先順位の提案で、承認済みの除外やカバレッジ率ではありません。
追加作業を選ぶ前に、backlogを再生成してください。

対応付けと未評価のqueueは全rootで空です。部分分解2062識別子を規格と照合し、
見出しと規範的義務を区別して残る適用条件を分解してから、新たなテストを選びます。
一部分解済みの領域でも、有意なdefault、失敗、独立性、順序、lifecycleの組合せを優先します。
oracleを導く前に、API欠落とsignature／本文の矛盾を確認します。

基底classの続き：第5章の全部分99番号を監査し、pure-method／既定bodyの文言、全virtual宣言条件、initiatorのprint／record、
transaction event／record順序、parent link、recording既定値／禁止区間error、handle保持を扱います。
全time単位、分解能／既定引数、field-operation再利用を見直し、active-policy欠落build 4件と引数既定値buildを保持します。
compiler受理を言語の妥当性へ置き換える前に、旧virtual overrideも規格のformal名で監査します。
選択した独自hook probeで全macro／自動configuration動作は立証しません。第5章の未評価番号はありませんが、契約と元のM1〜M4目標は未完です。

builtin-sequenceの続き：付録Eの全部分74番号を監査し、物理reset hook、選択childの実algorithm、model／child lifecycle、
中止／並行start、skip／error組合せ、全map／abstraction形状、歴史的walking-ones解釈を扱います。既定名差分2件、virtual dispatcherの受理、literalなprotected member名を保持します。
独自の実行中slot probeは委譲だけを認定します。Eの未評価番号はありませんが、それによって完了した契約はありません。

sequencerの続き：第15章の全部分67番号を監査し、独立して根拠付けるcounter意味でのburst途中の上限変更、
sequencer別状態、push／peek／getの自動記録条件、任意pipeline中止を扱います。正時刻上限の解釈と15.2.1の継承矛盾を保持します。
付録Bは未評価0で、部分135番号とB.4の未解決のcallback基底の記述を照合し、reporting、utility、field、I/O、TLM macroの全ての部分義務も継続します。

resourceの続き：付録Cの全部分71番号を監査し、recent-set sort解釈、空／重複／null queue、照合方言／backend別条件、
virtual regex／scope宣言、欠落typed-DB最大値helperを扱います。最初の最大値の同順位規則とrecent-set sort順を分け、
全precedence／lookup_type矛盾、既存のwarning欠落と記載外pure-hook buildを保持します。
選択alias、component get、interface handleで全型、自動configuration、並行履歴は認定しません。Cの未評価番号はなく、契約は部分的に残ります。

packageの次作業は、[現在のroot別集計](requirements.ja.md#レビュー用の未整理項目とroot別集計)を使い、付録Fの部分112番号に残る型、global service、callback変更、初期化、run／abort義務を監査することです。
返却値と実配送のevidenceを分け、分離したPRE_RUNとreport既定値の差分を保持します。

専用poolの続き：印刷pool返却と本文のitem返却の入力を区別します。明示したglobal束縛と有限の待機では、存在しないkeyの静的動作や全並行／寿命条件は決まりません。
既存fieldの引用修正、parentだけの安定義務、幅／LSBの別linkを保持し、結合期待行1つを3テストにしません。
metadata変更でguestの1記録が古くなるため、現在のsourceへ旧hashを付け直したり、Ghostの207から206へのfilterを再実行と説明したりしません。

virtual照会の続き：overviewとclass宣言の基底型の食違い、狭いconstructor／getterの幅の観測、無関係mapのERROR義務を保持します。
不正addressの戻り値やqueueの順序／追記を推測しません。唯一map／default／階層経路、配列index、regionの失敗／重複／再利用、callback／寿命、転送条件を別々に監査します。
getterやmodel内field配置から実際のstorageアクセスを認定しません。

走査の次作業：STRUCTURE単独指定の依存既定値3入力と明示VISITOR controlを分け、build診断から原因を断定しません。
pure method拒否の期待を保持し、受理された不正designは実行しません。追加のtree／graph形状、alias／循環、null、callback変更条件を監査します。
既定の空hookとconstructor形式は選択した証拠です。印刷された非virtual／pure acceptの食違いを照合し、F.5の未評価0を走査coverageの完了にしません。

recording／scalar macroの次作業：字面のenum signature、厳密な3引数attribute、別索引のcontrolを保持します。
collection macro、追加の正の幅、非定数／0／負のN条件を規格と照合してから拒否期待を追加します。
TR_HANDLEの解釈とgeneric変換を区別し、直接APIのcontrol成功で小整数macroの委譲や残るrecording lifecycleを完了にしません。

保護callbackの次作業：register／fieldとfrontdoor／backdoorの拒否条件、反対方向の対照、peer／familyの分離、削除履歴を分けて保持します。
独立したcallback順序、失敗／並行条件、post-predictとaccess policyの組合せへ続けます。選択guardの一致や18.11の未評価0で契約を完了にしません。

field-accessの次作業：registerがfieldに先行するpre-hook期待とcallback起点のmap変更2差分を、開始時mapを明示するcontrolと分けて保持します。
限定した全word best-effort RO条件を、選択sliceの保護や一致するpoke controlと分けます。部分的なaccess policy、callback／error履歴、map変更、prediction、副作用へ続け、
18.5の未評価0で完全性を立証しません。

field-macroの次作業：字面のcollection TとPACK単独の差分を、一致するcontrol 4件と分けて保持します。
event property、empty／null／alias／不正型の組合せ、独立した片方向pack／unpack、print／record／configuration、radix／recursionの組合せへ続けます。
選択two-stateのcopy／compare観測で全macro操作を認定しません。

core-serviceの次作業：記載methodだけの完全subclassは固定版の記載外phase-hopper hookをなお要求します。
build差分と別の追加hook controlを保持し、省略26入力は選択methodだけの理由で拒否されることを確認します。
実facility動作、初回custom service選択、enable seed決定性、global ready上限の伝播を監査し、独自override本体の成功でbuiltin algorithmを置換しません。

memory／special-registerの次作業：第18章の未評価は0ですが部分393番号が残ります。18.6〜18.8は未評価0でも部分的に残ります。
FIFOのconstructor-only前提と明示初期化control条件を分け、直接write／update、公開abstractと内部mirrorの解釈、backdoor除外、幅／容量、失敗／並行履歴を監査します。
memory-rights warning欠落と、以前のlocal-only lookup、coverage返却、公開read、map既定値の差分も保持します。
独自driver queueは検査系modelで、実HDLの証拠は別条件です。field／virtual-register宣言、adapter／predictor、callback義務へ続けます。
初期化controlのpassで直接constructor／API義務を置換しません。

第8章の未評価は0ですが60番号が部分分解です。built-inの全type_id categoryと明示例外、全name／type／既定値／override組合せ、再帰loop復旧、wildcard context、alias、print状態、wrapper寿命、概要の単一instance限定解釈を監査します。
宣言buildはruntimeのない合法simulationであり、負のcompiler拒否とは別です。printレビューはUT markerだけでなく囲んだruntime regexも確認します。
ERROR／nullの義務を分け、実測差分を保持します。

第9章の未評価は0ですが94番号が部分分解です。各classの継承／宣言条件、全graph形状、active sync／unsync変更とtopology、
不正／無関係／前方jump、全callback遷移、task thread cleanupを監査します。8 functionと13 taskのmatrixは2つの直接delegate fixtureであり、全自動schedule動作を証明しません。
get_imp／get_schedule、default-iteration prototypeの矛盾と実際のtimeout見出しF.7.3.3を保持します。

以前のM4 negative-elaboration対応の不足は、台帳schema 2で解消しました。実際の不正elaboration metadataへstageと正確な宣言regexが対応する診断linkだけを追加します。
compile戻り値と一致errorを測定evidenceとして保持し、実行時seedとは分けます。他のvirtual／pure-method宣言、不正派生class／型、constructor可視性のnegative matrixは残ります。
選択した直接生成禁止で、全抽象型義務を完了したとは扱いません。

第12章に未評価番号はありませんが、部分義務の監査が必要です。印刷されたblocking／nonblocking providerの矛盾、同種接続の不正呼出し後の管理状態、connectのP signature、forward-port本文、他の抽象／不正派生条件、user派生制約、正確なmember所有関係、全互換／不正topologyとprotocol履歴は残ります。
限定解釈probeは照合資料として使い、不具合の証明とは扱いません。

TLMの候補は、広いchannel／analysis適用条件、nonblocking／binding互換性、TLM 2 protocol条件、独立RSP既定値の差分、容量0のis_full文言、概要alias／imp parameterです。
宣言失敗をAPI欠落／DPI未linkと区別し、REQだけ指定して失敗したbuildには実行時結果を付けません。

同期の候補は、pool get_globalのsignature／本文矛盾、callback_mode省略既定値の矛盾、不正callback組の条件、delta遅延wait option、広いreset／cancel／並行性のcoverageです。
既存テストはpool初期sizeを仮定しないため、その独立性を保ち、必要な初期所属を別のspec-only検査に保持します。mode 0のcallback経路が正しくても中間totalは解決しません。

第6章の未評価番号は0ですが、部分分解98番号が残ります。print probeは選択した共通／設定内容を観測し、全分類、既定文面、reporting全体は認定しません。
printer 16.2節は16.2.10 table-format概要を限定した短rowの解釈で部分分解し、観測を未記載の普遍的な列／行構文へ置き換えません。第16章は未評価0でも部分176番号が残り、導入16は個別に文脈と分類し、recorder-link概要は部分分解のままです。
既定format意味、再帰履歴key、depth境界、循環graph、scope separator、4-state値、全radix／設定組合せ、caller所有を監査します。
限定したentry-depth matrixと、独立した上限超過済みの不一致は別々に保持します。

policy差し替えの監査は選択A／B／A scalar入力の先へ続け、入れ子object、alias、field操作によるhook無効化、追加設定の組合せ、同じrecorderの反復履歴を規格から確認します。章導入はこれらの部分義務へ対応する文脈であり、全組合せの認定ではありません。

`lock` または `grab` 中に、関連性のない所有者と関連性のある別シーケンスの要求が同時に保留される条件を検査しました。親の `lock` の下で `grab` を持つ子が関連性待ちで取り消された場合と、許可後かつ送信前に取り消した場合も検査しました。後者は待機中のpullと続くpullの両方を観測します。配送後に個別に `kill()` する検査では、ドライバが保持するアイテムの完了通知と、待機していた別シーケンスの2件の完了を確認しました。 [所有権と関連性](history.ja.md#2026-11-28-シーケンサの所有権と関連性) · [子の取消](history.ja.md#2026-11-28-シーケンサの所有権を持つ子の取消) · [許可後の取消](history.ja.md#2026-11-29-アイテム許可後の取消と配送再開) · [配送後の取消](history.ja.md#2026-11-29-配送済みアイテムの取消と完了通知)

`try_next_item()` の途中で選択先を送信前に取り消し、まだ他の候補がいない条件も検査しました。固定版は `null` を返した後も処理中の状態を保持するため、新しい要求が待機しても次のポーリングが失敗します。 [取消後のポーリング](history.ja.md#2026-11-29-取消後のポーリング再開)

容量制限のあるTLM FIFOのテストでは、待機していた書き込みが受理されたことを `put_ap` で観測します。flush後に空か新しい値だけが残る状態を許容し、続く転送が成功することを確かめます。 [待機中の書き込みとflush](history.ja.md#2026-12-02-待機中の書き込みとfifoのflush)

成功した読み出しの `bus2reg` と32ビット書き込みの `reg2bus` で、有効バイトとデータの対応を片方向ずつ検査しました。9ビットと13ビットの書き込みでは、両方のレーンを有効にした場合と、一方だけを有効にした場合の有効ビットを検査しました。絶対バイト順とビット数の逆変換は残ります。 [読み出しのテスト](history.ja.md#2026-11-28-アダプターの読み出しデータとバイトイネーブル) · [32ビット書き込みのテスト](history.ja.md#2026-11-28-アダプターの書き込みデータとバイトイネーブル) · [部分バイトのテスト](history.ja.md#2026-11-29-部分バイトの書き込み変換) · [部分バイトのレーン選択](history.ja.md#2026-11-29-部分バイト書き込みのレーン選択)

繰り返しマスクの読み出しでは、交互に有効な同じパターンを2通りの長さで指定しました。固定版の `bus2reg` は短いパターンの繰り返し先を無効にします。空のマスクも、全有効・全無効を指定した対照と比較しました。固定版では本来有効になる4バイトすべてが無効になります。 [繰り返しバイトイネーブルの変換](history.ja.md#2026-11-29-繰り返しバイトイネーブルの読み出し変換) · [空のバイトイネーブル](history.ja.md#2026-11-29-空のバイトイネーブルの読み出し変換)

4バイトの配列と全有効マスクを保ったまま転送長を2バイトにする場合も検査しました。固定版は転送範囲外の2バイトも有効にします。 [読み出しの転送長](history.ja.md#2026-11-29-読み出しの転送長と配列容量)

広幅レジスタ予測では、二つの書き込みビートに別々のバイトイネーブルを指定する条件を検査しました。固定版は最後のマスクを使うため、到着順でミラー値が変わります。 [広幅レジスタ予測のバイトイネーブル](history.ja.md#2026-11-29-広幅レジスタ予測のバイトイネーブル)

広幅レジスタの2ビート読み出しでは、先頭と最終の失敗、および同じ位置への正常な再読み出しを検査します。固定版は最初の状態を保持するため、最終ビートだけの失敗ではミラー値が更新されます。ビートごとの状態の集約は規格で明示されておらず、3ビート以上や `UVM_HAS_X` は引き続き確認が必要です。 [読み出しの失敗ビート](history.ja.md#2026-12-02-広幅レジスタ読み出しの失敗ビート)

型付きシーケンサを指定した既定RANDモードでは、子からの10件の配送を検査しました。ITEMモードでは、3件の直接配送と、完了通知後のコールバックを検査しました。USERモードでは選択コールバックが返した順の配送を、RANDCモードでは各一巡に三つの子から1件ずつ届くことを検査しました。固定版には規格のモード・件数アクセサーが欠けています。新しい検査では、アイテムを送らない子をシーケンサなしで起動した時点で固定版の制約を確認しました。 [RANDの配送](history.ja.md#2026-11-28-シーケンスライブラリの子からのアイテム配送) · [ITEMの配送](history.ja.md#2026-11-28-itemモードでの直接配送) · [USERの配送](history.ja.md#2026-11-28-userモードの選択と子からの配送) · [RANDCの配送](history.ja.md#2026-11-29-randcモードの巡回と配送)

二つのレポートハンドラを使い、リセット後の重要度とIDに対する抑止、詳細度の復元、もう一方の配信とサーバーの累積件数を検査しました。固定版UVMにアクションが残るため、既知差分として記録しています。 [リセットの検査](history.ja.md#2026-11-28-レポートハンドラのリセットと重要度id別アクション)

アダプターの親シーケンス条件とcatcher APIの欠落は残ります。
parent_sequence条項はdo_cloneを指定しているため、objectのclone APIと同じ意味と仮定する前に記述を確認します。
未解決の義務はbacklogに残します。

memory-managerではallocation／locality enumと設定memberの意味、人が読める状態、region生成／所有概要が残ります。
代入だけからGREEDY／THRIFTYやBROAD／NEARBYの動作を認定せず、部分条件、再設定制約、実backend転送を監査します。
burst-write offsetとburst-read output／refの食違いは選択委譲観測と分けて保持します。
古いdescriptorは、一括解放、region経由の解放、request_regionで得たdescriptorの解放、virtual registerの解放の後の再解放errorに直接検査ができました。同じ範囲を予約し直した後の再解放では、エラーを確認し、新しい予約と隣接予約が保持されることを確認しました。仮想レジスタ配列の実装中に、マネージャーから直接解放する場合のテストも追加しました。固定版は配列が領域を参照したまま再予約を許します。独立したモデルで仮想レジスタ自身から解放する手順は、期待どおりに動作します。 [再予約した領域の保護](history.ja.md#2026-11-29-再予約した領域の保護) · [仮想レジスタ配列が使用中の領域の保護](history.ja.md#2026-11-29-仮想レジスタ配列が使用中の領域の保護)

再設定した範囲には、予約、要求、ポリシーに渡す上下限の直接検査があります。縮小候補の上下限を有効な予約がまたぐ条件と、その予約を解放して縮小を再試行する条件も検査しました。別のテストでは、2バイト幅と4バイト幅の間を双方向に変更しようとした後も、後続の予約が元の幅を使うことを確認しました。予約を保持したまま上下限を動かし、GREEDY／BROADとTHRIFTY／NEARBYを双方向に変更する検査も追加しました。再設定後のTHRIFTY・NEARBYで、優先する位置と遠方の位置を選択できる条件も検査しました。固定版は設定値を保持しますが、別の範囲を選ぶ場合があります。領域の直後の位置を指定すると隣の予約へ達する挙動も記録しました。有効な2要素のバーストでは、独自フロントドアで絶対位置へ書き込むことを検査しました。バースト読み出しの追試では空配列が返りました。単独のSystemVerilog対照で、領域側の `output` を経由すると呼び出し元の配列長が下位の `ref` に伝わらないことを確認しました。領域APIで件数を指定する方法は解釈上の残件です。 [引数方向の対照](history.ja.md#2026-12-04-領域のバースト読み出しと動的配列の引数方向) [再設定後の割り当て先の選択](history.ja.md#2026-12-02-再設定後の割り当て先の選択) · [メモリ領域の直後にある位置](history.ja.md#2026-12-02-メモリ領域の直後にある位置) · [バースト書き込み](history.ja.md#2026-12-02-メモリ領域のバーストを記憶モデルへ書き込む検査) · [バースト読み出しの配列長](history.ja.md#2026-12-02-領域のバースト読み出しで要求した要素数) · [境界をまたぐ予約と再設定](history.ja.md#2026-11-30-境界をまたぐ予約と再設定) · [メモリ再設定時のバイト幅の保持](history.ja.md#2026-11-30-メモリ再設定時のバイト幅の保持) · [管理範囲と割り当て設定の切り替え](history.ja.md#2026-12-02-管理範囲と割り当て設定の切り替え)

RTLとの結合には直接のprofileが5件できましたが、他のprotocol、clock domain、byte enable、error応答、残りのレビュー項目は残ります。4値の経路にはVerilatorの記録のないspecのみのprofileが8件でき、規定のない経路はテストのガイドに一覧しています。macroによる乱数化には性質のprofileが5件できましたが、乱数分布の品質と乱数化に失敗した後の動作は残ります。正規表現にはregex-DPI変種の条件とcommand-lineのprofile 5件ができましたが、正規表現とHDL DPIの組合せなど、他のDPIに依存する動作は残ります。ファクトリでは、別のソースファイルに定義したパラメーター付きクラスに対して、型とパスの条件を一つずつ変えてインスタンス置換を検査しました。別々にコンパイルしたライブラリを使う条件は残ります。 [パラメーター付きクラスのファクトリ置換](history.ja.md#2026-12-02-別ファイルに定義したパラメーター付きクラスのファクトリ置換)

register連携の候補は、callbackのresize／無効化とoperation失敗条件、広いtranslation beat、独立した片方向payload検査、広いforce／release型と時間付きwrapperの相互作用です。
task-based read境界とcallback値pipelineには選択した検査系ができましたが、その存在だけで広い適用条件や保持する伝播4差分は解消しません。
診断severityの期待値を導く前に、印刷されたwrite宣言の矛盾と待機predictor検査の契約を確認します。

現在の要求案には、直接テストの未対応はありません。memory-walkの限定した歴史的解釈を含め、
直接対応のqueueを解消しますが、M1〜M4の完了ではありません。その解釈と残る部分義務を照合し、
適用条件、失敗、lifecycle／並行性、独立した検査を拡充します。
第11章のmethod条項は部分的な分解のままで、概要と構造上の見出しにAIの明示的分類があります。
他の箇所も個別に読み、根拠を保持し、見出し名から分類を推測しません。
より広いHDL動作、E.7の解釈、人のレビュー、分母承認も未完です。

## 次の追加作業の進め方

一致するcontrolは異なる前提の評価を助けても直接義務を置換できないため、次の検査系を選ぶ際は[引用・要求・実行の証拠](requirements.ja.md#引用要求実行の証拠)を参照してください。

1. local規格の該当条項と関連検査系を読みます。実測前に独立した期待観測を定めます。
   公開APIと独自testbench modelを使い、検査系自身のalgorithmとUVMの動作を区別します。
2. runner開始前に、名前、整形、metadata、lifetimeを整えます。必要な手続きlocalの初期化ではlifetimeを明示します。
   virtual baseには具体的な派生クラスを使います。enum名は型付きenum値から取得します。
   displayのformatは文字列literalにします。
3. 最終入力をVerilator 5.054のseed 1／73と、許可されたguest設定で測定します。
   長時間jobは管理されたsessionで動かし、完了batchを保存します。測定中に入力を編集しません。
4. 検査系の誤りと規範的差分を区別します。fingerprintに影響するmetadata／commentの変更も含め、変更した入力だけを
   再測定します。有効なAPI欠落はspec-onlyに残し、要求された標準APIをlegacy fieldで代用しません。
5. 台帳へ日英の義務と正確な期待出力anchorを追加します。索引対象の追加／変更時は`sync`の提案を確認し、
   未変更の記録と要求IDの一意性を保ちます。同じ観測を複数義務で共有しても、独立したテストにはなりません。
6. 台帳／索引、現在のfingerprint、互換なevidenceを検証します。現在のREADME／実行結果／既知差分、日英ガイド、
   必要に応じてFAQ／用語集を更新し、追加作業の詳細は履歴へ記載します。
7. 両言語の見出し、事実、literal、command、表、図、local linkを確認します。stage後の空白を確認し、reviewした範囲を
   commitし、pushが許可されている場合はremoteとCIを確認します。local規格や非公開simulatorの設定／診断は公開しません。

測定入力にはヘッダー、期待値、収集したhelperも含むため、変更後に更新が必要な記録は[指紋の確認項目](results.ja.md#記録の合算)に沿って判断してください。

`--root`はM1〜M4の段階やテストdirectoryではなく規格の章・付録を選ぶ値で、絞った表示でも台帳全体を先に検証する理由は[backlogのガイド](requirements.ja.md#レビュー用の未整理項目とroot別集計)で確認できます。

backlogと索引提案のコマンドです。

```sh
python3 tools/requirements.py backlog --root 14 --lang ja \
  --json out/requirements-backlog-14.json
python3 tools/requirements.py backlog --root 18 --lang ja \
  --json out/requirements-backlog-18.json
python3 tools/requirements.py backlog --root 12 --lang ja \
  --json out/requirements-backlog-12.json
python3 tools/requirements.py sync --output out/test-index-proposal.json
```

上の`sync`コマンドは対応付けのレビュー用に索引の案を書き出すもので、影響するリンクを確認して取り込む方法は[更新手順](requirements.ja.md#テストや対応付けの更新)で説明しています。

## 再開メッセージの例

以下の文面は記録済みの基準状態を伝える例なので、作業ツリーに未完の変更があれば併せて伝え、手元の状態を先に確認する方法は[再開時の確認](#再開と基本確認)を参照してください。

> READMEと日英のハンドオフを読み、作業ツリーと最新Checkを確認して、要求backlogを再生成してください。
> ユーザーが配置したIEEE規格を使い、M1〜M4の薄い領域の補強を続けてください。
> 未評価の規範的義務とmemory-walk解釈の照合を優先候補にし、M1〜M3でも意味のある新しい動作を追加してください。
> 規格に基づく期待値、商用結果の除外、Ghostの非公開性、AI照合状態、完全な日英文書を維持してください。
> 最終入力を測定し、有効なspec-only差分を残して、完了した変更・検証・残る制約を報告してください。
