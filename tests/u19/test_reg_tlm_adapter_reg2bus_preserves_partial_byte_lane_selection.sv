/*
:name: test_reg_tlm_adapter_reg2bus_preserves_partial_byte_lane_selection
:description: reg2bus preserves the selected lane of a partial-byte write
:tags: u19 uvm
:type: simulation
:lrm: 1800.2-2020 19.2.2.2.1 19.2.1.2.5 19.1.2.1 19.1.2.2 19.1.2.3 19.1.2.4 19.1.2.5 12.3.4.2.9 12.3.4.2.10 12.3.4.2.12 12.3.4.2.13 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_reg_tlm_adapter_reg2bus_preserves_partial_byte_lane_selection.expected
*/
// What it checks:
// Each partial-byte write selects either its full byte or its partial byte.
//
// How the expected output follows from the standard:
// 1800.2-2020 19.2.2.2.1 (UVM-TLM-REG2BUS-PARTIAL-BYTE-LANE-SELECTION)
// converts the write to a generic payload. The source's n_bits gives the bit
// extent (19.1.2.4) and byte_en selects one lane (19.1.2.5). The payload mask
// identifies the corresponding data byte (12.3.4.2.12). Only the valid low
// bits of an enabled partial byte contribute to the check.
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_reg_tlm_adapter_reg2bus_preserves_partial_byte_lane_selection;
  import uvm_pkg::*;

  initial begin
    automatic uvm_reg_tlm_adapter adapter = new("adapter");
    uvm_reg_bus_op source;
    uvm_sequence_item item;
    uvm_tlm_gp payload;
    byte unsigned bytes[];
    byte unsigned enables[];

    source.kind = UVM_WRITE;
    source.status = UVM_IS_OK;
    for (int trial = 0; trial < 2; trial++) begin
      source.addr = (trial == 0) ? 'h135 : 'h267;
      source.n_bits = (trial == 0) ? 9 : 13;
      // The full and partial bytes differ even in their shared valid bits.
      source.data = (trial == 0) ? 16'hfda4 : 16'hb2c7;

      for (int lane = 0; lane < 2; lane++) begin
        byte unsigned valid_mask;
        byte unsigned selected_byte;
        int unsigned data_length;
        int unsigned enable_length;
        int enabled_count;
        bit data_matches;

        source.byte_en = uvm_reg_byte_en_t'(1) << lane;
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

        valid_mask = (lane == 0) ? 8'hff : (8'h1 << (source.n_bits - 8)) - 8'h1;
        selected_byte = source.data[8 * lane +: 8] & valid_mask;
        enabled_count = 0;
        data_matches = 0;
        for (int index = 0; index < data_length; index++) begin
          byte unsigned enable_value;
          enable_value = (enable_length == 0) ? 8'hff : enables[index % enable_length];
          if (enable_value == 8'hff) begin
            enabled_count++;
            data_matches = (bytes[index] & valid_mask) == selected_byte;
          end else if (enable_value != 8'h00) begin
            $fatal(1, "invalid byte-enable value");
          end
        end

        $display("UT: bits %0d lane %0d write %0d address %0h enabled %0d selected_data %0d",
                 source.n_bits, lane, payload.is_write(), payload.get_address(),
                 enabled_count, enabled_count == 1 && data_matches);
      end
    end
    $finish;
  end
endmodule
