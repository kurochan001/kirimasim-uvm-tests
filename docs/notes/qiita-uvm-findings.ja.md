# kirimasim の開発中に見つけた Accellera UVM リファレンス実装の問題　上位バイトに書いたら、下位バイトも消えた

> 本記事の執筆と動作確認には OpenAI の Codex を使用しています。

## はじめに

[前回の開発状況の記事（2026/10/17）](https://qiita.com/sukimaengineer/items/c7c3db97258b201fb169)で、拙作の SystemVerilog シミュレータ [kirimasim](https://github.com/kurochan001/kirimasim) の開発を始めたことを書きました。そのときはまだ、UVM は「これから」の項目に入っていました。

その後、kirimasim でも Accellera の UVM リファレンス実装（uvm-core）を SystemVerilog のソースのままコンパイルして、UVM のテストを流せるようになりました。その開発過程で、リファレンス実装のほうにも、規格を読んで期待した動きと違うところがいくつか見つかりました。 影響が大きいと考えた 3 件は、再現コードと実行結果を添えて Accellera の GitHub に Issue を出しました。今回は、ほかに見つけたものもあわせて紹介します。

前回の記事に、レジスタに書き込んで `UVM_IS_OK` が返ってきたのに、バスには書き込みが出てこなかった、という話を書きました。あれは自分で作った UVM の内蔵ランタイムの話です。

今回も `UVM_IS_OK` が返ってきます。今度はバスに書き込みが出ています。1 バイト書いてほしいところに、2 バイト書いていました。

[UVM 入門・実践編（前半）](https://qiita.com/sukimaengineer/items/1fb074acc63fb61aea91)では、レジスタモデル（RAL）のミラー値と DUT の値がずれる例を、[実践編（後半）](https://qiita.com/sukimaengineer/items/5bc4af399d766d2a53c3)では、わざと DUT にバグを入れて、検査が働くかを確かめる例を紹介しました。今回は、検査に使っている UVM のほうを、どうやって確かめるか、という話でもあります。

### 今回 Issue を出したもの

ここでいう 2020.3.1 と 2020.3.2 は、どちらも IEEE 1800.2-2020 を対象にしたライブラリの版です。実践編で使った Verilator に加えて、kirimasim、Xezim、iverilog-uvm で同じ SystemVerilog のソースを動かしました。商用シミュレータはライセンスを持っていないので、確認していません。

| 章 | 何をしたか | 2020.3.1 | 2020.3.2 |
| --- | --- | --- | --- |
| 1 章 [#43](https://github.com/accellera-official/uvm-core/issues/43) | `0xAB5D` の上位バイトに `0x43` を書く | `0x4300` | `0x4300` |
| 2 章 [#42](https://github.com/accellera-official/uvm-core/issues/42) | 異常終了時のコールバックで、component が保存した情報を読む | 保存後に呼ばれる | 保存前に呼ばれる |
| 3 章 [#44](https://github.com/accellera-official/uvm-core/issues/44) | 4,096 バイトを pack し、バイト配列を渡して別の packer で復元する | 末尾 8 バイトが不一致 | 末尾 8 バイトが不一致 |

この 3 件のうち、2020.3.2 に替えて動きが変わったのは 2 章の 1 件です。1 章と 3 章の現象は、10 月の UVM 入門の記事で使った 2020.3.1 でも再現しました。

いずれも 2026/12/16 時点で Open です。以下の原因の説明は、私のほうでソースと実行結果を突き合わせて調べたものです。特に 3 章には、規格でいう「容量」に何を含めるか、という確認事項もあります。

## 1. 上位バイトに書いたら、下位バイトも消えた

### 書いたフィールドの値は合っている

16 ビットのレジスタを 1 個だけ持つ DUT（検証対象の回路）を用意しました。バスも 16 ビットで、上位と下位にそれぞれ書き込みを許可する信号（バイトイネーブル）があります。DUT の書き込みの部分はこれだけです。

```systemverilog
if (bus.byte_en[0]) stored[7:0]  <= bus.write_data[7:0];
if (bus.byte_en[1]) stored[15:8] <= bus.write_data[15:8];
```

レジスタモデルには、上位 8 ビットのフィールド `high_field` だけを作ります。下位 8 ビットは RTL にはありますが、モデルには登録していません。上位のフィールドに書き込んでから、レジスタ全体をバス経由で読みます。

```systemverilog
high_field.write(write_status, 'h43, UVM_FRONTDOOR, mapping);
reg_word.read(read_status, value, UVM_FRONTDOOR, mapping);
```

ここで、フィールドへの書き込みであれば、いつでもそのフィールドのところだけに書き込みが出るわけではありません。例えば、実践編の CTRL レジスタの EN と MODE は同じバイトに入っています。バイトイネーブルでは、この 2 つを選び分けられません。

今回は次のようにしました（IEEE 1800.2-2020 の 18.5.5.9、18.5.5.16）。

| 項目 | 設定、または確認した値 |
| --- | --- |
| フィールド | ビット 15 から 8 までの 1 バイトを専有。個別アクセス可能として設定 |
| アドレスマップ | リトルエンディアン、バス幅は 2 バイト |
| アダプター | `supports_byte_enable = 1`。`reg2bus()` で `rw.byte_en[1:0]` をそのまま渡す |
| `high_field.is_indv_accessible(UVM_FRONTDOOR, mapping)` | `1` |

[テストの全文（DUT、アダプター、driver、レジスタモデルを含む）](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv)を実行したときの、テストが表示した行です。

```text
UT: field eligible 1 initial mirror c7
UT: write ok 1 mask 3 high data 43 mirror 43
UT: read ok 1 data 4300 reads 1 writes 1 mirror 43
```

最初の `c7` は、モデルのリセット値です。DUT の上位バイトの初期値 `ab` とは違う値にしてあります。書いたあとのミラー値は `43` で、書き込みも読み出しも成功です。読み出し 1 回、書き込み 1 回で、回数も合っています。

ところが、2 行目の `mask 3` は、2 進数で `11` です。

| | 上位バイト [15:8] | 下位バイト [7:0] |
| --- | ---: | ---: |
| 書く前の DUT | `AB` | `5D` |
| バスに出た書き込みデータ | `43` | `00` |
| 期待したマスク `10` で書いた場合 | `43` | `5D` |
| 実際のマスク `11` で書いた結果 | `43` | `00` |

DUT は、バスに出てきたとおりに動いています。モデルが持っているのは上位のフィールドだけですから、そのミラー値を何回見ても、下位の `5D` が消えたことは分かりません。

### 下位バイトを 0 にして、もう一度流してみる

ここで、テストを作るときに下位バイトを 0 で初期化していたら、どうなったでしょうか。記事を書くにあたって、kirimasim で条件を 1 つずつ変えて流してみました。両方の版の uvm-core で結果は同じでした。

| 元のテストから変えたところ | DUT の初期値 | バスのマスク | 期待する読み戻し | 実際の読み戻し |
| --- | --- | --- | --- | --- |
| 変更なし | `AB5D` | `11` | `435D` | `4300` |
| 下位の初期値だけを 0 にした | `AB00` | `11` | `4300` | `4300` |
| アダプターで書き込みのマスクだけを `10` にした | `AB5D` | `10` | `435D` | `435D` |

2 行目は、レジスタ全体を読み戻しても合ってしまいます。書いてはいけないところに、もともと入っていた値と同じ値を書いたからです。マスクを見れば、こちらも見つけられます。

3 行目は、どこで値が変わったかを確かめるために、この 1 種類の書き込みしかないテストで行った実験です。汎用のアダプターでマスクを固定すると、今度は下位バイトに書けなくなります。

### どこで 2 バイトになったか

[`uvm_reg_map::do_bus_access()`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/reg/uvm_reg_map.svh#L2085-L2134) まで戻って見てみました。リンク先は 2020.3.1 で、2020.3.2 の配布物にも同じ処理があります。

フィールドの幅は 8 ビットなので、最初の `num_stream_bytes` は 1 です。ここでデータを上位に寄せるための `bit_shift` が 8 になり、`extra_byte` に 1 が入ります。これを足した 2 が、イネーブルを立てるバイト数に使われます。今回の `byte_offset` は 0 ですから、下位から 2 個とも 1 になります。

「1 バイトのデータを 1 バイトずらす」と「2 バイトにまたがるデータを書く」の違いが、ちょうどこの入力で表に出ます。[Accellera に出した Issue #43](https://github.com/accellera-official/uvm-core/issues/43) には、4 種類のシミュレータでの実行手順も載せました。

## 2. 異常終了のときに集めた情報が、1 つ前の値だった

### 同じ名前の pre_abort() が 2 つある

例えば、テストがタイムアウトしたときに、各 monitor が最後に受け取ったデータを保存して、最後に 1 か所でまとめてログに出したいとします。UVM には、どちらにも使えそうな `pre_abort()` があります。

| どこの `pre_abort()` か | この例でさせたいこと |
| --- | --- |
| `uvm_component` | monitor ごとに、手元のデータを保存する |
| `uvm_run_test_callback` | 登録しておいたコールバックから、保存したデータをまとめて出力する |

IEEE 1800.2-2020 の F.7.3.2 で `uvm_root::die()` の処理順を見ると、component の階層を子から親へたどったあとで、登録したコールバックを呼ぶことになっています。上の例では、保存したあとにまとめて出力できるはずです。

そこで、データを保存する処理を `saved = 1` の 1 行にして、コールバックでは `saved` を表示するだけにしてみました。タイムアウトを待つ必要はないので、テストから直接 `die()` を呼んでいます。コードの全文は付録にあります。

2020.3.1 の実行結果です。

```text
monitor: saved=1
callback: saved=1
```

次が、UVM のライブラリだけを 2020.3.2 に替えた結果です。

```text
callback: saved=0
monitor: saved=1
```

どちらも 1 回ずつ呼ばれています。コールバックが呼ばれたか、monitor の処理を通ったか、という 2 項目を別々に検査すると、両方とも通ります。

### ソースを上から読んでも、順序が分かりにくい

2020.3.2 の `src/base/uvm_test_runner.svh` で、終了処理をしているところを抜き出します。

```systemverilog
cs.set_core_state(UVM_CORE_PRE_ABORT);
top.m_do_pre_abort();
rs.report_summarize();
cs.set_core_state(UVM_CORE_ABORTED);
```

2 行目が component の階層をたどるところです。では、コールバックはどこで呼んでいるのでしょうか。

1 行目の、状態を変える処理の中です。 `uvm_run_test_callback` はコアの状態が変わったという通知を受け取り、状態が `UVM_CORE_PRE_ABORT` であれば、その場で `pre_abort()` を呼びます。

![図 1　UVM 2020.3.2 では、コールバックが saved の 0 を読み、そのあとで monitor が 1 を書き込む](../images/uvm-pre-abort-order.ja.png)

図 1 は 2020.3.2 の呼び出し順です。2 つの処理の間にシミュレーション時刻の差はありません。ログに時刻を出すだけでは順序を判定できません。先に呼ばれるはずのほうで値を変えて、もう一方でその値を読むと、順序をテストできます。

[Issue #42](https://github.com/accellera-official/uvm-core/issues/42) を出したときは Verilator と kirimasim で確認し、その後 Xezim と iverilog-uvm でも同じ順序になることを確かめました。このときの[スイートのテスト](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv)では、コンポーネント 1 個とコールバック 1 個を使って、呼び出し順と、そのときのコアの状態を調べました。親子の間で値を受け渡すテストに広げた話は、まとめで紹介します。

## 3. 4,096 バイト詰めて、4,096 バイト取り出したら、最後の 8 バイトが違った

### 同じ packer から取り出すと、Verilator では合っていた

`uvm_packer` は、例えば transaction のフィールドを順番に 1 本のビット列に詰めたり（pack）、詰めた順に取り出したり（unpack）するためのクラスです。

最初に試したのは、1 バイトずつ 4,096 回 `pack_field_int()` を呼んで、同じ packer から `unpack_field_int(8)` で 4,096 回取り出すテストです。ここで、kirimasim と Verilator の結果が分かれました。

kirimasim の開発中ですから、この結果だけを見ると、幅の広いビット列の扱いを kirimasim が間違えているのではないか、というのがまず気になるところです。そこで、取り出し方をもう 1 つ試しました。

![図 2　左は同じ packer から直接取り出す経路、右はバイト配列を別の packer に渡して取り出す経路](../images/uvm-packer-paths.ja.png)

図 2 の右側は、送る側で `get_packed_bytes()` を呼んで取り出したバイト配列を、受け取る側で新しく作った packer の `set_packed_bytes()` に渡す経路です。配列の中でどちらのビットからどの順で詰めるかをテスト側で決めてしまうと、別のことを調べてしまいます。そこで、最後に取り出した 1 バイトずつを元のデータと比べます。

表は 4,096 バイトのうち、値が違ったバイト数です。2020.3.1 と 2020.3.2 で同じ結果でした。

| シミュレータ | 同じ packer から直接 | バイト配列を別の packer に渡す |
| --- | ---: | ---: |
| Verilator | 0 | 8 |
| kirimasim | 8 | 8 |
| Xezim | 8 | 8 |
| iverilog-uvm | 8 | 8 |

今度は Verilator でも、同じところから値が違いました。

### 4,088 バイトと 4,089 バイトの間で何が変わるか

バイト配列を渡すほうで、データの長さを少しずつ変えました。違い始める位置は、先頭を 1 バイト目として数えています。

| 詰めたバイト数 | 取り出す前の `get_packed_size()` | 最初に違った位置 | 違ったバイト数 | 取り出したあとの残り |
| ---: | ---: | --- | ---: | ---: |
| 4,088 | 32,704 ビット | なし | 0 | 0 ビット |
| 4,089 | 32,712 ビット | 4,089 バイト目 | 1 | 0 ビット |
| 4,096 | 32,768 ビット | 4,089 バイト目 | 8 | 0 ビット |

最後の行でも、詰めた長さは合っていますし、最後まで取り出すと、残りはきれいに 0 になります。

### 8 バイトに何が入っているか

[`uvm_packer::flush()`](https://github.com/accellera-official/uvm-core/blob/78c06547a2a0a29b3dc9dcafae62b75b2ff61544/src/base/uvm_packer.svh#L420-L459) を見ると、書き込み位置と読み出し位置を、どちらも先頭から 64 ビット進めた位置（添字 64）に設定しています。先頭の 64 ビットは、バイト配列などを取り出すときに、この 2 つの位置を 32 ビットずつ保存するために使います。

| 内部のビット列の添字 | 用途 | 大きさ |
| --- | --- | ---: |
| 0 ～ 31 | 書き込み位置 | 4 バイト |
| 32 ～ 63 | 読み出し位置 | 4 バイト |
| 64 ～ 32,767 | データ | 4,088 バイト |

既定の格納領域は全部で 32,768 ビットです。ここから 64 ビットを引いて 8 で割ると、先ほどの 4,088 バイトになります。

では、同じ packer から取り出したときに Verilator だけ合ったのはなぜでしょうか。[UVM を使わずに、同じ幅のベクターに範囲外の添字で書くテスト](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/docs/repro/2026-12-12/wide_vector_out_of_range_index.sv)も流しました。今回の Verilator では、末尾のすぐ外に書いた値が、先頭に現れました。先頭には、バイト配列を取り出すときに管理情報を書きます。直接取り出すときだけ値が残った理由の一つとして考えています。

### 容量を 8 バイト増やしてみる

`UVM_PACKER_MAX_BYTES=4104` を定義して、uvm_pkg とテストを両方コンパイルし直しました。4 種類のシミュレータ、2 つの版、どちらの経路でも、4,096 バイトすべてが一致しました。

ここで、規格をどう読むかという点が残ります。IEEE 1800.2-2020 の B.6.3 には `UVM_PACKER_MIN_BITS` の既定値として 32,768 が出てきます。私はデータを 32,768 ビット保持できると考えてテストを作りました。管理情報をその中に含めるかについては 16.5.3.2 と合わせて確認したいところです。

[Issue #44](https://github.com/accellera-official/uvm-core/issues/44) には、どの長さから値が変わるかと、容量を増やした結果を載せました。4,104 という値は、今回のように 8 ビットのデータだけを 4,096 回詰めた場合の値です。オブジェクトを丸ごと pack する場合は、そこで実際に詰める情報の分も必要です。

## 4. ほかに見つけたもの

ここからは、今回、私のほうからは個別に Issue を出していないものです。ほかの方がすでに報告しているものもあるかもしれません。

### 2 回に分けて書いたレジスタのミラー値が、送った順で変わる

実践編（前半）では、monitor が観測したバスのアクセスを `uvm_reg_predictor` に渡して、レジスタモデルのミラー値を更新しました。あのときは 1 回の転送でレジスタ全体を渡せました。今度は[32 ビットのレジスタを 16 ビットのバスで扱います](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/u19/test_reg_predictor_wide_write_preserves_per_beat_byte_enables.sv)。

最初のミラー値を `11 22 33 44` とします。下位のアドレスに `BB AA` を、上位のアドレスに `DD CC` を書いたという情報を、monitor の analysis port から predictor に渡します。ただし、有効にするのは両端の `DD` と `AA` だけです。

| アドレス | データ | バイトイネーブル | 書き換えるところ |
| --- | --- | --- | --- |
| `0x20` | `BB AA` | `01` | `44` → `AA` |
| `0x22` | `DD CC` | `10` | `11` → `DD` |

書き換える場所が重なっていませんから、どちらを先に渡しても、最後は `DD 22 33 AA` になるはずです。

| predictor に渡す順序 | 1 回目のあと | 2 回目のあと |
| --- | --- | --- |
| 下位、上位 | `11 22 33 44` | `11 22 BB 44` |
| 上位、下位 | `11 22 33 44` | `11 22 33 AA` |

kirimasim では 2020.3.1、2020.3.2 ともこの結果です。1 行目で書き換わった `BB` は、どちらの転送でも書くように指定していません。

`uvm_reg_predictor` の処理を追うと、データは 2 回分をつなげていますが、予測のときに使っているバイトイネーブルは最後に届いた転送のものです。1 行目なら `10` が 32 ビット全体の下から 2 バイト目に効き、そこに `BB` が入ります。

1 章では DUT の値が変わりました。こちらのテストには DUT も driver もありません。バスで何が起きたかを与えて、それを見たモデルがどの値を覚えるかだけを調べています。

### COPY と COMPARE だとエラーになるのに、PACK と UNPACK だとエラーにならない

`uvm_field_op::set()` に、同時に指定できない操作をわざと 2 つ指定して、UVM のエラー件数が増えるかを調べました（5.7.2.2）。

| 指定した操作 | 立つビット | 2020.3.1 | 2020.3.2 |
| --- | --- | --- | --- |
| [`UVM_COPY` と `UVM_COMPARE`](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/u05/test_field_op_rejects_combined_copy_compare_flags.sv) | 0、2 | 増えた | 増えた |
| [`UVM_PACK` と `UVM_UNPACK`](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/u05/test_field_op_rejects_combined_pack_unpack_flags.sv) | 8、10 | 増えた | 増えなかった |

2020.3.2 の `src/base/uvm_field_op.svh` には、次の条件があります。

```systemverilog
if (flag_check & !$onehot(flag_check)) begin
```

ビットが 2 つ立っているので、右側の `!$onehot(flag_check)` は、どちらの場合も 1 です。ここで使っている `&` はビットごとの AND です。少し幅を短くして、16 進数で書くと分かりやすいと思います。

```text
COPY と COMPARE     0005 & 0001 = 0001
PACK と UNPACK      0500 & 0001 = 0000
```

エラーを出す側の条件に、COPY のビットが立っているかどうかが効いてしまいます。「複数の操作を指定したらエラーになる」というテストを COPY と COMPARE の 1 本で済ませていたら、ここは通ったままでした。前回の開発記事で書いた、まだ試していない隣の形をどう見つけるか、という話がここにも出てきました。

### そのほかの例

| テスト | 2020.3.2 で観測したこと |
| --- | --- |
| [仮想レジスタが使用中のメモリ領域を解放する](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/u18/test_mam_cannot_release_active_virtual_register_region.sv) | 仮想レジスタが領域を保持したまま、同じ範囲を再び予約できた |
| [読み出しの転送順を変更する](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/u18/test_reg_order_policy_little_endian_read_uses_requested_bus_order.sv) | アドレスは指定した順に出たが、`0x12345678` を期待した読み出しが `0x78563412` になった |
| [バックドアの符号化処理を 2 つつなぐ](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/u18/test_user_backdoor_encode_chain_propagates_all_value_elements.sv) | 先に実行したコールバックが書き換えた値が、次のコールバックに渡らなかった |
| [リソースプールを派生クラスに置き換える](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle.sv) | 基底クラスのハンドルから呼ぶと、派生側の `lookup_regex()` と `lookup_scope()` に届かなかった |
| [`end_of_elaboration_phase` でエラーを出す](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/uF/test_root_guard_error_in_end_of_elaboration_88.sv) | エラー件数を調べるタイミングが早く、そのフェーズで増えたエラーがあってもシミュレーション開始まで進んだ |

[Accellera UVM リファレンス実装で発見した問題の一覧](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/docs/uvm-findings.ja.md)には、各テストで参照した規格の項目、判断を保留している例、配布物の `DEVIATIONS.md` にすでに載っている差異も分けて書きました。

## 5. kirimasim のバグかどうかをどう調べたか

10 月の開発記事の最後に、UVM 入門の記事のテストベンチを kirimasim でも動かして、Verilator と同じ結果になるところを目指す、と書きました。実際に比較できるようになって、同じ結果になったときにも、まだ調べることがあるのが分かりました。

| 比べ方 | 分かったこと |
| --- | --- |
| シミュレータを替える | 1 章では 4 種類とも同じように下位バイトが消えた。全部が同じ結果でも、期待した値とは違う |
| UVM の版だけを替える | 2 章では同じシミュレータで `pre_abort()` の呼び出し順が入れ替わった |
| 同じデータの渡し方を替える | 3 章では、シミュレータごとに結果が違っていたものが、バイト配列を渡すと同じ位置から不一致になった |
| UVM を外す | 3 章では、範囲外への書き込みが先頭に現れる現象を、SystemVerilog のベクターだけで試せた |

逆に、シミュレータで結果が違っていて、いったん判断を保留した例もあります。[`wait_modified()` で同じリソースの変更を 2 人が待つテスト](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write.sv)です。kirimasim では 2 人とも再開し、Xezim では全員の再開を確認できませんでした。

共有のフラグを見て待っている場合、先に再開した側がすぐにフラグを下げると、もう一方が見たときには、すでに 0 かもしれません。[UVM を外した短い例](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/docs/repro/2026-12-04/resource_modification_waiters.sv)で、フラグを下げるタイミングを変えて試せるようにしてあります。こういう場合に、手元のシミュレータでたまたま通ったことを、正しく実装できた根拠にするのは難しいです。

### テストスイートの Fail の件数について

テストは [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) で公開しています。この記事の調査に使った版（`0ba1ef88`）には 2,826 本あります。テストの先頭には、規格のどこを見て、どうしてその値を期待したのかを書いています。

例えば、3 章の packer の容量は、[8 ビットずつ詰めるテスト](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/uB/test_size_version_packer_minimum_capacity_8_83.sv)と [64 ビットずつ詰めるテスト](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/tests/uB/test_size_version_packer_minimum_capacity_64_83.sv)の 2 本があります。1 か所の実装を見直して両方とも通れば、Fail は一度に 2 件減ります。

このため、[Nightly の結果](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)を見るときには、テストの本数と原因の数を分けて考える必要があります。また、原因の分類には AI を使っており、規格の読み方やテストそのものが間違っている可能性もあります。1 章と 2 章のテストで不一致が出た場合は「Accellera UVM 実装」に、3 章の 2 本で不一致が出た場合は「規格解釈」に入れています。

### 測ったこと・測っていないこと

| 項目 | 内容 |
| --- | --- |
| 参照した規格 | IEEE 1800.2-2020（UVM）、IEEE 1800-2023（SystemVerilog） |
| UVM | Accellera uvm-core 2020.3.1、2020.3.2。配布された SystemVerilog のソースを使い、`UVM_NO_DPI` を定義 |
| シミュレータ | Verilator 5.054、[kirimasim 0.6.1](https://github.com/kurochan001/kirimasim/commit/0ded42c6a7b468a0ccd0b77f33947da126d08c56)、[Xezim 0.11.7](https://github.com/aionhw/xezim/commit/e349bf4e2ea58a2cca2c0b04761961a88438d92e)、[iverilog-uvm 13.0 devel](https://github.com/dsellerbrock/iverilog-uvm/commit/3573b1306bc7074c67f22f496b6ed355ac856a69)（Icarus Verilog の UVM 対応フォーク） |
| パーサー | 今回の kirimasim は構文解析とエラボレーションに [slang](https://github.com/MikePopoloski/slang/commit/ee345d4253afc7ffa4e3be0b84169d5af0c17780) を使用。別のパーサーでも確かめたかったので、独自の [sv-parser](https://github.com/aionhw/xezim-core/tree/0ed1fc0f1ca75d48fec382aff1cd146f37ad3b71) を使う Xezim も加えた |
| 4 種類で比較した範囲 | 1 ～ 3 章の Issue の再現例。#43、#44 はシード 1 と 73 で確認。1 章の初期値とマスクを変えた追加実験、付録の短い例は kirimasim で両版を確認 |
| 商用シミュレータ | ライセンスを持っていないため、確認していない |

## まとめ

ここまで書いて、自分のテストベンチはどうなっているのか、もう一度見てみました。1 章のテストで表示していたバイトイネーブルは、ドライバがバスに出そうとした値でした。これだと、信号に代入するところで間違えても気がつきません。

そこで、手元の kirimasim-uvm-tests で 2 本のテストを見直し、1 本追加しました。

- フィールドへの書き込み　下位バイトの初期値は `5D` のままにして、DUT が書き込みを受け付けるクロックの立ち上がりで、データとバイトイネーブルをいっしょに見るようにしました。
- `pre_abort()`　子が `A5` を残し、親がその後ろに `5A` を付けます。コールバックが呼ばれたところで親の値をコピーしておきます。kirimasim で試すと、親が最後に持っていた値はどちらの版でも `A55A` でした。ところが、コールバックが読んだ値は 2020.3.1 では `A55A`、2020.3.2 では `0000` でした。
- pack と unpack　同じパッカーから直接取り出す 2 本に、バイト配列を別のパッカーに渡すテストを加えました。4,087 バイトから 4,096 バイトまで 1 バイトずつ増やし、最後まで比べて、最初に違った位置と違ったバイト数を記録します。2020.3.2 で 4 種類のシミュレータにかけると、どれも 4,089 バイト目から末尾までが違っていました。

実践編（後半）では、FIFO が満杯でもデータを受け付けてしまうように、わざと DUT を変えて、アサーションが働くかを確かめました。今回も、書き込みのテストにわざと間違いを入れて、kirimasim で流してみました。

ドライバの中で、転送用のオブジェクトには正しい `2'b10` を入れ、バスにはわざと `2'b11` を出します。下位バイトには、もともと入っているのと同じ `5D` を出します。読み戻すと期待どおりの `435D` です。それでも、今度はバスを見ているので、`2'b11` が出たところで間違いが分かりました。

3 章の「4,096 バイト」に、パッカーが自分で使う 8 バイトを含めるのか、私も気になっています。皆さんは B.6.3 と 16.5.3.2 をどう読まれましたか。解釈の手がかりになる条項がありましたら、コメントで教えていただけるとありがたいです。

## 付録　手元で試すには

### A. ライブラリを用意する

以下は、記事のテストを別のディレクトリに取り出して試す手順です。Git、Python 3、使用するシミュレータを用意してください。1 章は Verilator 5.054、2、3 章の短い例は kirimasim 0.6.1 での実行方法です。各シミュレータのコマンドには PATH が通っているものとします。

```sh
git clone https://github.com/kurochan001/kirimasim-uvm-tests.git uvm-article
cd uvm-article
git switch --detach 0ba1ef88ade3cbd3aecf7318426d4561e7272fac
python3 tools/fetch_uvm.py
python3 tools/fetch_uvm.py --lock third_party/uvm-2020.3.1.lock
```

`third_party/uvm/` の下に、版ごとのディレクトリができます。以降のコマンドは `uvm-article` で実行します。

### B. 上位バイトへの書き込みを Verilator で確認する

```sh
src="$PWD/third_party/uvm/2020.3.2/src"
test=tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv
verilator --binary --timing -j 3 -Wno-fatal -Wno-lint -Wno-style \
  --timescale 1ns/1ps -DUVM_NO_DPI -I"$src" \
  --Mdir obj_field --prefix Vfield "$src/uvm_pkg.sv" "$test"
./obj_field/Vfield +verilator+seed+1
```

`UT:` で始まる 3 行を見ます。テストは観測した値を表示し、期待値との照合はテストスイート側で行う作りです。単独で実行したときは、マスクが `3` でも終了コードは 0 になります。2020.3.1 でも試すときは、`src` の版を替え、ビルド用の `obj_field` も別の名前にしてください。

1 章の追加実験をする場合は、テストをコピーして、次のどちらか一方だけを変更します。

```systemverilog
// 2 行目の実験。DUT の initial stored = 16'hab5d; を置き換える
initial stored = 16'hab00;

// 3 行目の実験。元の DUT に戻し、reg2bus() で
// item.enables = rw.byte_en[1:0]; を置き換える
item.enables = (rw.kind == UVM_WRITE) ? 2'b10 : rw.byte_en[1:0];
```

### C. pre_abort() の順序を調べるコード

`abort_demo.sv` という名前で保存します。Issue に載せた例ではフラグの名前が `component_done` ですが、ここでは 2 章に合わせて `saved` にしてあります。

```systemverilog
module abort_demo;
  import uvm_pkg::*;
  bit saved = 0;

  class monitor extends uvm_component;
    function new();
      super.new("mon", null);
    endfunction
    virtual function void pre_abort();
      saved = 1;
      $display("monitor: saved=%0b", saved);
    endfunction
  endclass

  class dump_log extends uvm_run_test_callback;
    function new();
      super.new("dump_log");
    endfunction
    virtual function void pre_abort();
      $display("callback: saved=%0b", saved);
    endfunction
  endclass

  initial begin
    automatic monitor mon = new();
    automatic dump_log cb = new();
    if (!uvm_run_test_callback::add(cb))
      $fatal(1, "add failed");
    #1;
    uvm_root::get().die();
  end
endmodule
```

### D. バイト配列を経由して pack と unpack を試すコード

`pack_demo.sv` という名前で保存します。`first` は最初に違いが出た位置（1 から数えて、違いがなければ 0）、`errors` は値が違ったバイト数です。X や Z が返ってきても違いを検出できるように `!==` で比べます。

```systemverilog
module pack_demo;
  import uvm_pkg::*;

  function automatic byte unsigned pattern(int i);
    return 8'ha5 ^ i[7:0];
  endfunction

  function automatic void round_trip(int n);
    uvm_packer tx = new();
    uvm_packer rx = new();
    byte unsigned bytes[];
    uvm_integral_t actual;
    int bits, first = 0, errors = 0;

    tx.flush();
    for (int i = 0; i < n; i++)
      tx.pack_field_int(pattern(i), 8);

    tx.get_packed_bytes(bytes);
    rx.flush();
    rx.set_packed_bytes(bytes);
    bits = rx.get_packed_size();

    for (int i = 0; i < n; i++) begin
      actual = rx.unpack_field_int(8);
      if (actual[7:0] !== pattern(i)) begin
        if (errors == 0) first = i + 1;
        errors++;
      end
    end
    $display("n=%0d bits=%0d first=%0d errors=%0d left=%0d",
             n, bits, first, errors, rx.get_packed_size());
  endfunction

  initial begin
    round_trip(4088);
    round_trip(4089);
    round_trip(4096);
    $finish;
  end
endmodule
```

### E. 2 つの版で C と D を流す

```sh
for rev in 2020.3.1 2020.3.2; do
  src="$PWD/third_party/uvm/$rev/src"
  for test in abort_demo.sv pack_demo.sv; do
    kirimasim --timescale=1ns/1ps --seed=1 -DUVM_NO_DPI \
      "+incdir+$src" "$src/uvm_pkg.sv" "$test"
  done
  kirimasim --timescale=1ns/1ps --seed=1 -DUVM_NO_DPI \
    -DUVM_PACKER_MAX_BYTES=4104 "+incdir+$src" "$src/uvm_pkg.sv" pack_demo.sv
done
```

D の出力のうち、既定の容量で実行したときの 3 行です。

```text
n=4088 bits=32704 first=0 errors=0 left=0
n=4089 bits=32712 first=4089 errors=1 left=0
n=4096 bits=32768 first=4089 errors=8 left=0
```

容量を増やしたほうでは、どの行も `first=0 errors=0` になります。直接取り出すほうも試したい場合は、[Issue #44 の Reproducer](https://github.com/accellera-official/uvm-core/issues/44) に両方の経路を比べるコードがあります。

## 参考資料

- [Accellera の UVM 配布ページ](https://www.accellera.org/downloads/standards/uvm) ／ [uvm-core 2020.3.1 のソース](https://github.com/accellera-official/uvm-core/tree/78c06547a2a0a29b3dc9dcafae62b75b2ff61544)
- Accellera に出した Issue　[#42 終了処理の順序](https://github.com/accellera-official/uvm-core/issues/42) ／ [#43 フィールドへの書き込み](https://github.com/accellera-official/uvm-core/issues/43) ／ [#44 packer の容量](https://github.com/accellera-official/uvm-core/issues/44)
- [kirimasim-uvm-tests の調査記録](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/docs/uvm-findings.ja.md) ／ [補足調査の 22 テストとシードごとの結果](https://github.com/kurochan001/kirimasim-uvm-tests/blob/0ba1ef88ade3cbd3aecf7318426d4561e7272fac/docs/repro/2026-12-16/library-checks.tsv)
- [kirimasim を始めたときの開発記事](https://qiita.com/sukimaengineer/items/c7c3db97258b201fb169)
- UVM 化できていない現場のための UVM 入門　[基礎編](https://qiita.com/sukimaengineer/items/ac92b4ba4830eeb6e18b) ／ [実践編（前半）](https://qiita.com/sukimaengineer/items/1fb074acc63fb61aea91) ／ [実践編（後半）](https://qiita.com/sukimaengineer/items/5bc4af399d766d2a53c3)
