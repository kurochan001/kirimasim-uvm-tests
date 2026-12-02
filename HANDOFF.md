# OpenCode 引き継ぎ

[English](#english)

**テストスイートの開発**。メモリ再設定後に選ばれる割り当て先、領域境界でのアクセス、独自フロントドアを通したバースト書き込みを検査しました。別ファイルに定義したパラメーター付きクラスでは、指定の型とパスが揃ったときにファクトリが置換型を作ることを確認しました。広幅レジスタの読み出しでは、最終ビートだけが失敗すると固定版UVMがミラー値を更新することを確認しました。 [読み出しの失敗ビート](docs/history.ja.md#2026-12-02-広幅レジスタ読み出しの失敗ビート) · [割り当て先](docs/history.ja.md#2026-12-02-再設定後の割り当て先の選択) · [領域境界](docs/history.ja.md#2026-12-02-メモリ領域の直後にある位置) · [バースト書き込み](docs/history.ja.md#2026-12-02-メモリ領域のバーストを記憶モデルへ書き込む検査) · [ファクトリ](docs/history.ja.md#2026-12-02-別ファイルに定義したパラメーター付きクラスのファクトリ置換) · [残作業と優先候補](docs/handoff.ja.md#残作業と優先候補)

**kirimasim 0.4.0**。固定版UVMで現在の2,824入力を測定しました。2,588件で `uvm_object_wrapper` の未対応に到達し、99件は期待どおりコンパイル時に拒否されました。0.2.1と照合した2,818件は判定と診断がすべて一致しました。 [立ち上げ段階別の結果](docs/kirimasim-stages.ja.md#kirimasimの現在の記録の段階別の内訳)

**Ghostのライブラリ方式**。12月2日夜の全件測定と、新しい予測器テストの個別測定を合算しました。各シードで2,331件通過、493件失敗です。 [最新の再検証](docs/ghost-dual-handoff.ja.md#最新のライブラリ方式の再検証) · [失敗調査の手順](docs/testing.ja.md#ghostの失敗を調べる)

以下は11月26日のライブラリ方式の再測定記録です。

2026-11-27 更新。Ghost のライブラリ方式と通常の SystemVerilog で見つかった不具合の調査を、ここから再開できます。UVM は固定版 Accellera UVM 2020.3.1 を使います。ほかの開発作業の再開手順もあります。 [日本語の開発ハンドオフ](docs/handoff.ja.md#再開と基本確認) · [English development handoff](docs/handoff.md#resume-and-verify)

## 最初に確認すること

1. 測定に使った作業ディレクトリで `out/library-retest-20261126/STATUS.ja.md` の「再開時に優先する確認」を開きます。起票先、再現コード、ログ、判定根拠は同じディレクトリの `triage-index.json` にも記録しています。このページの `out/` へのリンクは、同じ作業環境に保存された測定資料を指します。
2. 固定ビルド `candidate-2158` の全2,794件、シード1・73の計5,588試行が完了しました。両シードとも2,311件通過、483件失敗でした。11月25日の第7周と入力指紋が全件一致し、判定・理由の変化は0件でした。 [全件比較](out/library-retest-20261126/candidate-2158/baseline-comparison.json)
3. 比較元は `out/library-retest-20261125-16h/rounds/07-20261125-175528/` です。次回も入力指紋が一致するケースを照合し、旧ビルドで通過し新ビルドで失敗したケースを優先します。最初の観測差分、終了コード、実行条件を取り、固定版UVMの実装と適用可能な参照シミュレータで確認します。起票前に既存Issueを照合します。
4. 新しい固定ビルド `b7abb6b0569f` では、#3857〜#3865 の最小例が通常・厳格モードと、固定版UVMライブラリ方式の通常・厳格モードでシード1・73の全72試行に一致しました。GitHubでは9件ともクローズ済みです。関連するバックドア4例の最終値はVerilatorと一致し、3例では呼出し履歴の差分が残ります。 [試行別結果](out/library-retest-20261126/build-b7abb6b0569f/targeted/summary.json) · [バックドアの比較](out/library-retest-20261126/STATUS.ja.md#既存台帳を使った差分確認)
5. 失敗483件の原因判定を記録しました。`b7abb6b0569f` で全件を再実行し、両シードの966試行を保存しました。バックドア3件の履歴およびモジュール変数の更新欠落は sukimasim #3866 にまとめて起票しました。`1c879c613` で修正され、元の3件は両シードで Verilator と全観測行が一致しました。 [検証台帳](out/library-retest-20261126/triage-483/findings.json) · [監査結果](out/library-retest-20261126/triage-483/audit-status.json) · [sukimasim #3866](https://github.com/kurochan001/sukimasim/issues/3866)

```sh
cd "$(git rev-parse --show-toplevel)"
git status --short --branch
run=out/library-retest-20261126/candidate-2158
launchctl print "gui/$(id -u)/org.kirimasim.uvm-library-retest-20261126"
cat "$run/full-finished.json" "$run/baseline-comparison.json"
tail -n 10 "$run/full.err"
```

完了ファイルがなくジョブが停止している場合は、`full.err` と `full-attempts.jsonl` を確認し、既存のログを保存してから再実行します。実行中にランナー、固定版UVM、試験入力を変更すると、終了時の指紋検査に失敗します。

## 確認済みの結果と資料

- 11月25日は全件7周と8周目の一部を実行しました。起票した4件は修正後にシード1・73で確認しました。 [測定結果と再現コード](docs/history.ja.md#2026-11-25-ghostのライブラリ方式の再テスト) · [English record](docs/history.md#2026-11-25-ghost-library-mode-retest)
- 11月26日は10件を起票しました。基底リソースを取る関数内の `$cast` は修正後にシード73で最小例と元のテストがそれぞれ16回通過し、Issueはクローズ済みです。残る9件は、クラスメンバーと仮想タスク、配列、関数結果の添字、整数遅延、非ブロッキング代入に関する差分です。起票先と再現コードはローカルの詳細記録からたどれます。
- 過去に失敗した通常のSystemVerilog 137件は、固定ビルド `b7abb6b0569f` で両シードとも15件通過、122件差分でした。最初の追試で通過した6件に加え、#3859〜#3864 に関係する9件が通過しました。 [シード別の比較](out/library-retest-20261126/build-b7abb6b0569f/ordinary-sv/comparison.json)
- FIFO の `update()` と読み出しは、独自frontdoorの対照で Ghost と Verilator 5.054 の両シードが一致しました。2件の `set()` に対して4回書き込む結果は、`write()` が仮想 `set()` を呼ぶ固定版UVMの実装と一致します。 [再現コード](out/library-retest-20261126/repro/inspect_fifo_update_read_frontdoor.sv)
- メモリ割当ての履歴依存の期待は参照シミュレータでも変動しました。バリアの `reset(0)` で古い待機者が残るのは、固定版UVMがイベントを作り直す実装と一致します。再現と判断の根拠は同じ `STATUS.ja.md` にあります。

別のチェックアウトでは、版管理下の再現コードとGhostの実行ガイドから再開できます。 [再現コード](docs/repro/2026-11-25/) · [ライブラリ方式の実行手順](docs/testing.ja.md#ghost)

## English

**Test-suite development.** New memory fixtures cover placement after reconfiguration, accesses at a region boundary and burst writes through a user frontdoor. A factory fixture checks that a parameterized type declared in a separate source file is replaced only when both its specialization and instance path match. The wide-register read fixture observes the pinned predictor updating the mirror when only the final beat fails. [Failed read beats](docs/history.md#2026-12-02-failed-beats-in-wide-register-reads) [Allocation choices](docs/history.md#2026-12-02-allocation-choices-after-reconfiguration) · [Region boundary](docs/history.md#2026-12-02-first-offset-past-a-memory-region-boundary) · [Burst writes](docs/history.md#2026-12-02-region-burst-write-through-memory-storage) · [Factory fixture](docs/history.md#2026-12-02-parameterized-factory-instance-overrides-across-source-files) · [Remaining work](docs/handoff.md#remaining-work-and-suggested-order)

**kirimasim 0.4.0.** The pinned-library run covers all 2,824 current inputs. The unsupported `uvm_object_wrapper` type accounts for 2,588 cases, and 99 match their expected compiler rejection. All 2,818 inputs comparable with 0.2.1 retained the same verdicts and diagnostics. [Results by bring-up stage](docs/kirimasim-stages.md#current-kirimasim-records-by-stage)

**Ghost library mode.** The December 2 evening full measurement and a targeted predictor run give 2,331 passes and 493 failures per seed. [Latest retest](docs/ghost-dual-handoff.md#latest-library-mode-retest) · [Failure investigation](docs/testing.md#investigating-a-ghost-failure)

The notes below cover the November 26 library-mode retest.

Updated November 27, 2026. Resume the Ghost investigation here for both ordinary SystemVerilog and library mode with pinned Accellera UVM 2020.3.1. For other work, see the [development handoff](docs/handoff.md#resume-and-verify).

1. On the same workstation, start at the top of `out/library-retest-20261126/STATUS.ja.md`. The same directory's `triage-index.json` records issue URLs, reproducers, captures and findings. Links under `out/` refer to artifacts saved in that local workspace.
2. Snapshot `candidate-2158` completed all 5,588 trials across 2,794 tests on seeds 1 and 73. Each seed had 2,311 passes and 483 failures. Every input hash matched round 7 from November 25, and there were no changes in verdict or reason. [Full comparison](out/library-retest-20261126/candidate-2158/baseline-comparison.json)
3. For the next full run, compare matching input hashes against `out/library-retest-20261125-16h/rounds/07-20261125-175528/`. Prioritize tests that passed on the older build and fail on the newer build. Capture the first difference, exit status and execution conditions. Check the pinned library, an applicable reference simulator and existing issues before filing.
4. On snapshot `b7abb6b0569f`, the minimal reproducers for #3857–#3865 matched in all 72 trials on seeds 1 and 73, covering default and strict settings in both ordinary SystemVerilog and pinned UVM library mode. All nine issues are closed upstream. The four related backdoor tests matched Verilator on final values, with call-trace differences in three. [Trial results](out/library-retest-20261126/build-b7abb6b0569f/targeted/summary.json) · [Backdoor comparison](out/library-retest-20261126/STATUS.ja.md#既存台帳を使った差分確認)
5. The findings cover all 483 failures, with captures for 966 trials on snapshot `b7abb6b0569f`. Three backdoor cases exposed lost updates to module variables and were filed as sukimasim #3866. After fix `1c879c613`, all three cases matched Verilator on both seeds. [Findings](out/library-retest-20261126/triage-483/findings.json) · [Audit](out/library-retest-20261126/triage-483/audit-status.json) · [sukimasim #3866](https://github.com/kurochan001/sukimasim/issues/3866)

If the job stopped before writing its completion file, inspect `full.err` and preserve the existing logs before rerunning. The run verifies the runner, library and test input hashes before writing its final reports.

- On November 25, seven full rounds and part of an eighth were run. All four issues filed that day were verified after their fixes on seeds 1 and 73. [Measurements and reproducers](docs/history.md#2026-11-25-ghost-library-mode-retest)
- Ten issues were filed on November 26. The intermittent resource downcast was fixed and closed. Its minimal example and original test each passed 16 times on seed 73. The nine other issues cover class members and virtual tasks, arrays, selections on function results, integral delays and nonblocking assignments.
- Of 137 ordinary SystemVerilog cases selected from earlier failures, 15 passed and 122 differed on both seeds on snapshot `b7abb6b0569f`. Nine tests related to #3859–#3864 joined the six that passed in the first retest. [Seed-by-seed comparison](out/library-retest-20261126/build-b7abb6b0569f/ordinary-sv/comparison.json)
- Ghost and Verilator 5.054 agreed on both seeds in the FIFO `update()` and read control with a custom frontdoor. Two calls to `set()` produced four writes, consistent with the pinned UVM implementation calling virtual `set()` inside `write()`. [Reproducer](out/library-retest-20261126/repro/inspect_fifo_update_read_frontdoor.sv)
- The memory-allocation expectation about prior addresses also varied on the reference simulator. The pinned library replaces the event in `reset(0)`, leaving the old barrier waiters on their original event. The local status file records the evidence.

For other checkouts, start with the tracked reproducers and the documented runner. [Reproducers](docs/repro/2026-11-25/) · [Ghost testing guide](docs/testing.md#ghost)
