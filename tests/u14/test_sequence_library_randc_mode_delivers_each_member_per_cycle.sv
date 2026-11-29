/*
:name: test_sequence_library_randc_mode_delivers_each_member_per_cycle
:description: RANDC mode delivers one request from every registered member in each complete cycle
:tags: u14 uvm
:type: simulation
:lrm: 1800.2-2020 14.4.4.8 14.4 14.4.4.6 14.4.5.3 14.1.2.7 14.2.3.1 14.2.6.2 14.2.6.3 15.2.1.2.1 15.2.1.2.3 15.3.3.1 B.3.2.2 F.2.4.3 1800-2023 18.4.2 6.21
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_sequence_library_randc_mode_delivers_each_member_per_cycle.expected
*/
// What it checks:
// The driver receives each registered member's request once per RANDC cycle.
//
// How the expected output follows from the standard:
// 1800.2-2020 14.4.4.8 (UVM-LIBRARY-RANDC-MODE-CYCLIC-DELIVERY) uses
// the random-cyclic index to select from the registered types. Start a
// library with three types and a selection count of six (14.4.4.6).
// Each group of three requests contains one from each member, in any
// order (1800-2023 18.4.2).
// These expectations come from the cited clauses, not from the output of a
// simulator.
// Setup uses configuration fields from the pinned library.
module test_sequence_library_randc_mode_delivers_each_member_per_cycle;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam int MEMBER_COUNT = 3;
  localparam int CYCLE_COUNT = 2;
  localparam int ITEM_COUNT = MEMBER_COUNT * CYCLE_COUNT;

  class packet extends uvm_sequence_item;
    `uvm_object_utils(packet)
    int member_id;

    function new(string name = "packet");
      super.new(name);
    endfunction
  endclass

  class alpha_sequence extends uvm_sequence#(packet);
    `uvm_object_utils(alpha_sequence)
    int member_id = 0;

    function new(string name = "alpha_sequence");
      super.new(name);
    endfunction

    virtual task body();
      packet request = new("request");
      request.member_id = member_id;
      start_item(request);
      finish_item(request);
    endtask
  endclass

  class beta_sequence extends alpha_sequence;
    `uvm_object_utils(beta_sequence)

    function new(string name = "beta_sequence");
      super.new(name);
      member_id = 1;
    endfunction
  endclass

  class gamma_sequence extends alpha_sequence;
    `uvm_object_utils(gamma_sequence)

    function new(string name = "gamma_sequence");
      super.new(name);
      member_id = 2;
    endfunction
  endclass

  class cyclic_library extends uvm_sequence_library#(packet);
    `uvm_object_utils(cyclic_library)
    `uvm_sequence_library_utils(cyclic_library)

    function new(string name = "cyclic_library");
      super.new(name);
      init_sequence_library();
    endfunction
  endclass

  class t extends uvm_test;
    `uvm_component_utils(t)
    cyclic_library library_instance;
    uvm_sequencer#(packet) sequencer;
    uvm_driver#(packet) driver;
    int delivered = 0;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      library_instance = new("library_instance");
      library_instance.add_sequence(alpha_sequence::get_type());
      library_instance.add_sequence(beta_sequence::get_type());
      library_instance.add_sequence(gamma_sequence::get_type());
      library_instance.selection_mode = UVM_SEQ_LIB_RANDC;
      library_instance.min_random_count = ITEM_COUNT;
      library_instance.max_random_count = ITEM_COUNT;
      library_instance.sequence_count = ITEM_COUNT;
      sequencer = new("sequencer", this);
      sequencer.disable_auto_item_recording();
      driver = new("driver", this);
    endfunction

    virtual function void connect_phase(uvm_phase phase);
      super.connect_phase(phase);
      driver.seq_item_port.connect(sequencer.seq_item_export);
    endfunction

    virtual task run_phase(uvm_phase phase);
      phase.raise_objection(this);
      fork
        library_instance.start(sequencer);
        begin
          for (int cycle = 0; cycle < CYCLE_COUNT; cycle++) begin
            int counts[MEMBER_COUNT] = '{default: 0};
            bit child_context = 1;
            bit complete_cycle = 1;

            repeat (MEMBER_COUNT) begin
              packet request;
              uvm_sequence_base child;
              driver.seq_item_port.get_next_item(request);
              if (request == null) $fatal(1, "driver received a null request");
              if (request.member_id inside {[0:MEMBER_COUNT - 1]})
                counts[request.member_id]++;
              child = request.get_parent_sequence();
              child_context &= child != null && child.get_parent_sequence() == library_instance;
              delivered++;
              driver.seq_item_port.item_done();
            end
            foreach (counts[index])
              complete_cycle &= counts[index] == 1;
            $display("UT: cycle %0d each_member_once %0d child_context %0d",
                     cycle, complete_cycle, child_context);
          end
        end
      join

      $display("UT: delivered %0d sent %0d", delivered, sequencer.get_num_reqs_sent());
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("t");
  initial begin
    #100;
    $fatal(1, "sequence library RANDC mode watchdog expired");
  end
endmodule
