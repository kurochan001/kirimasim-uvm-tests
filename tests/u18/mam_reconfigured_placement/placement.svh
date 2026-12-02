// A reconfigured manager holds 12..15. Both candidate starts have space
// for four locations. The distant candidate at 24 is in the extended range.
localparam int TRIALS = 8;
localparam uvm_reg_addr_t PREFERRED = CHECK_REUSE ? 8 : 16;
localparam uvm_reg_addr_t DISTANT = 24;

class placement_policy extends uvm_mem_mam_policy;
  bit allow_preferred;
  bit allow_distant;
  constraint candidates {
    (allow_preferred && start_offset == PREFERRED) ||
    (allow_distant && start_offset == DISTANT);
  }
endclass

typedef struct packed {
  bit config_ok;
  bit valid;
  bit preferred;
  bit retained;
} placement_result_t;

function automatic uvm_mem_mam_cfg new_config(
    bit reconfigured,
    uvm_mem_mam::alloc_mode_e mode = uvm_mem_mam::GREEDY,
    uvm_mem_mam::locality_e locality = uvm_mem_mam::BROAD);
  uvm_mem_mam_cfg cfg = new();
  cfg.n_bytes = 1;
  cfg.start_offset = reconfigured ? 4 : 0;
  cfg.end_offset = reconfigured ? 27 : 23;
  cfg.mode = mode;
  cfg.locality = locality;
  return cfg;
endfunction

function automatic placement_result_t allocate_once(bit allow_preferred, bit allow_distant);
  uvm_mem_mam manager = new("manager", new_config(0));
  uvm_mem_region held = manager.reserve_region(12, 4);
  uvm_mem_region earlier;
  uvm_mem_region selected;
  uvm_mem_region first_region;
  uvm_mem_region next_region;
  uvm_mem_mam_cfg previous;
  uvm_mem_mam_cfg current;
  placement_policy policy = new();
  placement_result_t result = '0;
  uvm_reg_addr_t start_offset;
  bit both_choices = allow_preferred && allow_distant;
  uvm_mem_mam::alloc_mode_e mode = both_choices && CHECK_REUSE ?
    uvm_mem_mam::THRIFTY : uvm_mem_mam::GREEDY;
  uvm_mem_mam::locality_e locality = both_choices && !CHECK_REUSE ?
    uvm_mem_mam::NEARBY : uvm_mem_mam::BROAD;

  if (held == null)
    $fatal(1, "could not establish the held reservation");
  if (CHECK_REUSE && both_choices) begin
    earlier = manager.reserve_region(PREFERRED, 4);
    if (earlier == null)
      $fatal(1, "could not establish the released reservation");
    manager.release_region(earlier);
  end
  previous = manager.reconfigure(new_config(1, mode, locality));
  current = manager.reconfigure();
  result.config_ok = previous != null && current != null &&
                     previous.start_offset == 0 && previous.end_offset == 23 &&
                     previous.mode == uvm_mem_mam::GREEDY &&
                     previous.locality == uvm_mem_mam::BROAD &&
                     current.n_bytes == 1 && current.start_offset == 4 &&
                     current.end_offset == 27 &&
                     current.mode == mode && current.locality == locality;

  policy.allow_preferred = allow_preferred;
  policy.allow_distant = allow_distant;
  selected = manager.request_region(4, policy);
  if (selected != null) begin
    start_offset = selected.get_start_offset();
    result.preferred = start_offset == PREFERRED;
    result.valid = ((allow_preferred && start_offset == PREFERRED) ||
                    (allow_distant && start_offset == DISTANT)) &&
                   selected.get_end_offset() == start_offset + 3 &&
                   selected.get_len() == 4 && selected.get_n_bytes() == 4;
    manager.release_region(selected);
  end
  first_region = manager.for_each(1);
  next_region = manager.for_each();
  result.retained = first_region == held && next_region == null &&
                    held.get_start_offset() == 12 && held.get_end_offset() == 15;
  return result;
endfunction

initial begin
  automatic placement_result_t preferred_only = allocate_once(1, 0);
  automatic placement_result_t distant_only = allocate_once(0, 1);
  placement_result_t result;
  automatic int valid = 0;
  automatic int config_ok = 0;
  automatic int preferred = 0;
  automatic int retained = 0;

  $display("UT: controls preferred %0d distant %0d",
           preferred_only.valid && preferred_only.config_ok && preferred_only.retained,
           distant_only.valid && distant_only.config_ok && distant_only.retained);
  repeat (TRIALS) begin
    result = allocate_once(1, 1);
    valid += int'(result.valid);
    config_ok += int'(result.config_ok);
    preferred += int'(result.preferred);
    retained += int'(result.retained);
  end
  $display("UT: choices config %0d valid %0d preferred %0d retained %0d",
           config_ok, valid, preferred, retained);
  $finish;
end
