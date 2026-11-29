/*
:name: test_reg_tlm_adapter_bus2reg_limits_active_bytes_to_data_length
:description: bus2reg limits active read data to the declared transfer length
:tags: u19 uvm
:type: simulation
:lrm: 1800.2-2020 19.2.2.2.2 19.2.1.2.6 19.1.2.1 19.1.2.2 19.1.2.3 19.1.2.5 19.1.2.6 12.3.4.2.9 12.3.4.2.10 12.3.4.2.12 12.3.4.2.13 12.3.4.2.14 12.3.4.2.24 12.3.4.2.27 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_reg_tlm_adapter_bus2reg_limits_active_bytes_to_data_length.expected
*/
// What it checks:
// Shortening the read to two bytes leaves the backing array intact and
// excludes the last two stored bytes from the enabled operation lanes.
//
// How the expected output follows from the standard:
// 1800.2-2020 19.2.2.2.2 (UVM-TLM-BUS2REG-DATA-LENGTH-LIMIT) converts
// the payload to a register operation. The declared data length limits the
// transfer (12.3.4.2.10). The four-entry mask enables every participating
// byte (12.3.4.2.12). Only the participating bytes can be active in the
// converted operation (19.1.2.3, 19.1.2.5).
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_reg_tlm_adapter_bus2reg_limits_active_bytes_to_data_length;
  import uvm_pkg::*;

  localparam uvm_reg_addr_t ADDRESS = 'h426;

  initial begin
    automatic uvm_reg_tlm_adapter adapter = new("adapter");
    automatic uvm_tlm_gp payload = new("payload");
    uvm_reg_bus_op op;
    byte unsigned input_data[];
    byte unsigned mask[];
    byte unsigned stored_data[];

    input_data = '{8'h21, 8'h43, 8'h65, 8'h87};
    mask = '{8'hff, 8'hff, 8'hff, 8'hff};
    payload.set_read();
    payload.set_address(ADDRESS);
    payload.set_data(input_data);
    payload.set_byte_enable(mask);
    payload.set_byte_enable_length(mask.size());
    payload.set_streaming_width(0);
    payload.set_response_status(UVM_TLM_OK_RESPONSE);

    for (int trial = 0; trial < 2; trial++) begin
      int length;
      int enabled_count;
      bit [3:0] source_entries;

      length = (trial == 0) ? 4 : 2;
      payload.set_data_length(length);
      payload.get_data(stored_data);

      op.kind = UVM_WRITE;
      op.addr = 0;
      op.data = '1;
      op.n_bits = 8 * length;
      op.byte_en = 0;
      op.status = UVM_NOT_OK;
      adapter.bus2reg(payload, op);

      enabled_count = 0;
      source_entries = 0;
      for (int lane = 0; lane < mask.size(); lane++) begin
        if (op.byte_en[lane]) begin
          enabled_count++;
          foreach (input_data[index])
            if (op.data[8 * lane +: 8] == input_data[index]) source_entries[index] = 1;
        end
      end
      $display("UT: length %0d storage %0d read_ok %0d enabled %0d entries %04b",
               length, stored_data.size(),
               op.kind == UVM_READ && op.addr == ADDRESS && op.status == UVM_IS_OK,
               enabled_count, source_entries);
    end
    $finish;
  end
endmodule
