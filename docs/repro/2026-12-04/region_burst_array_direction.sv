// IEEE 1800-2023 7.5 and 13.5: isolate the dynamic array at a burst-read
// wrapper boundary. The backend uses the size visible through its ref argument.
module region_burst_array_direction;
  typedef bit [15:0] word_t;

  task automatic read_words(input int start_offset, ref word_t values[]);
    $display("UT: backend offset %0h words %0d", start_offset, values.size());
    foreach (values[index]) values[index] = word_t'(start_offset + index);
  endtask

  task automatic output_wrapper(input int offset, output word_t values[]);
    read_words(32'h30 + offset, values);
  endtask

  task automatic ref_wrapper(input int offset, ref word_t values[]);
    read_words(32'h30 + offset, values);
  endtask

  task automatic sized_output_wrapper(input int offset, input int count, output word_t values[]);
    values = new[count];
    read_words(32'h30 + offset, values);
  endtask

  initial begin
    word_t results[];
    results = new[2];
    $display("UT: before output words %0d", results.size());
    output_wrapper(4, results);
    $display("UT: after output words %0d", results.size());

    results = new[2];
    ref_wrapper(4, results);
    $display("UT: after ref words %0d data %0h %0h",
             results.size(), results[0], results[1]);

    sized_output_wrapper(4, 2, results);
    $display("UT: after sized output words %0d data %0h %0h",
             results.size(), results[0], results[1]);
    $finish;
  end
endmodule
