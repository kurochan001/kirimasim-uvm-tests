/*
:name: test_rtl_field_frontdoor_write_preserves_unmodeled_byte
:description: An individually accessible field write drives only its byte of a physical RTL word
:tags: u18 uvm
:type: simulation
:lrm: 1800.2-2020 18.5.5.9 18.5.5.16 19.2.1.2.2 19.2.1.2.5 19.2.1.2.6 18.4.4.10 18.2.5.2 C.4.2.2.1 C.4.2.2.2 1800-2023 25.3 25.9 9.4.2
:uvm: 2020.3.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_rtl_field_frontdoor_write_preserves_unmodeled_byte.expected
*/
// The high field owns one byte and the adapter supports byte enables. The
// frontdoor write must select that byte (18.5.5.9, 18.5.5.16). The RTL starts
// at AB5D; only its high byte is written, so a subsequent full read returns
// 435D. Auto prediction updates the sole modeled field to 43. Sample the
// actual byte enables even if a stray write happens to preserve the low byte.

interface masked_register_bus(input bit clk);
  bit valid;
  bit write_request;
  bit [1:0] byte_en;
  logic [15:0] write_data;
  logic [15:0] read_data;
endinterface

module masked_register_dut(masked_register_bus bus);
  logic [15:0] stored;

  initial stored = 16'hab5d;
  always @(posedge bus.clk) begin
    if (bus.valid) begin
      if (bus.write_request) begin
        if (bus.byte_en[0]) stored[7:0] <= bus.write_data[7:0];
        if (bus.byte_en[1]) stored[15:8] <= bus.write_data[15:8];
      end
      else bus.read_data <= stored;
    end
  end
endmodule

module test_rtl_field_frontdoor_write_preserves_unmodeled_byte;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  localparam uvm_reg_addr_t WORD_ADDR = 'h20;
  bit clk;
  always #5 clk = ~clk;
  masked_register_bus bus(clk);
  masked_register_dut dut(bus);

  // Observe the same edge as the DUT, independently of the driver's item.
  bit [1:0] write_mask;
  logic [7:0] written_high;
  int writes = 0, reads = 0;
  always @(posedge bus.clk) begin
    if (bus.valid) begin
      if (bus.write_request) begin
        writes++;
        write_mask = bus.byte_en;
        written_high = bus.write_data[15:8];
      end
      else reads++;
    end
  end

  class word_transfer extends uvm_sequence_item;
    `uvm_object_utils(word_transfer)
    uvm_access_e kind;
    uvm_reg_addr_t address;
    bit [15:0] data;
    bit [1:0] enables;

    function new(string name = "word_transfer");
      super.new(name);
    endfunction
  endclass

  class word_adapter extends uvm_reg_adapter;
    function new();
      super.new("adapter");
      supports_byte_enable = 1;
    endfunction

    virtual function uvm_sequence_item reg2bus(const ref uvm_reg_bus_op rw);
      word_transfer item = new();
      item.kind = rw.kind;
      item.address = rw.addr;
      item.data = rw.data[15:0];
      item.enables = rw.byte_en[1:0];
      return item;
    endfunction

    virtual function void bus2reg(uvm_sequence_item bus_item, ref uvm_reg_bus_op rw);
      word_transfer item;
      if (!$cast(item, bus_item) || item == null) $fatal(1, "wrong bus item");
      rw.kind = item.kind;
      rw.addr = item.address;
      rw.data = uvm_reg_data_t'(item.data);
      rw.byte_en = uvm_reg_byte_en_t'(item.enables);
      rw.n_bits = 16;
      rw.status = UVM_IS_OK;
    endfunction
  endclass

  class word_driver extends uvm_driver #(word_transfer);
    virtual masked_register_bus vif;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual task run_phase(uvm_phase phase);
      word_transfer item;
      forever begin
        seq_item_port.get_next_item(item);
        if (item.address != WORD_ADDR) $fatal(1, "wrong word address");
        @(negedge vif.clk);
        vif.valid = 1;
        vif.write_request = item.kind == UVM_WRITE;
        vif.byte_en = item.enables;
        vif.write_data = item.data;
        @(negedge vif.clk);
        vif.valid = 0;
        if (item.kind == UVM_READ) item.data = vif.read_data;
        seq_item_port.item_done();
      end
    endtask
  endclass

  class word_model extends uvm_reg;
    function new();
      super.new("word", 16, UVM_NO_COVERAGE);
    endfunction
  endclass

  class model_block extends uvm_reg_block;
    function new();
      super.new("block", UVM_NO_COVERAGE);
    endfunction
  endclass

  class field_test extends uvm_test;
    `uvm_component_utils(field_test)
    model_block model;
    word_model reg_word;
    uvm_reg_field high_field;
    uvm_reg_map mapping;
    word_driver driver;
    uvm_sequencer #(word_transfer) sequencer;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    virtual function void build_phase(uvm_phase phase);
      word_adapter adapter;
      super.build_phase(phase);
      model = new();
      model.configure();
      reg_word = new();
      reg_word.configure(model);
      high_field = new("high");
      high_field.configure(reg_word, 8, 8, "RW", 0, 'hc7, 1, 0, 1);
      mapping = model.create_map("bus", 0, 2, UVM_LITTLE_ENDIAN);
      mapping.add_reg(reg_word, WORD_ADDR);
      adapter = new();
      sequencer = new("sequencer", this);
      driver = new("driver", this);
      if (!uvm_config_db #(virtual masked_register_bus)::get(this, "", "vif", driver.vif))
        $fatal(1, "a virtual interface is required");
      mapping.set_sequencer(sequencer, adapter);
      mapping.set_auto_predict(1);
      model.lock_model();
      model.reset();
    endfunction

    virtual function void connect_phase(uvm_phase phase);
      super.connect_phase(phase);
      driver.seq_item_port.connect(sequencer.seq_item_export);
    endfunction

    virtual task run_phase(uvm_phase phase);
      uvm_status_e write_status, read_status;
      uvm_reg_data_t value;
      phase.raise_objection(this);
      $display("UT: field eligible %0d initial mirror %0h",
               high_field.is_indv_accessible(UVM_FRONTDOOR, mapping),
               high_field.get_mirrored_value());
      high_field.write(write_status, 'h43, UVM_FRONTDOOR, mapping);
      $display("UT: write ok %0d mask %0h high data %0h mirror %0h",
               write_status == UVM_IS_OK, write_mask, written_high,
               high_field.get_mirrored_value());
      reg_word.read(read_status, value, UVM_FRONTDOOR, mapping);
      $display("UT: read ok %0d data %0h reads %0d writes %0d mirror %0h",
               read_status == UVM_IS_OK, value, reads, writes,
               high_field.get_mirrored_value());
      phase.drop_objection(this);
    endtask
  endclass

  initial begin
    uvm_config_db #(virtual masked_register_bus)::set(null, "uvm_test_top", "vif", bus);
    run_test("field_test");
  end
  initial begin
    #200;
    $fatal(1, "masked-word watchdog expired");
  end
endmodule
