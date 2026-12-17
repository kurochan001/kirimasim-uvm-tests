# UVM 2020.3.2 calls run-test `pre_abort()` callbacks before component hooks

In UVM 2020.3.2, a registered `uvm_run_test_callback::pre_abort()` runs before the component's `pre_abort()` hook. A callback that collects final diagnostics can therefore read stale data. The same test runs in the expected order with UVM 2020.3.1.

## Expected behavior

IEEE 1800.2-2020, F.7.3.2 b)–c), requires `uvm_root::die()` to call the component hooks throughout the hierarchy, bottom-up, before invoking the registered run-test callbacks. The component in this example sets a flag that the callback should see.

Both simulators print these lines with UVM 2020.3.1.

```text
component.pre_abort
callback.pre_abort component_done=1
```

## Observed behavior in 2020.3.2

```text
callback.pre_abort component_done=0
component.pre_abort
```

Both hooks run once. The callback reads the flag before the component sets it. All four runs exit with status 0 and report zero UVM warnings, errors and fatals.

## Reproducer

Save this as `pre_abort_order.sv`. It calls `die()` directly to isolate the order of the two hooks.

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

## How to reproduce

Set `UVM_HOME` to the root of the unpacked [Accellera UVM release](https://www.accellera.org/downloads/standards/uvm) containing `src/uvm_pkg.sv`. Run with 2020.3.2, then repeat with 2020.3.1 in a separate build directory. Only the two lines printed by the example are shown above.

**Verilator 5.054** on macOS 27.2.1 (arm64), Apple Clang 21.0.0

```sh
src="$UVM_HOME/src"
verilator --binary --timing -j 6 -Wno-fatal -Wno-lint -Wno-style \
  --timescale 1ns/1ps -DUVM_NO_DPI -I"$src" \
  "$src/uvm_pkg.sv" pre_abort_order.sv --top-module pre_abort_order \
  --Mdir obj_dir
./obj_dir/Vpre_abort_order
```

**kirimasim 0.6.1** ([0ded42c6a7b4](https://github.com/kurochan001/kirimasim/commit/0ded42c6a7b468a0ccd0b77f33947da126d08c56)) ran on the same system with the same `src` setting. This build used upstream [slang at `ee345d42`](https://github.com/MikePopoloski/slang/commit/ee345d4253afc7ffa4e3be0b84169d5af0c17780) for SystemVerilog parsing and elaboration. This differs from the [default slang revision for this kirimasim commit](https://github.com/kurochan001/kirimasim/blob/0ded42c6a7b468a0ccd0b77f33947da126d08c56/cmake/Dependencies.cmake#L37-L44).

```sh
kirimasim --timescale=1ns/1ps -DUVM_NO_DPI "+incdir+$src" \
  "$src/uvm_pkg.sv" pre_abort_order.sv
```

Verilator produced no build warnings with these flags. With both releases, kirimasim warned about an escape sequence in `uvm_config_db_implementation.svh` and format flags in `uvm_objection.svh` and `uvm_tlm2_generic_payload.svh`.

## Where the order changes

In the 2020.3.2 release archive, `src/base/uvm_test_runner.svh` lines 317–318 set the state to `UVM_CORE_PRE_ABORT` and then call `top.m_do_pre_abort()`. The state change synchronously dispatches the registered callbacks through `uvm_coreservice.svh` line 459 and `uvm_core_state_callback.svh` line 128. At `uvm_run_test_callback.svh` line 69, that notification invokes `pre_abort()` before the component traversal starts.

Could you restore the order specified in F.7.3.2 while keeping both hooks in `UVM_CORE_PRE_ABORT`?
