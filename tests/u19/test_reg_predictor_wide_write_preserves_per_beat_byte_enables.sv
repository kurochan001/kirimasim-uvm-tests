/*
:name: test_reg_predictor_wide_write_preserves_per_beat_byte_enables
:description: A wide-register predictor preserves byte enables from each observed write beat
:tags: u19 uvm
:type: simulation
:lrm: 1800.2-2020 19.3.2.1 19.3.2.2 19.3.2.3 19.3.2.4 19.2.1.2.5 19.2.1.2.6 19.1.2.3 19.1.2.5 18.1.2.6 18.2.3.3 18.4.2.1 18.4.2.2 18.4.4.15 18.5.3.2 18.5.5.17 1800-2023 6.21 8.19
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_reg_predictor_wide_write_preserves_per_beat_byte_enables.expected
*/
// What it checks:
// Two 16-bit writes to a 32-bit register select one byte each. Both
// arrivals are needed before the predictor updates the mirror.
//
// How the expected output follows from the standard:
// 1800.2-2020 19.3.2.1 (UVM-PREDICTOR-WIDE-WRITE-BYTE-ENABLES)
// collects the observed beats before predicting the register. The map
// determines each beat's position, and each bus operation enables only its
// selected byte (19.1.2.5). The register prediction updates those fields
// and retains the others (18.4.4.15, 18.5.5.17).
// These expectations come from the cited clauses, not from the output of a
// simulator.
module test_reg_predictor_wide_write_preserves_per_beat_byte_enables;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam bit [31:0] RESET_VALUE = 32'h11223344;
  localparam uvm_reg_addr_t LOW_ADDR = 'h20;
  localparam uvm_reg_addr_t HIGH_ADDR = 'h22;

  class packet extends uvm_sequence_item;
    `uvm_object_utils(packet)
    uvm_reg_addr_t address;
    bit [15:0] data;
    bit [1:0] enables;

    function new(string name = "packet");
      super.new(name);
    endfunction
  endclass

  class word_adapter extends uvm_reg_adapter;
    function new(string name = "adapter");
      super.new(name);
      supports_byte_enable = 1;
    endfunction

    virtual function uvm_sequence_item reg2bus(const ref uvm_reg_bus_op rw);
      packet item = new("item");
      item.address = rw.addr;
      item.data = rw.data[15:0];
      item.enables = rw.byte_en[1:0];
      return item;
    endfunction

    virtual function void bus2reg(uvm_sequence_item bus_item, ref uvm_reg_bus_op rw);
      packet item;
      if (!$cast(item, bus_item) || item == null) $fatal(1, "wrong bus packet type");
      rw.kind = UVM_WRITE;
      rw.addr = item.address;
      rw.data = uvm_reg_data_t'(item.data);
      rw.n_bits = 16;
      rw.byte_en = uvm_reg_byte_en_t'(item.enables);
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
      super.new("wide", 32, UVM_NO_COVERAGE);
    endfunction
  endclass

  class sink extends uvm_subscriber#(uvm_reg_item);
    int calls;
    uvm_object target;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void write(uvm_reg_item t);
      calls++;
      target = t.get_element();
    endfunction
  endclass

  class t extends uvm_test;
    `uvm_component_utils(t)
    model_block model;
    model_reg rg;
    uvm_reg_predictor#(packet) predictor;
    uvm_analysis_port#(packet) monitor;
    sink observation;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      uvm_reg_map mapping;
      word_adapter adapter;
      super.build_phase(phase);
      model = new();
      model.configure();
      rg = new();
      rg.configure(model);
      for (int lane = 0; lane < 4; lane++) begin
        uvm_reg_field field_handle = new($sformatf("byte_%0d", lane));
        field_handle.configure(rg, 8, 8 * lane, "RW", 0,
                               uvm_reg_data_t'(RESET_VALUE[8 * lane +: 8]), 1, 0, 1);
      end
      mapping = model.create_map("bus", 0, 2, UVM_LITTLE_ENDIAN);
      mapping.add_reg(rg, LOW_ADDR);
      mapping.set_auto_predict(0);
      model.lock_model();
      adapter = new();
      predictor = new("predictor", this);
      predictor.map = mapping;
      predictor.adapter = adapter;
      monitor = new("monitor", this);
      observation = new("sink", this);
    endfunction

    virtual function void connect_phase(uvm_phase phase);
      super.connect_phase(phase);
      monitor.connect(predictor.bus_in);
      predictor.reg_ap.connect(observation.analysis_export);
    endfunction

    function void observe(bit high);
      packet word = new("observed");
      word.address = high ? HIGH_ADDR : LOW_ADDR;
      word.data = high ? 16'hddcc : 16'hbbaa;
      word.enables = high ? 2'b10 : 2'b01;
      monitor.write(word);
    endfunction

    virtual task run_phase(uvm_phase phase);
      phase.raise_objection(this);
      for (int trial = 0; trial < 2; trial++) begin
        int prior_calls;
        bit high_first;
        high_first = (trial == 1);
        prior_calls = observation.calls;
        model.reset();
        observe(high_first);
        $display("UT: high_first %0d partial mirror %08h publications %0d",
                 high_first, 32'(rg.get_mirrored_value()), observation.calls - prior_calls);
        observe(!high_first);
        $display("UT: high_first %0d complete mirror %08h publications %0d target %0d",
                 high_first, 32'(rg.get_mirrored_value()), observation.calls - prior_calls,
                 observation.target == rg);
      end
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("t");
  initial begin
    #100;
    $fatal(1, "wide predictor watchdog expired");
  end
endmodule
