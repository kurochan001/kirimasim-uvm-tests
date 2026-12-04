// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module flag_waiters;
  class notification;
    bit changed;
    int entered;
    int woke;

    task wait_and_clear(bit defer_clear);
      entered++;
      wait (changed);
      if (defer_clear) #1;
      changed = 0;
      woke++;
    endtask
  endclass

  task automatic observe(bit defer_clear);
    notification notice = new;
    fork
      notice.wait_and_clear(defer_clear);
      notice.wait_and_clear(defer_clear);
    join_none
    #1;
    $display("UT: defer %0d entered %0d before %0d", defer_clear, notice.entered, notice.woke);
    notice.changed = 1;
    #2;
    $display("UT: defer %0d woke %0d", defer_clear, notice.woke);
    disable fork;
  endtask

  initial begin
    observe(0);
    observe(1);
    $finish;
  end
endmodule
