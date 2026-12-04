// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module class_queue_ref_argument;
  class collector;
    int values[$];

    task add_items(ref int destination[$]);
      destination.push_back(4);
      #1;
      destination.push_back(8);
    endtask

    task collect();
`ifdef LOCAL_ACTUAL
      int local_values[$];
      add_items(local_values);
      foreach (local_values[index]) values.push_back(local_values[index]);
`else
      add_items(values);
`endif
    endtask
  endclass

  initial begin
    automatic collector sample = new;
    sample.collect();
    $display("UT: size %0d values %0d %0d", sample.values.size(),
             sample.values[0], sample.values[1]);
    $finish;
  end
endmodule
