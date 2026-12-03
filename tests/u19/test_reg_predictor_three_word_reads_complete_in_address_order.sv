/*
:name: test_reg_predictor_three_word_reads_complete_in_address_order
:description: Assemble a 48-bit register from three words observed in different orders
:tags: u19 uvm
:type: simulation
:lrm: 1800.2-2020 19.3.2.1 19.3.2.3 19.3.2.4 18.4.4.15 18.5.5.17
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_reg_predictor_three_word_reads_complete_in_address_order.expected
*/
// A predictor waits for every word of the register before updating its
// mirror and publishing the observed value (19.3.2.1,
// UVM-PREDICTOR-WIDE-COMPLETION). In this byte-addressed little-endian map,
// offsets 0, 2 and 4 select bits 15:0, 31:16 and 47:32. After publishing the
// first complete read, the next read needs all three words again.

module test_reg_predictor_three_word_reads_complete_in_address_order;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam bit [47:0] RESET_VALUE = 48'h1357_9bdf_2468;
  localparam uvm_reg_addr_t LOW_ADDR = 'h20;
  localparam uvm_reg_addr_t MID_ADDR = LOW_ADDR + 2;
  localparam uvm_reg_addr_t HIGH_ADDR = LOW_ADDR + 4;

  class read_beat extends uvm_sequence_item;
    `uvm_object_utils(read_beat)
    uvm_reg_addr_t address;
    bit [15:0] data;

    function new(string name = "read_beat");
      super.new(name);
    endfunction
  endclass

  class read_adapter extends uvm_reg_adapter;
    function new();
      super.new("adapter");
    endfunction

    virtual function uvm_sequence_item reg2bus(const ref uvm_reg_bus_op rw);
      read_beat beat = new();
      beat.address = rw.addr;
      beat.data = rw.data[15:0];
      return beat;
    endfunction

    virtual function void bus2reg(uvm_sequence_item bus_item, ref uvm_reg_bus_op rw);
      read_beat beat;
      if (!$cast(beat, bus_item) || beat == null) $fatal(1, "wrong bus packet type");
      rw.kind = UVM_READ;
      rw.addr = beat.address;
      rw.data = uvm_reg_data_t'(beat.data);
      rw.n_bits = 16;
      rw.byte_en = '1;
      rw.status = UVM_IS_OK;
    endfunction
  endclass

  class model_block extends uvm_reg_block;
    function new();
      super.new("block", UVM_NO_COVERAGE);
    endfunction
  endclass

  class model_reg extends uvm_reg;
    function new();
      super.new("wide", 48, UVM_NO_COVERAGE);
    endfunction
  endclass

  class observations extends uvm_subscriber #(uvm_reg_item);
    int calls;
    uvm_object target;
    uvm_reg_map map;
    uvm_access_e kind;
    uvm_reg_data_t value;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void write(uvm_reg_item t);
      calls++;
      target = t.get_element();
      map = t.get_map();
      kind = t.get_kind();
      value = t.get_value();
    endfunction
  endclass

  class predictor_test extends uvm_test;
    `uvm_component_utils(predictor_test)
    model_block model;
    model_reg wide;
    uvm_reg_map mapping;
    uvm_analysis_port #(read_beat) monitor;
    uvm_reg_predictor #(read_beat) predictor;
    observations sink;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      uvm_reg_field field_handle;
      read_adapter adapter;
      super.build_phase(phase);
      model = new();
      model.configure();
      wide = new();
      wide.configure(model);
      field_handle = new("payload");
      field_handle.configure(wide, 48, 0, "RW", 0, RESET_VALUE, 1, 0, 1);
      mapping = model.create_map("bus", 0, 2, UVM_LITTLE_ENDIAN);
      mapping.add_reg(wide, LOW_ADDR);
      model.lock_model();
      model.reset();

      adapter = new();
      predictor = new("predictor", this);
      predictor.map = mapping;
      predictor.adapter = adapter;
      monitor = new("monitor", this);
      sink = new("sink", this);
    endfunction

    virtual function void connect_phase(uvm_phase phase);
      super.connect_phase(phase);
      monitor.connect(predictor.bus_in);
      predictor.reg_ap.connect(sink.analysis_export);
    endfunction

    function void observe(uvm_reg_addr_t address, bit [15:0] data);
      read_beat beat = new();
      beat.address = address;
      beat.data = data;
      monitor.write(beat);
    endfunction

    function void record_partial(string read_name, int words);
      $display("UT: %s words %0d mirror %0h calls %0d",
               read_name, words, wide.get_mirrored_value(), sink.calls);
    endfunction

    function void record_complete(string read_name);
      $display("UT: %s mirror %0h calls %0d value %0h read_item %0d",
               read_name, wide.get_mirrored_value(), sink.calls, sink.value,
               sink.target == wide && sink.map == mapping && sink.kind == UVM_READ);
    endfunction

    virtual task run_phase(uvm_phase phase);
      phase.raise_objection(this);
      observe(MID_ADDR, 16'h2ea5);
      record_partial("first", 1);
      observe(HIGH_ADDR, 16'hfed1);
      record_partial("first", 2);
      observe(LOW_ADDR, 16'h7a36);
      record_complete("first");
      observe(HIGH_ADDR, 16'h54ab);
      record_partial("second", 1);
      observe(LOW_ADDR, 16'h0312);
      record_partial("second", 2);
      observe(MID_ADDR, 16'hcf98);
      record_complete("second");
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("predictor_test");
  initial begin
    #100;
    $fatal(1, "predictor watchdog expired");
  end
endmodule
