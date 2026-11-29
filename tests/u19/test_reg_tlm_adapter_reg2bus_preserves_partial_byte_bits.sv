/*
:name: test_reg_tlm_adapter_reg2bus_preserves_partial_byte_bits
:description: reg2bus preserves the valid source bits of a partial-byte write
:tags: u19 uvm
:type: simulation
:lrm: 1800.2-2020 19.2.2.2.1 19.2.1.2.5 19.1.2.1 19.1.2.2 19.1.2.3 19.1.2.4 19.1.2.5 12.3.4.2.9 12.3.4.2.10 12.3.4.2.12 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_reg_tlm_adapter_reg2bus_preserves_partial_byte_bits.expected
*/
// What it checks:
// The enabled payload bytes include the whole source byte and the valid
// bits of the partial source byte.
//
// How the expected output follows from the standard:
// 1800.2-2020 19.2.2.2.1 (UVM-TLM-REG2BUS-PARTIAL-BYTE-BITS) carries the
// source data into a generic payload (19.1.2.3). The source's n_bits says
// which bits participate (19.1.2.4), and byte_en selects both source lanes
// (19.1.2.5). Match the two enabled payload bytes in either order,
// comparing only the valid low bits of the partial byte.
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_reg_tlm_adapter_reg2bus_preserves_partial_byte_bits;
  import uvm_pkg::*;

  initial begin
    automatic uvm_reg_tlm_adapter adapter = new("adapter");
    uvm_reg_bus_op source;
    uvm_sequence_item item;
    uvm_tlm_gp payload;
    byte unsigned bytes[];
    byte unsigned enables[];

    for (int trial = 0; trial < 2; trial++) begin
      automatic byte unsigned enabled_bytes[$];
      byte unsigned partial_mask;
      byte unsigned full_byte;
      byte unsigned partial_bits;
      int unsigned data_length;
      int unsigned enable_length;
      bit valid_data;

      source.kind = UVM_WRITE;
      source.addr = (trial == 0) ? 'h135 : 'h267;
      source.data = (trial == 0) ? 16'hfda4 : 16'hb2c7;
      source.n_bits = (trial == 0) ? 9 : 13;
      source.byte_en = 'h3;
      source.status = UVM_IS_OK;
      item = adapter.reg2bus(source);
      if (!$cast(payload, item) || payload == null)
        $fatal(1, "adapter returned the wrong payload");

      payload.get_data(bytes);
      payload.get_byte_enable(enables);
      data_length = payload.get_data_length();
      enable_length = payload.get_byte_enable_length();
      if (data_length * 8 < source.n_bits || bytes.size() < data_length ||
          enables.size() < enable_length)
        $fatal(1, "payload storage does not cover the transfer");

      for (int index = 0; index < data_length; index++) begin
        byte unsigned enable_value;
        enable_value = enable_length == 0 ? 8'hff : enables[index % enable_length];
        if (enable_value == 8'hff)
          enabled_bytes.push_back(bytes[index]);
        else if (enable_value != 8'h00)
          $fatal(1, "invalid byte-enable value");
      end

      partial_mask = (8'h1 << (source.n_bits - 8)) - 8'h1;
      full_byte = source.data[7:0];
      partial_bits = source.data[15:8] & partial_mask;
      valid_data = 0;
      if (enabled_bytes.size() == 2) begin
        valid_data =
          (enabled_bytes[0] == full_byte && (enabled_bytes[1] & partial_mask) == partial_bits) ||
          (enabled_bytes[1] == full_byte && (enabled_bytes[0] & partial_mask) == partial_bits);
      end
      $display("UT: bits %0d write %0d address %0h enabled %0d valid_data %0d",
               source.n_bits, payload.is_write(), payload.get_address(),
               enabled_bytes.size(), valid_data);
    end
    $finish;
  end
endmodule
