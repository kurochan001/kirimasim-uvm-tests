/*
:name: test_mam_reconfigure_switches_bounds_and_allocation_settings
:description: Reconfigure memory bounds, allocation mode, and locality together with a live reservation
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.12.4.2 18.12.4.1 18.12 18.12.5.1 18.12.5.3 18.12.6.2 18.12.7.2.1 18.12.7.2.2 18.12.7.2.3 18.12.7.2.4 18.12.2.1 18.12.2.2 18.12.9.2.1 18.12.9.2.2 18.12.9.2.3 18.12.9.2.4 18.12.9.2.5
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_mam_reconfigure_switches_bounds_and_allocation_settings.expected
*/
// What it checks:
// Switching between two compatible configurations returns the previous
// bounds, mode and locality. The current configuration and new reservations
// reflect the switch while the original reservation stays active.
// How the expected output follows from the standard:
// 18.12.4.2 allows reconfiguration with the original byte width when all
// live regions fit and specifies the returned prior configuration.
// 18.12.5.1 allows only reservations within the current managed range.

module test_mam_reconfigure_switches_bounds_and_allocation_settings;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam int LOCATION_BYTES = 2;

  class reservation_report_catcher extends uvm_report_catcher;
    virtual function action_e catch();
      if (get_severity() == UVM_ERROR)
        return CAUGHT;
      return THROW;
    endfunction
  endclass

  function automatic uvm_mem_mam_cfg new_config(bit shifted);
    uvm_mem_mam_cfg cfg = new();
    cfg.n_bytes = LOCATION_BYTES;
    cfg.start_offset = shifted ? 4 : 0;
    cfg.end_offset = shifted ? 19 : 15;
    cfg.mode = shifted ? uvm_mem_mam::THRIFTY : uvm_mem_mam::GREEDY;
    cfg.locality = shifted ? uvm_mem_mam::NEARBY : uvm_mem_mam::BROAD;
    return cfg;
  endfunction

  function automatic bit matches_config(uvm_mem_mam_cfg cfg, bit shifted);
    return cfg != null && cfg.n_bytes == LOCATION_BYTES &&
           cfg.start_offset == (shifted ? 4 : 0) &&
           cfg.end_offset == (shifted ? 19 : 15) &&
           cfg.mode == (shifted ? uvm_mem_mam::THRIFTY : uvm_mem_mam::GREEDY) &&
           cfg.locality == (shifted ? uvm_mem_mam::NEARBY : uvm_mem_mam::BROAD);
  endfunction

  function automatic void check_switch(uvm_mem_mam manager,
                                       uvm_mem_region held, bit shifted);
    string step_name = shifted ? "shifted" : "restored";
    uvm_reg_addr_t old_only = shifted ? 0 : 18;
    uvm_reg_addr_t new_only = shifted ? 18 : 0;
    uvm_mem_mam_cfg previous = manager.reconfigure(new_config(shifted));
    uvm_mem_mam_cfg current = manager.reconfigure();
    uvm_mem_region first_region = manager.for_each(1);
    uvm_mem_region next_region = manager.for_each();
    uvm_mem_region outside;
    uvm_mem_region added;
    reservation_report_catcher catcher = new();

    $display("UT: %s config previous %0d current %0d retained %0d",
             step_name, matches_config(previous, !shifted), matches_config(current, shifted),
             first_region == held && next_region == null &&
             held.get_start_offset() == 8 && held.get_end_offset() == 9);

    uvm_report_cb::add(null, catcher);
    outside = manager.reserve_region(old_only, 3);
    added = manager.reserve_region(new_only, 3);
    uvm_report_cb::delete(null, catcher);
    $display("UT: %s reservations old_only %0d new_edge %0d",
             step_name, outside != null,
             added != null && added.get_start_offset() == new_only &&
             added.get_end_offset() == new_only + 1 &&
             added.get_len() == 2 && added.get_n_bytes() == 4);
    if (outside != null)
      manager.release_region(outside);
    if (added != null)
      manager.release_region(added);
  endfunction

  initial begin
    automatic uvm_mem_mam manager = new("manager", new_config(0));
    automatic uvm_mem_region held = manager.reserve_region(8, 4);
    if (held == null)
      $fatal(1, "could not establish the shared reservation");
    check_switch(manager, held, 1);
    check_switch(manager, held, 0);
    $finish;
  end
endmodule
