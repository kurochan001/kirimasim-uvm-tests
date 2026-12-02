/*
:name: test_memory_region_first_offset_past_end_protects_neighbor
:description: A memory region does not access the first location of its neighbor
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.12.7.2.8 18.12 18.12.5.1 18.12.7.2.9 18.12.7.2.12 18.12.7.2.13 18.6.3.1 18.6.3.2 18.6.5.1 18.6.5.2 18.6.5.5 18.6.5.6 18.6.7.2 18.1.2.1 18.1.2.2 18.1.2.3 18.1.2.6 18.2.3.4 19.5.2.1 19.5.2.6 19.5.2.7 19.1.1.2.4 19.1.1.2.5 19.1.1.2.6 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_memory_region_first_offset_past_end_protects_neighbor.expected
*/
// What it checks:
// A valid last location accepts accesses. The next offset should not reach
// the adjacent reservation through this descriptor.
// How the expected output follows from the standard:
// 18.12 describes regions as separately accessible memories. The four
// access clauses target a location within the region. The test takes that
// wording to protect the neighbor even on an out-of-range call. It leaves
// the diagnostic, status and invalid-read data unconstrained.

module test_memory_region_first_offset_past_end_protects_neighbor;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam uvm_reg_addr_t REGION_START = 4;
  localparam uvm_reg_addr_t REGION_LEN = 2;
  localparam uvm_reg_addr_t NEIGHBOR_START = REGION_START + REGION_LEN;
  localparam uvm_reg_data_t NEIGHBOR_VALUE = 'ha6;

  class model_block extends uvm_reg_block;
    function new(); super.new("block", UVM_NO_COVERAGE); endfunction
  endclass

  class storage_backdoor extends uvm_reg_backdoor;
    uvm_reg_data_t values[16];
    int calls;
    function new(); super.new("storage"); endfunction

    virtual task read(uvm_reg_item rw);
      calls++;
      rw.set_value(values[rw.get_offset()], 0);
      rw.set_status(UVM_IS_OK);
    endtask

    virtual task write(uvm_reg_item rw);
      calls++;
      values[rw.get_offset()] = rw.get_value(0);
      rw.set_status(UVM_IS_OK);
    endtask
  endclass

  class boundary_report_catcher extends uvm_report_catcher;
    virtual function action_e catch();
      if (get_severity() inside {UVM_WARNING, UVM_ERROR, UVM_FATAL})
        return CAUGHT;
      return THROW;
    endfunction
  endclass

  initial begin
    automatic model_block blk = new();
    automatic uvm_mem mem = new("mem", 16, 8, "RW", UVM_NO_COVERAGE);
    automatic storage_backdoor storage = new();
    automatic boundary_report_catcher catcher = new();
    uvm_reg_map mapping;
    uvm_mem_region target;
    uvm_mem_region neighbor;
    uvm_status_e status;
    uvm_reg_data_t value;
    bit inside_ok;
    int calls_before;

    blk.configure();
    mem.configure(blk);
    mem.set_backdoor(storage);
    mapping = blk.create_map("map", 0, 1, UVM_LITTLE_ENDIAN);
    mapping.add_mem(mem, 0, "RW");
    blk.lock_model();
    target = mem.mam.reserve_region(REGION_START, REGION_LEN);
    neighbor = mem.mam.reserve_region(NEIGHBOR_START, REGION_LEN);
    if (target == null || neighbor == null)
      $fatal(1, "could not establish neighboring reservations");
    storage.values[NEIGHBOR_START] = NEIGHBOR_VALUE;

    target.write(status, REGION_LEN - 1, 'h52, UVM_BACKDOOR, mapping);
    inside_ok = status == UVM_IS_OK && storage.values[NEIGHBOR_START - 1] == 'h52;
    target.read(status, REGION_LEN - 1, value, UVM_BACKDOOR, mapping);
    inside_ok &= status == UVM_IS_OK && value == 'h52;
    target.poke(status, REGION_LEN - 1, 'h79);
    inside_ok &= status == UVM_IS_OK && storage.values[NEIGHBOR_START - 1] == 'h79;
    target.peek(status, REGION_LEN - 1, value);
    inside_ok &= status == UVM_IS_OK && value == 'h79;
    $display("UT: last_inside %0d neighbor %0d",
             inside_ok, storage.values[NEIGHBOR_START] == NEIGHBOR_VALUE);

    uvm_report_cb::add(null, catcher);
    calls_before = storage.calls;
    target.read(status, REGION_LEN, value, UVM_BACKDOOR, mapping);
    $display("UT: past_end read_blocked %0d", storage.calls == calls_before);
    calls_before = storage.calls;
    target.write(status, REGION_LEN, 'h18, UVM_BACKDOOR, mapping);
    $display("UT: past_end write_blocked %0d neighbor %0d",
             storage.calls == calls_before, storage.values[NEIGHBOR_START] == NEIGHBOR_VALUE);
    storage.values[NEIGHBOR_START] = NEIGHBOR_VALUE;
    calls_before = storage.calls;
    target.peek(status, REGION_LEN, value);
    $display("UT: past_end peek_blocked %0d", storage.calls == calls_before);
    calls_before = storage.calls;
    target.poke(status, REGION_LEN, 'h81);
    $display("UT: past_end poke_blocked %0d neighbor %0d",
             storage.calls == calls_before, storage.values[NEIGHBOR_START] == NEIGHBOR_VALUE);
    uvm_report_cb::delete(null, catcher);

    storage.values[NEIGHBOR_START] = NEIGHBOR_VALUE;
    neighbor.peek(status, 0, value);
    $display("UT: neighbor_descriptor %0d", status == UVM_IS_OK && value == NEIGHBOR_VALUE);
    $finish;
  end
endmodule
