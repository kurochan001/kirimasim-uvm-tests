/*
:name: test_report_handler_reset_clears_only_target_pair_action
:description: Reset clears the target report handler's severity-and-ID action and preserves the server's counts
:tags: u06 uvm
:type: simulation
:lrm: 1800.2-2020 6.3.8.3 6.3.4.1 6.3.4.3 6.3.5.1 6.3.5.2 6.3.3.3 6.4.4.1 6.5.1.2.6 6.5.1.2.8 6.5.1.2.14 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_report_handler_reset_clears_only_target_pair_action.expected
*/
// What it checks:
// Reset restores live report delivery for the selected handler alone.
//
// How the expected output follows from the standard:
// 1800.2-2020 6.3.8.3 (UVM-REPORT-RESET-PAIR-ACTION-ISOLATION) restores the
// selected handler's defaults. Two independent reporters suppress the
// same severity and ID. Reset the first and check its next eligible
// report is delivered. The peer still suppresses that ID. The server's
// counts accumulated before reset remain available (6.5.1.2.6 and .8).
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_report_handler_reset_clears_only_target_pair_action;
  import uvm_pkg::*;

  localparam string TRACKED_ID = "M1_RESET_PAIR";
  localparam string PEER_ID = "M1_RESET_PEER";

  initial begin
    automatic uvm_report_object first = new("first");
    automatic uvm_report_object peer = new("peer");
    automatic uvm_report_server server = uvm_report_server::get_server();
    int initial_infos;
    int initial_tracked;
    int initial_peer;
    int default_verbosity;
    int default_action;

    initial_infos = server.get_severity_count(UVM_INFO);
    initial_tracked = server.get_id_count(TRACKED_ID);
    initial_peer = server.get_id_count(PEER_ID);
    default_verbosity = first.get_report_verbosity_level(UVM_INFO, TRACKED_ID);
    default_action = first.get_report_action(UVM_INFO, TRACKED_ID);

    first.set_report_verbosity_level(UVM_NONE);
    peer.set_report_verbosity_level(default_verbosity + 1);
    first.uvm_report_info(TRACKED_ID, "accepted before configuration", UVM_NONE);
    first.set_report_severity_id_action(UVM_INFO, TRACKED_ID, UVM_NO_ACTION);
    peer.set_report_severity_id_action(UVM_INFO, TRACKED_ID, UVM_NO_ACTION);
    first.uvm_report_info(TRACKED_ID, "first suppressed before reset", UVM_NONE);
    peer.uvm_report_info(TRACKED_ID, "peer suppressed before reset", default_verbosity + 1);
    peer.uvm_report_info(PEER_ID, "peer accepted before reset", default_verbosity + 1);
    $display("UT: before selected %0d peer %0d info %0d",
             server.get_id_count(TRACKED_ID) - initial_tracked,
             server.get_id_count(PEER_ID) - initial_peer,
             server.get_severity_count(UVM_INFO) - initial_infos);

    first.reset_report_handler();
    $display("UT: reset first_action %0d first_threshold %0d peer_action %0d peer_threshold %0d",
             first.get_report_action(UVM_INFO, TRACKED_ID) == default_action,
             first.get_report_verbosity_level(UVM_INFO, TRACKED_ID) == default_verbosity,
             peer.get_report_action(UVM_INFO, TRACKED_ID) == UVM_NO_ACTION,
             peer.get_report_verbosity_level(UVM_INFO, TRACKED_ID) == default_verbosity + 1);
    $display("UT: retained selected %0d peer %0d info %0d",
             server.get_id_count(TRACKED_ID) - initial_tracked,
             server.get_id_count(PEER_ID) - initial_peer,
             server.get_severity_count(UVM_INFO) - initial_infos);

    first.uvm_report_info(TRACKED_ID, "first accepted at restored threshold", default_verbosity);
    first.uvm_report_info(TRACKED_ID, "first filtered above threshold", default_verbosity + 1);
    peer.uvm_report_info(TRACKED_ID, "peer still suppressed", default_verbosity + 1);
    peer.uvm_report_info(PEER_ID, "peer still accepted", default_verbosity + 1);
    $display("UT: after selected %0d peer %0d info %0d",
             server.get_id_count(TRACKED_ID) - initial_tracked,
             server.get_id_count(PEER_ID) - initial_peer,
             server.get_severity_count(UVM_INFO) - initial_infos);
    $finish;
  end
endmodule
