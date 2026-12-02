/*
:name: test_mam_thrifty_reuses_released_space_after_reconfiguration
:description: THRIFTY favors a released range after reconfiguration
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.12.2.1 18.12.2.2 18.12.4.1 18.12.4.2 18.12.5.1 18.12.5.2 18.12.5.3 18.12.6.2 18.12.7.2.1 18.12.7.2.2 18.12.7.2.3 18.12.7.2.4 18.12.8.1 18.12.8.2.2 18.12.9.2.1 18.12.9.2.2 18.12.9.2.3 18.12.9.2.4 18.12.9.2.5 1800-2023 6.21
:uvm: 2020.3.1
:files: mam_reconfigured_placement/placement.svh
:incdirs: mam_reconfigured_placement
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_mam_thrifty_reuses_released_space_after_reconfiguration.expected
*/
// What it checks:
// THRIFTY favors a released range after reconfiguration.
// How the expected output follows from the standard:
// 18.12.2.1 directs THRIFTY to reuse released memory as much as possible.
// Release 8..11 before switching from GREEDY to THRIFTY. Each request can
// reuse that range or select fresh 24..27 in the extended address space.
//
// The policy admits both choices symmetrically. Independent BROAD controls
// with neither location previously reserved establish that both starts fit.
module test_mam_thrifty_reuses_released_space_after_reconfiguration;
  import uvm_pkg::*;
  `include "uvm_macros.svh"
  localparam bit CHECK_REUSE = 1;
  `include "placement.svh"
endmodule
