/*
:name: test_memory_region_burst_write_updates_only_its_absolute_locations
:description: An in-range region burst writes its translated locations through a real uvm_mem (IEEE 1800.2-2020 Section 18.12.7.2.10)
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.12.7.2.10 18.12.5.1 18.6.5.3 18.2.3.4 19.4.2.3 19.1.1.2.3 19.1.1.2.4 19.1.1.2.5 19.1.1.2.6
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_memory_region_burst_write_updates_only_its_absolute_locations.expected
*/
// Both elements have the full memory width. The valid burst starts at relative
// offset two and ends at the last location of the reservation. A user frontdoor
// implements storage and exposes the absolute locations updated by uvm_mem.
module test_memory_region_burst_write_updates_only_its_absolute_locations;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam int WIDTH = $bits(uvm_reg_data_t);
  localparam int BYTES = (WIDTH + 7) / 8;

  class model_block extends uvm_reg_block;
    function new(); super.new("model"); endfunction
  endclass

  class storage_frontdoor extends uvm_reg_frontdoor;
    uvm_reg_data_t storage[16];
    int writes;
    uvm_reg_addr_t write_offset;
    int unsigned write_size;

    function new(); super.new("storage"); endfunction

    virtual task body();
      write_offset = rw_info.get_offset();
      write_size = rw_info.get_value_size();
      if (rw_info.get_kind() != UVM_BURST_WRITE || write_offset >= $size(storage) ||
          write_size > $size(storage) - write_offset) begin
        rw_info.set_status(UVM_NOT_OK);
        return;
      end

      writes++;
      for (int i = 0; i < write_size; i++)
        storage[write_offset + i] = rw_info.get_value(i);
      rw_info.set_status(UVM_IS_OK);
    endtask
  endclass

  class region_burst_test extends uvm_test;
    `uvm_component_utils(region_burst_test)
    model_block model;
    uvm_mem memory;
    uvm_reg_map mapping;
    storage_frontdoor frontdoor;

    function new(string name, uvm_component parent); super.new(name, parent); endfunction

    virtual function void build_phase(uvm_phase phase);
      uvm_sequencer #(uvm_sequence_item) sequencer;
      super.build_phase(phase);
      model = new();
      model.configure();
      memory = new("memory", 16, WIDTH);
      memory.configure(model);
      mapping = model.create_map("bus", 0, BYTES, UVM_LITTLE_ENDIAN);
      frontdoor = new();
      mapping.add_mem(memory, 0, "RW", 0, frontdoor);
      sequencer = new("sequencer", this);
      mapping.set_sequencer(sequencer);
      model.lock_model();
    endfunction

    virtual task run_phase(uvm_phase phase);
      uvm_mem_mam_cfg cfg = new();
      uvm_mem_mam manager;
      uvm_mem_region low, target, high;
      uvm_status_e status;
      uvm_reg_data_t control[] = '{'h611, 'h722};
      uvm_reg_data_t payload[] = '{'ha83, 'hb94};

      phase.raise_objection(this);
      cfg.n_bytes = BYTES;
      cfg.start_offset = 0;
      cfg.end_offset = 15;
      cfg.mode = uvm_mem_mam::GREEDY;
      cfg.locality = uvm_mem_mam::BROAD;
      manager = new("manager", cfg, memory);
      low = manager.reserve_region(2, 2*BYTES);
      target = manager.reserve_region(8, 4*BYTES);
      high = manager.reserve_region(12, 2*BYTES);
      if (low == null || target == null || high == null) $fatal(1, "missing reservation");

      frontdoor.storage[2] = 'h21;
      frontdoor.storage[3] = 'h32;
      frontdoor.storage[9] = 'h93;
      frontdoor.storage[12] = 'hc4;

      memory.burst_write(status, 6, control, UVM_FRONTDOOR, mapping);
      $display("UT: control status %0d offset %0d size %0d storage %0h %0h",
               status == UVM_IS_OK, frontdoor.write_offset, frontdoor.write_size,
               frontdoor.storage[6], frontdoor.storage[7]);
      target.burst_write(status, 2, payload, UVM_FRONTDOOR, mapping);
      $display("UT: region status %0d calls %0d offset %0d size %0d storage %0h %0h",
               status == UVM_IS_OK, frontdoor.writes, frontdoor.write_offset, frontdoor.write_size,
               frontdoor.storage[10], frontdoor.storage[11]);
      $display("UT: sentinels %0h %0h %0h %0h", frontdoor.storage[2], frontdoor.storage[3],
               frontdoor.storage[9], frontdoor.storage[12]);
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("region_burst_test");
  initial begin #100; $fatal(1, "region burst watchdog"); end
endmodule
