// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

package pool_dispatch_pkg;
  class pool_base;
    function int hidden();
      return 11;
    endfunction

    virtual function int dispatched();
      return 12;
    endfunction
  endclass
endpackage

module pool_dispatch;
  import pool_dispatch_pkg::*;

  class pool_extension extends pool_base;
    virtual function int hidden();
      return 21;
    endfunction

    virtual function int dispatched();
      return 22;
    endfunction
  endclass

  initial begin
    pool_base parent;
    pool_extension child;
    child = new;
    parent = child;
    $display("UT: base hidden %0d", parent.hidden());
    $display("UT: derived hidden %0d", child.hidden());
    $display("UT: base virtual %0d", parent.dispatched());
    $finish;
  end
endmodule
