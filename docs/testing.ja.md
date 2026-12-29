# テストと開発のガイド

[English](testing.md) · [README](../README.ja.md) · [FAQ](faq.ja.md)

現在のテスト形式、ライブラリの準備、ランナー、変更時の規則を説明します。
件数と対象範囲は[README](../README.ja.md)、測定の詳細は[実行結果](results.ja.md)、過去の作業は[履歴](history.ja.md)を参照してください。

初回実行は[スイートの実行](#スイートの実行)、テストのヘッダーを調べる場合は[メタデータ](#メタデータ)へ進み、専用helperの個別例の前に[ファイルを辿る具体例](reading-guide.ja.md#1件のテストをファイルで辿る)で全体を確認できます。

## 確かめること

シミュレータは言語を実行し、UVMライブラリは検査するclassを供給するので、役割の整理は[このリポジトリが検査すること](reading-guide.ja.md#このリポジトリが検査すること)を参照してください。

- **対象**：シミュレータがUVMライブラリを実行したとき、IEEE 1800.2-2020が定める結果になるか。
  フェーズの順序、objectionによるフェーズの終了、factoryの置き換え、config_dbの検索、
  シーケンスとシーケンサ、TLMの接続、レジスタ層などです。
- **期待値の根拠**：1800.2-2020の条項。`:lrm:`に記録し、テストの冒頭のコメントで、何を確かめるかを
  自分の言葉で説明します。規格本文は転載しません。
- **ライブラリ**：Accellera版UVMライブラリのリリース2020.3.2を、`third_party/uvm.lock`で固定して使います
  （「UVMライブラリ」を参照。2026年12月13日まではリリース2020.3.1でした）。配布物の`DEVIATIONS.md`には、ライブラリが規格と異なる箇所が3件あります
  （18.2.3.4、18.4.3.6、13.1.5.1）。期待値はこれらに依存させず、触れざるをえないテストは差異として記録します。
- **範囲外**：SystemVerilogの言語そのもの（kirimasim-testsで扱う）、UVMの教材、性能、
  レジスタモデルの生成ツール、ベンダー固有の拡張。

## ディレクトリ構成

`uNN`のディレクトリは規格の章、M1〜M4は開発段階を表し、要求との関係は[対象範囲の用語](glossary.ja.md#範囲とカバレッジ)で確認できます。

```text
tests/uNN/<name>.sv          メタデータ付きテスト（NNは1800.2の章）
tests/uNN/<name>.expected    期待する観測行
tests/u01/                  APIをまたぐ共通の規則
tests/uB/, uC/, uD/          付録テスト：マクロ、設定、callback
tests/uE/                   組み込みregister／memoryテストsequence
tests/uF/, uG/              文字列utility・command-lineの照会
tests/compat/                集計に含めない互換性検査と診断例
docs/testing*.md            テスト形式・実行・変更時の規則
docs/results*.md            現在の測定条件と記録
docs/requirements*.md       範囲の案・要求の対応付け・棚卸し
coverage/*.json             版管理する範囲・要求台帳・番号の分類・テスト索引・既知差分の原因・kirimasimの段階・
                            reportの宣言・slangの記録・APIの集計
docs/provenance*.md         関連リポジトリとソースの由来
docs/glossary*.md            用語集
docs/faq*.md                 よくある質問
docs/known-differences*.md   現在の制約とspecのみの期待値
docs/kirimasim-stages*.md   kirimasimの立ち上げ段階・短いセット・言語機能
docs/uvm-findings*.md        Accelleraへの報告とライブラリの調査結果
docs/handoff*.md            作業の引継ぎと再開手順
docs/history*.md             過去の追加作業と測定
third_party/uvm.lock         固定したライブラリ：リリース、取得元、コミット、指紋
third_party/uvm/<version>/   ライブラリ本体（取得するもので、コミットしない）
tools/fetch_uvm.py           ライブラリを取得し、指紋を確かめる
tools/uvm_common.py          ライブラリと一緒にコンパイルする方法、観測する行
tools/run_kirimasim.py       kirimasimのランナー
tools/run_verilator.py       Verilatorのランナー
tools/run_ghost.py           非公開プロファイルを使うGhostのランナー
tools/run_verilator_hdl.py   VPI HDLの部分集合を測るVerilatorのランナー（tools/uvm_hdl_vpi.cppを使う）
tools/run_verilator_cmdline.py  command-lineの部分集合を測るVerilatorのランナー（tools/cmdline_backend/を使う）
tools/run_verilator_regex.py 一覧のテストをregex DPIで再実行するVerilatorのランナー
tools/run_iverilog.py        Icarus Verilogとiverilog-uvmの比較用のランナー
tools/run_lyra.py            Lyraの比較用のランナー
tools/run_xezim.py           Xezimの比較用のランナー
tools/run_with_uvm.py        別の固定リリースのUVMでランナーを実行する
tools/suite_results.py       判定と結果JSON（kirimasim-testsから写したもの）
tools/lint_metadata.py       メタデータとテストの形式の検査
tools/requirements.py        要求台帳の案の検査と棚卸し
tools/known_causes.py        既知差分の原因の記録の検査と集計
tools/kirimasim_stages.py    kirimasimの段階の検査と短いセットの出力
tools/uvm_reports.py         テストが出してよいUVM_ERRORとUVM_FATALの行の宣言の検査
tools/api_census.py          libraryが条項を注記した宣言ごとに、それを使うテストを数える
tools/slang_elaborate.py     全テストをslangでelaborateし、coverage/slang_frontend.jsonと照合
tools/full_output.py         出力の全体の保存と2組の比較（判定とは別）
tools/code_identity.py       読みやすさの編集がcodeを保つことの検査と、指紋の持ち越し
tools/merge_seeds.py         同じビルドをシードを変えて測った記録の合算
tools/merge_parts.py         1回の実行を分けて測った記録の合算
tools/results_history.py     夜間実行の履歴の管理とレポートの作成
tools/results_ratchet.py     前回は一致し、今回は一致しないテストの一覧
tools/ci_select.py           CIで実行する変更分またはshard分のタグ付き検査を選ぶ
tools/ci_baseline.py         pushのCheckのために、検証済みのHEADの祖先で最も新しいものを探す
tools/verilator_release.py   固定版より新しいVerilatorの正式版があれば警告する
tools/slang-requirements.txt slangの検査で使う固定版pyslang（ハッシュ付き）
tools/sv_lifetimes.py        初期化付き手続き内ローカル変数の字句チェック
tools/clauses_1800_2.txt     1800.2-2020の条項番号（番号だけ）
tools/UPSTREAM               写したツールの元と、変えた点
```

共有する`.svh`ヘッダーはテストに取り込む補助コードで、単独のテスト件数には数えず、変更時には[影響する全入力と対応付けのレビュー](requirements.ja.md#テストや対応付けの更新)が必要です。

## テストの形式

テストは観測する動作と独自に導いた期待値を組み合わせるため、以下で使うoracleと期待出力の意味は[規格と期待値](glossary.ja.md#規格と期待値)を参照してください。

### 例

次のコードはメタデータのヘッダーだけを示しており、実行に必要なクラスやtop moduleは[動作確認用テストの全ソース](../tests/u09/test_common_phases_run_in_order.sv)で確認できます。

overrideはテスト用の派生クラスがcallbackや観測メソッドを提供する仕組みで、ソース全体に出てくる参照・メソッド呼び出し・型パラメーターの読み方は[コード表記の用語](glossary.ja.md#コードの表記を読む)で確認できます。

```systemverilog
/*
:name: test_common_phases_run_in_order
:description: the common phases run in their order, each bottom-up function phase calls the child before its parent, and the run phase lasts while an objection is raised (IEEE 1800.2-2020 Section 9.8.1)
:tags: u09 uvm
:type: simulation
:lrm: 1800.2-2020 9.8.1 9.5 9.6 9.7 10.5.1
:uvm: 2020.3.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:args: +UVM_TESTNAME=t
:expected_exit: 0
:expected_stdout: @test_common_phases_run_in_order.expected
*/
```

fixtureはテストの準備と観測を担う検査系、helperはテストを支える補助コードやデータのことで、以下の個別例で使う用語は[実行と結果の用語集](glossary.ja.md#実行と結果)で説明しています。

以下のhelperの説明は個別のテスト系列に必要な準備を扱うため、初めてテストを書く場合は、専用の検査系を使う前に[メタデータ](#メタデータ)と[観測の規則](#何を観測するか)へ進んでください。

memory／FIFO追加では[記載API設定](../tests/u18/helpers63/fifo_frontdoor_fixture63.svh)と
[固定build control](../tests/u18/helpers63_initialized/fifo_initialized_fixture63.svh)の独立helper directory 2個を宣言します。
利用sourceは`:files:`でhelperを指定し、directory内容が入力指紋に入ります。helper変更時は全依存入力を再測定します。
初期化variantは台帳でcontrol専用であり、constructor／configureだけの前提の入力をpassにしません。

core-service宣言も[記載methodだけの本体](../tests/uF/helpers64/core_method_bodies64.svh)と
[明示追加hook本体](../tests/uF/helpers64_decl_control/core_decl_control_bodies64.svh)を別の宣言directoryに保持します。
完全な追加hook入力はcontrol専用です。省略26入力は選択したpure method欠落1個だけを分離するためhookを使い、
最終診断は他の欠落method errorなしにそのmethodを示す必要があります。無関係なcompile拒否で期待値をpassにできません。

field-macro入力は字面のcollection型引数／PACK単独flagと、要素enum／明示UNPACK controlを分けます。
各variantは別の指紋と期待値fileを持ち、controlのpassで直接前提を置換しません。const ARG入力はruntimeのない不正compiler検査です。
互換packing roundtripはstream形式を規定せず、全ての片方向抑制条件を独立に認定しません。

[独自field-access helper](../tests/u18/helpers66/field_access_fixture66.svh)は分離したfrontdoor route bufferとbackdoor storageを供給し、
実HDLやmap aliasの整合性の証拠ではありません。物理隣接値をモデルresetと意図的に変えます。
callback起点のmap変更と開始時mapを明示するcontrolは異なる前提を保持します。helper変更時には全依存入力を再測定します。
別のpost行が一致してもpre順序が異なる全traceをpassにせず、旧seed logを現在の入力指紋で再利用しません。

[保護helper](../tests/u18/helpers67/protection_fixture67.svh)はregisterごとの独自frontdoor／backdoor storageとbyte field 2個を使います。
callback guard検査はERRORの存在、失敗status、転送0、storage保持を観測し、正確な診断文／件数は要求しません。反対方向と削除履歴を別に観測し、拒否read dataは規定しません。
post-predictはdirectと成功read／writeのkindを区別します。観測行にはliteral表示formatを使い、packed連結は整数式であることに注意します。helper変更時には全依存入力を再測定します。

[recording helper](../tests/uB/helpers68/recording_fixture68.svh)は実行中のtransaction handleを使って記述されたrecorder hookを観測します。
印刷された3引数attributeと4引数互換controlは別の入力同一性を持ちます。
追加引数を許容する6入力はcontrol専用で、直接small-field APIとenumNのcontrolは独自の直接義務も持ちます。
scalar macroの各方向は公開APIを独立に使い、7-bit末尾値を保持しますが、raw stream配置や全size／error動作は推測しません。
前提を変える前に[macroの解釈とcontrol](faq.ja.md#recordingとscalar-macroの条件)を参照してください。

[走査helper](../tests/uF/helpers69/traversal_fixture69.svh)は独自node・型付きvisitor・完全なinterface本体を供給します。
実際の組み込みadapterが走査を担い、独自本体は宣言されたdispatchの観測か公開実装への委譲を行います。
constructor wrapperは選択した省略／明示引数で実際の基底を呼びます。依存する既定値と明示型の入力は区別し、
型・名前・compiler結果の解釈は[走査のFAQ](faq.ja.md#走査の宣言と既定値)を参照してください。

[virtual照会helper](../tests/u18/helpers70/vreg_query_fixture70.svh)は、storage転送handlerなしの独自block／memory／map設定を供給します。
動的実装は明示し、別に既知差分があるmemory省略resizeの前提を避けます。regionの同一性にはmanagerの唯一の予約を使い、既知のowner getterには依存しません。
区間を限定したreport観測はseverityを保ち、固有の文言／件数を固定しません。constructor／getterの連鎖、字面のoverview基底型、object基底controlは限定を保持し、
[照会のFAQ](faq.ja.md#virtual-registerの照会と宣言の境界)で説明しています。

[field constructor helper](../tests/u18/helpers71/vreg_field_constructor71.svh)はfactoryで生成する独自派生型を使い、実際のsuper.new直後に公開名を取得します。
取得値から一般的なfactory生成後の命名policyは主張しません。専用global pool入力は明示した束縛後に実際の静的APIを呼び、印刷pool receiverを本文のitem型や生きた状態／待機controlと区別します。
修正した既存入力は本体とoracleを保持しても、主引用の変更に対応する新しい証拠が必要です。[照会と対応のFAQ](faq.ja.md#専用global照会と対応付けの修正)を参照してください。

[recorder-link helper](../tests/u16/helpers72/recorder_link_fixture72.svh)は独自のメモリ内database／stream／recorder callbackを提供します。
公開状態を確認した後のestablish_linkだけをerror観測の期間とし、独自catcher内で終了して回復動作を仮定しません。
外部記録databaseの検証ではなく、closeとfreeの境界は[期間のFAQ](faq.ja.md#recorderのlink可能期間)で説明しています。

[正準bus helper](../tests/u19/helpers73/busop_fixture73.svh)は、独自の数値word protocolで実際のreg2bus入力を記録します。
readの記憶域は独立に事前設定し、完了後の観測行をaddress順に並べます。bus2reg件数は同じrequestへ結果を戻す変換で、別response packet数ではありません。
有効bitだけを制約し、[bus操作のFAQ](faq.ja.md#正準bus操作)で範囲を説明しています。

[policy差し替えhelper](../tests/u16/helpers74/policy_plugin_fixture74.svh)は、1つのobject定義と独自policy派生型を使います。
recordは毎回新規、pack／unpackは同一互換policy／stream型で、observer tickがfieldと状態受渡しの順序を記録します。
内部形式や外部DBを仮定せず、[policyのFAQ](faq.ja.md#policy差し替えと型付きobject-stream)で観測範囲を説明しています。

[printer属性helper](../tests/u16/helpers75/printer_columns75.svh)は、公開APIへ固有の名前・型・size・値の文字列を渡し、見えるかどうかを確認します。
収集前／後の設定と新規peer／明示設定peerを区別し、[出力制御のFAQ](faq.ja.md#printerの属性と出力時の制御)で前提を説明しています。

[adapter親context helper](../tests/u19/helpers76/parent_sequence76.svh)は、要求sequence基底をdriverの公開parent照会で確認し、独自clone bridgeでprototypeを用意します。
register itemの親metadataとは別で、caller parentは省略し、[親contextのFAQ](faq.ja.md#adapterのsequence-context)で組合せの範囲を説明しています。

[model helper](../tests/u18/helpers79/hdl_models79.svh)と[view helper](../tests/u18/helpers79/hdl_views79.svh)は、標準get_slices入力と明示的な非標準member controlを分けます。
物理6入力はview helperをcompileせず、指紋には同じinclude directory内の兄弟fileも入るため、helper修正時には全22入力を再測定しました。
[pathのFAQ](faq.ja.md#register-hdl-pathと観測の前提)で、getterの障害、祖先ごとの既定値、実HDL観測を区別しています。

[coverage構築helper](../tests/u18/helpers80/coverage80.svh)は完全階層名／単純patternの選択、constructor中だけの追加、公開samplingの独自observerを用意します。
sampler本体はcovergroupではなく、実際の継承block methodで再帰routingを調べ、2つの外部protected呼出しはcompiler拒否として分離します。
搭載／有効maskが一致しても以前のmaskを返す観測が異なる全検査系はpassにならず、[coverageのFAQ](faq.ja.md#registerのcoverage構築とsampling)で解釈の範囲を説明しています。

[report-macro helper](../tests/uB/helpers81/report_macros81.svh)は実macroから配送されたmessageを独自serverで取得し、callerと明示RO、場所、MSG評価、括弧なし分岐、時間を分けて観測します。
可視MSGには正の評価だけを要求し、抑制INFOには0を要求します。初回の不要な1回制約を修正して全18入力を測り直し、最終タグ付き16入力も新たに測定します。
既定fatal動作や未指定の評価回数を認定しない範囲は[macroのFAQ](faq.ja.md#report-macroとinfoの境界)で説明しています。

[callback-macro helper](../tests/uB/helpers82/callbacks82.svh)は実登録／dispatch macroを使い、暗黙caller、明示mode、型、参照引数と完了呼出し間の変更を独自hookで観測します。
未登録呼出しのWARNING観測と、観測前に終了した空queue deleteは分け、typedefとMETHOD拒否の前提も[callbackのFAQ](faq.ja.md#callback登録とdispatch-macro)で説明しています。

size／versionの独自入力は、実reserved数に対するflag幅の上書き、正確なbit-vector ref、32768-bit packer保持、公開version定数を分けます。
上書きはUVM packageとテストの両方へ適用し、大きいenum buildと最小値macro欠落の差分を容量一致で置換しない前提は[size／versionのFAQ](faq.ja.md#サイズ定義とversion識別)で説明しています。

[report observer](../tests/uF/helpers84_report/report84.svh)は実APIからseverity／verbosity／ID／本文／発信元を取得し、既定actionは実行しません。
別のCOUNT-only error入力は正のquit上限のもとで実既定serverを使います。[sequence observer](../tests/uF/helpers84_sequence/states84.svh)はUVM stateを代入せず、実hook stateと自身のcounterだけを保持します。
helper folderは未変更で、header tag 11件を新たに測定します。[負のID閾値入力](../tests/uF/test_enum_state_none_negative_id_limit_literal_84.sv)のlocal observerは、呼出し区間中の正確なmessageだけを数え、明示した閾値0で正のcontrolも確認します。
改訂入力を新たに測定し、未変更の字義的kill測定を保持する範囲とmask／時刻／callbackの区別は[report／stateのFAQ](faq.ja.md#reportの列挙型とsequence-state)で説明しています。

[virtual backdoor helper](../tests/u18/helpers85/vreg_backdoor_fixture85.svh)は宣言word幅に制限した独自user記憶域とowner blockを供給し、実HDL入力はmodel記憶域を使わず公開array cellを使います。
2つのindexと3種類のdebug引数で全raw wordを独立に初期化し直して観測し、[backdoorのFAQ](faq.ja.md#virtual-registerのbackdoor観測)は配置順に依存しない複数word条件と残る失敗／回復条件を説明しています。

[callback helper](../tests/u18/helpers86/callback_fixture86.svh)は独自frontdoor／backdoorと実method／登録callbackを供給し、選択read／write種別だけの最初／最後を観測します。
型の構築は別の最小入力で確認し、[field単独の修正入力](../tests/u18/test_vreg_callback_field_post_write_standalone_status_86.sv)は観測する部分writeのfrontdoor／backdoorを同じ記憶域へ結びます。
3経路のcontrolと修正前後の入力同一性は[callbackのFAQ](faq.ja.md#virtual-registerのcallback契約)で説明しています。

[kill後復旧helper](../tests/u18/helpers87/killed_access_fixture87.svh)は実accessを独自backdoor内で待機させ、到達後のcaller kill、同じprovider上のpeer、reset後の別indexとvictim indexを観測します。
[frontdoor照会helper](../tests/u18/helpers87/frontdoor_query_fixture87.svh)は単一／複数mapで独立したsequence記憶域を使い、null／置換／peer／debug引数／復元を確認します。
有限のguardと、暗黙map選択を使わない条件は[accessのFAQ](faq.ja.md#killしたaccessの復旧とfrontdoorの選択)で説明しています。

[元のfinish helper](../tests/uF/helpers88/finish_fixture88.svh)と[guard helper](../tests/uF/helpers88/guard_fixture88.svh)は元の厳しい期待を保持します。
[正時間finish control](../tests/uF/helpers88_finish_control/finish_fixture88.svh)と[早いguard control](../tests/uF/helpers88_guard_control/guard_fixture88.svh)は別の前提です。
[未登録predictor helper](../tests/u19/helpers88/predictor_check_fixture88.svh)はbuild拒否を保持し、[登録済みhelper](../tests/u19/helpers88_registered/predictor_check_fixture88.svh)は独立modelの実check phaseを観測します。
元入力の一致を読み替えない理由は[root／predictorのFAQ](faq.ja.md#rootの終了guardとpredictorのcheck)で説明しています。

[callback helper](../tests/uF/helpers89/apprepend_fixture89.svh)は型付き交互挿入の実dispatch列と空peerを観測します。
[MAM helper](../tests/u18/helpers89/mam_modes_fixture89.svh)は型付きconfiguration、選択履歴／locality、保持端点snapshotを使い、[rand-field helper](../tests/u18/helpers89_cfg_random/configuration_rand_fixture89.svh)は反対値からの制約付き変更を別に確認します。
固定の期待行を変えずにhelperを強めて再測定する条件は[enum／allocationのFAQ](faq.ja.md#列挙型の効果とallocationの選好)で説明しています。

[policy observer](../tests/u18/helpers90_policy/policy_fixture90.svh)は選択randomization hookと公開request文脈を検査します。
[説明observer](../tests/u18/helpers90_description/description_fixture90.svh)は限定した状態比較を使い、[有効region observer](../tests/u18/helpers90_region/region_fixture90.svh)は解放後の同一性を未完に保ちます。
独自の[write](../tests/u18/helpers90_write/write_fixture90.svh)／[watch](../tests/u18/helpers90_watch/watch_fixture90.svh)本体は印刷virtual taskのdispatchを検査し、限界と失敗randomizationのhook差分は[manager文脈のFAQ](faq.ja.md#manager-policyの文脈と印刷backdoor-task)で説明しています。

[port検査系](../tests/uF/helpers91_ports/port_fixture91.svh)は型付きconstructor queryと実analysis転送を分けます。
元の[共有domain](../tests/uF/helpers91_phase/phase_fixture91.svh)と[prescoped](../tests/uF/helpers91_phase_prescoped/phase_fixture91.svh)のphase入力は異なるlookup前提を保持します。
[待機observer](../tests/uF/helpers91_wait/wait_fixture91.svh)、[objection observer](../tests/uF/helpers91_objection/objection_fixture91.svh)、[topology observer](../tests/uF/helpers91_topology/topology_fixture91.svh)は選択したevent／policyの効果を検査し、字義どおりの未初期化状態の解釈と期待値を変えない出力の区切りは[型付き役割のFAQ](faq.ja.md#名前付きの役割待機演算とtopology-policy)で説明しています。

[library検査系](../tests/uF/helpers92_library/library_fixture92.svh)は標準mode API、constructor既定RAND、明示legacy-field controlを分けます。
独自child body、実item driver、独自USER hookで乱数列を固定せず選択した効果を観測します。
[独立したALL variant](../tests/uF/helpers92_heartbeat_all/heartbeat_fixture92.svh)は監視list／参加順を反転して正のcountを変えます。
[heartbeat検査系](../tests/uF/helpers92_heartbeat/heartbeat_fixture92.svh)は元のONE入力でoutsiderの活動を保持し、[scopeを限定したcontrol](../tests/uF/helpers92_heartbeat_scoped/heartbeat_fixture92.svh)はその活動だけを外します。
独自catcherは非UTの公開report診断を記録して非INFO報告で終了を要求し、別stopと限定した無効化の前提は[mode／windowのFAQ](faq.ja.md#sequence-libraryのmodeとheartbeatのwindow)で説明しています。

[整数observer](../tests/uF/helpers93_numeric/numeric_fixture93.svh)は有限の定数scanf format、[wide observer](../tests/uF/helpers93_numeric_wide/numeric_fixture93.svh)は65-bit値を読む独立した桁算術を使います。
独自の[string](../tests/uF/helpers93_string/string_fixture93.svh)、[real](../tests/uF/helpers93_real/real_fixture93.svh)、[time／enum](../tests/uF/helpers93_time_enum/time_enum_fixture93.svh)検査系は、適切な型のscalar macroを使います。
[開いたrecorder hook](../tests/uF/helpers93_record/record_fixture93.svh)は選択metadata／data、[table row](../tests/u16/helpers93_table/table_fixture93.svh)は固有のcaller指定cellを観測し、binary DB、絶対時間単位、全表示配置を認定しない理由は[radix／observerのFAQ](faq.ja.md#radixの意味とobserverの限界)で説明しています。

[namespace helper](../tests/uF/helpers94_namespace/namespace_fixture94.sv)は別々にコンパイルする字句package 2つを供給し、[root helper](../tests/uF/helpers94_root/root_fixture94.svh)はrootを生成せず実際のsingleton／基底viewを照会します。
[registry helper](../tests/uB/helpers94_registry/registry_fixture94.svh)は低水準登録とcustom名だけを使い、[event helper](../tests/uB/helpers94_event/event_fixture94.svh)は準備でevent代入をせずcopy前後にwaiterを待機させます。
初期helper／compiler失敗の指紋は置き換わっており、保持するevent実行時差分は[明示した解釈の限界](faq.ja.md#package公開root-view低水準macro)と併せて読んでください。

[scalar packing helper](../tests/uB/helpers95_pack/collection_pack_fixture95.svh)と[scalar unpacking helper](../tests/uB/helpers95_unpack/collection_unpack_fixture95.svh)は選択したstatic-arrayの片方向観測を保持します。
[paired packing helper](../tests/uB/helpers95_pair_pack/collection_pair_pack_fixture95.svh)はmacro対による復元を検査し、[状態転送helper](../tests/uB/helpers95_pair_unpack/collection_pair_unpack_fixture95.svh)は変更しない型付き状態をfreshな互換policyへ渡します。
dynamic-array／queueの長さheaderをhelperで解釈せず、撤回した強すぎるflat oracleと残る片方向の限界は[collectionのFAQ](faq.ja.md#collection-macroの値とopaque状態)で説明しています。

[宣言helper](../tests/uB/helpers96_declarations/declaration_packages96.sv)は同じ2つのsuffix名を別々の字句packageに生成します。
[put検査系](../tests/uB/helpers96_put/put_fixture96.svh)は遅延する独自int handlerを使い、[get検査系](../tests/uB/helpers96_get/get_fixture96.svh)はreadiness、拒否status、成功時の独自class handleを観測し、失敗outputは規定しません。
両方で実際の接続と独立したcastを使い、配送の一致でnominal型の差分をpassにしない理由は[scopeのFAQ](faq.ja.md#tlm宣言scopeとcallback概要)で説明しています。

[乱数状態のhelper](../tests/u01/helpers97/rng_stability97.svh)は、同じ実装のopaque状態を復元し、独立したUVM呼出しなしの対照とcallerの乱数列や選択receiverのrandomize結果を比較します。
user生成と事前呼出しは測定前に行い、overrideなしの継承照会と単純データの呼出しへ適用する理由、数値乱数列と状態の直列化書式を固定しない理由は[適用条件のFAQ](faq.ja.md#乱数状態とapiの適用条件)で説明しています。

[返却述語のhelper](../tests/u01/helpers98/return_predicates98.svh)は独自のmodel内のlock階層とmap対応を構築し、妥当な成立／不成立状態で生の述語値を表示します。
明示mapと静的／動的実装済みvirtual arrayを使い、通常の偽の結果でnull-handle復旧や物理HDL／bus転送を示せない理由は[返却値のFAQ](faq.ja.md#真偽返却規則とmodelの文脈)で説明しています。

[継承APIのhelper](../tests/u01/helpers99/inherited_api99.svh)はconstructorだけを定義する独自bridge／leaf型を追加し、複数viewから名、生きた同一性、選択した継承APIを比較します。
明記されたcomponent full-name overrideを尊重し、限定setterの差分を保持するもので、直接の親配置、IDの数値、一致した部分行で全入力の適合性を決めない理由は[継承のFAQ](faq.ja.md#継承apiと明記されたoverride)で説明しています。

[transaction-parent helper](../tests/u05/helpers100/transaction_parent100.svh)は独自recorder／stream／database observerと型付きbegin-event callbackを供給します。
正確な親／子endpoint組を両方向で認め、文字列名や数値handleをoracleにせず、順序検査と保持する記録差分は[Q383](faq.ja.md#q383-transactionの親linkをどう観測しますか)で説明しています。
[byte-split helper](../tests/uF/helpers100/split100.svh)はnonzero byte区切りと再利用queueを使い、旧aliasや一般encodingの主張との違いは[Q384](faq.ja.md#q384-byte-split-profileは旧split-aliasも検証しますか)で説明しています。

命名profileは別の依存directoryにある独自[component](../tests/u01/helpers101_component/component101.svh)、[pool](../tests/u01/helpers101_pool/pool101.svh)、[sequence](../tests/u01/helpers101_sequence/sequence101.svh)、[model](../tests/u01/helpers101_model/model101.svh) helperを使います。
genericなsort oracleを作らず、正確なcase、所属の重複、key／parent／名前の変更、fieldの明示bit順序を観測し、lock前と限定rootの差分をcase-foldingの帰属と分ける理由は[Q388](faq.ja.md#q388-新profileでcase-foldingの不具合が証明されますか)で説明しています。

[名前指定callbackのhelper](../tests/uB/helpers102_named/named102.svh)は独自のcallback算術と既存4componentを使います。
完了呼出し間の登録／mode変更で対象ごとのqueueを保持し、検索走査順は仮定せず、参照とcallerの観測は[Q391](faq.ja.md#q391-名前指定callbackのlifecycle-profileは何を検査しますか)で説明しています。
別のliteral型関係control 2件はhelperやconstructorを使わず条件付き前提を保持し、macroを実行しません。
build差分でB.4の継承解釈を成功とせず、直接の義務も作りません。

[static callbackのhelper](../tests/u10/helpers103_static/static103.svh)は独自の無関係なcallback型群、派生型の端、正確なobject／null文脈を使います。
公開selected／null flagとopaqueなcaller iteratorを観測し、privateな位置やqueueを使わない追加後の条件は[Q395](faq.ja.md#q395-終端queueへ追加してもnullを期待する理由は)で説明しています。
実行前に全期待行を固定し、reset後の行の一致で以前の追加後の不一致を成功にはしません。

[明示accessのhelper](../tests/u18/helpers104_access/access104.svh)は実際のmemory queryを使い、共有入力には必要なmapを明示します。
別の[relocation helper](../tests/u18/helpers104_relocation/relocation104.svh)は固定したoffset／address観測とDIAG104 lookup probeを出力し、
診断が期待oracleや直接coverageを与えない理由は[Q400](faq.ja.md#q400-lookup診断でアドレス検索の適合性を示せますか)で説明しています。
非ゼロlocation offsetは既知差分があっても検査を保持します。

[入れ子transport helper](../tests/u12/helpers105_transport/transport105.svh)は通常の解決後に実port、2つのexport、選択impを使い、endpoint localのinput再束縛と見えるobject変更の違いは[Q402](faq.ja.md#q402-delayのreferenceはendpointがcallerのhandleを置換できる意味ですか)で説明しています。
nonblocking 4profileは復帰前に正確なcaller phaseのpropertyを読み、blocking profileは明示待機を使います。逐次2roundで共有／別object、local activation保持、置換側、非選択peerを観測します。endpoint算術と独自phaseは設定であり、helper変更時には依存する全6入力の新しい証拠が必要です。

[保留objection helper](../tests/u10/helpers106_objection/objection106.svh)は記載されたobjection／登録taskへgateを置き、公開件数を観測し、source・祖先・peerを名前で示すsnapshotは[Q405](faq.ja.md#q405-drain中の再raiseから何を追加しましたか)で説明しています。
段階／source／件数の代表的な12profileで、完了した2roundを実行します。印刷function signatureをcomponent taskで置き換えず、負の補正のDIAG106 hook行はoracle／対応を持たず、callback末尾のkillや正確なdelta順序も要求しません。helper変更時には依存する全12入力の証拠が古くなります。

[直接変換helper](../tests/u18/helpers107_map_translation/translation107.svh)はbus転送をせず公開map変換を呼びます。空と独立register登録済みで同じoracleを使い、entry幅の変更は別の直接照会を表し、登録memoryのresizeではありません。値を入れた結果配列、繰り返す照会、独立したローカル配列でobserverの準備を確認します。完全転送幅は規範的なまま、DIAG107の部分戻り値は調査用に残し、残る条件は[直接照会のFAQ](faq.ja.md#q409-mapの直接照会はregisterのaddress照会に何を追加しますか)で説明しています。

[recording無効化helper](../tests/u15/helpers108_recording/recording108.svh)は実際のpull／push転送、型付きtransaction pool callback、任意の独自driver markを接続します。最初の要求前にbase disableを呼び、別々のdriver gateで保留中の観測を配送順から独立させます。peerのevent件数はDIAG108だけで、自動markの抑制が明示transaction操作を無効にしない理由は[効果のFAQ](faq.ja.md#q413-recording無効化profileはflag-queryに何を追加しますか)で説明しています。

[自動property helper](../tests/u15/helpers109_recording/automatic109.svh)は、異なる固定要求propertyと、独自のmemory内database、stream、recorderを用意します。公開component／transaction／global設定で選択した記録条件を有効にし、実際のlibrary呼び出しがproperty dataを供給します。driver／coordinatorはrecordやbegin／endを呼ばず、正確なbackend件数はDIAG109だけに残し、証拠と残る既定条件は[propertyのFAQ](faq.ja.md#q416-property-profileはtransaction-markに何を追加しますか)で説明しています。

eventのdelta profileは[独自の共有helper](../tests/u10/helpers110_event_delta/event_delta110.svh)で既定waiterをblockし、
別module processでNBA更新を予約してから、新しい子を開始待ちにして実際のwaitを呼びます。
timeとrealtime、再利用2 round、独立peerを比較し、helperは#0を挿入しません。
schedulerの観測と診断専用のwaiter順序は[Q420](faq.ja.md#q420-新しい子と予約したnbaを両方使う理由は)で説明しています。

取消しprofileは[独自helper](../tests/u10/helpers111_cancel/event_cancel111.svh)で実callerを3人待機させ、
明示process handleで2人をkill／cancelし、生存者を解放します。組ごとの操作後だけを観測し、
同じeventの再利用2回と待機peerを保ち、不定の勝者順に依存しない理由は[Q422](faq.ja.md#q422-4件の取消しprofileは何を追加しますか)で説明しています。

unpack profileは[独自の型付きstream writerと観測側](../tests/u12/helpers112_unpack/payload_unpack112.svh)を使い、
payloadのdo_packを呼ばず、do_unpackをoverrideしません。通常ケースは入力fieldを確認し、観測ケースは直接setter dispatchを確認してから継承unpackの初回訪問を捕捉します。
限定した解釈と診断専用の正確な回数は[Q426](faq.ja.md#q426-field値が一致してもsetter順序を限定した解釈とする理由は)で説明しています。

RTL結合profileは、u19のhelper directoryにある[独自のregister-file designとinterface](../tests/u19/helpers116_rtl/rf_rtl116.sv)を`:files:`でcompileし、共有の[UVM環境](../tests/u19/helpers116_rtl/rf_env116.svh)をincludeするため、uC、u12、u14、u19のテストが同じdesignを使います。
driverとmonitorはclocking blockだけでdesignに触れ、期待値はhelperのdesignの規則、引用条項、1800-2023のclocking blockのtimingで決まります。各profileは[Q434](faq.ja.md#q434-rtl結合profileは何を検査しますか)で説明しています。

乱数化の性質profileは、[独自のevent log、driver、test base](../tests/uB/helpers118_rand/rand118.svh)を共有します。各profileはmacroによる乱数化を、特定の乱数値ではなく、制約の充足、呼出し順、回数で判定し、[Q438](faq.ja.md#q438-乱数化の性質profileは何を検査しますか)で説明しています。

ユーザーpackageのprofileは、[独自の4 package](../tests/u08/helpers120_pkg/agent_pkg120.sv)（agent、sequence、environment、extension）を別々の`:files:`としてこの順にcompileします。1800-2023の26.3がpackageをimportするscopeより先にそのpackageをcompileすることを求めるためです。u08とu15のテストは、factoryの静的登録、名前による生成、type_id::create、packageの境界を越えるoverrideを確かめ、各profileは[Q442](faq.ja.md#q442-ユーザーpackageのprofileは何を検査しますか)で説明しています。

### 4値の経路

4値の値はXやZのbitを持てます。specのみの8検査系は`:fourstate: yes`を宣言し、規格が結果を定める経路を検査します。通常のVerilator runnerは2値のテストを自動選択します。パスを明示するとこの絞り込みを通らずにビルドを試せますが、2値での診断用ビルドではX/Zの期待値を検証できません。

| 経路 | 条項 | 検査する規定の結果 |
| --- | --- | --- |
| configuration databaseと`uvm_config_int` | C.4.2.2.2、C.4.2.3.1 | 検索は設定したbitを返す |
| 型付きresource | C.2.5.4.1、C.2.5.4.2 | readは書いたbitを返す |
| 型付きイベント | 10.1.2.2.2、10.1.2.2.5 | 待機結果は最初のX/Zの位置を保持し、次のtriggerでイベントの保持値が変わる |
| TLM FIFOとanalysis FIFO | 12.2.4.2.2、12.2.8.3 | getはputしたbitを順に返す |
| `uvm_pool`の存在しないkey | 11.2.2.4 | 4値の要素型では全X（1800-2023のTable 7-1） |
| `uvm_queue`の範囲外getと空のpop | 11.3.2.4、11.3.2.8、11.3.2.9 | warningと全X |
| 直接の記録とfield macroによる記録 | 16.4.6.1、16.4.6.2、B.2.2.1.1 | hookがそのbitを受け取る |
| field macroのcopyとclone | B.2.2.1.1 | bitを保つ |

次の経路は規格が定めていないため、どの検査系もassertしません。

- `uvm_comparer::compare_field`、`compare_field_int`、field macroの比較（16.3.3.1、16.3.3.2）：XとZのbitをcase equalityで比べるかは述べていません。
- `uvm_printer::print_field`と`print_field_int`（16.2.3.8、16.2.3.9）：XとZの桁の書式は述べていません。
- `uvm_packer`のpackとunpack（16.5.4.8〜16.5.4.17）：XとZがpacked arrayで保たれるか、2値のpacked bit accessorでどう変換されるかは述べていません。
- `uvm_resource#(T)::write`（C.2.5.4.2）：XやZのbit以外が保存値と一致する値を同じ値とみなすかは述べていません。
- `uvm_hdl_read`、`uvm_hdl_deposit`、`uvm_hdl_force`（19.6）：`uvm_hdl_data_t`は4値ですが、検査には4値のHDL backendが必要で、スイートのVPI backendは2値のVerilatorで動きます。
- registerのbackdoor access（18.4.4.11、18.4.4.12、19.5）：XやZを`uvm_reg_data_t`へ渡す操作は規定されず、`uvm_reg_data_logic_t`（17.2.1.2）の使い道も規定されていません。
- `set_local`とlogic fieldの自動configuration（5.3.12、13.1.5.1）：結果のfield値は書込みaccess以上に述べられていません。
- TLM generic payloadのdataとbyte enable（12.3.4.2）は2値のbyte配列で、4値の経路はありません。

### メタデータ

ヘッダーは実行スクリプトにビルドと判定の条件を伝えるもので、条項の引用と要求への対応付けの関係は[Q76](faq.ja.md#q76-条項を引用すればその要求を検査したことになりますか)で説明しています。

`:spec_check: ai`は期待値を誰が照合したかを記録し、`:oracle: spec verilator@5.054`は固定リリースでの再現も記録するもので、両項目が別の確認を表す理由は[期待値の用語集](glossary.ja.md#規格と期待値)で説明しています。

kirimasim-testsとsv-testsの形式を引き継ぎ、UVMの設定と共通のビルド・判定設定を以下に説明します。

`:uvm:`の`2020.3.2`は実装のリリース、`:lrm:`の`1800.2-2020`は照合先の規格を表し、2つの版の付け方の違いは[ライブラリと規格の出典](provenance.ja.md#ライブラリと規格)で説明しています。

| フィールド | 意味 |
| --- | --- |
| `:lrm:` | `1800.2-2020 <clauses>`。言語の規則にも依存するテストは、その後に`1800-2023 <clauses>`を足す。1800.2の最初の条項がディレクトリを決める |
| `:tags:` | 章のディレクトリ`uNN`と`uvm`（sv-testsがUVMのテストに付けるタグ） |
| `:uvm:` | テストが前提にするライブラリのリリース。固定したものと同じでなければならない |
| `:uvm_dpi:` | `yes`はDPIを有効にするマクロ指定。実装の供給・リンクは別途必要。[コンパイル](#コンパイル)を参照 |
| `:uvm_defines:` | ライブラリに渡すマクロ（例：`UVM_ENABLE_DEPRECATED_API`） |
| `:uvm_cmdline_backend:` | `vpi`は実process引数を使う別command-line runnerを選択 |
| `:uvm_cmdline_oracle:` | `verilator@5.054`は再現済みcommand-line検査系を既定checkへ選択 |
| `:uvm_hdl_backend:` | `vpi`は別のHDL runnerを明示選択する。他のrunnerはlinkしない |
| `:dpi_c:` | `@../../tools/uvm_hdl_vpi.cpp`で独自backendを宣言し指紋へ含める |
| `:args:` | `+UVM_TESTNAME=…`などの実行時引数 |
| `:files:` | テスト基準の相対パスで、`.sv`／`.v`は指定順に先にコンパイルし、その他のファイルはincludeの探索先を追加するがヘッダーは明示的な読込が必要で、変更時は[入力の更新手順](requirements.ja.md#テストや対応付けの更新)を使う。 |
| `:incdirs:` | テスト基準の相対パスで追加するincludeの探索先で、その内容は[入力指紋](results.ja.md#記録の合算)に影響する。 |
| `:defines:` | `NAME`または`NAME=VALUE`でソースより前に渡すコンパイル時マクロで、追加のUVMマクロは[ライブラリのコンパイル](#コンパイル)で説明する。 |
| `:top_module:` | 起点となるSystemVerilogのmoduleを指定し、省略時はシミュレータが選ぶもので、`+UVM_TESTNAME`が選ぶUVMクラスとの違いは[具体例](reading-guide.ja.md#1件のテストをファイルで辿る)で示す。 |
| `:expected_exit:` | simulationテストでは必須。シミュレーションの終了コード、またはsignalによる終了を除く正のエラー終了を要求する`nonzero`で、別途行う出力の検査は[観測の規則](#何を観測するか)で説明する。 |
| `:expected_stderr_regex:` | 診断を照合する正規表現で、意図した拒否に正しい診断も必要な理由は[compiler検査の用語](glossary.ja.md#宣言の既定値とcompiler検査)で説明する。 |

`:expected_stdout:`の`@`で始まる値はテストのソースからの相対パスで期待値ファイルを指定し、そのファイルに記録する出力行は[Q7](faq.ja.md#q7-なぜuvmの全メッセージを比較せずut行だけを比べるのですか)で説明しています。

`--seeds`などはPython runnerの設定、`:args:`は`+UVM_TESTNAME=t`などをsimulation processへ渡す指定で、その使い分けは[初回実行のガイド](reading-guide.ja.md#最初の実行の前に)で確認できます。

`:oracle:`・`:spec_check:`・`:fourstate:`・`:nondeterministic:`・`:should_fail_because:`・
`:expected_stderr_regex:`・`:expected_exit:`・`:files:`・`:defines:`・`:incdirs:`・`:top_module:`の意味は
kirimasim-testsと同じです。共通実装の取得元は[ソースの出典](provenance.ja.md)を参照してください。

これらの指定と、選択するUVMクラス、期待値ファイルの関係は、[スモークテストをファイルで辿る例](reading-guide.ja.md#1件のテストをファイルで辿る)で確認できます。

`:fourstate: no`は検査系がX/Zの値を必要としないという宣言で、得られる2値の証拠の限界は[Q14](faq.ja.md#q14-seedを2つ変えれば決定性や4値の動作も証明できますか)で説明しています。

`:nondeterministic: no`は再現可能な観測を期待する検査系という宣言で、2つのseedの一致が全実行についての証明にはならない理由は[seedの限界](faq.ja.md#q14-seedを2つ変えれば決定性や4値の動作も証明できますか)で確認できます。

ヘッダーの`:uvm:`はテスト側のライブラリ版の指定であり、同梱モードでは供給されたライブラリを使うため、結果が前提にする実際のライブラリ条件の読み方は[Q11](faq.ja.md#q11-ghostの結果は何を確認しなぜ仮名なのですか)で確認できます。

不正な設計を検査するケースは`:type: elaboration`と`:should_fail_because:`を使い、`:expected_stderr_regex:`でfixture、class／methodまたはconst参照の診断を識別します。
期待するruntime出力や終了は持たせません。compile拒否と一致errorの両方が必要で、受理されたdesignはbinaryを実行せず不一致にします。
要求したseedはsimulation用であり、受理／拒否いずれの不正designも実行時seedを実行しません。台帳schema-2の診断形式は、この宣言oracleを測定と別に記録します。

ここでの`elaboration`はUVMのphaseを実行しないcompiler拒否テストの分類であり、拒否だけでなく意図した診断も必要な理由は[Q199](faq.ja.md#q199-compile拒否を一致に数える理由は)で説明しています。

診断のregex（正規表現）は期待するコンパイルエラーを選ぶ照合パターンであり、別の理由による拒否でそのoracleを満たせない理由は[compiler検査の用語](glossary.ja.md#宣言の既定値とcompiler検査)で説明しています。

既定sequencerなしの所有API検査系は、元のUVM_FATAL severityをcatchした後、検査系自身のfatalで意図的に終了します。
`:expected_exit: nonzero`と`:expected_stderr_regex:`は検査系固有のsentinelを要求し、library診断やlibrary fatalの終了コードを固定しません。
signalは引き続き失敗とし、nonzero終了だけでは必要な観測を満たしません。

`:files:`やinclude directoryで指定するhelperは同じdirectoryの他のfileも入力の指紋へ含める場合があるため、directoryを変更した際は影響する各テストで[対応付けの更新手順](requirements.ja.md#テストや対応付けの更新)を確認してください。

### 何を観測するか

観測行で共通なのは`UT: `という接頭辞で、その後のラベルや値は各検査系が定めており、ソースと期待値の辿り方は[具体例](reading-guide.ja.md#1件のテストをファイルで辿る)で確認できます。

`DIAG`で始まる行は`UT: `の比較に含めない調査用の出力で、その値をoracleにしない理由は[補償hookの例](faq.ja.md#q406-新しい件数が保留dropより少ない場合は何をassertしますか)で説明しています。

意図的に発生させたUVMエラー自体が必要な観測の場合もあり、エラーメッセージだけでテストの判定が決まらない理由は[Q7](faq.ja.md#q7-なぜuvmの全メッセージを比較せずut行だけを比べるのですか)で説明しています。

1800.2が定めるのは、レポートを組み立てるメソッドの役割までで、出来上がる文字列ではありません。
`compose_report_message`（6.5.1.2.15）は重大度・コンポーネント名・ID・メッセージから文字列を作りますが、
`UVM_INFO file(line) @ time: name [id] msg`という並びはライブラリが決めています。
ファイル名、行番号、時刻の書式も、ライブラリとシミュレータで変わります。そこで次のようにします。

- **既定のレポート行は比べない。**
- **simulationテストは、観測した値を`UT: `で始まる行に`$display`で出す。** 出すのは規格が定める値だけです
  （フェーズの順序、件数、読み戻した値、比較の結果など）。期待出力と比べるのはこの行だけです。
  レポートの仕組みが壊れていても、他の章のテストが巻き込まれずに済みます。
- **レポートの件数は値で読む。** report serverの`get_severity_count`・`get_id_count`で読み、
  `UT: `の行に出します。
- **6章（レポート）のテスト**は、独自のreport serverやreport catcherを使い、規格が定める入力
  （重大度、ID、冗長度、動作）と結果の対応を`UT: `の行で確かめます。
- 規格が定めないものに依存しません。乱数の値、同時に始まるプロセスの順序、
  規格が定める以外の自動生成名などです。

sequencer relevance上限fixtureは独自zero-time callbackを数え、選択上限または最初の超過で未指定のerror通知を許容します。
通知または上限付きfallback後にcallbackをblockし、復旧を仮定せずownerを完了させます。正時刻からの初回burstは時刻0の比較対象と独立です。
private counter／reset規則は主張しません。

transaction-event fixtureは実pull portを動かし、規格typed callbackで指定item-pool eventを観測します。初回要求前に無効化し、
明示component markと独自address／data gateで後続完了をモデル化します。選択した通知／timestampを扱い、初期pool所属、DB配置、物理DUT動作は認定しません。

builtin-sequence宣言fixtureは実際の省略／明示constructor呼出し、正確なstatic base／target receiver、protected slot用の独自合法派生accessorを使います。
最小不正probeはvirtual直接生成とprotected外部accessをruntimeなしで評価します。実行中factory-child probeは実行childを宣言slotと選択対象へ照合し、
独自bodyによってbuiltin access／walk algorithmを認定しません。既存full-algorithm controlは別の引用と実行同一性を保持します。

## 期待出力の決め方

期待値の誤りが疑われるときは条項に基づく修正が必要で、シミュレータやライブラリの差分との切り分け方は[Q18](faq.ja.md#q18-期待値の誤りはどう報告修正しますか)で説明しています。

1. 引用した条項から期待出力を決めます（`:oracle: spec`）。
2. ライブラリのソース（Apache-2.0）は規格の理解のために読めますが、期待値は規格から決めます。
   ライブラリ自身の`DEVIATIONS.md`と[既知差分](known-differences.ja.md)で、
   ライブラリの制約と固定版で再現したoracleを区別します。
   不足する必須動作を直接検査するテストは、specのみの期待値を保持します。
3. 固定版での再現：
   - Verilator 5.054は、`UVM_NO_DPI`でライブラリをビルドして実行できます。x・zに依存せず、
     seed 1と73の両方で再現したテストには、kirimasim-testsと同じく`verilator@5.054`を付けます。
   - Icarus Verilog 13.0は固定版UVMをコンパイルできません。Icarus Verilog系の測定は比較のためのもので、期待値の再現には使いません。 [Icarus Verilog](#icarus-verilog)
4. シミュレータと期待出力が食い違っても、出力を写して解決しません。判断するのは条項です。

### テストから結果までの流れ

引用した条項から決める期待値と、実行から得る観測結果を、判定の段階で照合します。

![引用条項から決めた期待値と実行の観測を、ランナーが照合して結果へ記録する流れ。](images/test-to-result.ja.svg)

ビルド・実行の失敗も結果として記録します。ライブラリの識別情報も実行条件の一部で、
Ghostの同梱モードでは供給されたUVMを使います。ステータスとコマンドの終了コードは
[FAQ](faq.ja.md#結果の読み方)を参照してください。

## UVMライブラリ

シミュレータとUVMライブラリは別々の前提なので、実行ファイルやpackageが見つからない場合は[最初の実行の前に](reading-guide.ja.md#最初の実行の前に)を確認してください。

### 取得

lockファイルは実行に使うライブラリの版と内容を固定するもので、取得した本体をスイートのソースと分ける理由は[ライブラリの出典](provenance.ja.md#ライブラリと規格)で確認できます。

`python3 tools/fetch_uvm.py`は、`third_party/uvm.lock`が名指すリリースUVM 2020.3.2を、
Accelleraがアーカイブだけで公開している[accellera.org](https://www.accellera.org/downloads/standards/uvm)から取得して
`third_party/uvm/2020.3.2/`に置き、展開したファイルの指紋（339ファイルそれぞれのパスとSHA-256）を確かめます。
取得先が圧縮し直すことがあるので、アーカイブ自体の指紋は使いません。
`--check`は、置いてあるコピーだけを確かめます。ライブラリはコミットしません。
CIでは[`fetch-uvm-release`](../.github/actions/fetch-uvm-release/action.yml)が一度だけ取得し、その指紋をキーにActionsのキャッシュに保ちます。
[`third_party/uvm-2020.3.1.lock`](../third_party/uvm-2020.3.1.lock)は、2026年12月13日までの固定版
（[accellera-official/uvm-core](https://github.com/accellera-official/uvm-core)のタグ`2020.3.1`、コミット`78c06547a2a0`、326ファイル）を名指します。
`--lock`でその版を取得し、[`tools/run_with_uvm.py`](../tools/run_with_uvm.py)でkirimasim、Icarus Verilog、通常のVerilatorの各runnerを使って比較できます。
[12月27日のKirima UVMとの比較](history.ja.md#2026-12-27-kirima-uvmの二つのモードでの全件実行)では、ライブラリのビルドごとに別のlockファイルを使いました。[夜間実行](results.ja.md#夜間実行)で使うのはAccelleraの固定版だけです。

### コンパイル

DPIはSystemVerilogから外部コードを呼ぶ仕組みで、DPIを有効にしたテストに必要な実装のリンクは[Q12](faq.ja.md#q12-uvm_dpi-yesだけでdpiを使うビルドが完成しますか)で説明しています。

- 固定版の実行は`src`をinclude先に追加し、テストより先に`src/uvm_pkg.sv`をコンパイルします。
  Verilatorは`-I`、kirimasim・Ghostは`+incdir+`を使います。Ghostの同梱モードは別途パッケージを供給します。
- テストが`:uvm_dpi: yes`としない限り`UVM_NO_DPI`を定義します。ライブラリのHDLバックドア用のDPIは、
  商用シミュレータ3種向けの実装しか持たないためです。DPIなしのライブラリは、`+UVM_TESTNAME`を自分で読み、
  名前の照合を正規表現ではなくglobで行い、コンポーネント名を検査しません。
  `UVM_NO_DPI`のサポートを削除するかもしれない、という警告も出します。
  正規表現や組み込みのHDLバックドアに依存するテストは`:uvm_dpi: yes`とし、DPIを読み込める対応環境が必要です
  （`UVM_HDL_NO_DPI`ならバックドアだけを外せます）。
- ユーザー定義の`uvm_reg_backdoor`による記憶域handlerはHDL DPIなしで使えます。
  商用シミュレータの実行・結果はプロジェクトの方針で除外し、組み込みHDL path／DPIの検査は未完です。
- 現在の2768件は`UVM_NO_DPI`を使い、61件が`:uvm_dpi: yes`を指定します。HDL backendが38件、command-line bridgeが23件です。
  `:uvm_dpi: yes`はこのマクロを外す指定で、
  C/C++のDPI実装を自動でビルド・リンクする指定ではありません。
  現在のVerilatorランナーはDPIのC/C++ソースを追加しません。
- `:uvm_defines:`で`UVM_ENABLE_DEPRECATED_API`を指定できますが、現在は付録Hのテストも、
  このマクロを要求するテストもありません。

ここで通常runnerとは`tools/run_verilator.py`を指し、[HDL runner](#verilatorのvpi-hdl部分集合)と[command-line runner](#verilatorのcommand-line部分集合)は、選択した検査系に必要な実装を明示的にlinkします。

### VerilatorのVPI HDL部分集合

このbackendはUVMのDPI呼出しをシミュレータの公開VPI interfaceへ接続するもので、2つのinterfaceと測定範囲の関係は[HDLの実行条件](glossary.ja.md#hdlの実行条件)で説明しています。

別の[HDL runner](../tools/run_verilator_hdl.py)は独自[backend](../tools/uvm_hdl_vpi.cpp)をlinkし、実HDL storageを使います。
Verilatorは5.054固定で、38検査系は`:uvm_dpi: yes`、`:uvm_hdl_backend: vpi`、宣言した`:dpi_c:`を設定します。
`UVM_REGEX_NO_DPI`と`UVM_CMDLINE_NO_DPI`で無関係なimportを無効にし、runnerはどちらのdefines fieldでもHDL無効化macroと既定1024-bit UVM DPI ABIの変更を拒否します。

ABIはSystemVerilogとCが値を受け渡す形式で、その容器は1024 bitに固定され、このbackendが現在accessするpacked objectは64 bitまでなので、宣言上の幅と実access能力の区別は[Q182](faq.ja.md#q182-hdl幅parameterの検査はforcerelease対応も示しますか)で確認できます。

```sh
python3 tools/run_verilator_hdl.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-hdl.json
```

check／read／depositは64 bit以下の対応packed handleへ到達します。memory 3検査系は実16-bit array wordと8／16-bit分割bankを扱い、neighbor cellで分離を確認します。
固定libraryのbackdoor_readがprotectedであるため、継承taskの2検査系は独自公開wrapperを使います。
別の合法宣言probeで公開readのaccess差分を保持し、wrapperの成功でその契約をpassにはしません。

force／releaseは公開forceable packed信号を必要とします。backendは文書化された公開capability markerを確認し、実handleへ標準VPI flagを使います。
公開markerそのものへの書込みやpath／valueの模擬は行いません。[公開extensionの文書](https://verilator.org/guide/latest/extensions.html)は統合interfaceの参照先で、当初の20件の測定にはVerilator 5.052を使い、拡充後のHDL 38件を5.054で再測定しました。
8／40-bit reg／wireの8入力は、反対値への更新中のforce保持、通常release、即時release/read、後続更新を扱い、別の1入力は存在しない／未instrument pathと有効controlを区別します。
regは次の手続き代入までforce値を保持し、駆動wireは即時に解決値を返す違いを[HDLのFAQ](faq.ja.md#hdlのforceとreleaseの条件)で説明しています。

可視性と評価の制約は[公開VPI文書](https://verilator.org/guide/latest/connecting.html#verification-procedural-interface-vpi)を参照してください。
deposit／forceの観測は再評価後、release/readの戻り値は呼出し直後に確認します。
一般array／select／型、時間単位変換／丸めや重なり／失敗を含む広いforce_time条件、4値、細かな権限、vendor overlayは未完で、simulatorの実装sourceは読みません。

通常runnerはbackendをlinkせず、全38件が`:oracle: spec`を保持します。別の`verilator_hdl`同一性、`runner_sha256`、backend設定で同じ期待値を使います。
37件は両seed一致、E.7 warning／転送なしの1件はseed 1差分で、厳格なHDL runnerは不一致で失敗終了します。
以前の28記録を保持し、未変更backendでregisterの物理6入力を新たに測定します。公開backdoor_read直接呼出し、peek、pokeは16／40-bit whole変数と合法な2変数split表現を扱います。
標準concat viewのget_slices欠落とは分離し、[register pathのFAQ](faq.ja.md#register-hdl-pathと観測の前提)でsymbolic controlと実HDLの違いを説明しています。
通常38件のDPI link失敗とは別の重複条件です。

現在のIEEE本文にないalgorithmの詳細には、明示的に限定したAI解釈を記録する場合があります。
memory-walkの公式の歴史的資料とレビュー上の限定は[Q134](faq.ja.md#q134-memory-walk-algorithmをどう解釈していますか)にあり、algorithm実装の複製や測定出力をoracleにしません。

### Verilatorのcommand-line部分集合

この条件は追加でリンクするbridgeを通じて実際のプロセス引数を観測し、通常runnerの結果で代用できない理由は[command-lineのFAQ](faq.ja.md#実command-lineと別実行条件)で説明しています。

[別runner](../tools/run_verilator_cmdline.py)は、標準VPIを通す独自の[引数bridge](../tools/cmdline_backend/uvm_cmdline_vpi.cpp)を使います。
[regex wrapper](../tools/cmdline_backend/uvm_cmdline_regex.cpp)は固定したApache-2.0 UVM regex実装をcompileし、
[移植用header](../tools/cmdline_backend/malloc.h)はmalloc headerのないhostへ標準の割当宣言を提供します。
bridgeへUVM parserを複製せず、simulator実装sourceも使いません。合成した一覧ではなく、実process引数です。

検査系は`:uvm_dpi: yes`、`:uvm_cmdline_backend: vpi`、`:uvm_defines: UVM_HDL_NO_DPI`を指定し、
bridgeを`:dpi_c:`、wrapper／headerを`:files:`へ宣言します。directory内容とlibrary lockをfingerprintへ含めます。
backend検証はcommand-line／regex DPI無効化、宣言欠落、別backend、4-state検査系を拒否します。HDL accessは無効で、
任意のregex、不正option、4-stateの完全性は主張しません。

```sh
python3 tools/run_verilator_cmdline.py --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator-cmdline.json
python3 tools/run_verilator_cmdline.py --all --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator-cmdline-all.json
```

既定では`:uvm_cmdline_oracle: verilator@5.054`で再現済み20検査系を選びます。`--all`はspecのみのquit警告検査と正規表現の2検査を加え、
差分をpassではない`known`で記録します。再現済み選択検査の回帰は`fail`で、終了codeも非zeroです。
modelを1回buildし、両seedを新規processで実行します。別の`verilator_cmdline`結果同一性でrunnerを独立にhashし、generic期待出力を共有します。
重複する通常23記録はDPIのlinkに失敗するため、両条件を分けます。Regressionは既定のcommand-line 20件を実行し、既知差分の3件は実行しません。

### Verilatorのregex DPI変種

[regex-DPI runner](../tools/run_verilator_regex.py)は、[変種の一覧](../coverage/regex_dpi_variants.txt)にある通常の2値検査系をUVM_NO_DPIなしでbuildし直します。
UVM_HDL_NO_DPIを定義し、固定版のregex wrapperと独自のcommand-line VPI bridgeをlinkするため、名前の照合はlibraryの正規表現DPIを使い、+UVM_TESTNAMEなどの引数はcommand-line DPIで届きます。
検査系のファイルと期待出力は変えず、一覧で`verilator@5.054`で終わる行はこの条件で一致した検査です。4値、不正design、DPIを選ぶ検査系は拒否します。

```sh
python3 tools/run_verilator_regex.py --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator-regex.json
```

別の`verilator_regex`結果同一性はrunnerを独立にhashするため、変更しても通常の記録は無効になりません。一覧の29検査系はすべて両seedで一致し、Regressionはcommand-line jobの後に専用のjobで実行するため、同時に使うhostedのjob枠は増えません。

## スイートの実行

通常・HDL・command-lineのrunnerはlinkする実装が異なるため、検査系に合う環境は[runnerの選択ガイド](reading-guide.ja.md#実行条件を選ぶ)で確認してください。

`/path/to/kirimasim`などのパスは手元の実行ファイルの場所へ置き換える例で、コマンドを使う前の準備は[必要な環境](faq.ja.md#q2-必要な環境とuvmの取得元は何ですか)で確認できます。

Verilatorの終了コードはタグ付きの不一致を集計するため、specのみのケースを含めるときに個々のstatusも必要な理由は[Q6. KNOWNがあるのにVerilatorコマンドが成功するのはなぜですか](faq.ja.md#q6-knownがあるのにverilatorコマンドが成功するのはなぜですか)を参照してください。

`--all`は選んだrunner内の検査対象を広げる指定で、[HDL backend](#verilatorのvpi-hdl部分集合)や[command-line bridge](#verilatorのcommand-line部分集合)をlinkするものではなく、それぞれ別のrunnerを使います。

UVM取得後は、インストールしたシミュレータのコマンドを選び、最初は以下の全件実行より小さい[1件の実行例](faq.ja.md#q3-まず1件だけ動かすにはどうしますか)から確認できます。

```sh
python3 tools/fetch_uvm.py
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8 --json out/kirimasim.json
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 2 --json out/verilator.json
```

`run_kirimasim.py`はDPIのbackendを渡さないので、`:uvm_dpi: yes`のテストを実行せず、unsupportedと報告します。このrunnerはVerilatorのrunnerと同じく`--timescale=1ns/1ps`を渡し、`:expected_exit:`が別の値を示さない限り終了code 0を求めます。

`--json` の結果には、実行ファイル、固定版UVMのリビジョンと内容、レポートの宣言とfrontend設定の指紋を記録します。実行前後にこれらを照合し、変更があれば終了コード2を返して、結果JSONの書き込みを見送ります。

`--timeout SECONDS` は、コンパイルからシミュレーション終了までの1テストあたりの実時間の上限です。kirimasimのrunnerの既定値は300秒です。[夜間実行](results.ja.md#夜間実行)に合わせる場合は `--timeout 900` を指定し、`--seed` を省略します。結果の設定欄には上限を `timeout_seconds` として記録します。

`--seed N` はkirimasimにシードを渡し、結果の設定欄にも記録します。省略時はシミュレータの既定値で実行します。

シミュレーションでは、標準出力の後に標準エラーを連結した文字列を `:expected_stderr_regex:` で照合します。ファクトリの一覧出力を検査するテストは、どちらに出たレポートも照合の対象にします。

ランナーにはPython 3.10以降が必要です。結果のJSONはkirimasim-testsと同じ形
（`tools/suite_results.py`）なので、履歴やレポートのツールでそのまま読めます。
`run_verilator.py`はテストごとにUVMパッケージ全体をビルドします。
`-j`は並行するテスト数、`--build-jobs`は各テストのC++ビルド並列数です
（既定の0はすべてのハードウェアスレッド）。各モデルのC++ビルドは数GiBのメモリを使うため、
共有hostで空きメモリが少ないときは`--build-jobs 1`と小さい`-j`を使ってください。ccacheは使いません。Verilatorは大きなモデルを
事前コンパイル済みヘッダーでビルドし、そこにビルド先の絶対パスが入るので、ccacheが別の場所で作った
ヘッダーを返すとビルドが壊れるためです。

runtimeでは`--seeds 1 73`で各モデルを一度だけビルドし、seedごとに新しいプロセスで実行します。
要求した全runtime seedで一致した場合だけ成功です。従来の`--seed N`も使えます。
結果JSONのconfigurationには、指定に応じて`seed`か`seeds`を記録します。

Verilatorの既定の対象はoracle付き・2値の2347件（runtime 2252・期待compiler拒否95）です。`--all`を付けると2値でspecのみの474件も含めます。
oracleのないテストの不一致は`known`で、コマンドを失敗させません。oracle付きの不一致は失敗です。
テストのパスを明示した場合は、そのテストだけが対象です。スモークテスト1件の実行例です。

```sh
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-smoke.json tests/u09/test_common_phases_run_in_order.sv
```

seedの一覧は複数の値を受け取るため、[1件を実行する例](faq.ja.md#q3-まず1件だけ動かすにはどうしますか)のように`--seeds 1 73`とソースのパスの間へ`--build-jobs`などのoptionを置いてください。

### 時間単位とreportの宣言

Verilatorの4つのrunnerは、すべてのモデルを`--timescale 1ns/1ps`でbuildします。このオプションは時間単位と精度が決まっていない設計要素に既定値を与えます。IEEE 1800-2023の3.14.2.3では、モジュールごとに異なる単位・精度を指定できます。同じ設計内で単位・精度が指定された要素と、指定されていない要素が混在するとエラーになります。

[`coverage/uvm_reports.json`](../coverage/uvm_reports.json)は、既定のreport serverが出力してよいseverityをテストごとに宣言します。既定では `UVM_ERROR` と `UVM_FATAL` のどちらも許しません。宣言はそのseverityの出力を許すだけで、出力を必須としたり、report IDや件数を照合したりはしません。`python3 tools/uvm_reports.py summary` で集計できます。12月27日の更新後は41件に宣言があり、errorのみ33件、fatalのみ4件、両方4件です。

通常は[期待どおりのreport 7件](history.ja.md#2026-12-27-期待どおりのreport-7件の宣言)のように、reportを求める条項を `basis` に挙げます。[割り当てのテスト5件](history.ja.md#2026-12-27-割り当てポリシーのテスト2件の宣言)では、引用した条項が求めているのは戻り値の `null` です。このときライブラリが併せて出す `UVM_ERROR [RegModel] Unable to randomize policy` は、条項に出力の規定がありませんが、スイートでは許しています。`python3 tools/uvm_reports.py check` は各条項がテストの `:lrm:` にあることを検査します。条項が何を求めているかは別途レビューします。

Verilatorの4つのrunner、kirimasim、Icarus Verilog、Lyra、Xezimのrunnerは、標準出力の行頭にある `UVM_ERROR ` と `UVM_FATAL ` を検出し、`UVM_ERROR :` などの集計行を除外します。catcherや独自のreport serverが出力を抑止した行は検出できません。検出したseverityが未宣言なら検査は失敗し、各runnerの規則に従って分類します。結果JSONの `configuration` には宣言ファイルのSHA-256を記録します。Ghostはテストに指定された出力・終了・診断の条件で判定します。想定したエラーが終了コードに影響する場合、固定版のプロファイルで[テストごとに報告IDと件数を照合](#固定版でテストごとに実行条件を選ぶ)できます。

runtimeの不一致は、選択したテストのヘッダーにある`:expected_stdout:`のパスを辿り、[結果の読み方](reading-guide.ja.md#結果を読む)に沿って`UT: `行を比較すると調べられます。

JSONは`tests`内の各ケースに`status`、記録がある場合は`reason`、入力の指紋を保存し、コマンドの終了コードと併せた読み方は[結果のガイド](reading-guide.ja.md#結果を読む)で確認できます。

保存したテストIDと判定は専用のJSONツールなしでも表示でき、コマンド終了後に使う[Pythonの例](reading-guide.ja.md#結果jsonを開く)を用意しています。

各実行は一時的なビルドディレクトリを使います。`out/`はGitの対象外で、CheckはそのJSONを公開しません。
結果の分類・終了コード・指紋の読み方は[FAQ](faq.ja.md)を参照してください。

### Icarus Verilog

Icarus Verilog系のrunnerは比較のための測定に使います。期待値の再現（oracleのタグ）には使いません。利用者が用意した外部の実行ファイルを指定し、このリポジトリはソースもバイナリも同梱しません。

```sh
python3 tools/run_iverilog.py --variant iverilog-uvm \
  --iverilog /path/to/iverilog-uvm/bin/iverilog --seed 1 -j 4 --json out/iverilog-uvm-seed-1.json
python3 tools/run_iverilog.py --variant icarus \
  --iverilog /path/to/icarus/bin/iverilog -j 4 --json out/icarus.json
```

`run_iverilog.py`は、公式のIcarus Verilog（`--variant icarus`）と、UVM対応のフォークiverilog-uvm（`--variant iverilog-uvm`）を別の名前で記録します。`iverilog -h`に`--uvm-home`があるのはフォークだけなので、指定した名前と実行ファイルが合わなければ実行しません。`vvp`は`iverilog`と同じディレクトリのものを使います。

どちらの版も、固定版UVMの`uvm_pkg.sv`をテストより先に`-DUVM_NO_DPI`でコンパイルし、`vvp -n`で実行します。フォークの`-uvm`、`--uvm-home`、`--uvm-no-dpi`は使わず、同梱のUVMも読みません。iverilogには既定の時間単位を与えるoptionがないため、`` `timescale 1ns/1ps``だけを書いたファイルを最初に渡します。言語の世代は既定で`-g2012`で、`--generation`で変えられます。`-u`を渡さないので、すべてのファイルが1つのコンパイル単位になります。

`--seed N`は、フォークの文書が示す`+ntb_random_seed=N`を`vvp`に渡します。公式版にはシードを指定するoptionの記載がないため、`--variant icarus`では`--seed`を受け付けず、既定のシードで1回だけ実行します。この結果を2シードの結果とは呼びません。

コンパイルの最初の診断が`sorry:`ならunsupportedとします。Icarus Verilogは実装していない構文をこの形で報告します。それ以外のコンパイルエラーはfailです。コンパイル拒否を期待するテストは、`:expected_stderr_regex:`が指す位置のエラーで拒否した場合だけ通過します。ライブラリなど別の場所のエラーは数えません。

`:uvm_dpi: yes`のテストは実行せずunsupportedと報告し、比較には汎用の`:expected_stdout:`だけを使います。`--timeout`はコンパイルと実行を合わせた1テストの上限で、既定は300秒です。`--json`の結果には、`iverilog`、`vvp`、`lib/ivl`の全ファイルから求めたSHA-256、版の名前、言語の世代、時間単位、指定したシード、固定版UVMのlock、reportの宣言を記録します。実行前後でこれらが変わった場合は、終了コード2を返して結果を書きません。

runnerはメモリを制限しません。12月5日のiverilog-uvmの測定では、3件のテストで `vvp` がメモリを使い続けたため、プロセスごとのアドレス空間の上限（`ulimit -v`）の下でrunnerを実行しました。 [測定の記録](results.ja.md#icarus-verilogとlyraの比較測定)

手動のworkflowである[Compare](../.github/workflows/compare.yml)は、このrunnerをGitHub Actionsで実行します。フォークをcommit `ab8fcba08ac9` で、フォークのREADMEにあるpackageと手順（`./configure --enable-libveriuser`）でビルドします。続いて代表31件（`tools/kirimasim_stages.py short --upto 6`）を、`ulimit -v 4194304` の下で `--seed 1` と `--seed 73` で実行し、代表ごとに両シードの状態を出力します。31件すべてが両シードで一致しなければjobは失敗します。シミュレータのビルドしたfileは残さず、記録も変えません。CheckとRegressionには含まれません。全件の実行はCIにありません。

### Lyra

Lyraのrunnerも比較のための測定に使います。期待値の再現（oracleのタグ）には使いません。利用者がソースからビルドした実行ファイルを指定し、このリポジトリはソースもバイナリも同梱しません。

実行ファイルのビルド元が分かる場合だけ、ビルド時に記録したコミット ID（7〜40桁の小文字の16進数）を `LYRA_REVISION` に設定してください。ランナーは申告された ID を検証しません。変数が未設定または空なら、次の例では `--revision` を省略します。

```sh
python3 tools/run_lyra.py --lyra /path/to/lyra/bazel-bin/lyra --cxx clang++ \
  ${LYRA_REVISION:+--revision="$LYRA_REVISION"} -j 4 --json out/lyra.json
```

`run_lyra.py`は、テストごとの一時ディレクトリで`lyra build`を実行し、固定版UVMの`uvm_pkg.sv`をテストより先に`-DUVM_NO_DPI`で渡して、できたプログラムを実行します。`lyra.toml`を置かず、コマンドラインに並べたファイルだけをコンパイルするので、Lyraが同梱するUVMの移植版は読みません。段階0のテストのビルドが開いたSystemVerilogのファイルは、固定版UVMの165件とテスト1件だけでした。既定の時間単位は`--timescale 1ns/1ps`で渡します。キャッシュはテストごとの一時ディレクトリに置き、以前の実行のプログラムを再利用しません。`coverage/slang_frontend.json`が`single-unit`とするテストにだけ`--single-unit`を渡します。

`--cxx`は、Lyraがプログラムのコンパイルとリンクに使うホストのC++コンパイラです。runnerはリンクを辿らず、与えられた名前のまま起動します。`clang++`が`clang`へのリンクである環境では、リンク先の名前で起動するとC++ライブラリがリンクされず、すべてのビルドが失敗します。

Lyraは実行時の乱数シードを指定するoptionを文書化していないため、runnerに`--seed`はなく、既定のシードで1回だけ実行します。この結果を2シードの結果とは呼びません。

ビルドの最初のエラーが`… is not yet supported`ならunsupportedとします。Lyraは未対応の構文をこの形で報告します。それ以外のビルドエラーはfailです。コンパイル拒否を期待するテストは、`:expected_stderr_regex:`が指す位置のエラーで拒否した場合だけ通過します。`internal error:`を含む行で終わったビルドと、終了コード2のビルドは、コンパイラ自身の失敗としてfailにします。`:uvm_dpi: yes`のテストは実行せずunsupportedと報告し、比較には汎用の`:expected_stdout:`だけを使います。

runnerのコマンド、メッセージ、終了コードは、2026-12-05にコミット`3bdf49ae`のビルドで確かめました。

- この版に`--version`はありません。記録は実行ファイルのSHA-256の先頭12桁でLyraを名乗り、`--revision`で渡したコミットを、ビルドした人の申告として併せて記録します。runnerはこのコミットを検証できません。
- 設計の拒否、未対応の構文、コマンドラインの誤りは、どれも終了コード1でした。コンパイラ自身の失敗は起きず、終了コード2は観測していません。12月5日の全件の測定でも同じでした。
- 診断は標準エラーに`file:line:column: error: …`の形で出ます。ファイル名は実行ディレクトリからの相対パスなので、runnerは理由の文字列からチェックアウトまでのパスを取り除きます。
- LyraのREADMEにある `bazel build //:lyra` は、Bazelの既定のコンパイルモード `fastbuild` でビルドします。この実行ファイルでは、段階0のテストのビルドは1コアで約6.5分、メモリは約1.8 GBでした。別のテストを同じキャッシュでビルドした1回の試行でも、約6分かかりました。`bazel build -c opt //:lyra` の実行ファイルでは、同じビルドが95秒でした。同じ負荷の下で続けて測った `fastbuild` の実行ファイルは510秒で、どちらもメモリは約1.8 GBでした。12月5日の全件の測定には `-c opt` の実行ファイルを使いました。
- 実行ファイルだけを写したものは、runfilesを見つけられませんでした。全件の測定では、`lyra.runfiles` ディレクトリと `lyra.repo_mapping` もあわせて写したものを使いました。

`--timeout`はビルドと実行を合わせた1テストの上限で、既定は1800秒です。`--json`の結果には、Lyraの実行ファイルとC++コンパイラのSHA-256、C++コンパイラの版、時間単位、固定版UVMのlock、reportの宣言、`--single-unit`の一覧を記録します。実行前後でこれらが変わった場合は、終了コード2を返して結果を書きません。

### Xezim

Xezimのrunnerも比較のための測定に使います。期待値の再現（oracleのタグ）には使いません。[Xezim](https://github.com/aionhw/xezim)はRustで書かれたオープンソースのSystemVerilogシミュレータです（Apache-2.0）。[Nightly](results.ja.md#夜間実行)が最新の`main`をビルドし、全テストをシード1と73で実行します。このリポジトリはXezimのソースもバイナリも同梱しません。

実行ファイルのビルド元が分かる場合だけ、ビルド時に記録したコミット ID（7〜40桁の小文字の16進数）を `XEZIM_REVISION` に設定してください。ランナーは申告された ID を検証しません。変数が未設定または空なら、次の例では `--revision` を省略します。

```sh
python3 tools/run_xezim.py --xezim /path/to/xezim/target/release/xezim \
  ${XEZIM_REVISION:+--revision="$XEZIM_REVISION"} --seed 1 -j 4 --json out/xezim-seed-1.json
```

`run_xezim.py`は、テストごとの一時ディレクトリでXezimを1回実行します。Xezimは1つのコマンドで解析、elaboration、シミュレーションを行います。固定版UVMの`uvm_pkg.sv`をテストより先に`-D UVM_NO_DPI`で渡し、環境変数`XEZIM_UVM_DIR`が指すUVMを加えるXezimの`-uvm`は使いません。Xezimの設計のキャッシュは既定で無効で、`--no-cache`は`XEZIM_ENABLE_CACHE`が設定されていても無効のままにするので、以前の実行が保存した設計を再利用しません。`--timescale 1ns/1ps`でVerilatorのrunnerと同じ既定の時間単位を与えます。Xezimは`--max-time`で別の上限を指定しない限り、シミュレーション時間100 msで止めます。runnerは`--max-time 1000000000s`を渡すので、ほかのシミュレータと同じく、実行はテスト自身の`$finish`で終わります。実時間はテストごとの制限時間で抑えます。`--seed N`は`+seed=N`を渡します。指定しない場合はXezimの既定のシードで、ヘルプによれば1です。

Xezim のランナーは `:uvm_dpi: yes` のテストを実行せず、`unsupported` と記録します。不正な設計（`:should_fail_because:`）は、シミュレーション開始前に拒否され、`error` を含む診断行が `:expected_stderr_regex:` に一致すると `pass` です。設計を受理した場合や診断が一致しない場合は `fail` です。通常のシミュレーション用テストは、コンパイルや elaboration に失敗すると `fail` です。出力の比較には共通の `:expected_stdout:` を使います。

Xezimのelaborationのエラーには、`Simulation error: Illegal access to protected member 'new' at tests/uF/….sv:35:47 (member of class 'uvm_root')`のように、位置をメッセージの後ろに書くものがあります。Xezimのソースでは、この位置も、前に書く場合と同じく問題のコードの位置です。runnerは、メッセージを照合したり引用したりする前に、この位置を前に移して、Xezimのほかのelaborationのエラーと同じ`Simulation error: file:line:column: message (…)`の形にします。ほかは変えません。語、位置、行の残りはXezimが出したままです。`Simulation error: Cannot instantiate abstract class 'uvm_object'`のように位置をまったく含まないエラーは、これまでどおり、エラーの位置を指定するテストには一致しません。この変更の前にXezim `d79a26a4`を実行した2026-12-12のNightlyでは、位置を移せば、両方のシードで7件の失敗が期待どおりの拒否になっていました。protectedのメンバー（`create_item`、`add_coverage`、`build_coverage`、`reg_seq`、`mem_seq`、`new`）への不正なアクセス6件と、`const`のプロパティへの代入1件です。

runnerのコマンド、メッセージ、終了コードは、2026-12-11に`ubuntu-24.04`上のコミット`d79a26a4`（0.11.7）のビルドで確かめました。確かめた一時的なworkflowでは、全テストをシード1で1回実行しました。

- ビルドには、Xezimの`.cargo/config.toml`が指定するclang、`llvm-ar`、`llvm-ranlib`が要ります。Xezim自身のCIは`apt-get install clang llvm`で入れています。リポジトリは`Cargo.lock`をcommitしておらず、フロントエンドはGitリポジトリ`aionhw/xezim-core`から取り込みます（`d79a26a4`のビルドはそのコミット`20470226`を使いました）。`cargo build --release`は4コアで約10分でした。
- `xezim -V`は`xezim version 0.11.7`と`git d79a26a (…)`の行を出し、記録は両方でビルドを名乗ります。この版に`--version`はありません。
- 解析またはelaborationができなかった実行は、終了コード1で、最後の行`Simulation finished at time N`なしで終わりました。解析のエラーは`file:line:column: error: …`の形で、elaborationのエラーは`Simulation error:`で始まり、位置をメッセージの前に書くもの、後ろに書くもの（`… at file:line:column`）、位置を含まないものがありました。シミュレーションした実行は、その最後の行で終わりました。
- 全テストの実行は、4件ずつ並行して11分でした。

`--timeout`は1テストの上限で、既定は900秒です。`--json`の結果には、実行ファイルのSHA-256、時間単位、時間の上限、固定版UVMのlock、reportの宣言、シード、指定した場合は `--revision` の値を記録します。`--revision`はrunnerが検証できないため、渡されたとおりに記録します。実行前後で実行ファイル、ライブラリ、設定が変わった場合は、終了コード2を返して結果を書きません。

### Ghost

Ghostは利用が認められた非公開シミュレータの公開用の仮名であり、結果が前提にするライブラリのモードは[Q11](faq.ja.md#q11-ghostの結果は何を確認しなぜ仮名なのですか)で説明しています。

Ghostの定期回帰には、非公開プロファイルで `uvm_mode: pinned` を指定します。
Checkは固定版プロファイルと模擬実行ファイルでGhostランナーを検査します。
同梱プロファイルは手動再現に使えます。

![Ghostの定期回帰は固定版UVMを使うライブラリ方式、手動再現はGhostがUVMを供給する組み込み方式。比較には結果JSONのUVM供給元を使う。](images/ghost-modes.ja.svg)

```sh
python3 tools/run_ghost.py --simulator /path/to/private/simulator \
  --profile /path/to/private-profile.json -j 2 --json out/ghost.json
```

非公開のJSONプロファイルに`arguments`（文字列の配列）、`environment`（文字列の対応表）、
`uvm_mode`を明示します。

- `pinned`：固定版UVMをテストより先にコンパイルします。同梱UVMの自動読み込みは
  プロファイル側で無効にします。
- `bundled`：UVMの供給をプロファイルとシミュレータに任せ、別のパッケージをコンパイルしません。
  共通の規格期待値と比較しますが、**固定版ライブラリの実行証拠にはしません**。
  テストの`:uvm:`から同梱ライブラリの版を推測しません。

同梱モードのプロファイルには、ソースとヘッダーを含む非公開ディレクトリ`uvm_library_dir`も
指定し、実行引数で同じライブラリを選びます。コードもヘッダーも実行ファイル内に組み込まれて
いる場合だけ、代わりに`uvm_embedded: true`を指定します。この2通りのどちらかが必要です。
ディレクトリのパスは結果に書きません。

公開JSONには`uvm_source`、`uvm_pinned`、テストが前提にする版（`test_uvm`）、実行ファイルと
プロファイルのSHA-256を記録します。固定版とディレクトリに置かれた同梱版では、ライブラリの
内容の指紋とファイル数も記録します。
固定版モードでは、実行前にライブラリの内容がlockと一致することも確かめます。
プロファイルで `--uvmhome` または `-uvmhome` を渡す場合は、そのライブラリも
同じlockと照合します。固定版か内容が一致するコピーのルート、またはその `src` ディレクトリを絶対パスで指定できます。

JSONを記録するときは、`--lib` や `--library` にライブラリの絶対パスを渡します。
名前で指定する場合は、`{"dependency_files":{"bridge":"/absolute/path/libbridge.so"}}`
のようにプロファイルでパスを設定すると、ランナーがそのパスを渡します。
自動ロードされるDPIライブラリやファイルリストなど、プロファイルが参照する他のファイルもここに指定できます。
`configuration.dependency_sha256` に各ファイルの内容の指紋を記録します。
結果を書く直前に、実行ファイル、プロファイル、UVM、依存ファイルの内容を再確認します。
シミュレータの名前・版・パス、プロファイルの内容、診断は非公開です。

#### 固定版でテストごとに実行条件を選ぶ

Ghost の非公開プロファイルには、次の項目を追加できます。省略すると従来の実行条件を使います。組み込み方式では指定できません。

| 項目 | 適用範囲 |
| --- | --- |
| `negative_test_flag` | `:should_fail_because:` のある不正入力にだけ追加する厳密な診断用のオプション。拒否と所定のエラー行の両方が必要です。 |
| `cmdline_dash_prefix` | `:uvm_cmdline_backend: vpi` のテストで、`:args:` のうちハイフンで始まる各引数の直前に置くオプション。テストが観測する引数の値や順序は保ちます。 |
| `hdl_counter_library` | [計数用の VPI 実装](../tools/uvm_hdl_vpi.cpp) をビルドした共有ライブラリの絶対パス。`:uvm_hdl_backend: vpi` で `uvm_test_hdl_reset_counts` をインポートするテストだけ、`--lib` または `--library` が指す1個のライブラリを置き換えます。通常の HDL 操作には元のライブラリを使い、両方の指紋を記録します。 |
| `counted_report_exit` と `report_count_pattern` | UVM のエラーを終了コードに反映する実行用の設定。値はそれぞれ `2` と、終了時の集計行全体に一致し、件数を1個のグループで取り出す正規表現です。 |

最後の設定では、`:expected_exit: 0` のテストのうち、[Ghost 用の報告一覧](../coverage/ghost_report_exits.json)にあるものだけが、終了コード2でも一致する可能性があります。規格から導いた `UT:` 行と必須診断に加え、重大度、報告 ID、一覧で指定したメッセージの先頭、各件数、終了時の合計を照合します。UVM の集計行は個別の報告に数えません。余分な報告、集計の欠落、異常終了は失敗です。

唯一の `count_only` は[表示を抑止した2件のエラー](../tests/uF/test_enum_state_error_count_continuation_84.sv)を扱います。テスト自身がエラー数と終了判定用のカウンタを確認し、ランナーは個別のエラー行がなく終了時の合計が2であることを確認します。ほかのシミュレータの[報告の宣言](../coverage/uvm_reports.json)は変更しません。

#### Ghost を2シードで測定する

`GHOST_EXE` と `GHOST_PROFILE` に実行ファイルと非公開プロファイルのパスを設定します。プロファイルの `arguments` からシード指定を外し、両実行で同じファイルを使います。`--timeout` は1テストの秒数で、既定値は300です。

```sh
mkdir -p out
run_dir=$(mktemp -d out/ghost-XXXXXX) || exit 2
for seed in 1 73; do
  python3 tools/run_ghost.py --simulator "$GHOST_EXE" --profile "$GHOST_PROFILE" \
    --seed "$seed" --timeout 600 -j 2 --json "$run_dir/$seed.json" || test "$?" -eq 1 || exit 2
done
python3 tools/merge_seeds.py --output "$run_dir/merged.json" "$run_dir/1.json" "$run_dir/73.json"
```

不一致を含む実行は終了コード1で記録を残します。両方で一致したテストだけを一致として合算します。シード、制限時間、適用した報告一覧の指紋は JSON の `configuration` に残ります。

#### Ghostの失敗を調べる

![実行条件をそろえて最初の差分を再現し、固定版UVMの差分の記録、規格解釈のレビュー、確認済みのGhost不具合の起票へ進む流れ。](images/ghost-failure-triage.ja.svg)

1. 新旧の結果は別々に保存します。ビルドを比較する前に、UVMの供給元、入力指紋、シード、バックエンドをそろえます。シードごとに同じプロファイルを使います。 [記録の合算](results.ja.md#記録の合算)
2. [2シードの測定手順](#ghost-を2シードで測定する)のGhostコマンドに対象の `.sv` のパスを追加し、同じプロファイルで両シードを実行します。シミュレーションでは最初に異なる `UT: ` 行、終了コード、期待したレポートを照合します。コンパイル拒否では診断が `:expected_stderr_regex:` と一致するか確認します。 [何を観測するか](#何を観測するか)
3. テストIDと入力指紋で原因台帳を引きます。Ghostと参照シミュレータの両方で同じ不一致が出た場合は、固定版の実装やライブラリだけを変えた対照実験で原因を確認します。テストが限定した解釈を採る場合は、引用条項が要求する挙動を確認します。 [既知差分の原因](known-differences.ja.md#既知差分の原因)
4. Ghostの不具合を報告するには、現行ビルドで再現し、最小例に絞ってからGhostの非公開Issueの既報を調べます。実行コマンド、期待値と実測、元のテストを記載します。原因が確定するまでは、途中の観測を調査記録に残します。 [Issueの投稿方針とフォーム](provenance.ja.md#issueの投稿方針とフォーム)

11月30日の再検証では、直近のテストを以前の結果と比較し、ライブラリだけを変える対照実験も行いました。 [11月30日から12月4日までのライブラリ方式の再検証](ghost-dual-handoff.ja.md#11月30日から12月4日までのライブラリ方式の再検証)

## 検査

Pythonの単体テストはrunnerや検証ツールのコードを、SystemVerilogの検査系はUVMの動作を確かめるものであり、Checkでの組み合わせは[CIの範囲](results.ja.md#継続的インテグレーション)で確認できます。

ライブラリの検査には取得済みのコピーが必要なので、まだない場合は[取得](#取得)の手順を済ませてから、以下の検査コマンドを実行します。

```sh
python3 tools/fetch_uvm.py --check
python3 -m unittest discover -s tools -p 'test_*.py'
python3 tools/lint_metadata.py
python3 tools/requirements.py check
python3 tools/known_causes.py check
python3 tools/uvm_reports.py check
python3 tools/kirimasim_stages.py check
python3 tools/slang_elaborate.py check
python3 tools/api_census.py check
```

最後の2つには、固定版の`pyslang`が要ります（[slangでのelaboration](#slangでのelaboration)）。ツールの単体テスト件数は上のunittestコマンドで確認できます。メタデータの対象はテスト2829件（simulation 2729件・elaboration 100件）です。
[台帳の検査](requirements.ja.md)は、範囲案、明示した期待値への対応、入力の指紋を検査し、カバレッジを主張しません。
[Check](../.github/workflows/check.yml)は`main`へのpush・pull request・手動実行で動きます。
Verilator jobは[Regression](../.github/workflows/regression.yml)のshardと同じく5.054・`UVM_NO_DPI`・seed 1と73でoracle付きのテストを実行し、
各モデルを一度ビルドして2回使います。実行の成功はその実行が選んだ検査の成功を示し、
UVMの全要求や全シミュレータの成功を示すものではありません。

[原因の検査](known-differences.ja.md#既知差分の原因)は、既知差分ごとに現在の入力の指紋を持つ記録が1件あることを確かめるため、specのみのテストを変えたら診断し直す必要があります。ただし、[codeの同一性の検査](#読みやすさの編集)で変更がcodeを保つと示せた場合は除きます。Checkは`python3 tools/known_causes.py reproduce`で、記録にあるUVMを使わない再現例もbuildし直します。

[段階の検査](kirimasim-stages.ja.md#段階を最新に保つ)は、各テストが`coverage/kirimasim_stages.json`のmarkerとoverrideの与えるkirimasimの立ち上げ段階を持つことを確かめます。そのため、テストの追加や変更、helperの変更の後は`python3 tools/kirimasim_stages.py update`を実行し、変更を見直す必要があります。各短いセットは、自分の段階のtag付きの実行テストを保つ必要があります。

Checkはcanaryに加え、タグ付きテストと[`tests/compat/`の2件](accellera-pr1.ja.md#追加分の実行方法)のうち、記録した入力が変わったものを実行します。変更を網羅できない場合は警告を出し、canaryだけを実行します。
Regressionは手動と毎週、タグ付き2347件と2値でspecのみの474件を重複しない20 shardで、command-line 20件、regex-DPI変種29件と合わせて実行します。
戻る条件と上限、以前の8 shard版Checkが完了しなかった理由は[CIの節](results.ja.md#継続的インテグレーション)で説明しています。
通常のVerilator runner、ライブラリのlockファイル、`coverage/uvm_reports.json` の変更は全件に影響します。これらの変更や多数の入力の変更後は、対象を絞らずにRegressionを実行して2値の全件を確認します。手動のRegressionは`tests/`の下のdirectory（入力`directories`、たとえば`u17 uG`）に絞れます。その場合、通常検査は指定ディレクトリのファイルを使うタグ付きテストを選び、115件ごとに1分割します（上限20分割）。`directories=compat` では対象が0件になるため、[互換性検査と診断例の実行手順](accellera-pr1.ja.md#追加分の実行方法)を使ってください。

### slangでのelaboration

Checkは、固定した上流の `pyslang` リリースとfrontend記録の設定で、全テストをelaborateします。設定にはrunnerの既定の時間単位を含みます。kirimasimの開発ビルドは、クラス特殊化の同一性に関する修正を含むslangのforkを固定しています。[frontendの記録](../coverage/slang_frontend.json) · [kirimasimのslang固定版](https://github.com/kurochan001/kirimasim/blob/d9d771544d5579a976824dc7eb6d4f119ba50a24/docs/notes/slang-patches.ja.md)

```sh
python3 -m pip install pyslang==12.1.0
python3 tools/slang_elaborate.py check
python3 tools/slang_elaborate.py summary
```

`check --json out/slang-errors.json` は選択したテストごとに最初のエラーを保存します。位置情報のないエラーも対象です。slangの実行がタイムアウトした場合は、対象テストを表示して終了し、結果ファイルは書き出しません。

合法なテストはerrorなしでelaborateでき、不正designは`:expected_stderr_regex:`に一致するerror行で拒否される必要があります。記録は例外91件を、理由、最初のerror、日英の注記とともに持ちます。`library` 76件（固定版libraryが規格と違う箇所で規格に従うテスト。うち1件はVerilatorがbuildし、slangが拒否します）、`warning-as-error` 10件と`suspected-limit` 3件（1800-2023の引用条項が許すcode）、`single-unit` 1件（全fileを1つのcompilation unitにする必要があり、`tools/run_kirimasim.py`と`tools/run_lyra.py`がこの1件に`--single-unit`を渡します）、`accepted-illegal` 1件です。記録にないテストにerrorが出たとき、記録にあるテストのerrorが消えるか変わったとき、記録が原因の記録と合わないときに、検査は失敗します。`suspected-limit`はユーザーの判断なしにupstreamへ報告しません。kirimasimが固定するslangのcommitで同じ結果になるかは未確認です。

## テストの追加・修正

watchdogはblockingの観測で待つ時間に上限を設ける仕組みで、完了しない動作を検出する役割は[実行の用語](glossary.ja.md#実行と結果)で説明しています。

source、helper、期待値を変えると入力同一性が変わるため、古い結果を再利用する前に[テストや対応付けの更新](requirements.ja.md#テストや対応付けの更新)に従ってください。

商用シミュレータの結果・出力・診断は、非公開・第三者・匿名化した資料も含め、期待値、実装判断、Issueへ利用しません。
[投稿方針](faq.ja.md#商用シミュレータとissueの投稿方針)と[Issueフォーム](../.github/ISSUE_TEMPLATE/report.yml)を使い、
報告のために商用製品を実行しないでください。報告に使える実行結果はVerilator・kirimasim・Icarus Verilog（フォークのiverilog-uvmを含む）に限り、Ghostの結果は報告に使いません。

シミュレータを動かす前に、引用した規格から観測結果を決めます。テストは独立させ、
規格が定める結果だけを`UT: `行に出力します。シミュレータとライブラリの組み合わせで差があっても、
規格の期待値を保持します。初期化付き手続き内ローカル変数は寿命を明示し（SystemVerilog 6.21）、
forkの共有状態が生存するようにし、blockingの観測にはwatchdogを設けます。
メタデータとツールを検査し、固定版のoracleタグは両seedで再現してから付けます。
足すか変えたテストは、slangでもelaborateできること（[slangでのelaboration](#slangでのelaboration)）、`:expected_exit:`を書くこと、引用した条項が`UVM_ERROR`や`UVM_FATAL`の行を求める場合は`coverage/uvm_reports.json`に宣言を持つこと（[reportの宣言](#時間単位とreportの宣言)）、立ち上げ段階を更新すること、一覧にある宣言を使い始める場合はAPIの集計を更新することも必要です。specのみのテストには、原因の記録が要ります。規格PDFはローカルに置き、Gitの対象にしません。

### 読みやすさの編集

commentや改行はsimulatorが読まないものですが、編集したfileを集めるすべてのテストの入力の指紋を変えます。このような編集は、出発点の版を指定して検査し、記録を持ち越します。

```sh
python3 tools/code_identity.py check --base BASE
python3 tools/code_identity.py refresh --base BASE
python3 tools/code_identity.py carry --base BASE --record OLD.json --output NEW.json
```

`check`は、`tests/`の下で編集したfileが、commentと空白を除いた字句、metadataの項目、compiler directiveの行、字句の間でのmetacomment（`// verilator ...`のようにtoolが読むcomment）の位置、引数付きのmacroの使用箇所の原文、`` `__LINE__ ``を使うfileでは各字句の絶対行番号を保つことを求めます。それ以外のfileと、`tests/`の外にある入力は変えないことを求めます。
`refresh`は、出発点で現在のものだった`coverage/test_index.json`と`coverage/known_causes.json`の指紋を持ち越し、`carry`は、もう一度は測れないrunnerのJSONで同じことを行い、持ち越した記録に印を付けます。編集した入力のVerilatorの結果は測り直します。guestの記録の規則は[記録の合算](results.ja.md#記録の合算)にあります。

期待値を記録したVerilatorの版を変えると、多くのテストで`:oracle:`と`:uvm_cmdline_oracle:`のsimulatorのtagが一度に変わります。`--retag`を付けると、3つのcommandはこの変更だけを受け入れ、metadataのほかの変更は受け入れません。これらのtagはどのsimulatorも読まず、kirimasimとGhostのrunnerも使わないので、guestの記録は同じ入力の記録のままです。Verilatorの記録はtagに従うので、測り直します。

## 権利と出典

スイートのライセンス、取得するライブラリのライセンス、引用する規格はそれぞれ別の資料に適用されるため、以下の規則を読む前に[出典の説明](provenance.ja.md#ライブラリと規格)で対応を確認できます。

- 1800.2の本文・図・サンプルコードは転載しません。条項番号を引用し、自分の言葉で説明します。
- UVMライブラリはApache-2.0です。取得するもので、コミットしません。
  コミットする場合は、`LICENSE.txt`と`NOTICE.txt`を一緒に置きます。
- GPL・LGPLのシミュレータ（Icarus Verilog、iverilog-uvm、Verilator）の実装ソースは読みません。
- 公開前のシミュレータの名前、版、実行プロファイル、パスは公開しません。

## ドキュメントの更新

コマンド、メタデータの例、実行結果の表などで説明が必要になりそうな箇所には一文の補足を置き、同じ言語の詳しい説明の見出しへ直接リンクしてください。

重要な用語が初めて出る箇所には短い説明と、[用語集](glossary.ja.md)・[FAQ](faq.ja.md)・[読み方ガイド](reading-guide.ja.md)の該当する節へのリンクを添え、その場から読み進められるようにします。

プロジェクトの各ガイドには英語の`.md`と日本語の`.ja.md`を用意し、見出し、事実、コマンド、表、図、
リンクを対応させて、同じ変更で両方を更新します。API名、metadata、コマンドのoption、期待出力など、
機械が読む文字列の表記は変えません。[LICENSE](../LICENSE)の原文には、全文の非公式な
[日本語参考訳](../LICENSE.ja.md)を用意します。

SVGは`docs/images/`に`.svg`と`.ja.svg`の対で置き、label、`title`、`desc`を翻訳します。
SVGのソースを直接編集できるため、両版のnode、矢印、method名を対応させて維持します。
埋め込む画像には、その言語で内容を説明するMarkdownの代替テキストを付けます。

リンク先は公開リポジトリだけにし、GhostのIssueは番号だけで示します。
[`test_public_names.py`](../tools/test_public_names.py)が、所有者のリポジトリへのリンクと
シミュレータの名前を検査します。リポジトリを公開したら、その一覧に加えてください。

READMEには現在の対象範囲、前提環境、コマンド、実行結果、未完の作業を記載します。
追加作業の経緯と過去の測定は[履歴](history.ja.md)、現在の測定方法は[実行結果](results.ja.md)、
ソースの由来は[出典](provenance.ja.md)へ記載します。節を移動したら、両言語のローカルリンクとanchorを確認します。
