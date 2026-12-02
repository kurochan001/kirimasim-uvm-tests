/*
:name: test_parameterized_factory_instance_override_matches_type_and_path
:description: A type-based instance override applies only to its registered specialization and instance path (IEEE 1800.2-2020 Section 8.3.1.4.1)
:tags: u08 uvm
:type: simulation
:lrm: 1800.2-2020 8.3.1.4.1 8.3.1.5 8.2.4.2.4 5.3.4.5 5.3.4.6 B.2.1.2 1800-2023 3.12.1 8.25
:uvm: 2020.3.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:files: parameterized_instance_override/packet_types.sv parameterized_instance_override/packet_policy.sv
:expected_exit: 0
:expected_stdout: @test_parameterized_factory_instance_override_matches_type_and_path.expected
*/
// The package defining the specialization, the package installing the override
// and the module issuing the requests are separate source files. Keep the leaf
// name constant while changing one match criterion at a time. Compare wrappers
// because parameterized registration does not supply a factory type name.
module test_parameterized_factory_instance_override_matches_type_and_path;
  import uvm_pkg::*;
  import factory_instance_packet_policy::*;
  typedef factory_instance_packet_types::packet #(16) wide_packet;

  initial begin
    narrow_packet selected, other_path, selected_again;
    wide_packet other_type;
    automatic uvm_object_wrapper narrow_proxy = narrow_packet::get_type();
    automatic uvm_object_wrapper wide_proxy = wide_packet::get_type();
    automatic uvm_object_wrapper selected_proxy = selected_packet::get_type();

    install_override(uvm_factory::get());
    selected = narrow_packet::type_id::create("packet", null, "env.active");
    other_path = narrow_packet::type_id::create("packet", null, "env.preview");
    other_type = wide_packet::type_id::create("packet", null, "env.active");
    selected_again = narrow_packet::type_id::create("packet", null, "env.active");
    if (selected == null || other_path == null || other_type == null || selected_again == null)
      $fatal(1, "missing factory product");

    selected.payload = 8'ha5;
    other_path.payload = 8'h3c;
    other_type.payload = 16'hb6c1;
    selected_again.payload = 8'h7e;
    $display("UT: proxies distinct %0d", narrow_proxy != wide_proxy &&
             selected_proxy != narrow_proxy && selected_proxy != wide_proxy);
    $display("UT: selected %0d other path %0d other type %0d selected again %0d",
             selected.get_object_type() == selected_proxy,
             other_path.get_object_type() == narrow_proxy,
             other_type.get_object_type() == wide_proxy,
             selected_again.get_object_type() == selected_proxy);
    $display("UT: payloads %0h %0h %0h %0h names %s %s %s %s", selected.payload,
             other_path.payload, other_type.payload, selected_again.payload, selected.get_name(),
             other_path.get_name(), other_type.get_name(), selected_again.get_name());
    $finish;
  end
endmodule
