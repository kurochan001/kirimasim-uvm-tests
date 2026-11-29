/*
:name: test_mam_reconfigure_preserves_regions_crossing_candidate_bounds
:description: A memory manager retains its address range when reconfiguration would exclude part of a live reservation
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.12.4.2 18.12 18.12.4.1 18.12.5.1 18.12.5.3 18.12.6.2 18.12.7.2.1 18.12.7.2.2 18.12.9.2.1 18.12.9.2.2 18.12.9.2.3 18.12.9.2.4 18.12.9.2.5
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_mam_reconfigure_preserves_regions_crossing_candidate_bounds.expected
*/
// What it checks:
// A shrink that cuts through a live reservation keeps the old bounds and
// both reservations. The same shrink succeeds after releasing the crossing
// reservation, with the fully contained reservation still active.
// How the expected output follows from the standard:
// 18.12 keeps a region reserved until explicit release, and 18.12.4.2
// requires all allocated regions to fit after reconfiguration. Separate
// trials cross each proposed bound. Enumeration and explicit reservations
// show which descriptors and bounds are in effect (18.12.6.2, 18.12.5.1).

module test_mam_reconfigure_preserves_regions_crossing_candidate_bounds;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam int LOCATION_BYTES = 2;
  localparam uvm_reg_addr_t OLD_START = 4;
  localparam uvm_reg_addr_t OLD_END = 27;
  localparam uvm_reg_addr_t NEW_START = 8;
  localparam uvm_reg_addr_t NEW_END = 23;

  class probe_report_catcher extends uvm_report_catcher;
    virtual function action_e catch();
      if (get_severity() == UVM_ERROR)
        return CAUGHT;
      return THROW;
    endfunction
  endclass

  function automatic uvm_mem_mam_cfg new_config(uvm_reg_addr_t start_offset,
                                                uvm_reg_addr_t end_offset);
    uvm_mem_mam_cfg cfg = new();
    cfg.n_bytes = LOCATION_BYTES;
    cfg.start_offset = start_offset;
    cfg.end_offset = end_offset;
    cfg.mode = uvm_mem_mam::GREEDY;
    cfg.locality = uvm_mem_mam::BROAD;
    return cfg;
  endfunction

  function automatic bit has_range(uvm_mem_mam_cfg cfg,
                                   uvm_reg_addr_t start_offset,
                                   uvm_reg_addr_t end_offset);
    return cfg != null && cfg.n_bytes == LOCATION_BYTES &&
           cfg.start_offset == start_offset && cfg.end_offset == end_offset;
  endfunction

  function automatic bit has_only_regions(uvm_mem_mam manager,
                                         uvm_mem_region peer,
                                         uvm_mem_region crossing = null);
    uvm_mem_region region = manager.for_each(1);
    bit saw_peer = 0;
    bit saw_crossing = crossing == null;
    while (region != null) begin
      if (region == peer && !saw_peer)
        saw_peer = 1;
      else if (region == crossing && !saw_crossing)
        saw_crossing = 1;
      else
        return 0;
      region = manager.for_each();
    end
    return saw_peer && saw_crossing;
  endfunction

  function automatic void check_shrink(bit lower);
    string side = lower ? "low" : "high";
    uvm_reg_addr_t crossing_start = lower ? 6 : 22;
    uvm_reg_addr_t outside_start = lower ? OLD_START : OLD_END - 1;
    uvm_reg_addr_t new_edge = lower ? NEW_START : NEW_END;
    uvm_mem_mam manager = new(side, new_config(OLD_START, OLD_END));
    uvm_mem_mam_cfg candidate = new_config(NEW_START, NEW_END);
    uvm_mem_mam_cfg previous;
    uvm_mem_region peer = manager.reserve_region(14, 2 * LOCATION_BYTES);
    uvm_mem_region crossing = manager.reserve_region(crossing_start, 4 * LOCATION_BYTES);
    uvm_mem_region before_retry;
    uvm_mem_region outside;
    uvm_mem_region boundary;
    probe_report_catcher catcher = new();
    bit config_unchanged;
    bit live_pair;
    bit peer_only;

    if (peer == null || crossing == null)
      $fatal(1, "could not establish both initial reservations");

    // Judge the state after the incompatible request independently of reports.
    uvm_report_cb::add(null, catcher);
    void'(manager.reconfigure(candidate));
    config_unchanged = has_range(manager.reconfigure(), OLD_START, OLD_END);
    live_pair = has_only_regions(manager, peer, crossing);
    before_retry = manager.reserve_region(outside_start, 2 * LOCATION_BYTES);
    uvm_report_cb::delete(null, catcher);
    $display("UT: shrink %s state config_unchanged %0d live_pair %0d old_range_available %0d",
             side, config_unchanged, live_pair, before_retry != null);
    if (before_retry != null)
      manager.release_region(before_retry);

    manager.release_region(crossing);
    previous = manager.reconfigure(candidate);
    peer_only = has_only_regions(manager, peer);
    uvm_report_cb::add(null, catcher);
    outside = manager.reserve_region(outside_start, 2 * LOCATION_BYTES);
    boundary = manager.reserve_region(new_edge, LOCATION_BYTES);
    uvm_report_cb::delete(null, catcher);
    $display("UT: %s retry old_cfg %0d applied %0d peer_only %0d outer_rejected %0d edge %0d",
             side, has_range(previous, OLD_START, OLD_END),
             has_range(manager.reconfigure(), NEW_START, NEW_END), peer_only,
             outside == null,
             boundary != null && boundary.get_start_offset() == new_edge &&
             boundary.get_end_offset() == new_edge);
  endfunction

  initial begin
    check_shrink(1);
    check_shrink(0);
    $finish;
  end
endmodule
