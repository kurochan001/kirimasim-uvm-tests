/*
:name: test_mam_nearby_uses_adjacent_space_after_reconfiguration
:description: NEARBY selects adjacent space after reconfiguration
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.12.2.2 18.12.2.1 18.12.4.1 18.12.4.2 18.12.5.1 18.12.5.2 18.12.5.3 18.12.6.2 18.12.7.2.1 18.12.7.2.2 18.12.7.2.3 18.12.7.2.4 18.12.8.1 18.12.8.2.2 18.12.9.2.1 18.12.9.2.2 18.12.9.2.3 18.12.9.2.4 18.12.9.2.5 1800-2023 6.21
:uvm: 2020.3.1
:files: mam_reconfigured_placement/placement.svh
:incdirs: mam_reconfigured_placement
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_mam_nearby_uses_adjacent_space_after_reconfiguration.expected
*/
// What it checks:
// NEARBY selects adjacent space after reconfiguration.
// How the expected output follows from the standard:
// 18.12.2.2 specifies adjacency for NEARBY. Hold 12..15 across a change
// from BROAD to NEARBY. Both 16..19 and 24..27 are fresh, and only the
// former is adjacent to the held region.
//
// The policy admits both choices symmetrically. Independent GREEDY/BROAD
// controls establish that each fixed choice fits the new bounds.
module test_mam_nearby_uses_adjacent_space_after_reconfiguration;
  import uvm_pkg::*;
  `include "uvm_macros.svh"
  localparam bit CHECK_REUSE = 0;
  `include "placement.svh"
endmodule
