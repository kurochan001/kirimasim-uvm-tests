module class_member_associative_array;
  class registry;
    local int values[int];

    function int store_and_load(int key, int value);
      values[key] = value;
      return values[key];
    endfunction
  endclass

  initial begin
    automatic registry records = new();
    $display("UT: stored %0d", records.store_and_load(23, 41));
    $finish;
  end
endmodule
