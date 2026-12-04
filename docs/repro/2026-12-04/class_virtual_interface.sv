// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

interface byte_bus;
  bit [7:0] data;
endinterface

module class_virtual_interface;
  byte_bus first();
  byte_bus second();

`ifdef MODULE_PROPERTY
  virtual byte_bus selected;
`else
  class holder;
    virtual byte_bus selected;
  endclass
`endif

  initial begin
`ifdef MODULE_PROPERTY
    selected = second;
    selected.data = 8'h35;
`else
    automatic holder sample = new;
    sample.selected = second;
    sample.selected.data = 8'h35;
`endif
    $display("UT: first %0d second %0d", first.data, second.data);
    $finish;
  end
endmodule
