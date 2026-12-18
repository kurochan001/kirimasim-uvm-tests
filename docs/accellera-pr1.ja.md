# Accellera uvm-tests の公開PRと検証項目の対応

[English](accellera-pr1.md) · [README](../README.ja.md)

[Accellera uvm-tests PR #1](https://github.com/accellera-official/uvm-tests/pull/1) の [`c3c4e3a4`](https://github.com/accellera-official/uvm-tests/pull/1/commits/c3c4e3a48ddba52131ad57d6f0ca19c9cf904427) にある `test.sv` 27本を、[追加前の2,826本](https://github.com/kurochan001/kirimasim-uvm-tests/tree/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) と照合しました。各ケースの刺激、期待する観測、失敗条件を、[要求台帳](../coverage/requirements.json)、既存の入力と期待値、ランナーの判定に照らして比較しました。PR のコード、ログ、実行スクリプトは取り込まず、必要な検査を独自に作成しました。

27本のうち、既存で確認できるものが7本、規格テストの追加が2本、互換性検査にまとめたものが5本、ランナーの単体テストで扱うものが10本、Perl固有で対象外のものが3本です。複数の行が同じテストを参照します。IEEE 1800.2 の集計には2本だけを加え、合計2,828本としました。PR の27本を各社ツールで実行した結果や、Accellera による認証を示す表ではありません。

## 27本の対応

| PR の tests/ 以下 | 対応 | 検証内容と判断 |
| --- | --- | --- |
| `00basic/00hello` | [既存](../tests/u09/test_common_phases_run_in_order.sv) | `+UVM_TESTNAME` でテストを選び、`run_test()` から report・final まで進む。 |
| `00basic/01compfail` | [既存](../tools/test_suite_results.py) | 不正な設計は該当箇所の診断で拒否される必要がある。型の誤代入は言語側の例。 |
| `00basic/02runfail` | [既存](../tools/test_runners.py) | 失敗を期待する実行は終了条件で判定する。`$cast` 自体は言語側の例。 |
| `00basic/03error` | [規格追加](../tests/u06/test_report_server_counts_repeated_errors_across_ids.sv) | エラー3件について、総数と2種類のID別の増分を独立に検査する。 |
| `00basic/06plusargs` | [互換追加](../tests/compat/accellera_profile.sv) | コンパイル時の定義と実行時の引数が両方届くことを確認する。 |
| `00basic/07toolargs` | [互換追加](../tests/compat/accellera_profile.sv) | 定義の指定元を2つに分け、実行引数も2個渡す。各社固有のオプションは対象外。 |
| `00basic/10post_test` | 対象外 | Perlでログの有無を検査する仕組みはない。こちらの観測が欠けた場合は `00nopass` で扱う。 |
| `00basic/20subgroup` | [単体追加](../tools/test_suite_results.py) | 探索の起点にあるテストを保持する。 |
| `00basic/20subgroup/10subsub` | [単体追加](../tools/test_suite_results.py) | 同じファイル名が子階層にもある場合を確認する。 |
| `00basic/20subgroup/10subsub/10subsubsub` | [単体追加](../tools/test_suite_results.py) | 孫階層でも相対パスをIDに含める。 |
| `00basic/20subgroup/20subsub/10subsubsub` | [単体追加](../tools/test_suite_results.py) | 別の枝の同名テストを区別し、補助ファイルを除く。 |
| `00basic/25typename` | [互換追加](../tests/compat/accellera_profile.sv) | 入れ子のパラメータ化クラスで `uvm_typename` と `$typename` を照合。同じ実体を指す基底型とも区別する。 |
| `00basic/30static_init` | [規格追加](../tests/uF/test_first_init_selects_statically_constructed_core_service.sv) | 初回の `uvm_init` 直前の未初期化状態、直後のサービスとファクトリの同一性を確認する。ルート生成は後述。 |
| `00basic/40split_string` | [既存](../tests/uF/test_string_split_preserves_consecutive_and_edge_empty_fields.sv) | `uvm_string_split` は空の要素を保持する。空入力、区切りだけの入力、連続・両端の区切りを検査済み。 |
| `00basic/99compat/7455` | [互換追加](../tests/compat/accellera_profile.sv) | 既存の規格版マクロ検査に加え、旧マクロ、バージョン文字列の参照先、固定版の値を検査する。 |
| `00basic/99compat/7528_split_string` | [互換追加](../tests/compat/accellera_profile.sv) | 旧 `uvm_split_string` は空の要素を除き、呼び出し前のキューを置き換える。 |
| `XXfail/00nopass` | [単体追加](../tools/test_runners.py) | 成功の表示だけで必要な観測行がなければ失敗とする。 |
| `XXfail/01fatal` | [既存](../tools/test_runners.py) | 未申告の `UVM_FATAL` を検出する。 |
| `XXfail/02error` | [既存](../tools/test_runners.py) | 未申告の `UVM_ERROR` を検出する。 |
| `XXfail/03error` | [単体追加](../tools/test_runners.py) | エラーを許可しても期待件数3と観測値2・4の不一致を検出し、3だけを通す。 |
| `XXfail/05failed` | [単体追加](../tools/test_runners.py) | 成功と失敗を示す観測行の混在を、両方の順序で検出する。 |
| `XXfail/10comfail` | [単体追加](../tools/test_runners.py) | コンパイルに失敗したら実行に進まない。 |
| `XXfail/20runfail` | [既存](../tools/test_runners.py) | 期待出力がそろっても、想定外の異常終了を検出する。 |
| `XXfail/30postcompfail` | [単体追加](../tools/test_runners.py) | コンパイラの標準出力が期待値と一致しても失敗を優先する。 |
| `XXfail/31postfail` | [単体追加](../tools/test_runners.py) | 正常終了かつ出力一致でも、別に要求した診断がなければ失敗とする。 |
| `XXfail/32postbad` | 対象外 | Perlフックの構文エラー。 |
| `XXfail/33postpoor` | 対象外 | Perlフックの戻り値欠落。 |

## 期待値を決めた根拠

- 初期化では、[既存の再呼び出し検査](../tests/uF/test_package_repeated_initialization_preserves_the_selected_service_and_initialized_state.sv) が許している暗黙の初期化を、新しい検査では前提条件の違反として検出します。静的初期化中にファクトリ、報告サーバー、各種ポリシーなどを準備し、初回の呼び出しで指定したサービスが選ばれるかを確認します。
- エラー集計では、[従来の件数検査](../tests/u06/test_report_server_counts_severity_and_id.sv) に加え、RX、TX、RX の順に報告します。表示を抑えた状態でも、総数は3、RX は2、TX は1だけ増える必要があります。未申告のエラーを検出する設定は維持しています。
- 標準APIの[空文字列と区切りだけの入力](../tests/uF/test_string_split_empty_and_single_separator_replace_prior_queue.sv) は既存テストで確認します。旧APIの空要素の扱い、型名の表記、旧版のマクロは互換性検査に分けました。[既存の版マクロ](../tests/uB/test_size_version_prior_standard_version_ladder_83.sv) に加え、過去の6個のマクロを確認します。PR が想定したマイナー版 `2.0` は、[固定版](../third_party/uvm.lock) に合わせて `3.2` としました。
- ランナーは `UT: ` で始まる行、終了コード、要求した診断を照合します。PR の成功・失敗の表示規則は使いません。件数の比較対象は報告サーバーが返す値です。ログに現れたエラー行数を判定に使う機能は追加していません。

## 追加分の実行方法

[準備手順](testing.ja.md#スイートの実行)に沿って `verilator` と `kirimasim` に `PATH` を通し、リポジトリのルートで以下を Bash で実行します。Verilator のコマンドでは、シードの一覧とテストのパスを `--` で区切ります。

`tests/compat/` の互換性検査とルートの診断例は、入力変更時に Check の Verilator ジョブが選びます。[固定テストだけに切り替わる条件](results.ja.md#継続的インテグレーション)も適用されます。Nightly と Regression の規格テスト集計には含まれません。手動の Regression で `directories=compat` を指定しても対象は0件です。Measure は `tests/*/test_*.sv` のみを受け付けるため、この2本の再実行には下のコマンドを使ってください。

```bash
python3 tools/fetch_uvm.py
cases=(
  tests/u06/test_report_server_counts_repeated_errors_across_ids.sv
  tests/uF/test_first_init_selects_statically_constructed_core_service.sv
  tests/compat/accellera_profile.sv
)
python3 tools/run_verilator.py --seeds 1 73 -- "${cases[@]}" tests/compat/static_root.sv
for seed in 1 73; do
  python3 tools/run_kirimasim.py --seed "$seed" "${cases[@]}"
done
python3 -m unittest discover -s tools -p 'test_*.py'
```

## ルートの静的生成で見つかった差

[診断用の最小例](../tests/compat/static_root.sv) では、独自サービスが `uvm_root` の派生クラスも生成します。kirimasim 0.6.2、UVM 2020.3.2、DPIなし、シード1・73で、生成時点だけを変えて比較しました。

| サービスの生成時点 | 観測結果 |
| --- | --- |
| `initial` 内で生成 | 初回呼び出し前は未初期化で、指定したサービスが選ばれ、終了コードは0 |
| 静的初期化で生成 | `UVM/BAD_TOP` が繰り返され、呼び出しの深さが上限に達して終了コードは6 |

同じ静的生成の例は Verilator 5.054 では両シードとも正常終了しました。原因の帰属は未確定です。この診断用の例は規格テストの合否に含めていません。各シードの2回目のコマンドで失敗を再現できます。

```bash
uvm=third_party/uvm/2020.3.2/src
for seed in 1 73; do
  cmd=(kirimasim --seed="$seed" --timescale=1ns/1ps "+incdir+$uvm" -DUVM_NO_DPI)
  inputs=("$uvm/uvm_pkg.sv" tests/compat/static_root.sv)
  "${cmd[@]}" -DCONSTRUCT_IN_PROCESS "${inputs[@]}"
  "${cmd[@]}" "${inputs[@]}"
done
```
