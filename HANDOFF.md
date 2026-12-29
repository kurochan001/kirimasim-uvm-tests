# OpenCode 引き継ぎ

[English](#english)

2026-12-07：kirimasim シリーズのレビューが残したことは [docs/notes/claude-code-handoff-2026-12-07.ja.md](docs/notes/claude-code-handoff-2026-12-07.ja.md) にあります（English: [docs/notes/claude-code-handoff-2026-12-07.md](docs/notes/claude-code-handoff-2026-12-07.md)）。

## 2026-12-29 夜間実行と比較条件

[12月29日の Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595) では、スイート `d70d4cfe`、Accellera UVM 2020.3.2、kirimasim 0.7.5 で全2,829件中2,376件が一致し、392件が失敗しました。未対応61件はすべて DPI が必要で実行を見送ったテストです。[実測結果と条件](docs/results.ja.md#現在のスナップショット) · [開発ハンドオフ](docs/handoff.ja.md)

[12月27日の Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52051291157) は成功しましたが、報告の宣言が変わったため Verilator のタグ付き検査は固定の1件だけです。同日付の[全体 Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) は宣言を9件追加する前の `8af47fc7` で実行しています。

## 2026-12-16 Ghostのライブラリ方式とNightlyの更新

固定版UVM 2020.3.2、スイート `0ba1ef88` の全2,826件をシード1・73で再測定しました。各シードで2,432件通過、394件失敗。前回の「その他」96件のうち、実行条件を直した60件と意図したUVMエラーの報告内容を照合した33件が通過し、1件は現行台帳のAccellera UVM実装に入ります。残る2件はリソースの変更待ちとHDLのforce解除です。[結果と残件](docs/ghost-dual-handoff.ja.md#12月16日のライブラリ方式の再測定) · [測定手順](docs/testing.ja.md#ghost-を2シードで測定する) · ローカルの照合記録 `out/ghost-pinned-20261216-bVkcUn/audit.json`

## 2026-12-14 Lyra 3bdf49aeとUVM 2020.3.2の全件測定（WSL2への依頼）

12月13日に、固定版のUVMは2020.3.2になりました（`main`の`e68e039a`）。Nightlyのレポートにある Lyra の行は、12月5日に2020.3.1で測ったもので、`lyra (UVM 2020.3.1)`と表示されています。版の違いだけを見るため、12月5日と同じ実行ファイル（Lyra `3bdf49ae`を`bazel build -c opt //:lyra`でビルドしたもの、`version`は`build 118168e2a235`）で、全2,826入力を2020.3.2で測り直してください。条件は12月5日と同じで、既定のシードで1回、`--timeout 3600`、16並列です。期待値、タグ、原因の記録は変えません。

12月18日の追記：`main`のテストは2,829件になりました。測定は全2,829件で行ってください。版だけの違いを見る比較には、12月5日の後に加わった3件と、`:uvm:`と`:oracle:`以外の入力も変わった30件を除いた2,796件を使います。変わった30件は、`u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte`、`uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle`、`uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state`、`uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods`と、`uF/test_core_service_concrete_extension_must_implement_*`の26件です。

**12月29日の追記**　測定対象は全2,829件のままです。12月5日（`2c0bff25`）と `d70d4cfe` の比較では、上記の2,796件から[報告の許可条件](docs/testing.ja.md#時間単位とreportの宣言)が変わった9件を除くと、比較候補は2,787件です。ライブラリのlock、`:uvm:`、`:oracle:`、正規表現用のラッパーが参照するUVMの版の違いは除外して照合しました。このうち61件は両版とも Lyra の runner が DPI のため実行を見送るので、実行対象は2,726件です。[`run_lyra.py`](tools/run_lyra.py) のコンパイラ選択と内部エラー判定も変わりました。差をUVMの版に帰属させる前に、runner、C++コンパイラ、実行条件を揃えて確認してください。

WSL2では、次のとおりにしてください。`main`にはcommitもpushもしないでください。PRも作らないでください。

1. 測定に使うチェックアウトで`git pull --ff-only origin main`を実行し、`third_party/uvm.lock`の`version`が`2020.3.2`であることを確かめてから、`python3 tools/fetch_uvm.py`でUVM 2020.3.2を取得します。測定が終わるまで、このチェックアウトでは`git pull`をしないでください。
2. `sha256sum <Lyraの実行ファイル>`が`118168e2a235`で始まることを確かめます。違う場合や実行ファイルがない場合は、Lyraの`3bdf49ae`を`bazel build -c opt //:lyra`でビルドし直し、そのことと新しいSHA-256を`RUN.txt`に書きます。
3. 次のコマンドで測ります。12月5日は4時間40分かかりました。実行中は、`free -g`と`sudo dmesg -T | grep -i -E 'out of memory|oom-kill|killed process'`でメモリを時々確かめます。OOM killerの記録が出たら止めて、`-j 8`でやり直します。

```sh
out=out/uvm-2020.3.2; mkdir -p "$out"
python3 tools/run_lyra.py --lyra <Lyraの実行ファイル> --revision 3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d \
  -j 16 --timeout 3600 --json "$out/lyra-3bdf49ae-uvm-2020.3.2.json" > "$out/lyra.log" 2>&1
python3 -c 'import json, re, sys; p = re.compile(r"Killed|signal 9|out of memory|cannot allocate memory|timed out", re.I); print(sum(bool(p.search(r.get("reason", ""))) for r in json.load(open(sys.argv[1]))["tests"].values()))' \
  "$out/lyra-3bdf49ae-uvm-2020.3.2.json"
```

4. 最後のコマンドが出す件数（理由がメモリ不足か時間切れを示すテストの数）を`RUN.txt`に書きます。12月5日の記録は0件でした。記録に、ホームのパス、ユーザー名、ホスト名、`/mnt/c/Users`が含まれていないことを確かめます。1件でも含まれていたら、pushせずに止め、そのことだけを所有者に伝えてください（含まれていた文字列は書かないでください）。
5. 記録は書き換えずに、記録と`SHA256SUMS`、かかった時間と`-j`の値を書いた`RUN.txt`を持つ孤立したブランチ`transfer/uvm-2020.3.2-lyra`をpushします。このリポジトリは公開なので、ブランチがある間は記録も公開されます。どのworkflowもこのブランチでは動きません。Macで記録を取り込んだら、ブランチは消します。

```sh
grep -l -e "$HOME" -e "$(whoami)" -e "$(hostname)" -e /mnt/c/Users "$out/lyra-3bdf49ae-uvm-2020.3.2.json"   # 何か出たら止める
tmp=$(mktemp -d)/transfer
git worktree add --orphan -b transfer/uvm-2020.3.2-lyra "$tmp"
cp "$out/lyra-3bdf49ae-uvm-2020.3.2.json" "$tmp/"
(cd "$tmp" && sha256sum lyra-3bdf49ae-uvm-2020.3.2.json > SHA256SUMS \
  && printf 'elapsed: <時間>\njobs: -j <値>\nmemory or time-outs: <件数>\n' > RUN.txt \
  && git add . && git commit -m "Lyra 3bdf49ae with UVM 2020.3.2 for the Mac" \
  && git push origin transfer/uvm-2020.3.2-lyra)
git worktree remove "$tmp"
```

## 2026-12-14 GhostのUVM 2020.3.2での全件測定

- Macで、Ghostのライブラリ方式で`e68e039a`の全2,826入力をシード1・73で測りました。実行ファイル`bab5ba40edd9`、DPIライブラリ、プロファイルは12月4日と同じです。5,652試行は3件ずつ並行して3時間17分で終わり、異常終了・タイムアウトは0件でした。各シードで2,339件通過、487件失敗です。 [結果と比較](docs/ghost-dual-handoff.ja.md#12月14日のuvm-202032での全件測定)
- 12月4日から判定が変わったのは8件です。2020.3.2で固定版ライブラリの差分がなくなった6件が通過し、2020.3.2で変わったpre_abortの1件が失敗し、期待を更新した定数フィールドの1件が通過しました。
- 合算した記録をローカル実行として`results`ブランチに取り込み、レポートのGhostの行はこの測定になりました。測定の資料はMacの`out/ghost-main-20261213-uvm202032/`にあります。

## 2026-12-12 Verilator 5.054とUVM 2020.3.2の全件測定（WSL2）

所有者は、固定版のUVMを2020.3.1から2020.3.2へ移すことを決めました。その最初の段階として、所有者の判断で、WSL2のマシンでVerilator 5.054とUVM 2020.3.2を使い、2値のテスト2,818件をシード1と73で測りました。依頼の手順は[`67fe0f57`の時点のこのファイル](https://github.com/kurochan001/kirimasim-uvm-tests/blob/67fe0f573a854c23be6025df63d783135ca7f24b/HANDOFF.md)にあります。この記録はタグの根拠にはしていません。

- WSL2は測定を終え、`transfer/uvm-2020.3.2-verilator`（`ab578432`）をpushしました。2,818件のうち、一致は2,349件、`known`は466件、失敗は3件でした。失敗したのはタグのある3件で、`u05/test_field_op_rejects_combined_pack_unpack_flags`と`uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state`はシード1の出力が違い、`uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods`は`get_test_runner`がないためにビルドに失敗しました。
- 測定にかかった時間は8時間45分です。`-j`は、パート0が12、パート1〜19が16です。12月13日の02:15から06:05までは、Windows Updateによる再起動で止まりました。途中だったパート9の記録は残さず、同じループでパート9から続けました。記録とログには、メモリ不足や時間切れの跡はなく、測り直したパートもありません。
- まとめた記録では、24件の`known`の理由にローカルのチェックアウトの絶対パスが入っていました。WSL2はpushを止め、所有者の承認を得てから、`tests/`と`third_party/`の前の部分だけを削りました。判定と入力の指紋は変えていません。書き換える前の記録は、WSL2の`out/uvm-2020.3.2/`に残しています。12月13日から、runnerは理由からチェックアウトのパスを除いて記録します。
- `known`のビルド失敗141件のうち61件は、UVMのDPIの関数が見つからないリンクのエラーで、理由にはこのホストのリンカーの名前（`mold`）が入っています。
- Macで2020.3.1の結果と比べると、10件の結果が変わりました。9件は版の違いによるもので、6件は2020.3.2で直った差分、3件は上の失敗です。残る1件（MAMの`u18/test_mam_greedy_fresh_low_history_89`）は、どちらの版でも同じシードで一致し、別のシードで違うテストです。これを受けて、12月13日に固定版を2020.3.2に移しました（[履歴](docs/history.ja.md#2026-12-13-固定版のuvmを202032へ移す)）。GhostとLyraは、2020.3.2で測り直します。

## 2026-12-06 kirimasim 5fc42115の全件測定

- kirimasimの `main` の先頭 `5fc42115` をMac上で `release` presetでビルドし、`27f6eee4` の全2,826入力を0.5.0と同じ条件で測りました。実行時一致2,171件、期待したコンパイル拒否99件、失敗386件、未対応170件で、段階ごとの件数まで0.5.0と同じです。4並列で16分でした。 [全件測定](docs/kirimasim-stages.ja.md#kirimasim-5fc42115のソースからの全件測定)
- [共通2,822入力の比較](docs/results.ja.md#共通2822入力の比較)には、0.5.0と同じ件数の `5fc42115` を載せています。WSL2の `out/issue1/figure.py`（ローカル）は当時の図を0.5.0の行で描きます。
- ビルドは `out/kirimasim-main-5fc42115/`、測定は `out/kirimasim-targeted-5fc42115/` にあります（どちらもローカル）。

## 2026-12-05 Lyraの全件測定

- Lyra `3bdf49ae` の全2,826入力を、`bazel build -c opt //:lyra` でビルドした実行ファイルで測りました。既定シードの1回で、実行時一致2,260件、期待したコンパイル拒否99件、失敗400件、未対応67件です。16並列で4時間40分でした。READMEの比較図と表、results、testing、historyを日英で更新しました。 [結果](docs/results.ja.md#icarus-verilogとlyraの比較測定)
- LyraのREADMEの `bazel build //:lyra` はBazelの既定のモード `fastbuild` でビルドし、段階0のビルドが同じ負荷の下で510秒でした（`-c opt` は95秒）。その実行ファイルで始めた測定は912件で止めました。912件の判定と理由は `-c opt` と同じです。記録は `out/issue1/lyra-opt-full.json`（ローカル）、止めた測定の記録は `out/issue1/lyra-full/`（ローカル）です。
- Issue #1は12月6日（UTCでは12月5日18:03）に完了としてクローズしました。Lyraの結果はIssueにコメントしていません。

## 2026-12-05 kirimasim 0.5.0の全件測定

- リリース版0.5.0のcommit `f4013f2c`（GitHubの `main` にある「Release kirimasim 0.5.0」）を `release` presetでビルドし、`2c0bff25` の全2,826入力を `56bf484f` と同じ条件で測りました。実行時一致2,171件、期待したコンパイル拒否99件、失敗386件、未対応170件です。8並列で18分でした。 [0.5.0の全件測定](docs/kirimasim-stages.ja.md#kirimasim-050リリース版の全件測定)
- READMEの比較図では、`56bf484f` の行を0.5.0に置き換えました。図を描き直す `out/issue1/figure.py`（ローカル）も、同じ置き換えをします。

## 2026-12-05 Issue #1 のWSL2での測定

下の「引き継ぎ（WSL2）」の手順1〜6を、x86-64のUbuntu 24.04で実行しました。スイートは `2c0bff25` で、テストの入力は `de9c9a8a` と同じです。結果と条件は [results](docs/results.ja.md#icarus-verilogとlyraの比較測定) にまとめました。

| ビルド | 段階0 | 代表31件 | 全2,826入力 |
| --- | --- | --- | --- |
| iverilog-uvm `ab8fcba08ac9`（Z3 4.8.12） | 通過 | シード1・73とも31件通過 | 両シードで実行時一致2,244件、期待したコンパイル拒否2件、失敗519件、未対応61件 |
| Icarus Verilog master `df626f7be8b8` | 未対応 | 31件すべて未対応 | 未対応2,826件 |
| Icarus Verilog 13.0（タグ `v13_0`） | 失敗 | 31件すべて失敗 | 失敗2,765件、未対応61件 |
| Lyra `3bdf49ae8016`（`-c opt`） | 通過 | 31件通過 | 既定シードで実行時一致2,260件、期待したコンパイル拒否99件、失敗400件、未対応67件 |

- Macの暫定結果と、段階0と代表31件の判定は同じでした。フォークのシード指定と、読み込むファイルが固定版UVMとテストだけであることも、このビルドで確かめ直しました。
- `tools/run_lyra.py` を実物で確かめて直しました。`--cxx` をリンクの先の名前で起動してリンクに失敗する誤りがあり、この版のLyraに `--version` はなく、失敗の終了コードはどれも1でした。確かめた内容は [testing](docs/testing.ja.md#lyra) にあります。
- Lyraの全件は、`out/issue1/launch_lyra_opt.sh` で48件ずつの記録を `out/issue1/lyra-opt-full/` に置いて測り、`out/issue1/merge.py lyra-opt-full` で合算し、`tally.py` と `figure.py` でREADMEの図と表を作りました。`out/issue1/` のスクリプトはこのホストだけにあるローカルのもので、リポジトリには入っていません。
- この種の測定では、ホストを守る設定を先に入れます。`out/issue1/guard.sh` が、core dumpの無効化、プロセスごとのアドレス空間の上限、メモリ上の一時ディレクトリを設定し、効いていなければ起動しません。上限なしでは、iverilog-uvmの `vvp` が3件のテストでメモリを70 GB以上使いました。WSL2では、異常終了したプロセスのdumpがWindows側のドライブに書かれます。
- iverilog-uvmの全件の結果は、12月5日にフォークのメンテナーのコメントへの返信として[Issueに書きました](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1#issuecomment-7431736177)。CIへの追加（Issueの手順4）は、手動のworkflowである[Compare](.github/workflows/compare.yml)として12月5日に入れました。iverilog-uvmの代表31件を両シードで実行し、[最初の実行](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/47492798698)は成功しました。その後、Issue #1はLyraの結果をコメントせずに、完了としてクローズしました。

## 2026-12-05 Issue #1 の引き継ぎ（WSL2）

[Issue #1](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1) は、Lyra、iverilog-uvm、公式のIcarus Verilogを比較対象に加える提案です。Macでは段階0と代表31件まで確認しましたが、全件測定は2回とも途中で止まりました。LyraはApple silicon上のx86-64 Linuxでbuildが完了しませんでした。以降はx86-64のWSL2（Ubuntu 24.04）で進めます。Macの `out/` は引き継げないため、必要な事実をこの節に記録します。

### Macでの確認結果（暫定）

条件はスイート `de9c9a8a`、固定版UVM 2020.3.1（`78c06547a2a0`）、`UVM_NO_DPI`、時間単位 `1ns/1ps` です。代表31件は、コミット前の下書きのランナーで測りました。判定規則は確定版と同じですが、公開する結果は確定版のランナーで取り直します。

| ビルド | 由来 | 段階0 | 代表31件 |
| --- | --- | --- | --- |
| iverilog-uvm `ab8fcba08ac9` | dsellerbrock/iverilog-uvm。`--enable-libveriuser` でビルドし、z3 5.3.1を使用 | 通過 | シード1・73とも31件通過 |
| Icarus Verilog 14.0 devel `df626f7be8b8` | steveicarus/iverilogのmaster | 未対応。`uvm_object_globals.svh:707` で `sorry: Unpacked structs not supported.`。`-g2017` と `-g2023` でも同じ | 31件すべて同じ理由で未対応 |
| Icarus Verilog 13.0 | Homebrewのbottle（`v13_0`） | 失敗。`uvm_svcmd_dpi.svh:81` で構文エラー | 31件すべて同じ理由で失敗 |
| Lyra `3bdf49ae8016` | hankhsu1996/lyra | 未測定 | 未測定 |

- フォークの `+ntb_random_seed=N` は、シード1と73で `$urandom` と `randomize()` の値を変え、同じシードでは同じ値を返しました。公式版にはシードを指定するoptionの記載がないため、既定のシードで1回だけ測ります。
- `iverilog -M` で読み込まれた169ファイルを確認しました。固定版UVM、時間単位のファイル、テスト本体だけで、フォークの同梱UVMは読んでいません。
- 中断した全件測定の途中経過では、コンパイル拒否を期待するテストの多くが失敗しました。`:expected_stderr_regex:` は `ファイル:行:列:` を求めますが、Icarus Verilogの診断には列番号がありません。正しい行で拒否しても失敗になります。期待値は変えずに、テストファイル内で拒否した件数と、位置の書式が一致しない件数を分けて報告します。
- Lyraは、QEMUのユーザーモードではLLVMのclangとllvm-arが断続的にsegfaultしました。同じコマンドを手で繰り返すと成功しました。Rosetta 2ではメモリが不足しました。どちらもLyraの不具合とは判断していません。

### WSL2での手順

1. Ubuntu 24.04（x86-64）に、Python 3.10以降、git、Icarus Verilogのビルドに使うautoconf、gperf、flex、bison、g++、makeを入れます。フォークが使うZ3などは、そのREADMEに従います。Lyraには、bazelisk、libstdc++ 13.2以降の `clang++` または `c++`、16 GB以上のメモリが必要です。
2. スイートを取得して `python3 tools/fetch_uvm.py` を実行し、3つのIcarus系を `out/` の下でソースからビルドします。13.0はタグ `v13_0` を使います。各ビルドのコミット、configureの引数、`iverilog -V` を記録します。GPL・LGPLの実装ソースは読まず、READMEと文書だけを参照します。
3. `tools/run_iverilog.py` で、段階0、代表31件、全件の順に測ります。iverilog-uvmはシード1・73、公式版は既定のシードです。全件は `-j 4 --timeout 900` を目安にします。
4. Lyraを `bazel build //:lyra` でビルドし、`tools/run_lyra.py` を段階0の1件で確かめます。このランナーは、Lyraの文書とcommand-lineのソース（Apache-2.0 WITH LLVM-exception）から書いたもので、実物では動かしていません。`lyra build` の `--cxx`、`--cache-dir`、`-o`、`--timescale`、`--single-unit`、`-I`、`-D`、`--top`、`--version` と、終了コード（設計の拒否が1、コンパイラ自身の失敗が2）を確認します。違う点があればランナーと単体テストを直してから測り、[testingガイド](docs/testing.ja.md#icarus-verilog)にLyraの節を加えます。Lyraにはシードを指定するoptionの記載がありません。
5. 集計では、実行時一致と期待したコンパイル拒否を分け、失敗、未対応、未測定と区別します。iverilog-uvmは両シードで一致した場合だけ一致に数え、シード間の差は別に記録します。
6. 当時の[比較表](docs/results.ja.md#共通2822入力の比較)は、UVM 2020.3.1の共通2,822入力で集計しました。全2,826入力から除いたのは、追加した2件と、診断の期待を更新した2件です。`u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte`、`u19/test_reg_predictor_three_word_reads_complete_in_address_order`、`uB/test_callback_macro_method_signature_arity_82`、`uB/test_field_macro_constant_property_is_not_a_legal_data_operation_argument` の4件です。測れなかったツールは「未測定」と示し、0%や失敗として描きません。
7. README、results、testing、historyを日英で更新します。項目ごとにコミットし、Checkと同じ検査をローカルで通してからpushします。Issueへのコメントは、ユーザーに確認してから行います。CIへの追加（Issueの手順4）は、手動のworkflowであるCompareとして済んでいます。

```sh
python3 tools/fetch_uvm.py
uvm=out/iverilog-uvm-ab8fcba0/install/bin/iverilog
python3 tools/run_iverilog.py --variant iverilog-uvm --iverilog "$uvm" --seed 1 \
  --json out/issue1/iverilog-uvm-stage0-seed-1.json \
  tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv
for seed in 1 73; do
  python3 tools/run_iverilog.py --variant iverilog-uvm --iverilog "$uvm" --seed "$seed" -j 4 \
    --json "out/issue1/iverilog-uvm-short-seed-$seed.json" $(python3 tools/kirimasim_stages.py short --upto 6)
done
python3 tools/run_iverilog.py --variant icarus \
  --iverilog out/icarus-master-df626f7b/install/bin/iverilog -j 4 --timeout 900 \
  --json out/issue1/icarus-master.json
```

## 2026-12-04の再開

2026-12-03夜から12-04朝までの記録です。テストスイート側はレビュー修正とREADMEの最初のSVG追加まで `main` に反映済みです。朝の更新では、kirimasim本体が固定版Accellera UVM 2020.3.1で段階0を通過した測定点を日英READMEに追加しました。

### テストスイートの確定結果

- `dd7f5654` でレビュー指摘5件を修正しました。`fd849dc3` で、UbuntuのVerilator内部障害を該当する再現ケースで照合できるようにしました。`1b003efc` で日英READMEに段階0の推移とシミュレータ比較を追加しました。[レビュー修正](https://github.com/kurochan001/kirimasim-uvm-tests/commit/dd7f5654) · [Ubuntuでの確認条件](https://github.com/kurochan001/kirimasim-uvm-tests/commit/fd849dc3) · [段階0の推移](README.ja.md#uvm対応の進捗)
- GitHub Actionsの全体Regressionは24ジョブすべて成功しました。最新のCheckも成功し、`1b003efc` が差分CIの比較基準として取得できることを確認しました。[全体Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/46984515147) · [最新Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/47108485152)
- ローカルは単体テスト297件、既知差の再現9件、通常Verilator 2,344件、コマンドラインDPI 20件、regex-DPI 26件が通過しました。HDL-DPIは38件中37件が通過し、残る1件はアクセス不能なHDLパスを固定版UVMが読み取って `UVM_ERROR` を出す既知差です。シード1・73で再現し、自動監視は完了しました。ローカル回帰（`out/repository-review-fix/regression-progress.json`） · シード73のHDLログ（ローカル、`out/repository-review-fix/hdl-known-seed-73/run.stdout`）

### kirimasim本体のUVM対応

- 12月3日の測定点 `0084490e` では、段階0のSIR検証で内部エラーが22件出ました。タスク内の `semaphore.get()` の最小例は修正後のビルドで通過しました。段階0のログ（ローカル、`out/readme-uvm-progress/stage-0.stderr`） · 最小例（ローカル、`out/repository-review-fix/kirimasim-p53-check/semaphore/task-get.sv`）
- `eaa85cbd` でSIR内部エラーは10件に減りました。12月3日夜の `9a7a8f6d` をシード1・DPI無効で再測定しても、段階0と段階1の代表各1件で同じ結果でした。各テストで `unrelated virtual slot has an implementation` が10件、終了コードが3、`UT:` 出力が0行でした。夜の再測定（ローカル、`out/readme-uvm-progress/followup-9a7a8f6d/summary.json`）
- 12月4日の公開測定では、Releaseビルド `82056b45` で7段階の代表31件がすべて通過しました。シード1・73、`vm`・`native` の4設定で計124試行です。このスイートのコミットは `1b003efc` で、DPIは無効です。[代表テストの測定記録](docs/kirimasim-stages.ja.md#12月4日の開発ビルドと短いセット)
- ローカルの `d9d77154` でも124試行がすべて通過しました。ソースからの実行32試行と、固定コピーで検証済みSIRから実行した92試行です。段階0を両方式で照合した4試行も一致しました。ローカルの再測定（`out/kirimasim-uvm-20261204/pinned/sir-replay/results.json`）
- 全出力比較で、報告元の絶対パスと実行ディレクトリからの相対パスを同じ表記に揃えるよう修正しました。Verilator 5.054とkirimasim `d9d77154` で、段階0とreport serverの全出力が一致しました。比較結果（ローカル、`out/kirimasim-uvm-20261204/full-output/comparison-d9d77154.json`）

### 12月4日の追加検証

- Ghostのライブラリ方式で、失敗記録493件を2つの固定ビルドで再検証しました。各ビルドでシード1・73の通常986試行とstrict 96試行が完了し、判定・終了コード・観測・原因判定用の診断が一致しました。診断設定に関するstrictの試行は全件通過し、新規Bug Issueは0件です。 [原因と再検証](docs/ghost-dual-handoff.ja.md#11月30日から12月4日までのライブラリ方式の再検証)
- 新しい48ビットレジスタの読み出し検査は、到着順を変えた連続2回の読み出しで、3ワードが揃った時点のミラー更新と通知を確認します。GhostとVerilatorで両シードとも通過しました。 [検査と測定結果](docs/history.ja.md#2026-12-04-到着順を変えた3ワードのレジスタ読み出し)
- `d9d77154` を表示するローカルビルドで、`f074787f` の全2,824入力を固定版UVM・DPI無効で測定しました。実行ファイルの指紋を照合し、開発中の `randc` 対応が入ったビルドと確認しています。ファクトリ出力4件のランナー修正後の再実行を反映すると、実行時の一致2,156件、期待したコンパイル拒否99件、失敗385件、未対応184件です。`f4010fe9` との全件照合で判定と観測行が異なったのは `randc` の1件だけでした。 [ビルドの由来と全件の比較](docs/kirimasim-stages.ja.md#12月4日のソース測定) · 全件記録（ローカル、`out/kirimasim-uvm-main-d9d77154/result.json`） · 全件の照合（ローカル、`out/kirimasim-targeted-f4010fe9/comparison-d9d77154.json`）
- 登録解除の2件で `foreach` 中の連想配列削除を切り分けました。隔離したUVMで走査後に削除するとkirimasimで通過し、元の2件は後続Ghostビルドでも両シードが通過しました。 [再現と対照実験](docs/kirimasim-stages.ja.md#マップの登録解除と連想配列の走査)
- kirimasim本体の `90d23767` で代表6件を再実行し、判定と診断が `d9d77154` と一致しました。 [mainでの追試](docs/kirimasim-stages.ja.md#kirimasimのmainでの追試)
- 本体 `f4010fe9` でスイート `cf7a6fbb` の2,826入力の測定が完了しました。実行時一致2,156件、期待したコンパイル拒否99件、失敗385件、未対応186件です。READMEでは4つの測定で入力指紋が一致する2,824件を比較しました。代表31件の全124試行もソースから実行して通過しました。 [段階別の全件結果](docs/kirimasim-stages.ja.md#kirimasim-f4010fe9のソースからの全件測定)
- Ghostのライブラリ方式はスイート `8c78e3b2` の全5,652試行を完了しました。その後の定数フィールド1件の個別再測定を反映し、現行2,826入力は各シード2,334件通過、492件失敗です。12月2日と入力指紋が一致する2,822件は、両シードですべて判定が一致しました。異常終了・タイムアウト・新規Bug Issueは0件です。 [最新の全件再測定](docs/ghost-dual-handoff.ja.md#12月4日のライブラリ方式の全件再測定) · 現行の原因別記録（ローカル、`out/ghost-main-20261204/current-failures.json`）
- `5f1b021a` の2,826入力は、固定したpyslang 12.1.0で既存の例外91件を含めて全件確認し、新たな問題は0件でした。Ghostの `--uvmhome` に固定版の `src` を指定できるよう更新し、Pythonの単体テスト306件と、Ghostのパッケージ読み込みを両シードで確認しました。 全件のpyslang記録（ローカル、`out/slang-main-5f1b021a/result.json`） · [Ghostのランナー修正](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c1cfb798)
- kirimasim `10d5be86`（0.4.1の開発ビルド）で、`c1cfb798` の全2,826入力のソース測定が完了しました。実行時一致2,157件、期待したコンパイル拒否99件、失敗384件、未対応186件です。`f4010fe9` で修正した期待の個別再実行も照合に用い、全件の判定と観測行が一致しました。代表31件も全124試行が通過しました。 [全件測定](docs/kirimasim-stages.ja.md#kirimasim-10d5be86のソースからの全件測定)
- 公開mainの `56bf484f` を変更のない作業ツリーからReleaseでビルドし、`37c5306e` の全2,826入力を測定しました。実行時一致2,158件、期待したコンパイル拒否99件、失敗384件、未対応185件です。`10d5be86` からの変化は、`randc` の検査1件が未対応から通過に変わったことだけでした。代表31件も全124試行が `10d5be86` と一致しました。12月4日に、READMEの比較図をこのビルドに更新しました（比較表には12月6日の `5fc42115` を掲載）。 [全件測定](docs/kirimasim-stages.ja.md#kirimasim-56bf484fのソースからの全件測定) · [共通入力の比較](docs/results.ja.md#共通2822入力の比較) · ビルドの由来（ローカル、`out/kirimasim-main-56bf484f/binary.json`）

### 次回の測定手順

1. ビルド時に作業ツリーのコミットと追跡済みファイルの変更を記録します。測定前に実行ファイルの `--version` とSHA-256を確認します。段階0が通ったら段階1の代表と短いセットに広げます。長い測定では実行ファイルを `out/` に複製します。入力と固定ライブラリを揃え、終了コード・最初の診断・`UT:` 出力を保存します。 [段階と短いセット](docs/kirimasim-stages.ja.md)
2. 仮想メソッド表の診断が残る場合は、パラメーター付きの `uvm_registry_common` と `uvm_resource` の特殊化が持つスロットと宣言元クラスを確認します。既存のLLDB記録にはクラス名と `initialize`、`get_type_name`、`do_read` などのスロット名があります。クラス名とスロットの記録（ローカル、`out/repository-review-fix/kirimasim-p53-check/stage-0-class-names.log`）
3. 日英READMEの[進捗図](README.ja.md#uvm対応の進捗)は同じ段階0テストの推移を示します。シミュレータ別の全件比較は[夜間実行の結果](README.ja.md#夜間実行の結果)で自動更新します。

```sh
kiri_src=../kirimasim-issue-sync-task-waits
exe="$kiri_src/build/release/src/driver/kirimasim"
rtk proxy git -C "$kiri_src" rev-parse HEAD
rtk proxy git -C "$kiri_src" status --short --branch --untracked-files=no
rtk proxy "$exe" --version
rtk proxy shasum -a 256 "$exe"
rtk proxy python3 tools/run_kirimasim.py --kirimasim "$exe" \
  --json out/kirimasim-resume-stage-0.json \
  tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv
```

Ghostの調査を再開する場合はライブラリ方式を使います。Ghost固有と確認した差分は、Ghostの非公開Issueを照合してから起票します。この節の `out/` は同じ作業環境に保存された測定資料です。[Ghost失敗の調査手順](docs/testing.ja.md#ghostの失敗を調べる)

## 2026-12-02までの記録

**テストスイートの開発**。メモリ再設定後に選ばれる割り当て先、領域境界でのアクセス、独自フロントドアを通したバースト書き込みを検査しました。別ファイルに定義したパラメーター付きクラスでは、指定の型とパスが揃ったときにファクトリが置換型を作ることを確認しました。広幅レジスタの読み出しでは、最終ビートだけが失敗すると固定版UVMがミラー値を更新することを確認しました。 [読み出しの失敗ビート](docs/history.ja.md#2026-12-02-広幅レジスタ読み出しの失敗ビート) · [割り当て先](docs/history.ja.md#2026-12-02-再設定後の割り当て先の選択) · [領域境界](docs/history.ja.md#2026-12-02-メモリ領域の直後にある位置) · [バースト書き込み](docs/history.ja.md#2026-12-02-メモリ領域のバーストを記憶モデルへ書き込む検査) · [ファクトリ](docs/history.ja.md#2026-12-02-別ファイルに定義したパラメーター付きクラスのファクトリ置換) · [残作業と優先候補](docs/handoff.ja.md#残作業と優先候補)

**kirimasim 0.4.0**。固定版UVMで当時の2,824入力を測定しました。2,588件で `uvm_object_wrapper` の未対応に到達し、99件は期待どおりコンパイル時に拒否されました。0.2.1と照合した2,818件は判定と診断がすべて一致しました。 [立ち上げ段階別の結果](docs/kirimasim-stages.ja.md#kirimasimの現在の記録の段階別の内訳)

**Ghostのライブラリ方式**。12月2日夜の全件測定と、新しい予測器テストの個別測定を合算しました。各シードで2,331件通過、493件失敗です。 [12月2日の比較基準](docs/ghost-dual-handoff.ja.md#11月30日から12月4日までのライブラリ方式の再検証) · [失敗調査の手順](docs/testing.ja.md#ghostの失敗を調べる)

以下は11月26日のライブラリ方式の再測定記録です。

2026-11-27 更新。Ghost のライブラリ方式と通常の SystemVerilog で見つかった不具合の調査を、ここから再開できます。UVM は固定版の Accellera UVM を使います（2026年12月13日から2020.3.2、それまでは2020.3.1）。ほかの開発作業の再開手順もあります。 [日本語の開発ハンドオフ](docs/handoff.ja.md#再開と基本確認) · [English development handoff](docs/handoff.md#resume-and-verify)

## 最初に確認すること

1. 測定に使った作業ディレクトリで `out/library-retest-20261126/STATUS.ja.md` の「再開時に優先する確認」を開きます。起票先、再現コード、ログ、判定根拠は同じディレクトリの `triage-index.json` にも記録しています。このページに書いた `out/` のパスは、同じ作業環境に保存された測定資料で、GitHubや新しいcloneにはありません。
2. 固定ビルド `candidate-2158` の全2,794件、シード1・73の計5,588試行が完了しました。両シードとも2,311件通過、483件失敗でした。11月25日の第7周と入力指紋が全件一致し、判定・理由の変化は0件でした。 全件比較（ローカル、`out/library-retest-20261126/candidate-2158/baseline-comparison.json`）
3. 比較元は `out/library-retest-20261125-16h/rounds/07-20261125-175528/` です。次回も入力指紋が一致するケースを照合し、旧ビルドで通過し新ビルドで失敗したケースを優先します。最初の観測差分、終了コード、実行条件を取り、固定版UVMの実装と適用可能な参照シミュレータで確認します。起票前に既存Issueを照合します。
4. 新しい固定ビルド `b7abb6b0569f` では、#3857〜#3865 の最小例が通常・厳格モードと、固定版UVMライブラリ方式の通常・厳格モードでシード1・73の全72試行に一致しました。GitHubでは9件ともクローズ済みです。関連するバックドア4例の最終値はVerilatorと一致し、3例では呼出し履歴の差分が残ります。 試行別結果（ローカル、`out/library-retest-20261126/build-b7abb6b0569f/targeted/summary.json`） · バックドアの比較（ローカル、`out/library-retest-20261126/STATUS.ja.md#既存台帳を使った差分確認`）
5. 失敗483件の原因判定を記録しました。`b7abb6b0569f` で全件を再実行し、両シードの966試行を保存しました。バックドア3件の履歴およびモジュール変数の更新欠落は、Ghostの非公開Issue #3866 にまとめて起票しました。`1c879c613` で修正され、元の3件は両シードで Verilator と全観測行が一致しました。 検証台帳（ローカル、`out/library-retest-20261126/triage-483/findings.json`） · 監査結果（ローカル、`out/library-retest-20261126/triage-483/audit-status.json`）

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
- 過去に失敗した通常のSystemVerilog 137件は、固定ビルド `b7abb6b0569f` で両シードとも15件通過、122件差分でした。最初の追試で通過した6件に加え、#3859〜#3864 に関係する9件が通過しました。 シード別の比較（ローカル、`out/library-retest-20261126/build-b7abb6b0569f/ordinary-sv/comparison.json`）
- FIFO の `update()` と読み出しは、独自frontdoorの対照で Ghost と Verilator 5.054 の両シードが一致しました。2件の `set()` に対して4回書き込む結果は、`write()` が仮想 `set()` を呼ぶ固定版UVMの実装と一致します。 再現コード（ローカル、`out/library-retest-20261126/repro/inspect_fifo_update_read_frontdoor.sv`）
- メモリ割当ての履歴依存の期待は参照シミュレータでも変動しました。バリアの `reset(0)` で古い待機者が残るのは、固定版UVMがイベントを作り直す実装と一致します。再現と判断の根拠は同じ `STATUS.ja.md` にあります。

別のチェックアウトでは、版管理下の再現コードとGhostの実行ガイドから再開できます。 [再現コード](docs/repro/2026-11-25/) · [ライブラリ方式の実行手順](docs/testing.ja.md#ghost)

## English

**Nightly and comparison conditions (December 29, 2026).** In the [December 29 Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595), kirimasim 0.7.5 with Accellera UVM 2020.3.2 matched 2,376 of 2,829 tests at `d70d4cfe`. There were 392 failures. All 61 unsupported cases were skipped because they need DPI. [Measurements and conditions](docs/results.md#current-snapshot) · [Development handoff](docs/handoff.md)

The [December 27 Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52051291157) passed. A change to the report declarations limited its tagged Verilator selection to one fixed canary. The [full Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) dated the same day used `8af47fc7`, before nine tests gained declarations.

**Ghost library-mode retest (December 16).** At seeds 1 and 73, Ghost passed 2,432 of 2,826 tests on suite `0ba1ef88` with UVM 2020.3.2. Of the 96 previous “other” failures, 60 matched with corrected runner options, 33 matched after checking the intended reports and one now counts as an Accellera UVM implementation difference. Resource modification and HDL force release remain open. [Results and follow-up](docs/ghost-dual-handoff.md#december-16-library-mode-retest) · [Run instructions](docs/testing.md#running-ghost-at-two-seeds)

**Request to WSL2: Lyra 3bdf49ae with UVM 2020.3.2 (December 14).** Since December 13 the pinned UVM is 2020.3.2 (`main` at `e68e039a`). The Lyra row of the Nightly report is the December 5 run with 2020.3.1, shown as `lyra (UVM 2020.3.1)`. To see the change of the release alone, the request is to run all 2,826 inputs again with 2020.3.2 and the executable of December 5 (Lyra `3bdf49ae` built with `bazel build -c opt //:lyra`, version `build 118168e2a235`), under the conditions of that run: the default seed once, `--timeout 3600` and 16 tests at a time. The expectations, tags and cause record stay unchanged. Added on December 18: `main` now has 2,829 tests, so the run covers all 2,829. The comparison of the releases alone uses 2,796 of them, without the three tests added since December 5 and the 30 whose inputs changed beyond `:uvm:` and `:oracle:`, which the Japanese section names. The steps are in the Japanese section above: update the checkout and fetch 2020.3.2, check the SHA-256 of the executable, run `tools/run_lyra.py` while watching memory, check the record for memory errors, time-outs and local paths, and push it unchanged on the orphan branch `transfer/uvm-2020.3.2-lyra` with `SHA256SUMS` and `RUN.txt`, without committing to `main`. The Mac imports it and then deletes the branch.

**Lyra comparison update (December 29).** Still select all 2,829 tests. Of the 2,796 cases identified above, nine changed [report permissions](docs/testing.md#time-unit-and-report-declarations) between December 5 (`2c0bff25`) and `d70d4cfe`, leaving 2,787 comparison candidates. This comparison disregards the library lock, `:uvm:`, `:oracle:` and the UVM version referenced by the regex wrapper. The Lyra runner skips the same 61 DPI cases in both releases, leaving 2,726 cases to run. [`run_lyra.py`](tools/run_lyra.py) also changed how it selects the compiler and detects internal errors. Match the runner, C++ compiler and execution settings before attributing a difference to the UVM release.

**Ghost with UVM 2020.3.2 (December 14).** On the Mac, Ghost ran all 2,826 inputs of `e68e039a` in library mode at seeds 1 and 73, with the executable `bab5ba40edd9`, the DPI library and the profiles of December 4. The 5,652 trials took 3 hours 17 minutes, three at a time, with no crash or timeout, and each seed had 2,339 passes and 487 failures. Eight verdicts changed from December 4: the six tests whose pinned-library differences 2020.3.2 removed pass, the order of the pre-abort callbacks, which 2020.3.2 changed, fails, and the revised constant-field fixture passes. The merged record is imported into the `results` branch as a local run, and the report's Ghost row is this run. The evidence is in `out/ghost-main-20261213-uvm202032/` on the Mac. [Results and comparison](docs/ghost-dual-handoff.md#december-14-full-sweep-with-uvm-202032)

**Verilator 5.054 with UVM 2020.3.2 on WSL2 (December 12).** The owner decided to move the pinned UVM from 2020.3.1 to 2020.3.2. As its first stage, the WSL2 machine, which the owner chose, ran the 2,818 two-state tests with Verilator 5.054 and UVM 2020.3.2 at seeds 1 and 73; the steps of the request are in [this file at `67fe0f57`](https://github.com/kurochan001/kirimasim-uvm-tests/blob/67fe0f573a854c23be6025df63d783135ca7f24b/HANDOFF.md). The record is not evidence for a tag. WSL2 pushed `transfer/uvm-2020.3.2-verilator` (`ab578432`): of the 2,818 tests, 2,349 match, 466 are `known` and 3 fail. The three are tagged tests whose result changed with 2020.3.2: `u05/test_field_op_rejects_combined_pack_unpack_flags` and `uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state` differ in their output on seed 1, and `uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods` fails to build because `get_test_runner` is missing. The measurement took 8 hours 45 minutes, with `-j 12` for part 0 and `-j 16` for parts 1 to 19; a restart by Windows Update stopped it from 02:15 to 06:05 on December 13, the record of the unfinished part 9 was not kept, and the same loop went on from part 9. No record or log shows a lack of memory or time, and no part was measured again. The reasons of 24 `known` tests contained the absolute path of the local checkout, so WSL2 stopped the push; with the owner's approval, only the part before `tests/` or `third_party/` was removed, leaving the verdicts and input fingerprints unchanged, and the record as merged stays in `out/uvm-2020.3.2/` on WSL2. Since December 13 the runners record reasons without the path of the checkout. 61 of the 141 `known` build failures are link errors on UVM DPI functions, whose reasons name this host's linker, `mold`. Compared on the Mac with the 2020.3.1 results, 10 results changed: 9 come from the release, 6 differences that 2020.3.2 fixes and the 3 failures above, and the MAM test `u18/test_mam_greedy_fresh_low_history_89` matches at the same seeds with either release and differs at others. On December 13 the pinned release moved to 2020.3.2 ([history](docs/history.md#2026-12-13-the-pinned-uvm-moves-to-202032)); Ghost and Lyra are measured again with it.

**kirimasim 5fc42115 (December 6).** The head of kirimasim `main`, `5fc42115`, was built on the Mac with the `release` preset and ran all 2,826 inputs of `27f6eee4` under the conditions of the 0.5.0 run: 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported, the counts of 0.5.0 in every stage, in 16 minutes with 4 at a time. The [shared-input comparison](docs/results.md#comparison-on-2822-shared-inputs) lists `5fc42115` with the same counts as 0.5.0. The original script `out/issue1/figure.py` (local, on WSL2) draws the 0.5.0 row. The build is in `out/kirimasim-main-5fc42115/` and the run in `out/kirimasim-targeted-5fc42115/` (both local). [5fc42115 full run](docs/kirimasim-stages.md#kirimasim-5fc42115-full-source-run)

**Lyra over every input (December 5).** Lyra `3bdf49ae` ran all 2,826 inputs with an executable built by `bazel build -c opt //:lyra`, once with the default seed: 2,260 runtime matches, 99 expected compiler rejections, 400 failures and 67 unsupported, in 4 hours 40 minutes with 16 at a time. The README figure and table, results, testing and history are updated in both languages. The `bazel build //:lyra` of Lyra's README builds in Bazel's default mode `fastbuild`; under the same load its build of the stage 0 test took 510 seconds, against 95 for `-c opt`. A run with that executable was stopped after 912 tests, whose verdicts and reasons are the same as with `-c opt`. The record is `out/issue1/lyra-opt-full.json` (local), and that of the stopped run is `out/issue1/lyra-full/` (local). Issue #1 was closed as completed on December 6 (December 5, 18:03 UTC), without a comment on the Lyra results. [Results](docs/results.md#icarus-verilog-and-lyra-comparison)

**kirimasim 0.5.0 release (December 5).** The release commit `f4013f2c` ("Release kirimasim 0.5.0" on `main`) was built with the `release` preset and ran all 2,826 inputs of `2c0bff25` under the conditions of the `56bf484f` run: 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported, in 18 minutes with 8 at a time. Its row replaces that of `56bf484f` in the README figure, and `out/issue1/figure.py` (local), which redraws the figure, does the same. [0.5.0 full run](docs/kirimasim-stages.md#kirimasim-050-release-full-run)

**Issue #1 measurements on WSL2 (December 5).** Steps 1 to 6 of the handoff below ran on x86-64 Ubuntu 24.04 at suite `2c0bff25`, whose test inputs are those of `de9c9a8a`. [Results and conditions](docs/results.md#icarus-verilog-and-lyra-comparison)

- iverilog-uvm `ab8fcba08ac9` (Z3 4.8.12) passed stage 0 and all 31 representatives on seeds 1 and 73. Over all 2,826 inputs it has, on both seeds, 2,244 runtime matches, 2 expected compiler rejections, 519 failures and 61 unsupported.
- Icarus Verilog master `df626f7be8b8` is unsupported on all 2,826 inputs, and 13.0 (tag `v13_0`) has 2,765 failures and 61 unsupported. Both stop in the pinned UVM package.
- Lyra `3bdf49ae8016` passed stage 0 and all 31 representatives. Its full run, with the `-c opt` executable, kept records of 48 tests each in `out/issue1/lyra-opt-full/` (started by `out/issue1/launch_lyra_opt.sh`), was merged with `out/issue1/merge.py lyra-opt-full`, and gave the README figure and tables through `tally.py` and `figure.py`. The scripts in `out/issue1/` are local to that host and are not in the repository.
- `tools/run_lyra.py` was checked against the build and fixed: it ran `--cxx` under the name of the link's target, which made every link fail; this Lyra has no `--version`; and every failure ended with exit code 1. [What was checked](docs/testing.md#lyra)
- Protect the host before such a measurement. `out/issue1/guard.sh` disables core dumps, limits the address space of each process and puts temporary files in memory, and does not start unless all three are in place. Without a limit, `vvp` of iverilog-uvm used over 70 GB in three tests. On WSL2 the dump of a process that ends abnormally is written to a Windows drive.
- The full results of iverilog-uvm were [posted on the Issue](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1#issuecomment-7431736177) on December 5, in reply to a comment by the maintainer of the fork. The addition to CI (step 4 of the Issue) is the manual workflow [Compare](.github/workflows/compare.yml), added on December 5. It runs the 31 representatives of iverilog-uvm on both seeds, and its [first run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/47492798698) succeeded. Issue #1 was then closed as completed, without a comment on the Lyra results.

**Issue #1 handoff to WSL2 (December 5).** [Issue #1](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1) proposes Lyra, iverilog-uvm and the official Icarus Verilog as comparison targets. Work continues on an x86-64 WSL2 machine with Ubuntu 24.04; the Mac's `out/` does not carry over, so the [Japanese section](#2026-12-05-issue-1-の引き継ぎwsl2) records the facts and steps. On the Mac, at suite `de9c9a8a` with pinned UVM 2020.3.1, `UVM_NO_DPI` and `1ns/1ps`:

- iverilog-uvm `ab8fcba08ac9` passed stage 0 and all 31 representatives on seeds 1 and 73. Its `+ntb_random_seed` changed `$urandom` and `randomize()` values between seeds and repeated them for the same seed. `iverilog -M` showed that it read only the pinned UVM, the time-scale file and the test.
- Icarus Verilog master `df626f7be8b8` stopped at stage 0 as unsupported (`sorry: Unpacked structs not supported.` at `uvm_object_globals.svh:707`, also with `-g2017` and `-g2023`). Icarus Verilog 13.0 failed with a syntax error at `uvm_svcmd_dpi.svh:81`. The official build documents no seed option, so it runs once with the default seed.
- The 31-test records used an uncommitted draft of the runner with the same rules; rerun them with the committed runner before publishing.
- Many expected compile rejections fail because `:expected_stderr_regex:` asks for `file:line:column:` and Icarus diagnostics have no column. Keep the expectations and report rejections in the test file apart from the format mismatch.
- Lyra `3bdf49ae8016` is unmeasured. Under QEMU user mode its LLVM tools segfaulted intermittently, and the same commands succeeded by hand; under Rosetta 2 the Mac ran out of memory. Neither is judged a Lyra defect. `tools/run_lyra.py` was written from Lyra's documentation and command-line source and has not run against a Lyra build; check its options and exit codes with the stage-0 test first.
- The [archived comparison](docs/results.md#comparison-on-2822-shared-inputs) used the 2,822 inputs shared across runs with UVM 2020.3.1. It excludes the four tests listed in step 6 of the Japanese section. Show a tool that could not be measured as unmeasured, never as 0% or failed. Keep runtime matches, expected rejections, failures and unsupported apart, and count iverilog-uvm as a match only when both seeds match.

The [December 4 checkpoint and restart commands](#2026-12-04の再開) follow the Issue #1 section at the top of this file.

**Test-suite development.** New memory fixtures cover placement after reconfiguration, accesses at a region boundary and burst writes through a user frontdoor. A factory fixture checks that a parameterized type declared in a separate source file is replaced only when both its specialization and instance path match. The wide-register read fixture observes the pinned predictor updating the mirror when only the final beat fails. [Failed read beats](docs/history.md#2026-12-02-failed-beats-in-wide-register-reads) [Allocation choices](docs/history.md#2026-12-02-allocation-choices-after-reconfiguration) · [Region boundary](docs/history.md#2026-12-02-first-offset-past-a-memory-region-boundary) · [Burst writes](docs/history.md#2026-12-02-region-burst-write-through-memory-storage) · [Factory fixture](docs/history.md#2026-12-02-parameterized-factory-instance-overrides-across-source-files) · [Remaining work](docs/handoff.md#remaining-work-and-suggested-order)

**kirimasim 0.4.1 development build `56bf484f`.** Rebuilt in Release mode from an unmodified worktree of public main, it completed all 2,826 source inputs at suite revision `37c5306e`, with 2,158 runtime matches, 99 expected compiler rejections, 384 failures and 185 unsupported. The only change from `10d5be86` is one `randc` fixture that moved from unsupported to a match. On December 4, the README compared the 2,822 shared inputs with the archived kirimasim 0.4.0 release, Verilator 5.054 and Ghost library-mode results. The archived table lists the December 6 build `5fc42115`. [Full source run](docs/kirimasim-stages.md#kirimasim-56bf484f-full-source-run) · [Shared inputs](docs/results.md#comparison-on-2822-shared-inputs) · Build provenance (local, `out/kirimasim-main-56bf484f/binary.json`)

**Ghost library mode.** The December 2 evening full measurement and a targeted predictor run give 2,331 passes and 493 failures per seed. [Latest retest](docs/ghost-dual-handoff.md#library-mode-retests-from-november-30-to-december-4) · [Failure investigation](docs/testing.md#investigating-a-ghost-failure)

The notes below cover the November 26 library-mode retest.

Updated November 27, 2026. Resume the Ghost investigation here for both ordinary SystemVerilog and library mode with the pinned Accellera UVM (2020.3.2 since December 13, 2026, and 2020.3.1 before). For other work, see the [development handoff](docs/handoff.md#resume-and-verify).

1. On the same workstation, start at the top of `out/library-retest-20261126/STATUS.ja.md`. The same directory's `triage-index.json` records issue URLs, reproducers, captures and findings. Links under `out/` refer to artifacts saved in that local workspace.
2. Snapshot `candidate-2158` completed all 5,588 trials across 2,794 tests on seeds 1 and 73. Each seed had 2,311 passes and 483 failures. Every input hash matched round 7 from November 25, and there were no changes in verdict or reason. Full comparison (local, `out/library-retest-20261126/candidate-2158/baseline-comparison.json`)
3. For the next full run, compare matching input hashes against `out/library-retest-20261125-16h/rounds/07-20261125-175528/`. Prioritize tests that passed on the older build and fail on the newer build. Capture the first difference, exit status and execution conditions. Check the pinned library, an applicable reference simulator and existing issues before filing.
4. On snapshot `b7abb6b0569f`, the minimal reproducers for #3857–#3865 matched in all 72 trials on seeds 1 and 73, covering default and strict settings in both ordinary SystemVerilog and pinned UVM library mode. All nine issues are closed upstream. The four related backdoor tests matched Verilator on final values, with call-trace differences in three. Trial results (local, `out/library-retest-20261126/build-b7abb6b0569f/targeted/summary.json`) · Backdoor comparison (local, `out/library-retest-20261126/STATUS.ja.md#既存台帳を使った差分確認`)
5. The findings cover all 483 failures, with captures for 966 trials on snapshot `b7abb6b0569f`. Three backdoor cases exposed lost updates to module variables and were filed as private Ghost issue #3866. After fix `1c879c613`, all three cases matched Verilator on both seeds. Findings (local, `out/library-retest-20261126/triage-483/findings.json`) · Audit (local, `out/library-retest-20261126/triage-483/audit-status.json`)

If the job stopped before writing its completion file, inspect `full.err` and preserve the existing logs before rerunning. The run verifies the runner, library and test input hashes before writing its final reports.

- On November 25, seven full rounds and part of an eighth were run. All four issues filed that day were verified after their fixes on seeds 1 and 73. [Measurements and reproducers](docs/history.md#2026-11-25-ghost-library-mode-retest)
- Ten issues were filed on November 26. The intermittent resource downcast was fixed and closed. Its minimal example and original test each passed 16 times on seed 73. The nine other issues cover class members and virtual tasks, arrays, selections on function results, integral delays and nonblocking assignments.
- Of 137 ordinary SystemVerilog cases selected from earlier failures, 15 passed and 122 differed on both seeds on snapshot `b7abb6b0569f`. Nine tests related to #3859–#3864 joined the six that passed in the first retest. Seed-by-seed comparison (local, `out/library-retest-20261126/build-b7abb6b0569f/ordinary-sv/comparison.json`)
- Ghost and Verilator 5.054 agreed on both seeds in the FIFO `update()` and read control with a custom frontdoor. Two calls to `set()` produced four writes, consistent with the pinned UVM implementation calling virtual `set()` inside `write()`. Reproducer (local, `out/library-retest-20261126/repro/inspect_fifo_update_read_frontdoor.sv`)
- The memory-allocation expectation about prior addresses also varied on the reference simulator. The pinned library replaces the event in `reset(0)`, leaving the old barrier waiters on their original event. The local status file records the evidence.

For other checkouts, start with the tracked reproducers and the documented runner. [Reproducers](docs/repro/2026-11-25/) · [Ghost testing guide](docs/testing.md#ghost)
