// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module wide_vector_out_of_range_index;
  bit [32767:0] wide;
  bit [99:0] narrow;
  int index;
  bit wide_read, narrow_read;

  initial begin
    wide = 0;
    narrow = 0;
    for (int i = 0; i < 8; i++) begin
      index = 32768 + i;
      wide[index] = 1'b1;
      index = 100 + i;
      narrow[index] = 1'b1;
    end
    index = 32770;
    wide_read = wide[index];
    index = 102;
    narrow_read = narrow[index];
    $display("UT: wide low %h ones %0d read %0d", wide[7:0], $countones(wide), wide_read);
    $display("UT: narrow low %h ones %0d read %0d", narrow[7:0], $countones(narrow), narrow_read);
    $finish;
  end
endmodule
