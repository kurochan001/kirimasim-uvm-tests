/*
:name: test_sequencer_kill_after_delivery_preserves_driver_acknowledgement
:description: Killing the sending sequence leaves its delivered item available for driver acknowledgement
:tags: u15 uvm
:type: simulation
:lrm: 1800.2-2020 15.4.1 14.2.5.8 14.2.5.11 14.2.5.12 14.2.6.2 14.2.6.3 15.2.1.2.1 15.2.1.2.3 15.3.2.11 15.3.2.15 15.3.2.16 15.3.2.22 15.3.3.1 F.2.4.2 1800-2023 6.21 9.4.3
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_sequencer_kill_after_delivery_preserves_driver_acknowledgement.expected
*/
// What it checks:
// The driver can acknowledge a delivered item after its sequence is killed.
// The next pulls receive the items of an unrelated waiting sequence.
//
// How the expected output follows from the standard:
// 1800.2-2020 15.4.1 (UVM-SEQUENCER-KILL-DELIVERED-ITEM-COMPLETION)
// keeps the delivered item current until item_done. Killing the owner
// terminates its sequence and removes its grab (14.2.5.11). The driver
// completes the delivered item, then pulls work from the waiting peer
// (15.2.1.2.1, 15.2.1.2.3).
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_sequencer_kill_after_delivery_preserves_driver_acknowledgement;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class packet extends uvm_sequence_item;
    int payload;

    function new(string name = "packet");
      super.new(name);
    endfunction
  endclass

  class traffic_sequence extends uvm_sequence#(packet);
    int first_value;
    int count = 1;
    bit take_grab;
    bit requesting;
    bit granted;
    int completed;
    int kills;

    function new(string name = "traffic_sequence");
      super.new(name);
    endfunction

    virtual task body();
      if (take_grab) grab();
      for (int index = 0; index < count; index++) begin
        packet request = new("request");
        request.payload = first_value + index;
        requesting = 1;
        start_item(request);
        granted = 1;
        finish_item(request);
        completed++;
      end
      if (take_grab) ungrab();
    endtask

    virtual function void do_kill();
      kills++;
    endfunction
  endclass

  class t extends uvm_test;
    `uvm_component_utils(t)
    uvm_sequencer#(packet) sequencer;
    uvm_driver#(packet) driver;
    traffic_sequence victim;
    traffic_sequence peer;
    bit victim_returned;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      sequencer = new("sequencer", this);
      sequencer.disable_auto_item_recording();
      driver = new("driver", this);
      victim = new("victim");
      victim.first_value = 11;
      victim.take_grab = 1;
      peer = new("peer");
      peer.first_value = 22;
      peer.count = 2;
    endfunction

    virtual function void connect_phase(uvm_phase phase);
      super.connect_phase(phase);
      driver.seq_item_port.connect(sequencer.seq_item_export);
    endfunction

    virtual task run_phase(uvm_phase phase);
      phase.raise_objection(this);
      fork
        begin
          victim.start(sequencer);
          victim_returned = 1;
        end
        begin
          wait (victim.requesting);
          peer.start(sequencer);
        end
        begin
          packet held;
          int payloads[2];
          bit peer_context;

          wait (peer.requesting);
          driver.seq_item_port.get_next_item(held);
          if (held == null) $fatal(1, "driver did not receive the first item");
          #1;
          $display("UT: delivered %0d current %0d grabbed %0d peer_blocked %0d sent %0d",
                   held.payload, sequencer.get_current_item() == held,
                   sequencer.current_grabber() == victim, peer.is_blocked() && !peer.granted,
                   sequencer.get_num_reqs_sent());

          victim.kill();
          $display("UT: killed stopped %0d grabbed %0d kills %0d still_current %0d",
                   victim.get_sequence_state() == UVM_STOPPED, sequencer.is_grabbed(),
                   victim.kills, sequencer.get_current_item() == held);

          wait (victim_returned);
          driver.seq_item_port.item_done();
          $display("UT: acknowledged current_null %0d sent %0d",
                   sequencer.get_current_item() == null, sequencer.get_num_reqs_sent());

          peer_context = 1;
          foreach (payloads[index]) begin
            packet request;
            driver.seq_item_port.get_next_item(request);
            if (request == null) $fatal(1, "driver did not receive a peer item");
            payloads[index] = request.payload;
            peer_context &= request.get_parent_sequence() == peer;
            driver.seq_item_port.item_done();
          end
          $display("UT: peer payloads %0d %0d context %0d sent %0d",
                   payloads[0], payloads[1], peer_context, sequencer.get_num_reqs_sent());
        end
      join

      $display("UT: completed victim %0d peer %0d current_null %0d",
               victim.completed, peer.completed, sequencer.get_current_item() == null);
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("t");
  initial begin
    #100;
    $fatal(1, "kill-after-delivery watchdog expired");
  end
endmodule
