# Nightly results of kirimasim-uvm-tests

[English](README.md) / [日本語](README.ja.md)

The [Nightly workflow](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml) of [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) writes this branch. Each night it builds the latest kirimasim, the latest iverilog-uvm and the latest Xezim from source, runs every test on `main` with the pinned UVM 2020.3.2 library and DPI disabled, adds the results to `history.json` and draws the charts below. Local runs can also be imported and are marked `local`.

The pinned library has been UVM 2020.3.2 since the run of 2026-12-14; earlier runs used UVM 2020.3.1, and a row measured with another release names it.

Latest run: 2026-12-25 23:11 UTC, suite commit [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95), 2829 tests, [workflow run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51851694606).

![Latest results of each simulator](charts/summary.svg?v=20261225T231141)

## Latest results per simulator

Each row uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results keep their own dates.

A green workflow does not mean every test matched, and a match is a check of the standard-derived expectation, not proof of conformance. Read [how to read a result](https://github.com/kurochan001/kirimasim-uvm-tests/blob/8af47fc776af383b0223c50a863c46a0d72d7f95/docs/reading-guide.md#read-a-result) and [what each status means](https://github.com/kurochan001/kirimasim-uvm-tests/blob/8af47fc776af383b0223c50a863c46a0d72d7f95/docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) before comparing totals. Runtime matches ran the design and printed the expected lines; rejections are tests of illegal designs that the compiler refused with the expected diagnostic. Unsupported counts tests that use features the simulator reports as unsupported and tests skipped because the runner provides no DPI backend. The number in parentheses counts only those skipped tests.

**Fail total** includes all three categories. Each row uses the suite's [cause record](https://github.com/kurochan001/kirimasim-uvm-tests/blob/8af47fc776af383b0223c50a863c46a0d72d7f95/docs/known-differences.md#causes-of-the-known-differences) at the time of the run. Accellera UVM implementation (`library`) and spec interpretation (`interpretation`) count failing tests with those labels. Other failures include unclassified tests and may depend on the runner. These counts alone cannot establish a simulator bug. Legacy rows show the combined count where available. A dash means no separate count.

| Simulator | Build | Run (UTC) | Suite | Seeds | Match | Runtime / rejection | Fail total | Accellera UVM implementation | Spec interpretation | UVM + spec (legacy) | Other failures | Known differences | Unsupported (needs DPI) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim | kirimasim 0.7.3 (commit 519e542a748c), built with GNU 13.3.0, [`519e542a7`](https://github.com/kurochan001/kirimasim/commit/519e542a748c5f045737d1ccad9d5bf77dbeb86b) | 2026-12-25 23:11 | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | default | 2373 (83.9%) | 2274 / 99 | 394 | 325 | 67 | — | 2 | 0 | 62 (61) |
| iverilog-uvm | Icarus Verilog version 13.0 (devel) (d9cfef74), [`d9cfef742`](https://github.com/dsellerbrock/iverilog-uvm/commit/d9cfef7429093037aa13212dd6027d7ca2835fb6) | 2026-12-25 23:11 | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 1, 73 | 2251 (79.6%) | 2249 / 2 | 517 | 319 | 63 | — | 135 | 0 | 61 (61) |
| xezim | xezim version 0.11.8 (git a8354f6), [`a8354f67b`](https://github.com/aionhw/xezim/commit/a8354f67b77e960bdf29a78b33a01eadfaf56107) | 2026-12-25 23:11 | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 1, 73 | 2273 (80.3%) | 2253 / 20 | 495 | 312 | 59 | — | 124 | 0 | 61 (61) |
| Verilator | Verilator 5.054 2026-11-01 rev v5.054 | 2026-12-20 11:44 | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 1, 73 | 2351 (83.3%) | 2256 / 95 | 0 | 0 | 0 | — | 0 | 470 | 0 (0) |
| lyra (UVM 2020.3.1) | build 118168e2a235, [`3bdf49ae8`](https://github.com/hankhsu1996/lyra/commit/3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d) | 2026-12-05 13:27 (local) | [`2c0bff2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/2c0bff25f02b046063ad7de3e5e4014c26d1c67d) | default | 2359 (83.5%) | 2260 / 99 | 400 | — | — | 388 | 12 | 0 | 67 (61) |
| Ghost | private build 9907f8ca59de | 2026-12-16 12:59 (local) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 1, 73 | 2432 (86.1%) | 2333 / 99 | 394 | 327 | 65 | — | 2 | 0 | 0 (0) |

iverilog-uvm is a separate fork of Icarus Verilog that adds UVM support. A test matches only when it matches on both seeds 1 and 73.

A test of Xezim matches only when it matches on both seeds 1 and 73.

Tests that matched Verilator 5.054 carry its oracle tag, so its matches serve as a baseline. The weekly Regression and manual full runs test two-state cases with seeds 1 and 73. The row shows the latest full run imported into the history. If Nightly imports no new result, the previous row keeps its original date and suite commit. A spec-only test that differs is a known difference. The eight four-state tests are excluded.

The Nightly cannot run Lyra: it needs x86-64 Linux, and a run of every test took 4 hours 40 minutes with 16 tests at a time. Its results are those of a local run, marked local. Lyra has no option for the seed, so each test ran once with its default seed.

Ghost is an unreleased simulator that takes part under an alias; its executable cannot run on the Nightly's runners. Its results are those of a local run with the library pinned at the time of the run, marked local; a test matches only when it matches on both seeds 1 and 73.

![Tests that match their expected results](charts/overview.svg?v=20261225T231141)

![Share of the tests that match](charts/rate.svg?v=20261225T231141)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table of recent runs.

### kirimasim

Newly match (57): `u14/test_sequence_library_add_sequence_ignores_duplicate_wrappers`, `u14/test_sequence_library_add_sequences_deduplicates_without_changing_input_queue`, `u14/test_sequence_library_constructor_distinguishes_omitted_and_explicit_names`, `u14/test_sequence_library_default_rand_delivers_items_from_members`, `u14/test_sequence_library_default_rand_executes_alpha_selection`, `u14/test_sequence_library_default_rand_executes_beta_selection`, `u14/test_sequence_library_default_rand_executes_single_selection`, `u14/test_sequence_library_default_rand_executes_unforced_selection`, `u14/test_sequence_library_default_selector_increments_and_wraps_at_inclusive_max`, `u14/test_sequence_library_default_selectors_have_independent_positions`, `u14/test_sequence_library_get_sequences_appends_after_caller_prefix`, `u14/test_sequence_library_index_invalid_probes_preserve_valid_types`, `u14/test_sequence_library_index_lookup_matches_public_enumeration_and_repeated_identity`, `u14/test_sequence_library_index_lookup_tracks_instance_removal_without_changing_a_peer`, `u14/test_sequence_library_index_membership_is_local_to_each_library_instance`, `u14/test_sequence_library_inherits_the_selected_request_and_response_sequence_type`, `u14/test_sequence_library_item_mode_delivers_requests_without_starting_members`, `u14/test_sequence_library_protected_counter_excludes_gated_children_and_preserves_a_peer`, `u14/test_sequence_library_protected_counter_excludes_timed_children_and_preserves_a_peer`, `u14/test_sequence_library_randc_field_preserves_cycles_for_subset`, `u14/test_sequence_library_randc_mode_delivers_each_member_per_cycle`, `u14/test_sequence_library_remove_instance_type_preserves_other_library`, `u14/test_sequence_library_typewide_queue_registration_deduplicates_future_membership`, `u14/test_sequence_library_typewide_registration_affects_only_future_instances`, `u14/test_sequence_library_user_mode_executes_selected_members`, `u15/test_default_sequence_equal_precedence_keeps_instance_first_after_filter`, `u15/test_default_sequence_equal_precedence_keeps_wrapper_first_after_filter`, `u15/test_default_sequence_factory_override_uses_required_creation_context`, `u15/test_default_sequence_filters_higher_precedence_integer_resource`, `u15/test_default_sequence_filters_unrelated_null_object_resource`, `u15/test_default_sequence_higher_precedence_instance_beats_wrapper`, `u15/test_default_sequence_higher_precedence_null_disables_lower_wrapper`, `u15/test_default_sequence_higher_precedence_null_wrapper_disables_instance`, `u15/test_default_sequence_higher_precedence_wrapper_beats_instance`, `u15/test_default_sequence_ignores_resources_with_a_different_name`, `u15/test_default_sequence_instance_keeps_context_and_disables_randomization`, `u15/test_default_sequence_is_killed_when_its_phase_ends`, `u15/test_default_sequence_resources_select_independent_phase_instances`, `u15/test_default_sequence_wrapper_creates_randomizes_and_sets_context`, `u18/test_mam_policy_default_repeated_0_90`, `u18/test_mam_policy_default_repeated_1_90`, `u18/test_mam_policy_default_replaced_0_90`, `u18/test_mam_policy_default_replaced_1_90`, `u18/test_mam_policy_explicit_overrides_default_0_90`, `u18/test_mam_policy_explicit_overrides_default_1_90`, `u18/test_mam_reconfigure_expand_request_115`, `u18/test_mam_reconfigure_expand_reserve_115`, `u18/test_mam_reconfigure_shrink_request_115`, `u18/test_mam_reconfigure_shrink_reserve_115`, `uF/test_library_default_rand_0_92`, `uF/test_library_default_rand_1_92`, `uF/test_library_legacy_item_0_92`, `uF/test_library_legacy_item_1_92`, `uF/test_library_legacy_randc_0_92`, `uF/test_library_legacy_randc_1_92`, `uF/test_library_legacy_user_0_92`, `uF/test_library_legacy_user_1_92`

### xezim

Newly match (15): `u05/test_transaction_parent_profile_0_0_100`, `u05/test_transaction_parent_profile_0_1_100`, `u05/test_transaction_parent_profile_1_0_100`, `u05/test_transaction_parent_profile_1_1_100`, `u05/test_transaction_parent_profile_2_0_100`, `u05/test_transaction_parent_profile_2_1_100`, `u05/test_transaction_parent_profile_3_0_100`, `u05/test_transaction_parent_profile_3_1_100`, `u13/test_agent_activity_uses_independent_enum_configuration`, `u18/test_map_memory_lookup_byte_units_cover_interior_and_last_locations_and_exclude_gaps`, `u18/test_map_memory_lookup_word_units_cover_interior_and_last_locations_and_exclude_gaps`, `u18/test_map_unmapped_memory_uses_custom_frontdoor_and_ignores_its_nominal_physical_offset`, `u18/test_mem_set_offset_relocates_addresses_and_locked_lookup_range`, `uC/test_fourstate_config_db_values_117`, `uC/test_resource_read_only_failure_does_not_notify_a_pending_modification_waiter`


## By kirimasim bring-up stage

Every test has the [bring-up stage](https://github.com/kurochan001/kirimasim-uvm-tests/blob/8af47fc776af383b0223c50a863c46a0d72d7f95/docs/kirimasim-stages.md) of the parts of UVM it uses, from 0 (uvm_pkg only) to 6 (register layer). Cells show matching tests / recorded results.

![Matching tests by kirimasim bring-up stage](charts/stages.svg?v=20261225T231141)

## By clause and annex

Each test directory holds the tests of one clause or annex of IEEE 1800.2-2020: u05 for clause 5, uB for annex B. Cells show matching tests / recorded results.

![Matching tests by clause and annex](charts/chapters.svg?v=20261225T231141)

## Most frequent reasons

The reasons that two or more tests share in each simulator's latest result, most frequent first. Failures classified as implementation or interpretation differences are covered in the cause record and omitted here. `latest/<simulator>.json` has the status of every test, and the job log of the workflow run has every reason.

### kirimasim

| Differ: reason | Tests |
| --- | ---: |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### iverilog-uvm

| Differ: reason | Tests |
| --- | ---: |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 0 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 0 same_time 1 desired 1 n` | 4 |
| `compilation failed: tests/uB/helpers94_event/event_fixture94.svh:40: error: Class packet94 has no property active.` | 2 |
| `output differs (exit 1): line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 n` | 2 |
| `output differs: line 6 is 'UT: round 1 released survivor 0 victims 1 waiters 0 peer 1', expected 'UT: round 1 released survivor 1 victims 1 waiters 0 peer 1'` | 2 |
| `the design was accepted, but it is illegal` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### xezim

| Differ: reason | Tests |
| --- | ---: |
| `exit code 1, expected 0` | 8 |
| `the design was accepted, but it is illegal` | 5 |
| `output differs: line 1 is 'UT: paths79 cartesian 0', expected 'UT: paths79 cartesian 1'` | 2 |
| `output differs: line 2 is 'UT: responses alpha beta  reusable 1 empty 0', expected 'UT: responses alpha beta beta reusable 1 empty 1'` | 2 |
| `output differs: line 4 is 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...', expected 'UT: round 1 already child 1 same_time 1 desired 1 nba_pen...` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### lyra (UVM 2020.3.1)

| Unsupported: reason | Tests |
| --- | ---: |
| `the '%u' conversion is not yet supported` | 4 |
| `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` | 2 |

| Differ: reason | Tests |
| --- | ---: |
| `compilation failed: tests/u16/helpers93_table/table_fixture93.svh:31:23: error: cannot mix strings and integers in a concatenation (use a cast if this is desire` | 2 |
| `undeclared UVM_ERROR: UVM_ERROR [RegModel] Unable to randomize policy` | 2 |

### Ghost

| Differ: reason | Tests |
| --- | ---: |
| `output differs` | 2 |

## Each simulator over time

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261225T231141)

![iverilog-uvm: results by status](charts/status-iverilog-uvm.svg?v=20261225T231141)

![xezim: results by status](charts/status-xezim.svg?v=20261225T231141)

![Verilator: results by status](charts/status-verilator.svg?v=20261225T231141)

![lyra (UVM 2020.3.1): results by status](charts/status-lyra.svg?v=20261225T231141)

![Ghost: results by status](charts/status-ghost.svg?v=20261225T231141)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The build is shown when it changed.

| Run (UTC) | Suite | Tests | kirimasim | iverilog-uvm | xezim | Verilator | lyra (UVM 2020.3.1) | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-25 23:11](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51851694606) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2373 (+57 −0) `519e542a7` | 2251 `d9cfef742` | 2273 (+15 −0) `a8354f67b` | — | — | — |
| [2026-12-24 23:01](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51670913846) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | — | 2251 | 2258 (+3 −0) `b51bd3be7` | — | — | — |
| [2026-12-23 22:40](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51443725506) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 `1a0fe8abd` | 2251 `91979dc3d` | 2255 (+4 −5) `7509558ca` | — | — | — |
| [2026-12-22 22:40](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/51177184369) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 `ab81fb458` | 2251 | 2256 (+23 −4) `81bced4c2` | — | — | — |
| [2026-12-22 00:47](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50923120389) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 `f830f1f46` | 2251 `5ac6c0717` | 2237 (+0 −8) `b82321cd0` | — | — | — |
| [2026-12-20 22:06](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50674933615) | [`8af47fc`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8af47fc776af383b0223c50a863c46a0d72d7f95) | 2829 | 2316 (+323 −0) `1e2a3d396` | 2251 | 2245 `5b13f0493` | — | — | — |
| [2026-12-20 11:44](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50535444208) | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 2829 | — | — | — | 2351 (+2 −1) | — | — |
| [2026-12-19 21:05](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50532782627) | [`c033dfd`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c033dfd97fdb4ce859d51c1c594e62e55d55aff4) | 2829 | 1993 (+2 −288) `18b858aad` | 2251 `069a43a4d` | 2245 `50678682c` | — | — | — |
| [2026-12-18 21:51](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50385446918) | [`faceee3`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/faceee3fbad9c7c352eefb7f5be4ff872934c396) | 2829 | 2279 `8fa0b9215` | 2251 `62db56b87` | 2245 (+0 −2) `58d6311f3` | — | — | — |
| [2026-12-17 22:13](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50154166168) | [`5ff2fa4`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/5ff2fa4d36bf9cef3b0718cf43512df27826a1f5) | 2829 | 2279 (+2 −0) `59af0d0bf` | 2251 (+2 −0) | 2247 (+3 −0) `6e22fbac6` | — | — | — |
| [2026-12-17 01:21](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49929483020) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 2826 | 2277 `00e538d1f` | 2249 `b69e63981` | 2244 `22973b49e` | — | — | — |
| 2026-12-16 12:59 (local) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 2826 | — | — | — | — | — | 2432 (+93 −0) `private build 9907f8ca59de` |
| [2026-12-16 10:24](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49746903541) | [`0ba1ef8`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0ba1ef88ade3cbd3aecf7318426d4561e7272fac) | 2826 | 2277 `dd31846ae` | 2249 `284dde06c` | 2244 `779fd160c` | — | — | — |
| [2026-12-15 14:12](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49546171914) | [`c273b47`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c273b47a343df4da73cabe7c559d1aafb9a21bd1) | 2826 | 2277 (+3 −1) `0ded42c6a` | 2249 (+0 −1) `3573b1306` | 2244 (+21 −0) `8621a14fa` | — | — | — |
| [2026-12-14 12:04](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49132818743) | [`e68e039`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e68e039a4a84191bf6de0e63322f33d52fcf165b) | 2826 | — | — | — | 2350 `5.054` | — | — |
| [2026-12-14 09:00](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49229760166) | [`c273b47`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c273b47a343df4da73cabe7c559d1aafb9a21bd1) | 2826 | 2275 (+1 −0) `b88a32a61` | 2250 (+1 −0) | 2223 (+7 −2) `207f8d1f2` | — | — | — |
| [2026-12-14 01:18](https://github.com/kurochan001/kirimasim-uvm-tests/blob/fd7a0a5c78757fb9d444eba69faea14afe59e52c/docs/ghost-dual-handoff.md#december-14-full-sweep-with-uvm-202032) (local) | [`e68e039`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e68e039a4a84191bf6de0e63322f33d52fcf165b) | 2826 | — | — | — | — | — | 2339 (+7 −1) |
| [2026-12-13 08:02](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49077712605) | [`f36e809`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/f36e8093c2a0fea6399a54461ec7a6af761e9873) | 2826 | 2270 `2772e55f5` | 2246 | 2218 (+7 −0) `22a8ad2f6` | — | — | — |
| [2026-12-12 10:01](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48952383796) | [`ab13e12`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/ab13e1224b6e260735ca5f5c8461793b85ede85a) | 2826 | 2270 `331705983` | 2246 | 2211 `d79a26a4f` | — | — | — |
| [2026-12-12 00:28](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48892443600) | [`9472f45`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/9472f450c4bddac14cb8bcf24f2e627c90469178) | 2826 | 2270 `8d6274134` | 2246 | — | — | — | — |
| [2026-12-11 22:48](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48876882951) | [`88dbbd2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/88dbbd27f8ba21f3f9803faaa2cb9f3254fec9fb) | 2826 | 2270 `c52e6bc4a` | 2246 | — | — | — | — |
| [2026-12-11 14:20](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253) | [`0a3578d`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/0a3578d9f34c565be4bfa74f276867cb07f9c2c9) | 2826 | 2270 `da750929b` | 2246 `a5c63134f` | — | — | — | — |
| [2026-12-05 13:27](https://github.com/kurochan001/kirimasim-uvm-tests/blob/b4be54af2b7ce94d29171859cce3498d44e3e8ea/docs/history.md#2026-12-05-lyra-over-every-input) (local) | [`2c0bff2`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/2c0bff25f02b046063ad7de3e5e4014c26d1c67d) | 2826 | — | — | — | — | 2359 `3bdf49ae8` | — |
| [2026-12-04 07:57](https://github.com/kurochan001/kirimasim-uvm-tests/blob/b4be54af2b7ce94d29171859cce3498d44e3e8ea/docs/ghost-dual-handoff.md#december-4-full-library-mode-sweep) (local) | [`8c78e3b`](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8c78e3b297b28f6fa6cf384655fb02f288077059) | 2826 | — | — | — | — | — | 2333 `private build bab5ba40edd9` |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status, by stage and by clause, its most frequent reasons, and the tests whose result changed.
- `latest/<simulator>.json`: the status of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above; `charts/summary.svg` is also shown in the README of `main`.
