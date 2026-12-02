/*
:name: test_tlm_fifo_flush_releases_capacity_to_an_already_blocked_producer
:description: flushing a full bounded FIFO lets an existing blocking writer enqueue its value (IEEE 1800.2-2020 Section 12.2.8.2.6)
:tags: u12 uvm
:type: simulation
:lrm: 1800.2-2020 12.2.8.2.6 12.2.4.2.1 12.2.4.2.2 12.2.4.2.6 12.2.8.1.3 12.2.8.1.5 12.2.8.2.1 12.2.8.2.3 12.2.8.2.4 12.2.8.2.5
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_tlm_fifo_flush_releases_capacity_to_an_already_blocked_producer.expected
*/
// Flush frees capacity for a pending put. The analysis port records the
// accepted value independently of post-flush occupancy. The flush and resumed
// put can overlap, so the value may already have been drained or still be
// available. Anything still queued must be the new value.
module test_tlm_fifo_flush_releases_capacity_to_an_already_blocked_producer;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class put_observer extends uvm_subscriber #(int);
    int values[$];
    function new(string name, uvm_component parent); super.new(name, parent); endfunction
    function void write(int t); values.push_back(t); endfunction
  endclass

  class t extends uvm_test;
    `uvm_component_utils(t)
    uvm_tlm_fifo#(int) fifo;
    uvm_put_port #(int) writer;
    put_observer accepted;
    bit returned = 0;
    function new(string name, uvm_component parent); super.new(name, parent); endfunction

    function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      fifo = new("fifo", this, 1);
      writer = new("writer", this);
      accepted = new("accepted", this);
    endfunction

    function void connect_phase(uvm_phase phase);
      writer.connect(fifo.put_export);
      fifo.put_ap.connect(accepted.analysis_export);
    endfunction

    task run_phase(uvm_phase phase);
      int value;
      int occupancy;
      bit state_ok;
      bit found;
      phase.raise_objection(this);

      writer.put(17);
      fork
        begin
          writer.put(42);
          returned = 1;
        end
        begin
          #1;
          $display("UT: before_flush blocked %0d full %0d used %0d accepted %0d",
                   !returned, fifo.is_full(), fifo.used(), accepted.values.size());
          fifo.flush();
        end
      join

      occupancy = fifo.used();
      state_ok = (occupancy == 0 && fifo.is_empty() && !fifo.is_full()) ||
                 (occupancy == 1 && !fifo.is_empty() && fifo.is_full());
      found = fifo.try_get(value);
      $display("UT: resumed %0d accepted %0d state %0d remaining_valid %0d empty %0d",
               returned, accepted.values.size() == 2 && accepted.values[0] == 17 &&
               accepted.values[1] == 42, state_ok,
               found == (occupancy == 1) && (!found || value == 42), fifo.is_empty());

      writer.put(73);
      fifo.get(value);
      $display("UT: reusable value %0d empty %0d", value, fifo.is_empty());

      phase.drop_objection(this);
    endtask
  endclass
  initial run_test("t");
  initial begin #40; $fatal(1, "FIFO concurrency watchdog expired"); end
endmodule
