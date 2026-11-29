/*
:name: test_mam_reconfigure_keeps_location_width
:description: Reconfiguration preserves the manager's byte width when widening or narrowing is requested
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.12.4.2 18.12.4.1 18.12.5.1 18.12.6.2 18.12.7.2.1 18.12.7.2.2 18.12.7.2.3 18.12.7.2.4 18.12.9.2.1 18.12.9.2.2 18.12.9.2.3 18.12.9.2.4 18.12.9.2.5
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_mam_reconfigure_keeps_location_width.expected
*/
// What it checks:
// An empty manager keeps its original number of bytes per memory location
// after an attempt to change that width. A subsequent reservation uses the
// original width. A compatible change of bounds leaves the reservation active.
// How the expected output follows from the standard:
// 18.12.4.2 fixes the width at construction. Reserving five bytes at offset 4
// uses three two-byte locations or two four-byte locations under 18.12.5.1
// and 18.12.7.2.1 through 18.12.7.2.4.

module test_mam_reconfigure_keeps_location_width;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class width_report_catcher extends uvm_report_catcher;
    virtual function action_e catch();
      if (get_severity() == UVM_ERROR)
        return CAUGHT;
      return THROW;
    endfunction
  endclass

  function automatic uvm_mem_mam_cfg new_config(int unsigned width,
                                                uvm_reg_addr_t first,
                                                uvm_reg_addr_t last);
    uvm_mem_mam_cfg cfg = new();
    cfg.n_bytes = width;
    cfg.start_offset = first;
    cfg.end_offset = last;
    cfg.mode = uvm_mem_mam::GREEDY;
    cfg.locality = uvm_mem_mam::BROAD;
    return cfg;
  endfunction

  function automatic void check_width(int unsigned initial_width,
                                      int unsigned requested_width);
    uvm_mem_mam manager = new("mam", new_config(initial_width, 0, 15));
    uvm_mem_mam_cfg incompatible = new_config(requested_width, 0, 15);
    uvm_mem_mam_cfg compatible = new_config(initial_width, 3, 12);
    uvm_mem_mam_cfg current;
    uvm_mem_mam_cfg previous;
    uvm_mem_region region;
    uvm_mem_region first_region;
    uvm_mem_region next_region;
    width_report_catcher catcher = new();
    bit adopted_bounds;
    bit retained_region;

    // The expected output concerns allocation state, regardless of reports.
    uvm_report_cb::add(null, catcher);
    void'(manager.reconfigure(incompatible));
    uvm_report_cb::delete(null, catcher);
    current = manager.reconfigure();
    region = manager.reserve_region(4, 5);
    if (current == null || region == null)
      $fatal(1, "allocation probe could not run");
    $display("UT: width %0d to %0d now %0d start %0d end %0d len %0d bytes %0d",
             initial_width, requested_width, current.n_bytes,
             region.get_start_offset(), region.get_end_offset(),
             region.get_len(), region.get_n_bytes());

    previous = manager.reconfigure(compatible);
    current = manager.reconfigure();
    if (previous == null || current == null)
      $fatal(1, "compatible reconfiguration did not return configurations");
    adopted_bounds = current.n_bytes == initial_width &&
                     current.start_offset == 3 && current.end_offset == 12;
    first_region = manager.for_each(1);
    next_region = manager.for_each();
    retained_region = first_region == region && next_region == null;
    $display("UT: width %0d compatible %0d previous_width %0d retained %0d",
             initial_width, adopted_bounds, previous.n_bytes, retained_region);
  endfunction

  initial begin
    check_width(2, 4);
    check_width(4, 2);
    $finish;
  end
endmodule
