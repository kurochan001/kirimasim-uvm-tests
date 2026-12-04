// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module randc_two_cycles;
  class item;
    randc bit [1:0] lane;
  endclass

  initial begin
    automatic item value = new;
    bit [3:0] seen;
    int full_cycles;
    full_cycles = 0;
    for (int cycle = 0; cycle < 2; cycle++) begin
      seen = 0;
      repeat (4) begin
        if (value.randomize() == 0) $fatal(1, "randomize failed");
        seen[value.lane] = 1;
      end
      if (seen == 4'b1111) full_cycles++;
    end
    $display("UT: full_cycles %0d", full_cycles);
    $finish;
  end
endmodule
