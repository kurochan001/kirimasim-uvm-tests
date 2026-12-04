// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module class_assoc_default;
  class counter;
`ifdef EXPLICIT_LOOKUP
    int values[string];
`else
    int values[string] = '{default:17};
`endif

    function int read(string key);
`ifdef EXPLICIT_LOOKUP
      if (!values.exists(key)) return 17;
`endif
      return values[key];
    endfunction
  endclass

  initial begin
    automatic counter sample = new;
    sample.values["present"] = 9;
    $display("UT: missing %0d present %0d size %0d",
             sample.read("missing"), sample.read("present"), sample.values.num());
    $finish;
  end
endmodule
