/*
:name: accellera_profile
:description: Extra Accellera 2020.3.2 compatibility checks outside the IEEE test inventory
:type: simulation
:uvm: 2020.3.2
:oracle: verilator@5.054
:fourstate: no
:uvm_defines: PROFILE_FIRST=17
:defines: PROFILE_SECOND=29
:args: +profile_left=17 +profile_right=29
:expected_exit: 0
:expected_stdout: @accellera_profile.expected
*/
// Run explicitly with the normal runners. No IEEE clause is asserted for
// legacy aliases, the shape of a type name, or the release-specific defines.
`include "uvm_macros.svh"
`define PROFILE_TEXT(x) `"x`"
module accellera_profile;
  import uvm_pkg::*;

  class payload #(type Element);
  endclass
  class envelope #(type Body, int Depth) extends Body;
  endclass
  typedef payload#(byte) bytes_t;
  typedef envelope#(bytes_t, 5) packet_t;

  initial begin
    int left, right;
    string words[$];
    packet_t packet;
    bytes_t parent;
    string label;

    // Both compile-time sources and both run-time arguments must arrive.
    if (!$value$plusargs("profile_left=%d", left)) left = -1;
    if (!$value$plusargs("profile_right=%d", right)) right = -1;
    $display("UT: options %0d %0d %0d %0d", `PROFILE_FIRST, `PROFILE_SECOND, left, right);

    // The legacy routine discards empty pieces and clears the previous queue.
    words.push_back("old");
    uvm_split_string("::red:::green:blue::", ":", words);
    $display("UT: legacy tokens %0d values %0d", words.size(),
             words.size() == 3 && words[0] == "red" && words[1] == "green" && words[2] == "blue");
    uvm_split_string(":::", ":", words);
    $display("UT: legacy separators %0d", words.size());
    words.push_back("old");
    uvm_split_string("", ":", words);
    $display("UT: legacy empty %0d", words.size());

    // A base handle and a derived handle point at the same instance. Avoid
    // freezing a vendor's spelling of scope names or parameters in a gold file.
    packet = new();
    parent = packet;
    label = `uvm_typename(packet);
    $display("UT: type named %0d static %0d distinct %0d",
             label.len() > 0, label == $typename(packet), label != `uvm_typename(parent));

    $display("UT: package alias %0d",
             `PROFILE_TEXT(`UVM_VERSION_STRING) == "uvm_pkg::UVM_VERSION_STRING");
    $display("UT: version %s %0d %s alias %0d revision %0d",
             `PROFILE_TEXT(`UVM_NAME), `UVM_MAJOR_REV, `PROFILE_TEXT(`UVM_MINOR_REV),
             `UVM_VERSION_STRING == uvm_pkg::UVM_VERSION_STRING,
             uvm_revision_string() == "Accellera:1800.2:UVM:2020.3.2");
`ifdef UVM_POST_VERSION_1_1
    $display("UT: after 1.1");
`endif
`ifdef UVM_POST_VERSION_1_2
    $display("UT: after 1.2");
`endif
`ifdef UVM_VERSION_POST_2017_1_0
    $display("UT: after 2017.1.0");
`endif
`ifdef UVM_VERSION_POST_2017_1_1
    $display("UT: after 2017.1.1");
`endif
`ifdef UVM_VERSION_POST_2020_1_0
    $display("UT: after 2020.1.0");
`endif
`ifdef UVM_VERSION_POST_2020_1_1
    $display("UT: after 2020.1.1");
`endif
    $finish;
  end
endmodule
`undef PROFILE_TEXT
