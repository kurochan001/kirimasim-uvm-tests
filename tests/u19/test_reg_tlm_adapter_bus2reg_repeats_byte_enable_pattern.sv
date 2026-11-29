/*
:name: test_reg_tlm_adapter_bus2reg_repeats_byte_enable_pattern
:description: bus2reg applies a short byte-enable pattern across the whole read payload
:tags: u19 uvm
:type: simulation
:lrm: 1800.2-2020 19.2.2.2.2 19.2.1.2.6 19.1.2.1 19.1.2.2 19.1.2.3 19.1.2.5 19.1.2.6 12.3.4.2.9 12.3.4.2.12 12.3.4.2.13 12.3.4.2.15 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_reg_tlm_adapter_bus2reg_repeats_byte_enable_pattern.expected
*/
// What it checks:
// Short and expanded byte-enable patterns select the same data entries.
//
// How the expected output follows from the standard:
// 1800.2-2020 19.2.2.2.2 (UVM-TLM-BUS2REG-REPEATED-BYTE-ENABLE)
// converts the payload into the caller's operation. Clause 12.3.4.2.12
// defines a short mask as repeating across the data. Clauses 19.1.2.3
// and 19.1.2.5 associate each enabled lane with its data. Compare the
// indices of the source bytes carried by the enabled result lanes.
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_reg_tlm_adapter_bus2reg_repeats_byte_enable_pattern;
  import uvm_pkg::*;

  localparam uvm_reg_addr_t ADDRESS = 'h320;

  initial begin
    automatic uvm_reg_tlm_adapter adapter = new("adapter");
    automatic uvm_tlm_gp payload = new("payload");
    uvm_reg_bus_op op;
    byte unsigned input_data[];
    byte unsigned enables[];
    bit [3:0] source_entries;
    int enabled_count;

    input_data = new[4];
    input_data[0] = 8'h12;
    input_data[1] = 8'h34;
    input_data[2] = 8'ha7;
    input_data[3] = 8'hd8;
    payload.set_read();
    payload.set_address(ADDRESS);
    payload.set_data(input_data);
    payload.set_data_length(input_data.size());
    payload.set_streaming_width(input_data.size());
    payload.set_response_status(UVM_TLM_OK_RESPONSE);

    for (int period = 4; period >= 2; period -= 2) begin
      enables = new[period];
      for (int parity = 0; parity < 2; parity++) begin
        foreach (enables[index])
          enables[index] = (index % 2 == parity) ? 8'hff : 8'h00;
        payload.set_byte_enable(enables);
        payload.set_byte_enable_length(enables.size());

        op.kind = UVM_WRITE;
        op.addr = 0;
        op.data = '1;
        op.n_bits = 32;
        op.byte_en = '1;
        op.status = UVM_NOT_OK;
        adapter.bus2reg(payload, op);

        source_entries = 0;
        enabled_count = 0;
        for (int lane = 0; lane < input_data.size(); lane++) begin
          if (op.byte_en[lane]) begin
            enabled_count++;
            foreach (input_data[index])
              if (op.data[8 * lane +: 8] == input_data[index]) source_entries[index] = 1;
          end
        end
        $display("UT: period %0d parity %0d read_ok %0d enabled %0d entries %04b",
                 period, parity, op.kind == UVM_READ && op.addr == ADDRESS &&
                                 op.status == UVM_IS_OK,
                 enabled_count, source_entries);
      end
    end
    $finish;
  end
endmodule
