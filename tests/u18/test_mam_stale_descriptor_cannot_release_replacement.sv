/*
:name: test_mam_stale_descriptor_cannot_release_replacement
:description: A stale descriptor cannot release a replacement reservation at the same offset
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.12.5.3 18.12.4.1 18.12.5.1 18.12.6.2 18.12.7.2.1 18.12.7.2.2 18.12.7.2.3 18.12.7.2.5 18.12.9.2.1 18.12.9.2.2 18.12.9.2.3 6.6.5 D.4.4 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_mam_stale_descriptor_cannot_release_replacement.expected
*/
// What it checks:
// Only the current descriptor can release a reused range.
//
// How the expected output follows from the standard:
// 1800.2-2020 18.12.5.3 (UVM-MAM-STALE-DESCRIPTOR-PROTECTS-REPLACEMENT)
// requires an error for a descriptor that is no longer allocated. The
// replacement is still allocated, so a reservation overlapping it fails
// (18.12.5.1). Releasing the replacement makes the range available again.
// Enumeration exposes the live handles in each state (18.12.6.2).
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_mam_stale_descriptor_cannot_release_replacement;
  import uvm_pkg::*;

  class error_probe extends uvm_report_catcher;
    int errors;

    virtual function action_e catch();
      if (get_severity() == UVM_ERROR) begin
        errors++;
        return CAUGHT;
      end
      return THROW;
    endfunction
  endclass

  function automatic bit has_two_regions(uvm_mem_mam manager,
                                         uvm_mem_region expected_first,
                                         uvm_mem_region expected_second);
    uvm_mem_region first;
    uvm_mem_region second;
    first = manager.for_each(1);
    second = manager.for_each();
    return manager.for_each() == null &&
           ((first == expected_first && second == expected_second) ||
            (first == expected_second && second == expected_first));
  endfunction

  initial begin
    automatic uvm_mem_mam_cfg cfg = new();
    automatic error_probe probe = new();
    uvm_mem_mam manager;
    uvm_mem_region retired;
    uvm_mem_region neighbor;
    uvm_mem_region replacement;
    uvm_mem_region overlap;
    uvm_mem_region remaining;
    uvm_mem_region final_region;
    bit stale_error;
    bit live_pair;
    bit neighbor_only;

    cfg.n_bytes = 2;
    cfg.start_offset = 0;
    cfg.end_offset = 31;
    cfg.mode = uvm_mem_mam::GREEDY;
    cfg.locality = uvm_mem_mam::BROAD;
    manager = new("manager", cfg);
    retired = manager.reserve_region(8, 8);
    neighbor = manager.reserve_region(12, 4);
    if (retired == null || neighbor == null) $fatal(1, "initial reservation missing");

    retired.release_region();
    replacement = manager.reserve_region(8, 8);
    if (replacement == null) $fatal(1, "replacement reservation missing");
    $display("UT: replacement distinct %0d start %0d end %0d length %0d",
             replacement != retired, replacement.get_start_offset(),
             replacement.get_end_offset(), replacement.get_len());

    uvm_report_cb::add(null, probe);
    manager.release_region(retired);
    stale_error = (probe.errors != 0);
    live_pair = has_two_regions(manager, replacement, neighbor);
    overlap = manager.reserve_region(8, 8);
    uvm_report_cb::delete(null, probe);
    $display("UT: stale error %0d live_pair %0d overlap_rejected %0d",
             stale_error, live_pair, overlap == null);

    manager.release_region(replacement);
    remaining = manager.for_each(1);
    neighbor_only = (remaining == neighbor && manager.for_each() == null);
    final_region = manager.reserve_region(8, 8);
    if (final_region == null) $fatal(1, "live descriptor release did not free the range");
    $display("UT: valid_release neighbor_only %0d reused_start %0d live_pair %0d",
             neighbor_only, final_region.get_start_offset(),
             has_two_regions(manager, final_region, neighbor));
    $finish;
  end
endmodule
