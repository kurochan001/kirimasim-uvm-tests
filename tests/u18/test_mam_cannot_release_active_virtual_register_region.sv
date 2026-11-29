/*
:name: test_mam_cannot_release_active_virtual_register_region
:description: Releasing an active virtual register region through the memory allocation manager preserves the reservation
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.9.1.1.5 18.9.1.1.3 18.9.1.1.6 18.9.1.2.2 18.9.1.1.1 18.9.1.1.2 18.6.3.1 18.6.3.2 18.1.2.1 18.1.2.2 18.12.5.1 18.12.5.3 18.12.6.2
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_mam_cannot_release_active_virtual_register_region.expected
*/
// What it checks:
// The manager cannot release a region that implements a virtual register
// array. The virtual register's release operation makes its region reusable.
// How the expected output follows from the standard:
// 18.9.1.1.5 and 18.9.1.1.6 distinguish the two release paths. The protected
// region remains in the manager under 18.12.6.2 and blocks an overlapping
// reservation under 18.12.5.1. A separate model checks the legal release path.

module test_mam_cannot_release_active_virtual_register_region;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam uvm_reg_addr_t BASE_OFFSET = 'h8;
  localparam int ARRAY_SIZE = 2;

  class model_block extends uvm_reg_block;
    function new(string name); super.new(name, UVM_NO_COVERAGE); endfunction
  endclass

  class release_report_catcher extends uvm_report_catcher;
    virtual function action_e catch();
      if (get_severity() == UVM_ERROR)
        return CAUGHT;
      return THROW;
    endfunction
  endclass

  function automatic void check_release(string model_name, bit via_manager);
    model_block blk = new(model_name);
    uvm_mem mem = new("mem", 32, 8, "RW", UVM_NO_COVERAGE);
    uvm_vreg vreg = new("vreg", 8);
    uvm_mem_mam manager;
    uvm_mem_region original;
    uvm_mem_region first_region;
    uvm_mem_region replacement;
    release_report_catcher report_catcher = new();

    blk.configure();
    mem.configure(blk);
    vreg.configure(blk);
    manager = mem.mam;
    if (!vreg.implement(ARRAY_SIZE, mem, BASE_OFFSET, 1))
      $fatal(1, "dynamic virtual register implementation failed");
    original = vreg.get_region();
    if (original == null || manager.for_each(1) != original)
      $fatal(1, "dynamic implementation did not reserve its region");

    if (via_manager) begin
      // The release attempt and the overlap probe may report errors.
      uvm_report_cb::add(null, report_catcher);
      manager.release_region(original);
      first_region = manager.for_each(1);
      replacement = manager.reserve_region(BASE_OFFSET, ARRAY_SIZE);
      uvm_report_cb::delete(null, report_catcher);
      $display("UT: manager retained %0d vreg_implemented %0d overlap_rejected %0d",
               first_region == original,
               vreg.get_region() == original && vreg.get_memory() == mem,
               replacement == null);
    end else begin
      vreg.release_region();
      first_region = manager.for_each(1);
      replacement = manager.reserve_region(BASE_OFFSET, ARRAY_SIZE);
      $display("UT: vreg removed %0d vreg_unimplemented %0d range_available %0d",
               first_region == null,
               vreg.get_region() == null && vreg.get_memory() == null,
               replacement != null);
    end
  endfunction

  initial begin
    check_release("manager_release_model", 1);
    check_release("vreg_release_model", 0);
    $finish;
  end
endmodule
