/*
:name: test_sequence_library_user_mode_executes_selected_members
:description: A USER-mode sequence library executes the registered members selected by its override
:tags: u14 uvm
:type: simulation
:lrm: 1800.2-2020 14.4.4.9 14.4 14.4.4.6 14.4.4.10 14.4.5.3 14.1.2.7 14.2.3.1 14.2.6.2 14.2.6.3 15.2.1.2.1 15.2.1.2.3 15.3.3.1 B.3.2.2 F.2.4.3 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_sequence_library_user_mode_executes_selected_members.expected
*/
// What it checks:
// USER-mode execution follows the index returned by the selection hook.
//
// How the expected output follows from the standard:
// 1800.2-2020 14.4.4.9 (UVM-LIBRARY-USER-MODE-SELECTED-MEMBERS) uses the
// override's index to select the next registered member. For two members
// and a count of three, the override selects indices 1, 1 and 0. Resolve
// each index via get_sequence (14.4.4.10) before launch to derive the
// payload order independently of registration order.
// These expectations come from the cited clauses, not from the output of a
// simulator.
// Setup uses configuration fields from the pinned library.
module test_sequence_library_user_mode_executes_selected_members;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam int ITEM_COUNT = 3;

  class packet extends uvm_sequence_item;
    `uvm_object_utils(packet)
    int payload;

    function new(string name = "packet");
      super.new(name);
    endfunction
  endclass

  class alpha_sequence extends uvm_sequence#(packet);
    `uvm_object_utils(alpha_sequence)
    int payload = 11;

    function new(string name = "alpha_sequence");
      super.new(name);
    endfunction

    virtual task body();
      packet request = new("request");
      request.payload = payload;
      start_item(request);
      finish_item(request);
    endtask
  endclass

  class beta_sequence extends alpha_sequence;
    `uvm_object_utils(beta_sequence)

    function new(string name = "beta_sequence");
      super.new(name);
      payload = 22;
    endfunction
  endclass

  class user_library extends uvm_sequence_library#(packet);
    `uvm_object_utils(user_library)
    `uvm_sequence_library_utils(user_library)
    int calls = 0;
    bit max_matches = 1;

    function new(string name = "user_library");
      super.new(name);
      init_sequence_library();
    endfunction

    virtual function int unsigned select_sequence(int unsigned max);
      calls++;
      max_matches &= max == 1;
      if (calls < ITEM_COUNT)
        return max;
      return 0;
    endfunction
  endclass

  class t extends uvm_test;
    `uvm_component_utils(t)
    user_library library_instance;
    uvm_sequencer#(packet) sequencer;
    uvm_driver#(packet) driver;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      library_instance = new("library_instance");
      library_instance.add_sequence(alpha_sequence::get_type());
      library_instance.add_sequence(beta_sequence::get_type());
      library_instance.selection_mode = UVM_SEQ_LIB_USER;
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
      uvm_object_wrapper members[2];
      int payloads[2];
      bit selected_order = 1;
      bit child_context = 1;

      phase.raise_objection(this);
      members[0] = library_instance.get_sequence(0);
      members[1] = library_instance.get_sequence(1);
      if (!((members[0] == alpha_sequence::get_type() && members[1] == beta_sequence::get_type()) ||
            (members[0] == beta_sequence::get_type() && members[1] == alpha_sequence::get_type())))
        $fatal(1, "library indices do not identify the two registered members");
      foreach (members[index])
        payloads[index] = members[index] == alpha_sequence::get_type() ? 11 : 22;

      fork
        library_instance.start(sequencer);
        begin
          for (int index = 0; index < ITEM_COUNT; index++) begin
            packet request;
            uvm_sequence_base child;
            driver.seq_item_port.get_next_item(request);
            if (request == null) $fatal(1, "driver received a null request");
            selected_order &= request.payload == payloads[index < ITEM_COUNT - 1 ? 1 : 0];
            child = request.get_parent_sequence();
            child_context &= child != null && child.get_parent_sequence() == library_instance;
            driver.seq_item_port.item_done();
          end
        end
      join

      $display("UT: selector calls %0d max_matches %0d",
               library_instance.calls, library_instance.max_matches);
      $display("UT: delivery selected_order %0d child_context %0d sent %0d",
               selected_order, child_context, sequencer.get_num_reqs_sent());
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("t");
  initial begin
    #100;
    $fatal(1, "sequence library USER mode watchdog expired");
  end
endmodule
