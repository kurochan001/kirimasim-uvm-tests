package factory_instance_packet_policy;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  typedef factory_instance_packet_types::packet #(8) narrow_packet;

  class selected_packet extends narrow_packet;
    `uvm_object_utils(selected_packet)

    function new(string name="packet");
      super.new(name);
    endfunction
  endclass

  function automatic void install_override(uvm_factory factory);
    factory.set_inst_override_by_type(narrow_packet::get_type(),
                                      selected_packet::get_type(), "env.active.packet");
  endfunction
endpackage
