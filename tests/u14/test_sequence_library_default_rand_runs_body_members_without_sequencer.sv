/*
:name: test_sequence_library_default_rand_runs_body_members_without_sequencer
:description: Default RAND executes body-only members with and without a sequencer
:tags: u14 uvm
:type: simulation
:lrm: 1800.2-2020 14.4 14.4.4.1 14.4.4.6 14.4.5.3 14.2.3.1 14.1.2.5 14.1.2.7 14.1.3 14.2.2.4 B.3.2.2 F.2.4.2 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_sequence_library_default_rand_runs_body_members_without_sequencer.expected
*/
// What it checks:
// Default RAND can start registered sequences that only execute their body.
//
// How the expected output follows from the standard:
// 1800.2-2020 14.4 (UVM-LIBRARY-BODY-MEMBERS-WITHOUT-SEQUENCER) lets a library
// start as a sequence (14.2.3.1). Clause 14.1.3 covers a start with no
// sequencer. Neither body performs an operation that requires one.
// A singleton type and the default count yield ten child executions in
// each run (14.4.4.6).
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_sequence_library_default_rand_runs_body_members_without_sequencer;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class body_member extends uvm_sequence#(uvm_sequence_item);
    `uvm_object_utils(body_member)
    static uvm_sequence_base expected_parent;
    static uvm_sequencer_base expected_sequencer;
    static int started;
    static int completed;
    static bit context_matches;

    function new(string name = "body_member");
      super.new(name);
    endfunction

    virtual task body();
      started++;
      context_matches &= get_parent_sequence() == expected_parent &&
                         get_sequencer() == expected_sequencer;
      #1;
      completed++;
    endtask
  endclass

  class body_library extends uvm_sequence_library#(uvm_sequence_item);
    `uvm_object_utils(body_library)
    `uvm_sequence_library_utils(body_library)

    function new(string name = "body_library");
      super.new(name);
      init_sequence_library();
      add_sequence(body_member::get_type());
    endfunction
  endclass

  class t extends uvm_test;
    `uvm_component_utils(t)
    uvm_sequencer#(uvm_sequence_item) sequencer;
    body_library bound;
    body_library unbound;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      sequencer = new("sequencer", this);
      bound = new("bound");
      unbound = new("unbound");
    endfunction

    task run_case(body_library library_instance, uvm_sequencer_base selected_sequencer,
                  string label);
      body_member::expected_parent = library_instance;
      body_member::expected_sequencer = selected_sequencer;
      body_member::started = 0;
      body_member::completed = 0;
      body_member::context_matches = 1;
      library_instance.start(selected_sequencer);
      $display("UT: %s started %0d completed %0d context %0d finished %0d",
               label, body_member::started, body_member::completed, body_member::context_matches,
               library_instance.get_sequence_state() == UVM_FINISHED);
    endtask

    virtual task run_phase(uvm_phase phase);
      phase.raise_objection(this);
      run_case(bound, sequencer, "bound");
      run_case(unbound, null, "unbound");
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("t");
  initial begin
    #100;
    $fatal(1, "body-only sequence library watchdog expired");
  end
endmodule
