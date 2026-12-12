// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

package override_pkg;
  class base_c;
    function int value(); return 11; endfunction
  endclass

  class derived_c extends base_c;
    virtual function int value(); return 21; endfunction
  endclass
endpackage

module virtual_override_of_a_non_virtual_method;
  import override_pkg::*;

`ifdef MODULE_EXTENSION
  // Never constructed or called.
  class module_extension extends base_c;
    virtual function int value(); return 31; endfunction
  endclass
`endif

  initial begin
    derived_c child;
    base_c parent;
    child = new;
    parent = child;
    $display("UT: base handle %0d", parent.value());
    $display("UT: derived handle %0d", child.value());
    $finish;
  end
endmodule
