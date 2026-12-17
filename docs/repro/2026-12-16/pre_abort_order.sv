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
