/*
:name: test_first_init_selects_statically_constructed_core_service
:description: First explicit uvm_init selects a statically constructed service and its factory
:tags: uF uvm
:type: simulation
:lrm: 1800.2-2020 F.3.1.3 F.3.1.1 F.4.1.3 F.4.1.4.2 F.4.1.4.3 F.4.2.1 8.3.1.2.1 1800-2023 6.21
:uvm: 2020.3.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_first_init_selects_statically_constructed_core_service.expected
*/
// What it checks:
// A service created before the initial process supplies the first factory.
// How the expected output follows from the standard:
// F.3.1.3 (UVM-PACKAGE-FIRST-EXPLICIT-SERVICE) selects the supplied service
// on first initialization. F.4.1.3 and 8.3.1.2.1 expose that same handle and
// its factory. Check the precondition separately: an earlier implicit init
// would exercise the already tested repeated-call path instead.
// Use only instance methods to prepare the service before the explicit call.
module test_first_init_selects_statically_constructed_core_service;
  import uvm_pkg::*;

  class prepared_service extends uvm_default_coreservice_t;
    uvm_default_factory prepared_factory;

    bit ready;

    function new();
      super.new();
      prepared_factory = new();
      set_factory(prepared_factory);
      // Prepare the other services except the global root. An implicit
      // core lookup here would invalidate the precondition below.
      ready = get_report_server() != null;
      ready &= get_default_tr_database() != null;
      ready &= get_component_visitor() != null;
      ready &= get_default_printer() != null;
      ready &= get_default_packer() != null;
      ready &= get_default_comparer() != null;
      ready &= get_default_copier() != null;
      ready &= get_resource_pool() != null;
    endfunction
  endclass

  prepared_service requested = new();

  initial begin
    uvm_coreservice_t active;
    $display("UT: first_init defaults %0d", requested.ready);
    $display("UT: first_init uninitialized %0d", get_core_state() == UVM_CORE_UNINITIALIZED);
    uvm_init(requested);
    active = uvm_coreservice_t::get();
    $display("UT: first_init selected %0d initialized %0d",
             active == requested, get_core_state() == UVM_CORE_INITIALIZED);
    $display("UT: first_init prepared_factory %0d",
             requested.prepared_factory != null &&
             uvm_factory::get() == requested.prepared_factory);
    $finish;
  end
endmodule
