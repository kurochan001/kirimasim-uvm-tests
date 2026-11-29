/*
:name: test_reg_tlm_adapter_bus2reg_enables_all_bytes_when_mask_is_empty
:description: bus2reg enables every read byte when the payload has no byte-enable pattern
:tags: u19 uvm
:type: simulation
:lrm: 1800.2-2020 19.2.2.2.2 19.2.1.2.6 19.1.2.1 19.1.2.2 19.1.2.3 19.1.2.5 19.1.2.6 12.3.4.2.9 12.3.4.2.12 12.3.4.2.13 12.3.4.2.15 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_reg_tlm_adapter_bus2reg_enables_all_bytes_when_mask_is_empty.expected
*/
// What it checks:
// Clearing the byte-enable array restores the full read data extent.
//
// How the expected output follows from the standard:
// 1800.2-2020 19.2.2.2.2 (UVM-TLM-BUS2REG-EMPTY-BYTE-ENABLE) converts
// each read payload into a generic operation. An empty array means the
// transaction does not use byte enables (12.3.4.2.12). Its four data
// bytes are all active. An explicit array of zeros disables every lane.
// Observe the source entries carried by the enabled result lanes.
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_reg_tlm_adapter_bus2reg_enables_all_bytes_when_mask_is_empty;
  import uvm_pkg::*;

  localparam uvm_reg_addr_t ADDRESS = 'h412;

  initial begin
    automatic uvm_reg_tlm_adapter adapter = new("adapter");
    automatic uvm_tlm_gp payload = new("payload");
    automatic string labels[3] = '{"all_on", "all_off", "empty"};
    uvm_reg_bus_op op;
    byte unsigned input_data[];
    byte unsigned enables[];
    bit [3:0] source_entries;
    int enabled_count;

    input_data = new[4];
    input_data[0] = 8'h21;
    input_data[1] = 8'h43;
    input_data[2] = 8'h65;
    input_data[3] = 8'h87;
    payload.set_read();
    payload.set_address(ADDRESS);
    payload.set_data(input_data);
    payload.set_data_length(input_data.size());
    payload.set_streaming_width(input_data.size());
    payload.set_response_status(UVM_TLM_OK_RESPONSE);

    foreach (labels[trial]) begin
      enables = new[trial == 2 ? 0 : input_data.size()];
      foreach (enables[index])
        enables[index] = (trial == 0) ? 8'hff : 8'h00;
      payload.set_byte_enable(enables);
      payload.set_byte_enable_length(enables.size());

      op.kind = UVM_WRITE;
      op.addr = 0;
      op.data = '1;
      op.n_bits = 32;
      op.byte_en = 0;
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
      $display("UT: %s mask_length %0d read_ok %0d enabled %0d entries %04b",
               labels[trial], payload.get_byte_enable_length(),
               op.kind == UVM_READ && op.addr == ADDRESS && op.status == UVM_IS_OK,
               enabled_count, source_entries);
    end
    $finish;
  end
endmodule
