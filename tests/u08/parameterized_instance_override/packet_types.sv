package factory_instance_packet_types;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class packet #(int WIDTH=8) extends uvm_sequence_item;
    `uvm_object_param_utils(packet #(WIDTH))
    bit [WIDTH-1:0] payload;

    function new(string name="packet");
      super.new(name);
    endfunction
  endclass
endpackage
