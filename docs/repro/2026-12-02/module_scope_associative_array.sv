module module_scope_associative_array;
  int values[int];

  initial begin
    values[23] = 41;
    $display("UT: stored %0d", values[23]);
    $finish;
  end
endmodule
