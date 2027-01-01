# Claude Code への引き継ぎ — Kirima UVM の Nightly 比較

2027-01-01 · [English](#english) · [テスト側の Issue #5][follow] · [ライブラリ側の検証記録][n5-ja]

## 1. 現在の状態

**[修正 7fbe950][fix] を含む配布版が出たら、Nightly で再測定します。** [本体 #2][iv] と [本体 #3][xe] は修正とローカル検証が完了し、クローズ済みです。1月1日時点でテスト側の [lock][lock] が指定する `v2020.3.2-1` には、この修正が含まれていません。

| 測定 | iverilog-uvm `d199cc16` | Xezim |
| --- | --- | --- |
| [12月31日 UTC の Nightly][nightly]（Ubuntu 24.04、スイート `cc07bf6`、配布版の修正モード） | 2,829件中、共通のパッケージ読み込みで2,768件が停止。残る61件は DPI 必須 | 0.12.0 で2,829件中2,589件一致、179件不一致、61件未対応 |
| [1月1日の本体側の検証][n5-ja]（macOS arm64、スイート `2bcfdebf`、変更後の全修正） | 2,829件中2,576件一致、192件不一致、61件未対応。共通の読み込みエラーは解消 | 0.11.8 で関連194件を比較。[対象10件][cases]が回復し、一致が168件から178件に増加 |

両測定ともシード1・73、DPI 無効、1件900秒です。Xezim は版と対象件数が異なります。開発版の数値は Linux の Nightly に合算しません。

## 2. 次にすること

1. [作業方針](AGENTS.md)、[AI 開発方針](AI_POLICY.ja.md)、[承認済みツール](docs/OPEN_SOURCE_TOOLS.ja.md) と [#5][follow] の進捗を確認します。[配布版一覧][releases]で修正が入った版を探します。公開前の再現には[本体の開発ビルド手順][repro]を使えます。
2. 対象の配布版が公開されたら、タグ、コミット、アーカイブのハッシュ、展開後の内容、ファイル数と修正モードを確認して [Kirima UVM 用 lock][lock] を更新します。公式版は [Accellera UVM 2020.3.2][base] に固定し、既存のテストと期待値を維持します。
3. [読み込みテスト](#commands)を両シードで実行します。旧配布版では 0077 の代入先と 0075 のプロパティ参照が原因で停止します。最小例は [#2 の規格確認][grammar] にあります（IEEE 1800-2023 §10.4.1、A.8.4、A.8.5）。
4. [Nightly][workflow] で、シミュレータごとに同一ビルド・同一入力で公式版と修正版を比較します。iverilog-uvm の共通エラー解消、Xezim の対象10件、両ライブラリの片方だけ一致したテストを確認します。全件のシード統合は [merge_seeds.py][merge]、比較条件の検査は [check_uvm_pair.py][pair] が担当します。
5. [結果ブランチ][results]の公開後、README と `docs/results` の日英両版に測定日、版、件数、未対応理由を反映し、実行 URL と結果を [#5][follow] に記録します。旧版の測定履歴は保持します。

## Commands

リポジトリ直下で Python 3.12 以上を使います。`IVERILOG` は iverilog-uvm フォークの実行ファイルの絶対パスです。`v2020.3.2-1` を指定したまま実行すると、コンパイルエラーを再現できます。

```sh
python3 -m unittest discover -s tools -p 'test_*.py'
python3 tools/fetch_uvm.py --lock third_party/kirima-uvm-fix.lock
for seed in 1 73; do
  python3 tools/run_with_uvm.py --lock third_party/kirima-uvm-fix.lock \
    tools/run_iverilog.py --variant iverilog-uvm --iverilog "$IVERILOG" \
    --seed "$seed" --timeout 900 -j 1 \
    tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv
done
```

全件実行では [Nightly][workflow] のメモリ制限を確認してください。Linux の iverilog-uvm ジョブは `ulimit -v 4194304` でプロセスごとの仮想メモリを 4 GiB に制限しています。

## English

**Resume with [suite issue #5][follow].** Kirima UVM [fixed the package import and cyclic selection][fix] and closed [#2][iv] and [#3][xe]. The [December 31 Nightly][nightly] used v2020.3.2-1. On iverilog-uvm `d199cc16`, all 2,768 attempted tests stopped in the shared package and 61 required DPI. The [January 1 macOS verification][n5] recorded 2,576 matches, 192 failures and 61 unsupported tests. Xezim 0.11.8 recovered all [ten cases][cases] in a 194-test selection. Keep those results separate from the full Linux run on Xezim 0.12.0.

1. Check the [approved tools](docs/OPEN_SOURCE_TOOLS.md) and [release list][releases]. Once a release includes the fix, verify its provenance and digests and update the [fix-mode lock][lock]. Keep the [Accellera baseline][base] and expectations unchanged. For an unreleased build, follow the [library instructions][repro].
2. Run the [commands above](#commands) with Python 3.12 or later and `IVERILOG` set to the absolute path of the fork’s executable. The old lock reproduces the error. For full runs on Linux, keep the 4 GiB address space limit per process used by the iverilog-uvm job in [Nightly][workflow]. Check both seeds, the ten Xezim cases and tests matching only one library in each pair.
3. Verify the [published results][results]. Update both languages of the README and results notes, preserve earlier measurements and report the run and unsupported counts in [#5][follow].

[iv]: https://github.com/kurochan001/kirima-uvm/issues/2
[xe]: https://github.com/kurochan001/kirima-uvm/issues/3
[follow]: https://github.com/kurochan001/kirimasim-uvm-tests/issues/5
[grammar]: https://github.com/kurochan001/kirima-uvm/issues/2#issuecomment-8274526651
[fix]: https://github.com/kurochan001/kirima-uvm/commit/7fbe950cee3cd540babb88d8bf55af1569995469
[n5-ja]: https://github.com/kurochan001/kirima-uvm/blob/7fbe950cee3cd540babb88d8bf55af1569995469/checks/n5.ja.md
[n5]: https://github.com/kurochan001/kirima-uvm/blob/7fbe950cee3cd540babb88d8bf55af1569995469/checks/n5.md
[repro]: https://github.com/kurochan001/kirima-uvm/blob/7fbe950cee3cd540babb88d8bf55af1569995469/checks/n5.md#reproduction
[cases]: https://github.com/kurochan001/kirima-uvm/blob/7fbe950cee3cd540babb88d8bf55af1569995469/checks/n5-xezim.txt
[releases]: https://github.com/kurochan001/kirima-uvm/releases
[nightly]: https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53046942322
[results]: https://github.com/kurochan001/kirimasim-uvm-tests/tree/results
[lock]: third_party/kirima-uvm-fix.lock
[base]: third_party/uvm.lock
[workflow]: .github/workflows/nightly.yml
[merge]: tools/merge_seeds.py
[pair]: tools/check_uvm_pair.py
