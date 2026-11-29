/*
:name: test_sequencer_kill_after_grant_rearbitrates_pending_pull
:description: Killing a granted sequence before send lets the ongoing driver pull reach the peer
:tags: u15 uvm
:type: simulation
:lrm: 1800.2-2020 15.2.1.2.1 14.2.5.11 14.2.5.12 14.2.6.2 14.2.6.3 15.2.1.2.3 15.3.2.6 15.3.2.11 15.3.2.15 15.3.2.16 15.3.3.1 14.1.2.7 F.2.4.2 1800-2023 9.4.3 6.21
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_sequencer_kill_after_grant_rearbitrates_pending_pull.expected
*/
// What it checks:
// A driver already waiting on a pull receives a pending peer's item when the
// granted sequence is killed before sending its own item.
//
// How the expected output follows from the standard:
// 1800.2-2020 15.2.1.2.1 (UVM-SEQUENCER-KILL-GRANTED-REQUEST-RECOVERY)
// keeps the existing pull waiting for the next item. Killing the owner
// removes its requests and grab (14.2.5.11), allowing the peer to send.
// The controller opens the owner's send gate in the grant's time slot.
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_sequencer_kill_after_grant_rearbitrates_pending_pull;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class packet extends uvm_sequence_item;
    int payload;

    function new(string name = "packet");
      super.new(name);
    endfunction
  endclass

  class granted_sequence extends uvm_sequence#(packet);
    bit pending;
    bit granted;
    bit send_released;
    bit sent;
    int kills;
    time granted_at;

    function new(string name = "granted_sequence");
      super.new(name);
    endfunction

    virtual task body();
      packet request = new("victim_request");
      request.payload = 99;
      grab();
      pending = 1;
      start_item(request);
      granted_at = $time;
      granted = 1;
      wait (send_released);
      sent = 1;
      finish_item(request);
      ungrab();
    endtask

    virtual function void do_kill();
      kills++;
    endfunction
  endclass

  class peer_sequence extends uvm_sequence#(packet);
    bit pending;
    bit granted;
    int completed;

    function new(string name = "peer_sequence");
      super.new(name);
    endfunction

    virtual task body();
      for (int index = 0; index < 2; index++) begin
        packet request = new("peer_request");
        request.payload = 22 + index;
        pending = 1;
        start_item(request);
        granted = 1;
        finish_item(request);
        completed++;
      end
    endtask
  endclass

  class t extends uvm_test;
    `uvm_component_utils(t)
    uvm_sequencer#(packet) sequencer;
    uvm_driver#(packet) driver;
    granted_sequence victim;
    peer_sequence peer;
    bit victim_returned;
    bit first_pull_returned;
    bit peer_context = 1;
    int payloads[2];

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      sequencer = new("sequencer", this);
      sequencer.disable_auto_item_recording();
      driver = new("driver", this);
      victim = new("victim");
      peer = new("peer");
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
          wait (victim.pending);
          peer.start(sequencer);
        end
        begin
          wait (peer.pending);
          foreach (payloads[index]) begin
            packet request;
            driver.seq_item_port.get_next_item(request);
            if (request == null) $fatal(1, "driver received a null request");
            first_pull_returned = 1;
            payloads[index] = request.payload;
            peer_context &= request.get_parent_sequence() == peer;
            driver.seq_item_port.item_done();
          end
        end
        begin
          wait (victim.granted);
          $display("UT: before owner %0d peer_pending %0d sent %0d pull_returned %0d",
                   sequencer.current_grabber() == victim, peer.pending && !peer.granted,
                   sequencer.get_num_reqs_sent(), first_pull_returned);
          victim.kill();
          victim.send_released = 1;
          $display("UT: killed stopped %0d grabbed %0d do_kill %0d same_time %0d",
                   victim.get_sequence_state() == UVM_STOPPED, sequencer.is_grabbed(),
                   victim.kills, $time == victim.granted_at);
        end
      join

      $display("UT: driver payloads %0d %0d peer_context %0d sent %0d",
               payloads[0], payloads[1], peer_context, sequencer.get_num_reqs_sent());
      $display("UT: finished victim_returned %0d victim_sent %0d peer_completed %0d",
               victim_returned, victim.sent, peer.completed);
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("t");
  initial begin
    #100;
    $fatal(1, "kill-after-grant watchdog expired");
  end
endmodule
