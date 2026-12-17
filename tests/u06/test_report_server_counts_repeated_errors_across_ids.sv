/*
:name: test_report_server_counts_repeated_errors_across_ids
:description: Three processed errors contribute to one severity total and two distinct ID totals
:tags: u06 uvm
:type: simulation
:lrm: 1800.2-2020 6.5.1.2.6 6.5.1.2.8 6.5.1.2.16 6.3.5.2 1800-2023 6.21
:uvm: 2020.3.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_report_server_counts_repeated_errors_across_ids.expected
*/
// What it checks:
// Repeating an error ID must neither collapse reports nor merge distinct IDs.
// How the expected output follows from the standard:
// 6.5.1.2.6 (UVM-REPORT-SERVER-SEVERITY-COUNT) counts all three errors.
// 6.5.1.2.8 (UVM-REPORT-SERVER-ID-COUNT) counts two for RX and one for TX.
// Use UVM_COUNT without UVM_DISPLAY so the normal undeclared-error guard
// remains active. The oracle is the change in server counters, not log text.
module test_report_server_counts_repeated_errors_across_ids;
  import uvm_pkg::*;

  initial begin
    automatic uvm_report_object port = new("port");
    automatic uvm_report_server server = uvm_report_server::get_server();
    automatic int errors = server.get_severity_count(UVM_ERROR);
    automatic int rx = server.get_id_count("RX");
    automatic int tx = server.get_id_count("TX");

    port.set_report_severity_action(UVM_ERROR, UVM_COUNT);
    port.uvm_report_error("RX", "short frame");
    port.uvm_report_error("TX", "no credit");
    port.uvm_report_error("RX", "short frame");

    $display("UT: processed errors %0d rx %0d tx %0d",
             server.get_severity_count(UVM_ERROR) - errors,
             server.get_id_count("RX") - rx, server.get_id_count("TX") - tx);
    $finish;
  end
endmodule
