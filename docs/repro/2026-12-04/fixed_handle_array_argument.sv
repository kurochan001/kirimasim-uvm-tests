// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module fixed_handle_array_argument;
  class item;
    int value;

    function new(int value);
      this.value = value;
    endfunction
  endclass

  class probe;
    item slots[3];

    function new();
      foreach (slots[index]) slots[index] = new(11 * (index + 1));
    endfunction

    function void consume(input item values[]);
      $display("UT: size %0d", values.size());
      foreach (values[index])
        $display("UT: index %0d value %0d same %0d", index, values[index].value,
                 values[index] == slots[index]);
    endfunction

    function void transfer();
`ifdef USE_DYNAMIC_ACTUAL
      item actual[] = new[3];
      foreach (slots[index]) actual[index] = slots[index];
      consume(actual);
`else
      consume(slots);
`endif
    endfunction
  endclass

  initial begin
    automatic probe sample = new;
    sample.transfer();
    $finish;
  end
endmodule
