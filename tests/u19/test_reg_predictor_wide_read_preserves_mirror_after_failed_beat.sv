/*
:name: test_reg_predictor_wide_read_preserves_mirror_after_failed_beat
:description: A wide read with a failed beat leaves the mirror intact before a successful retry
:tags: u19 uvm
:type: simulation
:lrm: 1800.2-2020 19.3.2.1 19.3.2.2 19.3.2.3 19.3.2.4 19.2.1.2.6 19.1.2.6 19.1.1.2.6 17.2.2.1 18.4.4.15 18.2.3.3 18.1.2.6
:uvm: 2020.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_reg_predictor_wide_read_preserves_mirror_after_failed_beat.expected
*/
// The predictor needs both successful beats to determine an observed value
// for the whole register. A UVM_NOT_OK beat does not supply valid read data.
// The clauses leave the failed transfer's publication behavior open, so only
// a complete successful retry is checked on reg_ap.
module test_reg_predictor_wide_read_preserves_mirror_after_failed_beat;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam bit [31:0] RESET_VALUE = 32'h11223344;
  localparam uvm_reg_addr_t LOW_ADDR = 'h20;
  localparam uvm_reg_addr_t HIGH_ADDR = 'h22;

  class read_beat extends uvm_sequence_item;
    `uvm_object_utils(read_beat)
    uvm_reg_addr_t address;
    bit [15:0] data;
    uvm_status_e status;

    function new(string name = "read_beat");
      super.new(name);
    endfunction
  endclass

  class read_adapter extends uvm_reg_adapter;
    function new(); super.new("adapter"); endfunction

    virtual function uvm_sequence_item reg2bus(const ref uvm_reg_bus_op rw);
      read_beat beat = new();
      beat.address = rw.addr;
      beat.data = rw.data[15:0];
      beat.status = rw.status;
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
      rw.status = beat.status;
    endfunction
  endclass

  class model_block extends uvm_reg_block;
    function new(); super.new("block", UVM_NO_COVERAGE); endfunction
  endclass

  class model_reg extends uvm_reg;
    function new(); super.new("wide", 32, UVM_NO_COVERAGE); endfunction
  endclass

  class observations extends uvm_subscriber #(uvm_reg_item);
    int calls;
    uvm_object target;
    uvm_access_e kind;
    uvm_status_e status;
    uvm_reg_data_t value;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void write(uvm_reg_item t);
      calls++;
      target = t.get_element();
      kind = t.get_kind();
      status = t.get_status();
      value = t.get_value();
    endfunction
  endclass

  class predictor_test extends uvm_test;
    `uvm_component_utils(predictor_test)
    model_block model;
    model_reg wide;
    uvm_analysis_port #(read_beat) monitor;
    uvm_reg_predictor #(read_beat) predictor;
    observations sink;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      uvm_reg_map mapping;
      uvm_reg_field field_handle;
      read_adapter adapter;
      super.build_phase(phase);
      model = new();
      model.configure();
      wide = new();
      wide.configure(model);
      field_handle = new("payload");
      field_handle.configure(wide, 32, 0, "RW", 0, RESET_VALUE, 1, 0, 1);
      mapping = model.create_map("bus", 0, 2, UVM_LITTLE_ENDIAN);
      mapping.add_reg(wide, LOW_ADDR);
      model.lock_model();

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

    function void observe(uvm_reg_addr_t address, bit [15:0] data, uvm_status_e status);
      read_beat beat = new();
      beat.address = address;
      beat.data = data;
      beat.status = status;
      monitor.write(beat);
    endfunction

    virtual task run_phase(uvm_phase phase);
      phase.raise_objection(this);
      for (int trial = 0; trial < 2; trial++) begin
        bit failed_first = (trial == 0);
        int before_read = sink.calls;
        bit retry_quiet;
        uvm_reg_data_t before_retry_value;
        model.reset();

        observe(LOW_ADDR, 16'ha53c, failed_first ? UVM_NOT_OK : UVM_IS_OK);
        $display("UT: failed_first %0d partial mirror %08h quiet %0d",
                 failed_first, 32'(wide.get_mirrored_value()), sink.calls == before_read);
        observe(HIGH_ADDR, 16'hcf77, failed_first ? UVM_IS_OK : UVM_NOT_OK);
        $display("UT: failed_first %0d failed mirror %08h desired %08h",
                 failed_first, 32'(wide.get_mirrored_value()), 32'(wide.get()));

        before_read = sink.calls;
        before_retry_value = wide.get_mirrored_value();
        observe(LOW_ADDR, 16'h9a13, UVM_IS_OK);
        retry_quiet = sink.calls == before_read && wide.get_mirrored_value() == before_retry_value;
        observe(HIGH_ADDR, 16'hb6d2, UVM_IS_OK);
        $write("UT: failed_first %0d retry quiet %0d mirror %08h desired %08h ",
               failed_first, retry_quiet, 32'(wide.get_mirrored_value()), 32'(wide.get()));
        $display("publications %0d value %08h valid %0d",
                 sink.calls - before_read, 32'(sink.value),
                 sink.target == wide && sink.kind == UVM_READ && sink.status == UVM_IS_OK);
      end
      phase.drop_objection(this);
    endtask
  endclass

  initial run_test("predictor_test");
  initial begin #100; $fatal(1, "predictor watchdog expired"); end
endmodule
