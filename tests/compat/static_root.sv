/*
:name: static_root
:description: Diagnostic for root construction before a simulation process exists
:type: simulation
:uvm: 2020.3.2
:oracle: verilator@5.054
:fourstate: no
:expected_exit: 0
:expected_stdout: UT: static root 1 precondition 1 selected 1
*/
// Compare early root construction with the CONSTRUCT_IN_PROCESS control.
// See docs/accellera-pr1.md for the observed failure and scope.
module static_root;
  import uvm_pkg::*;

  class early_root extends uvm_root;
    function new();
      super.new();
    endfunction
  endclass

  class early_service extends uvm_default_coreservice_t;
    early_root root_handle = new();

    virtual function uvm_root get_root();
      return root_handle;
    endfunction
  endclass

`ifdef CONSTRUCT_IN_PROCESS
  early_service supplied;
`else
  early_service supplied = new();
`endif

  initial begin
    bit was_idle;
`ifdef CONSTRUCT_IN_PROCESS
    supplied = new();
`endif
    was_idle = get_core_state() == UVM_CORE_UNINITIALIZED;
    uvm_init(supplied);
    $display("UT: static root %0d precondition %0d selected %0d",
             supplied.root_handle != null, was_idle, uvm_coreservice_t::get() == supplied);
    $finish;
  end
endmodule
