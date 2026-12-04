// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module implicit_super_hooks;
  class parent;
    rand bit [3:0] value;
    constraint selected { value == 9; }
`ifdef DEFINE_PARENT_HOOKS
    function void pre_randomize(); endfunction
    function void post_randomize(); endfunction
`endif
  endclass

  class child extends parent;
    int entered, completed;

    function void pre_randomize();
      super.pre_randomize();
      entered++;
    endfunction

    function void post_randomize();
      super.post_randomize();
      completed++;
    endfunction
  endclass

  initial begin
    automatic child sample = new;
    if (sample.randomize() != 1) $fatal(1, "randomize failed");
    $display("UT: value %0d pre %0d post %0d", sample.value, sample.entered, sample.completed);
    $finish;
  end
endmodule
