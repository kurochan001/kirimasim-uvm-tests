/*
:name: test_sequencer_try_next_item_recovers_after_selected_sequence_is_killed
:description: A null poll after cancellation allows the driver to poll a new request
:tags: u15 uvm
:type: simulation
:lrm: 1800.2-2020 15.5.2.4 15.5.2.5 15.2.1.2.2 15.2.1.2.3 14.2.5.11 14.2.5.12 14.2.6.2 14.2.6.3 15.3.2.17 15.3.2.22 15.3.3.1 15.4.1 F.2.4.2 1800-2023 6.21 9.4.3
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_sequencer_try_next_item_recovers_after_selected_sequence_is_killed.expected
*/
// What it checks:
// A poll returns null if its only selected sequence is killed before send.
// The same driver port can then pull and acknowledge a fresh request.
//
// How the expected output follows from the standard:
// 1800.2-2020 15.5.2.4 (UVM-SEQUENCER-TRY-NEXT-CANCELLED-GRANT-RECOVERY)
// returns null in the absence of an available item. The acknowledgement
// applies to a returned item. Killing the selected sequence removes its
// request (14.2.5.11). The controller opens the send gate in the grant's
// time slot after killing the sequence, leaving no item to acknowledge.
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_sequencer_try_next_item_recovers_after_selected_sequence_is_killed;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class packet extends uvm_sequence_item;
    int payload;

    function new(string name = "packet");
      super.new(name);
    endfunction
  endclass

  class traffic_sequence extends uvm_sequence#(packet);
    int value;
    bit gate_send;
    bit requesting;
    bit granted;
    bit send_released;
    bit completed;
    int kills;

    function new(string name = "traffic_sequence");
      super.new(name);
    endfunction

    virtual task body();
      packet request = new("request");
      request.payload = value;
      requesting = 1;
      start_item(request);
      granted = 1;
      if (gate_send) wait (send_released);
      finish_item(request);
      completed = 1;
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

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      sequencer = new("sequencer", this);
      sequencer.disable_auto_item_recording();
      driver = new("driver", this);
      victim = new("victim");
      victim.value = 11;
      victim.gate_send = 1;
      peer = new("peer");
      peer.value = 22;
    endfunction

    virtual function void connect_phase(uvm_phase phase);
      super.connect_phase(phase);
      driver.seq_item_port.connect(sequencer.seq_item_export);
    endfunction

    virtual task run_phase(uvm_phase phase);
      packet idle_item;
      packet cancelled_item;
      phase.raise_objection(this);
      driver.seq_item_port.try_next_item(idle_item);
      $display("UT: idle null %0d current_null %0d",
               idle_item == null, sequencer.get_current_item() == null);

      fork
        victim.start(sequencer);
        begin
          wait (victim.requesting);
          driver.seq_item_port.try_next_item(cancelled_item);
        end
        begin
          wait (victim.granted);
          victim.kill();
          victim.send_released = 1;
        end
      join
      $display("UT: cancelled null %0d current_null %0d stopped %0d kills %0d sent %0d",
               cancelled_item == null, sequencer.get_current_item() == null,
               victim.get_sequence_state() == UVM_STOPPED, victim.kills,
               sequencer.get_num_reqs_sent());

      fork
        peer.start(sequencer);
        begin
          packet peer_item;
          bit available;
          wait (peer.requesting);
          #1;
          available = sequencer.has_do_available();
          driver.seq_item_port.try_next_item(peer_item);
          $display("UT: fresh available %0d received %0d payload %0d",
                   available, peer_item != null, peer_item == null ? 0 : peer_item.payload);
          if (peer_item != null)
            driver.seq_item_port.item_done();
          else
            peer.kill();
        end
      join
      $display("UT: finished peer %0d current_null %0d sent %0d",
               peer.completed, sequencer.get_current_item() == null,
               sequencer.get_num_reqs_sent());
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("t");
  initial begin
    #100;
    $fatal(1, "try-next-item recovery watchdog expired");
  end
endmodule
