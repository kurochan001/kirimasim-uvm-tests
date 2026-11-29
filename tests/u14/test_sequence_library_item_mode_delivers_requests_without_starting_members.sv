/*
:name: test_sequence_library_item_mode_delivers_requests_without_starting_members
:description: ITEM mode delivers its configured number of typed requests directly to the driver
:tags: u14 uvm
:type: simulation
:lrm: 1800.2-2020 14.4 14.4.4.6 14.4.5.3 14.1.2.5 14.1.2.7 14.2.3.7 14.2.6.2 14.2.6.3 15.2.1.2.1 15.2.1.2.3 15.3.3.1 B.3.2.2 F.2.4.3 1800-2023 6.21
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_sequence_library_item_mode_delivers_requests_without_starting_members.expected
*/
// What it checks:
// ITEM mode emits REQ items directly and leaves the registered member idle.
//
// How the expected output follows from the standard:
// 1800.2-2020 14.4 (UVM-LIBRARY-ITEM-MODE-DIRECT-REQUESTS) requires ITEM
// mode to generate REQ items without starting sequences. The explicit
// sequence_count of three sets the number of items (14.4.4.6). The
// driver completes each transfer through item_done (15.2.1.2.3).
// The library's post_do runs after that notification (14.2.3.7).
// These expectations come from the cited clauses, not from the output of a
// simulator.
// Mode and bounds use the pinned library's configuration fields. The
// standard accessor methods are covered by separate fixtures.
module test_sequence_library_item_mode_delivers_requests_without_starting_members;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam int ITEM_COUNT = 3;

  class packet extends uvm_sequence_item;
    `uvm_object_utils(packet)

    function new(string name = "packet");
      super.new(name);
    endfunction
  endclass

  class member_sequence extends uvm_sequence#(packet);
    `uvm_object_utils(member_sequence)
    static int started = 0;

    function new(string name = "member_sequence");
      super.new(name);
    endfunction

    virtual task body();
      packet item_value = new("member_request");
      started++;
      start_item(item_value);
      finish_item(item_value);
    endtask
  endclass

  class item_library extends uvm_sequence_library#(packet);
    `uvm_object_utils(item_library)
    `uvm_sequence_library_utils(item_library)
    int completed = 0;

    function new(string name = "item_library");
      super.new(name);
      init_sequence_library();
    endfunction

    virtual function void post_do(uvm_sequence_item this_item);
      super.post_do(this_item);
      completed++;
    endfunction
  endclass

  class t extends uvm_test;
    `uvm_component_utils(t)
    item_library library_instance;
    uvm_sequencer#(packet) sequencer;
    uvm_driver#(packet) driver;
    int delivered = 0;
    bit direct_context = 1;
    bit held_until_ack = 1;
    bit library_returned = 0;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      library_instance = new("library_instance");
      library_instance.add_sequence(member_sequence::get_type());
      library_instance.selection_mode = UVM_SEQ_LIB_ITEM;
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
        begin
          library_instance.start(sequencer);
          library_returned = 1;
        end
        begin
          packet request;
          repeat (ITEM_COUNT) begin
            driver.seq_item_port.get_next_item(request);
            if (request == null) $fatal(1, "driver received a null request");
            delivered++;
            direct_context &= request.get_parent_sequence() == library_instance &&
                              request.get_sequencer() == sequencer;
            #1;
            held_until_ack &= !library_returned && library_instance.completed == delivered - 1;
            driver.seq_item_port.item_done();
          end
        end
      join

      $display("UT: item_mode delivered %0d sent %0d member_starts %0d",
               delivered, sequencer.get_num_reqs_sent(), member_sequence::started);
      $display("UT: direct_context %0d waited_for_ack %0d completed %0d library_returned %0d",
               direct_context, held_until_ack, library_instance.completed, library_returned);
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("t");
  initial begin
    #100;
    $fatal(1, "sequence library ITEM mode watchdog expired");
  end
endmodule
