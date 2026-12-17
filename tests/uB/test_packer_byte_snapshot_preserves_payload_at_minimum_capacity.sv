/*
:name: test_packer_byte_snapshot_preserves_payload_at_minimum_capacity
:description: A fresh packer restores every byte across the default capacity boundary
:tags: uB uvm
:type: simulation
:lrm: 1800.2-2020 B.6.3 16.5.3.1 16.5.3.2 16.5.3.3 16.5.4.9 16.5.4.17 1800-2023 6.21 7.5 11.4.5 13.5.2
:uvm: 2020.3.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_packer_byte_snapshot_preserves_payload_at_minimum_capacity.expected
*/
// What it checks:
// A byte snapshot transferred to another compatible packer retains all
// payload bytes up to the 32768-bit default minimum.
//
// How the expected output follows from the standard:
// This test reads B.6.3 as a minimum for fields, excluding private state
// (UVM-SIZE-VERSION-PACKER-MINIMUM-RETENTION). Under 16.5.3.1-3, a snapshot
// restores the unread fields and size without consuming the writer. Pack
// and unpack matching 8-bit fields (16.5.4.9 and 16.5.4.17). Every value
// must survive and the reader must finish empty. No serialized length,
// byte order or particular encoding of private state is assumed.
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_packer_byte_snapshot_preserves_payload_at_minimum_capacity;
  import uvm_pkg::*;

  function automatic byte unsigned payload(int index);
    return 8'ha5 ^ index[7:0];
  endfunction

  function automatic void round_trip(int count);
    uvm_packer writer = new();
    uvm_packer reader = new();
    byte unsigned snapshot[];
    uvm_integral_t value;
    int first_bad = 0, wrong = 0;
    bit sizes_ok;

    writer.flush();
    for (int i = 0; i < count; i++)
      writer.pack_field_int(payload(i), 8);
    writer.get_packed_bytes(snapshot);
    reader.flush();
    reader.set_packed_bytes(snapshot);
    sizes_ok = reader.get_packed_size() == count * 8;
    for (int i = 0; i < count; i++) begin
      value = reader.unpack_field_int(8);
      if (value[7:0] !== payload(i)) begin
        if (wrong == 0) first_bad = i + 1;
        wrong++;
      end
    end
    sizes_ok &= reader.get_packed_size() == 0;
    sizes_ok &= writer.get_packed_size() == count * 8;
    $display("UT: snapshot bytes %0d sizes %0d first_bad %0d wrong %0d",
             count, sizes_ok, first_bad, wrong);
  endfunction

  initial begin
    // Straddle the last eight bytes one byte at a time. Include a shorter
    // control and never ask for more than the specified minimum.
    for (int n = 4087; n <= 4096; n++) round_trip(n);
    $finish;
  end
endmodule
