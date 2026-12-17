# UVM 2020.3.2 で登録済みの `pre_abort()` コールバックがコンポーネントの処理より先に呼ばれる

[英語の投稿案](uvm-pre-abort-order-issue.md) · [再現コード](../repro/2026-12-16/pre_abort_order.sv)

UVM 2020.3.2 では、登録した `uvm_run_test_callback::pre_abort()` がコンポーネントの `pre_abort()` より先に実行されます。そのため、終了時の診断情報を集めるコールバックが更新前のデータを読み取る可能性があります。同じテストを UVM 2020.3.1 で実行すると期待した順序になります。

## 期待される動作

IEEE 1800.2-2020 の F.7.3.2 b)〜c) では、`uvm_root::die()` は階層全体のコンポーネントを子から親の順に処理し、その後に登録済みのコールバックを呼びます。この例では、コンポーネントが設定したフラグをコールバックから読み取れるはずです。

UVM 2020.3.1 では、両シミュレータで次の2行が出力されました。

```text
component.pre_abort
callback.pre_abort component_done=1
```

## 2020.3.2 で観測した動作

```text
callback.pre_abort component_done=0
component.pre_abort
```

どちらの処理も1回ずつ実行されました。コンポーネントがフラグを設定する前にコールバックが読み取っていることが分かります。全4回の実行で終了コードは0、UVM の警告、エラー、致命的エラーはいずれも0件でした。

## 再現コード

以下を `pre_abort_order.sv` として保存します。2つの処理の順序を切り分けるために `die()` を直接呼び出しています。

```systemverilog
// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module pre_abort_order;
  import uvm_pkg::*;
  bit component_done = 0;

  class probe extends uvm_component;
    function new();
      super.new("probe", null);
    endfunction
    virtual function void pre_abort();
      component_done = 1;
      $display("component.pre_abort");
    endfunction
  endclass

  class observer extends uvm_run_test_callback;
    function new();
      super.new("observer");
    endfunction
    virtual function void pre_abort();
      $display("callback.pre_abort component_done=%0d", component_done);
    endfunction
  endclass

  initial begin
    automatic probe p = new();
    automatic observer cb = new();
    if (!uvm_run_test_callback::add(cb))
      $fatal(1, "Callback registration failed");
    #1;
    uvm_root::get().die();
  end
endmodule
```

## 再現手順

[Accellera 配布版の UVM](https://www.accellera.org/downloads/standards/uvm) を展開し、`src/uvm_pkg.sv` があるルートディレクトリを `UVM_HOME` に設定します。2020.3.2 で実行後、別のビルドディレクトリで 2020.3.1 に切り替えて繰り返します。上の出力例には、再現コードが表示する2行だけを抜粋しました。

**Verilator 5.054** を macOS 27.2.1（arm64）、Apple Clang 21.0.0 で実行しました。

```sh
src="$UVM_HOME/src"
verilator --binary --timing -j 6 -Wno-fatal -Wno-lint -Wno-style \
  --timescale 1ns/1ps -DUVM_NO_DPI -I"$src" \
  "$src/uvm_pkg.sv" pre_abort_order.sv --top-module pre_abort_order \
  --Mdir obj_dir
./obj_dir/Vpre_abort_order
```

**kirimasim 0.6.1**（[0ded42c6a7b4](https://github.com/kurochan001/kirimasim/commit/0ded42c6a7b468a0ccd0b77f33947da126d08c56)）も同じ環境と `src` の設定で実行しました。今回のビルドは SystemVerilog の構文解析とエラボレーションに、[slang 本家の `ee345d42`](https://github.com/MikePopoloski/slang/commit/ee345d4253afc7ffa4e3be0b84169d5af0c17780) を使用しています。これは[この kirimasim コミットが既定で指定する slang の版](https://github.com/kurochan001/kirimasim/blob/0ded42c6a7b468a0ccd0b77f33947da126d08c56/cmake/Dependencies.cmake#L37-L44)と異なります。

```sh
kirimasim --timescale=1ns/1ps -DUVM_NO_DPI "+incdir+$src" \
  "$src/uvm_pkg.sv" pre_abort_order.sv
```

上記のフラグで Verilator のビルド時の警告はありませんでした。kirimasim は両版で `uvm_config_db_implementation.svh` のエスケープシーケンス、`uvm_objection.svh` と `uvm_tlm2_generic_payload.svh` の書式フラグについて警告を出しました。

## 呼び出し順が変わる箇所

配布版 2020.3.2 の `src/base/uvm_test_runner.svh` 317〜318行では、状態を `UVM_CORE_PRE_ABORT` に設定してから `top.m_do_pre_abort()` を呼びます。この状態設定の途中で `uvm_coreservice.svh` 459行と `uvm_core_state_callback.svh` 128行を経由して登録済みのコールバックを同期的に呼び出します。`uvm_run_test_callback.svh` 69行で `pre_abort()` が実行される時点では、コンポーネント階層の処理はまだ始まっていません。

両方の処理が `UVM_CORE_PRE_ABORT` の状態で実行されることを維持しつつ、F.7.3.2 で規定された順序に戻していただけますか。
