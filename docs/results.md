# Current results and measurement methodology

[日本語](results.ja.md) · [README](../README.md) · [Known differences](known-differences.md)

## Current snapshot

### Nightly on December 29, 2026

[This run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595) used suite `d70d4cfe` with Accellera UVM 2020.3.2. Each runner executed 2,768 of the 2,829 tests and marked the 61 that require DPI as `unsupported`. kirimasim used its default seed. For iverilog-uvm and Xezim, a match required both seeds 1 and 73. [Recorded results](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/README.md) · [Latest results](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#readme)

| Simulator | Matches | Failures | UVM implementation | Spec interpretation | Other |
| --- | ---: | ---: | ---: | ---: | ---: |
| kirimasim 0.7.5 `4e16e400` | 2,376 | 392 | 325 | 67 | 0 |
| iverilog-uvm `998f5bd2` | 2,254 | 514 | 318 | 63 | 133 |
| Xezim 0.11.8 `8138069b` | 2,291 | 477 | 310 | 59 | 108 |

The last three columns break down failures using the [cause record](known-differences.md#causes-of-the-known-differences). The kirimasim total includes 2,277 runtime matches and 99 expected compiler rejections. See the [counts by bring-up stage](kirimasim-stages.md#current-kirimasim-records-by-stage) for each UVM feature group.

### Full Verilator Regression on December 27, 2026

[Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) measured the 2,821 two-state tests at `8af47fc7` with Verilator 5.054, UVM 2020.3.2 and runtime seeds 1 and 73. The [individual verdicts](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/latest/verilator.json) include 2,256 runtime matches, 95 expected compiler rejections, 470 `known` differences and zero failures.

**All 2,347 tagged tests and four of the 474 spec-only two-state tests matched.** The four were [GREEDY allocation](../tests/u18/test_mam_greedy_fresh_low_history_89.sv), direct unpacking with [8-bit](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv) and [64-bit](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv) elements, and [two processes waiting for one resource](known-differences.md#two-processes-waiting-for-one-resource). The seed, an out-of-range write or process order can mask a difference. These matches alone do not change the tags.

[Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52051291157) on the same date used `d70d4cfe` with [nine additional report declarations](testing.md#time-unit-and-report-declarations). The shared file changed, so the tagged Verilator selection was limited to the fixed canary. The full Regression above predates that change.

### Comparison with Kirima UVM

The [December 27 local comparison](history.md#2026-12-27-the-suite-with-the-two-modes-of-kirima-uvm) ran all 2,829 tests with each library on kirimasim 0.7.4 for macOS arm64. Each run used the default seed, DPI disabled and a 900-second limit per test.

| Library | Matches | Of which expected rejections | Failures | Unsupported |
| --- | ---: | ---: | ---: | ---: |
| Accellera UVM 2020.3.2 | 2,373 | 99 | 394 | 62 |
| Kirima UVM v2020.3.2-1 compatible mode | 2,373 | 99 | 394 | 62 |
| Kirima UVM v2020.3.2-1 fix mode | 2,702 | 100 | 65 | 62 |

Every verdict and recorded reason in compatible mode agreed with the official release. In fix mode, 329 failures became matches and no matches became failures. The table shows measurements before the report declarations changed. [Subsequent retests](history.md#2026-12-27-declarations-for-the-two-allocation-policy-tests) covered selected cases only.

#### Paired Nightly results on December 30, 2026

The [comparison from this run](https://github.com/kurochan001/kirimasim-uvm-tests/blob/2078d7a05144aa2e98ac4f6f0ad0d25e1e10fbc4/README.md#kirima-uvm-fix-vs-accellera-uvm) covers 2,829 tests in each pair. The same 61 tests required DPI and were unsupported throughout.

| Simulator | Accellera matches | Kirima fix matches | Only Kirima fix | Only Accellera |
| --- | ---: | ---: | ---: | ---: |
| kirimasim `9f103dfb` | 2,376 | 2,712 | 336 | 0 |
| iverilog-uvm `d199cc16` | 2,254 | 0 | 0 | 2,254 |
| Xezim `51ef8736` | 2,291 | 2,580 | 299 | 10 |

Of the ten Xezim tests that matched only with Accellera, eight exercise the register TLM adapter, one checks prediction after register relocation and one checks `randc` in the sequence library. The [job log](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938/job/163226132356) shows the observed and expected values. See [kirima-uvm #3](https://github.com/kurochan001/kirima-uvm/issues/3) for reproduction steps and investigation of the ten differences.

#### Shared compilation error on iverilog-uvm

In the [December 30 Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938), [iverilog-uvm `d199cc16`](https://github.com/dsellerbrock/iverilog-uvm/commit/d199cc160b88755c3e49dcd7c99f38ce29fe9cbd) with Kirima UVM v2020.3.2-1 in fix mode reported `uvm_vreg.svh:647: syntax error` first for all 2,768 attempted tests on [seed 1](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938/job/163230041270) and [seed 73](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52738679938/job/163230041355). The 61 DPI tests were unsupported. The shared package stopped compilation before the tests could exercise their individual behavior.

In a separate local probe, `3573b130` rejected the assignment `(this.r).owner = 1;` and accepted `this.r.owner = 1;`. Removing the parentheses from the assignment target `(REGION).XvregX` in an isolated copy of `fix_vreg_region.svh` exposed another error at `uvm_reg_adapter.svh:273`. After also changing `(GP).` to `GP.` in `fix_tlm_bus2reg_bytes.svh`, the [package import test](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv) matched. The published counts exclude this one-test experiment. See [kirima-uvm #2](https://github.com/kurochan001/kirima-uvm/issues/2) for minimal reproducer and investigation.

### Scope and earlier measurements

Runtime matches, compiler rejections and unmeasured inputs describe different execution conditions; [Read a result](reading-guide.md#read-a-result) explains how to read the counts together.

The 2026-11-21 migration moved the fixed release from 5.052 to 5.054 and
remeasured every two-state input on 5.054 locally at seeds 1/73. The 2312 tests
whose tags moved to `verilator@5.054` are the ones that matched in that
measurement, and the 459 known differences are the ones that did not, with
their causes re-assigned in the cause record. The three DPI-condition subsets
were remeasured on 5.054 too, and their states match the 5.052 records. The hosted Regression ([run 44905474705](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44905474705)) ran all 2312 tagged checks with Verilator 5.054 on 2ae19a1b and succeeded in all 24 jobs, as recorded in the history and here.
On November 23, four revised simulation cases matched both seeds and three revised illegal designs were rejected. The 0.1.3 kirimasim run covered the 2778 inputs present that day. On November 24, Verilator matched the fourteen new two-state simulations at both seeds and rejected the external protected-method call. [Regression details](history.md#2026-11-24-state-changes-and-outstanding-requests)

The suite has 2829 fixtures in 22 directories, with 2729 simulation and 100
elaboration. Milestone totals are M1 1210 (1129/81), M2 649 (641/8) and M3 970
(959/11), with runtime/elaboration counts in parentheses. All use `spec_check: ai`;
none records human review. Of 2768 no-DPI fixtures, 100 are illegal elaboration
checks. The thirty-eight HDL-DPI and twenty-three command-line/regex-DPI runtime fixtures
remain separate.

Counts do not establish a reviewed coverage percentage.

Backend rows revisit inputs already included in the ordinary row under different conditions; [the execution setup](testing.md#the-uvm-library) explains why their results are counted separately.

A runtime match at seeds 1/73 still counts as one fixture, while a seed requested in configuration may be skipped after a first mismatch; [the seed-count explanation](faq.md#q201-did-all-2778-tests-run-at-two-seeds) explains how to read the execution scope column.

The table below records the library and conditions for each measurement. The [pinned release changed from 2020.3.1 to 2020.3.2](history.md#2026-12-13-the-pinned-uvm-moves-to-202032) on December 13, 2026.

| Simulator and library | Observation | Execution scope |
| --- | --- | --- |
| Verilator 5.054, UVM 2020.3.2, [December 14 full Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/49132818743) | 2,350 `pass` (2,255 runtime matches and 95 expected compiler rejections), 468 `known`, 0 `fail` | 2,818 two-state inputs at `e68e039a`, seeds 1 and 73, before the [resource pool test change](known-differences.md#virtual-methods-of-the-resource-pool) |
| Verilator 5.054, UVM 2020.3.2, before the switch | 2349 `pass`: 2254 runtime + 95 compile rejection; 466 `known`; 3 `fail`. Two of the failures are recorded as differences of 2020.3.2 from the standard, and the third, whose helper lacked the three pure methods that 2020.3.2 adds, matches at seeds 1/73 in a local run | WSL2 run of December 12–13 on the inputs of `67fe0f57`, before the switch, with seeds 1/73. |
| Verilator 5.054, UVM 2020.3.1 (pinned until December 13) | 2345 `pass`: 2250 runtime (two of them untagged) + 95 compile rejection; 473 `known` | Runtime matches use seeds 1/73; expected compiler rejections execute no runtime seed |
| Verilator 5.054, UVM 2020.3.1 and 2020.3.2, original VPI HDL backend | 37 `pass`; 1 `fail` | Separate overlapping 38-case condition; matches at seeds 1/73, difference at seed 1 |
| Verilator 5.054, UVM 2020.3.1 and 2020.3.2, original command-line VPI bridge and its regex DPI | 20 `pass`; 3 `known` | Separate overlapping 23-case condition; matches at seeds 1/73, differences at seed 1 |
| Verilator 5.054, UVM 2020.3.1 and 2020.3.2, listed ordinary fixtures with regex and command-line DPI | 29 `pass` | Separate overlapping 29-case condition from `coverage/regex_dpi_variants.txt`; matches at seeds 1/73. Three inputs were added on December 19 and measured on 2020.3.2 only |
| kirimasim 0.4.0 (commit 4133d0dffc11), UVM 2020.3.1 | 99 expected compiler rejections, 2649 unsupported, 76 failures | December 2 frozen suite plus seven targeted measurements, including the revised FIFO fixture |
| kirimasim development build `5fc42115`, UVM 2020.3.1 | 2171 runtime matches, 99 expected compiler rejections, 386 failures, 170 unsupported | December 6 source run on all 2826 inputs at `27f6eee4`, default seed, DPI disabled and 900 seconds per input |
| kirimasim 0.5.0 release (commit `f4013f2c`), UVM 2020.3.1 | 2171 runtime matches, 99 expected compiler rejections, 386 failures, 170 unsupported | December 5 source run on all 2826 inputs at `2c0bff25`, default seed, DPI disabled and 900 seconds per input |
| kirimasim 0.4.1 development build `56bf484f`, UVM 2020.3.1 | 2158 runtime matches, 99 expected compiler rejections, 384 failures, 185 unsupported | December 4 source run on all 2826 inputs at `37c5306e`, default seed, DPI disabled and 900 seconds per input |
| kirimasim 0.4.1 development build `10d5be86`, UVM 2020.3.1 | 2157 runtime matches, 99 expected compiler rejections, 384 failures, 186 unsupported | December 4 source run on all 2826 inputs at `c1cfb798`, default seed, DPI disabled and 900 seconds per input |
| kirimasim development build `f4010fe9`, UVM 2020.3.1 | 2156 runtime matches, 99 expected compiler rejections, 385 failures, 186 unsupported | December 4 source run on all 2826 inputs at `cf7a6fbb`, default seed, DPI disabled and 900 seconds per input |
| iverilog-uvm `ab8fcba0`, UVM 2020.3.1 | 2244 runtime matches; 2 expected compiler rejections; 519 failures; 61 unsupported | December 5 run of the 2826 inputs at `2c0bff25` on seeds 1 and 73; a test counts as a match only when both seeds match. DPI disabled; 900 seconds per input |
| Icarus Verilog master `df626f7b`, UVM 2020.3.1 | 2826 unsupported | December 5 run of the same 2826 inputs, once with the default seed. The UVM 2020.3.1 package stops at an unsupported construct |
| Icarus Verilog 13.0 (`v13_0`), UVM 2020.3.1 | 2765 failures; 61 unsupported | December 5 run of the same 2826 inputs, once with the default seed. The UVM 2020.3.1 package stops at a syntax error |
| Lyra `3bdf49ae`, UVM 2020.3.1 | 2260 runtime matches; 99 expected compiler rejections; 400 failures; 67 unsupported | December 5 run of the same 2826 inputs, once with the default seed, with a build made by `bazel build -c opt //:lyra`. DPI disabled; 3600 seconds per input |

The pinned library is Accellera UVM 2020.3.2, which Accellera publishes only as an
archive, with 339 files checked against [the lock](../third_party/uvm.lock). Until
December 13, 2026, it was UVM 2020.3.1, commit `78c06547a2a0`, with 326 files.

### Comparison on 2,822 shared inputs

The December 4–6, 2026 comparison used UVM 2020.3.1, the release pinned at the time. Input fingerprints matched across runs for 2,822 of the 2,826 tests. The comparison excludes two new tests and two with revised diagnostic expectations. See [Nightly results](../README.md#nightly-results) for the latest full-suite comparison.

| Simulator | Runtime matches | Expected rejections | Known differences | Failures | Unsupported | Unmeasured |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Verilator 5.054 | 2,249 | 93 | 472 | — | — | 8 |
| kirimasim `5fc42115` | 2,170 | 97 | — | 385 | 170 | — |
| iverilog-uvm `ab8fcba0` | 2,243 | 2 | — | 516 | 61 | — |
| Lyra `3bdf49ae` | 2,259 | 97 | — | 399 | 67 | — |

A match for iverilog-uvm required a match at both seeds 1 and 73. Lyra ran once with its default seed. kirimasim ran with DPI disabled.

The December 6 kirimasim development build [`5fc42115`](kirimasim-stages.md#kirimasim-5fc42115-full-source-run) and the December 5 [0.5.0 release](kirimasim-stages.md#kirimasim-050-release-full-run) (`f4013f2c`) had identical counts on the shared inputs. Their suite revisions `27f6eee4` and `2c0bff25` had the same test inputs as `37c5306e`, which the `56bf484f` run used.

The `56bf484f` source run also covers the 48-bit predictor, the RTL field-write fixture, and the two revised macro diagnostic fixtures. The only change in the full-run counts from `10d5be86` is one `randc` fixture that moved from unsupported to a match. The other 2,825 inputs kept their verdicts and saved observation lines. Before that, the only change from `f4010fe9` to `10d5be86` was the newly declared root-extension fatal. Targeted reruns on `f4010fe9` established the verdicts for the revised expectations. Those verdicts and all available observation lines match `10d5be86` across the suite. The 31-test short set used four tier and seed settings separately. [56bf484f full source run](kirimasim-stages.md#kirimasim-56bf484f-full-source-run) · [Short-set evidence](kirimasim-stages.md#december-4-development-short-sets)

### Icarus Verilog and Lyra comparison

On December 5, the three Icarus Verilog builds and Lyra ran all 2,826 inputs of suite `2c0bff25`. The test inputs are those of `37c5306e`, which the `56bf484f` run used. The conditions were UVM 2020.3.1, the release pinned then, `UVM_NO_DPI` and the time scale `1ns/1ps`, and for Icarus Verilog also the language generation `-g2012`. Every build was made from source on Ubuntu 24.04 (x86-64), and no implementation source of Icarus Verilog was read. [Issue #1](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1) · [Icarus Verilog runner](testing.md#icarus-verilog) · [Lyra runner](testing.md#lyra)

| Build | Origin | Reported version | Result over all 2,826 inputs |
| --- | --- | --- | --- |
| iverilog-uvm | dsellerbrock/iverilog-uvm `ab8fcba08ac9`; `./configure --enable-libveriuser`; Z3 4.8.12 | `Icarus Verilog version 13.0 (devel) (ab8fcba08)` | On both seeds: 2,244 runtime matches, 2 expected compiler rejections, 519 failures, 61 unsupported |
| Icarus Verilog master | steveicarus/iverilog `df626f7be8b8`; `./configure` without arguments | `Icarus Verilog version 14.0 (devel) (s20260301-1375-gdf626f7be)` | 2,826 unsupported |
| Icarus Verilog 13.0 | steveicarus/iverilog tag `v13_0` (`dfeee909ed9f`); `./configure` without arguments | `Icarus Verilog version 13.0 (stable) (v13_0)` | 2,765 failures, 61 unsupported |
| Lyra | hankhsu1996/lyra `3bdf49ae8016`; `bazel build -c opt //:lyra` | None; the executable's SHA-256 begins `118168e2a235` | Once with the default seed: 2,260 runtime matches, 99 expected compiler rejections, 400 failures, 67 unsupported |

Each `./configure` also got a `--prefix` for the install directory. For 13.0, `autoconf.sh` regenerates the tracked `configure`, and a build of that tree reports `v13_0-dirty`. The measured build restored the tracked `configure` after running it and before `make`, and reports `v13_0`.

**iverilog-uvm.** Seed 1 gave 2,247 `pass` and seed 73 gave 2,246, each with 61 unsupported. The verdict changed with the seed for one test, which matches on seed 1 and prints a different observed line on seed 73. Three other tests fail on both seeds and differ only in which line differs. The 61 unsupported tests have `:uvm_dpi: yes`; the runner passes no DPI back end and does not run them. No test timed out. In this build too, the fork's `+ntb_random_seed` changed the values of `$urandom` and `randomize()` between seeds 1 and 73 and repeated them for the same seed. The stage 0 compilation read 165 files of the pinned UVM, the test and the time-scale file, and none of the UVM that the fork bundles. [The test whose verdict changes with the seed](../tests/u18/test_mam_thrifty_reuses_released_space_after_reconfiguration.sv) · Seed 1 record (local, `out/issue1/iverilog-uvm-full-seed-1.json`) · Seed 73 record (local, `out/issue1/iverilog-uvm-full-seed-73.json`)

| Stage | Tests | Runtime matches | Expected rejections | Failures | Unsupported |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 (uvm_pkg only) | 1 | 1 | 0 | 0 | 0 |
| 1 (minimal run_test) | 1,036 | 829 | 0 | 189 | 18 |
| 2 (factory) | 102 | 88 | 0 | 13 | 1 |
| 3 (config_db) | 114 | 61 | 0 | 50 | 3 |
| 4 (sequence) | 340 | 272 | 2 | 65 | 1 |
| 5 (TLM) | 252 | 225 | 0 | 27 | 0 |
| 6 (register layer) | 981 | 768 | 0 | 175 | 38 |

The 518 failures of seed 1 are 324 differences in observed lines, 98 tests that expect a compile rejection, 90 failed compilations, 4 abnormal ends and 2 undeclared `UVM_ERROR` or `UVM_FATAL` reports. Their causes were not investigated. This measurement does not tell whether a difference comes from the standard, the pinned UVM or the simulator.

Of the 100 tests that expect a compile rejection, the runner counts 2 as matches. The saved diagnostics sort the other 98 as follows. No expectation was changed.

| Tests | Result of the compilation |
| ---: | --- |
| 2 | Rejected with an error at the place `:expected_stderr_regex:` names (a match) |
| 80 | An error in the test file with the words the regular expression asks for, but the diagnostic has the form `file:line:` without a column. It matches once the column is dropped from the `file:line:column:` of the regular expression |
| 14 | An error in the test file that does not match even without the column: the wording or the quoting of the diagnostic is not what the regular expression asks for |
| 1 | Rejected, but no error line names the test file |
| 3 | The design was accepted |

The 4 abnormal ends are the same on both seeds. In three u14 tests `vvp` keeps allocating memory. Without a limit it passed 70 GB and the kernel ended it, so the full runs limited the address space of each process to 8 GB, and these three tests ended abnormally at the limit. Against the records taken without a limit before they were stopped, 900 tests on seed 1 and 750 on seed 73, the only difference in verdict or reason was how these three ended. One u18 test ends with signal 11, also with the limit raised to 64 GB. [One of the three tests that keep allocating](../tests/u14/test_sequence_finish_item_null_input_reports_error_before_mid_do.sv) · [The test that ends with signal 11](../tests/u18/test_coverage_sample_values_recurses_only_through_the_selected_subtree.sv)

**Results by kind of test.** The verdicts over both seeds, split into the tagged tests (those recorded as reproducing their expectation with Verilator 5.054 and the pinned UVM) and the spec-only tests. The match column is a runtime match on both seeds for a runtime test and the expected rejection for a compile rejection.

| Kind of test | Tests | Match | Failures | Unsupported |
| --- | ---: | ---: | ---: | ---: |
| Tagged runtime tests | 2,250 | 2,213 | 37 | 0 |
| Tagged compile rejections | 95 | 2 | 93 | 0 |
| Spec-only runtime tests | 476 | 31 | 384 | 61 |
| Spec-only compile rejections | 5 | 0 | 5 | 0 |

For the 384 spec-only runtime tests that fail, the [cause records](known-differences.md#causes-of-the-known-differences) name the library for 321, the interpretation for 59 and the simulator for 4. The 31 that match are 7 of the 8 four-state tests, 13 tests whose cause is the simulator, 7 whose cause is the library and 4 whose cause is the interpretation. The 11 tests whose cause is the library or the interpretation match because iverilog-uvm goes on past the place the cause record names. In 10 of them the pinned UVM calls a method or writes a member through a null handle. Verilator 5.054 ends the run there with `Null pointer dereferenced`. iverilog-uvm prints nothing about the null handle and runs to the end. In the remaining one the test passes an argument to `new` for a pinned class that declares no constructor. Verilator 5.054 rejects the build, and iverilog-uvm accepts it with a warning that the argument is ignored. Small programs without UVM showed the same behavior of the two simulators; on iverilog-uvm a call through a null handle returned the default value of its type. No cause record was changed. The 3 accepted designs in the table of compile rejections are 2 tagged tests and 1 spec-only test whose cause is the library.

The 37 tagged runtime tests that do not match are 23 differences in observed lines, 13 failed compilations and 1 abnormal end, with the same recorded reason on both seeds. The abnormal end is the u18 test above. The recorded diagnostics of the 13 failed compilations are a `syntax error` in the test file for 7, an error about the type of an assignment in the test file for 5 (`the type of the variable … doesn't match the context type` for 4 and `class value is not assignment-compatible with the context type` for 1) and `Enumeration name UVM_CVR_ALL has a negative value` in a file of the pinned UVM for 1. Of the 23 differences in observed lines, 12 are in `tests/u10`.

The 13 failed compilations, with the place of the recorded diagnostic:

- [`u11/test_pool_constructor_names_and_default_type_keep_local_instances_independent`](../tests/u11/test_pool_constructor_names_and_default_type_keep_local_instances_independent.sv) (line 48)
- [`u12/test_request_response_channel_defaults_preserve_component_constructor_identity`](../tests/u12/test_request_response_channel_defaults_preserve_component_constructor_identity.sv) (line 64)
- [`u12/test_tlm2_interface_default_and_request_only_types_preserve_virtual_blocking_dispatch`](../tests/u12/test_tlm2_interface_default_and_request_only_types_preserve_virtual_blocking_dispatch.sv) (line 72)
- [`u12/test_tlm_interface_base_defaults_and_distinct_type_parameters_dispatch_virtual_transport`](../tests/u12/test_tlm_interface_base_defaults_and_distinct_type_parameters_dispatch_virtual_transport.sv) (line 68)
- [`u15/test_pull_port_custom_transaction_events_gate_address_and_data_completion`](../tests/u15/test_pull_port_custom_transaction_events_gate_address_and_data_completion.sv) (line 62)
- [`u15/test_pull_port_manual_recording_end_event_gates_pipelined_completion`](../tests/u15/test_pull_port_manual_recording_end_event_gates_pipelined_completion.sv) (line 63)
- [`u17/test_register_global_configured_widths_match_public_type_declarations`](../tests/u17/test_register_global_configured_widths_match_public_type_declarations.sv) (at `reg/uvm_reg_model.svh:295` of the pinned UVM)
- [`uB/test_component_abstract_utils_create_the_overriding_concrete_components`](../tests/uB/test_component_abstract_utils_create_the_overriding_concrete_components.sv) (line 124)
- [`uB/test_object_abstract_utils_create_the_overriding_concrete_types_with_fields`](../tests/uB/test_object_abstract_utils_create_the_overriding_concrete_types_with_fields.sv) (line 126)
- [`uB/test_object_param_utils_register_each_specialization_with_its_own_proxy`](../tests/uB/test_object_param_utils_register_each_specialization_with_its_own_proxy.sv) (line 94)
- [`uC/test_resource_db_default_and_explicit_rsrc_aliases_represent_the_required_container_types`](../tests/uC/test_resource_db_default_and_explicit_rsrc_aliases_represent_the_required_container_types.sv) (line 39)
- [`uC/test_resource_db_named_default_and_anonymous_entries_retain_typed_values_and_lookup_identity`](../tests/uC/test_resource_db_named_default_and_anonymous_entries_retain_typed_values_and_lookup_identity.sv) (line 55)
- [`uC/test_rtl_parameterized_agents_get_their_own_virtual_interface_136`](../tests/uC/test_rtl_parameterized_agents_get_their_own_virtual_interface_136.sv) (line 127)

The 23 differences in observed lines:

- [`u01/test_random_stability_enum_0_97`](../tests/u01/test_random_stability_enum_0_97.sv)
- [`u10/test_event_cancel_reuse_off_111`](../tests/u10/test_event_cancel_reuse_off_111.sv)
- [`u10/test_event_cancel_reuse_on_111`](../tests/u10/test_event_cancel_reuse_on_111.sv)
- [`u10/test_event_on_off_waits_follow_reset_and_a_second_trigger`](../tests/u10/test_event_on_off_waits_follow_reset_and_a_second_trigger.sv)
- [`u10/test_event_persistent_trigger_data_is_immediate_only_in_the_triggering_time_slice`](../tests/u10/test_event_persistent_trigger_data_is_immediate_only_in_the_triggering_time_slice.sv)
- [`u10/test_event_raw_persistent_wait_is_immediate_in_slice_but_waits_in_a_later_slice`](../tests/u10/test_event_raw_persistent_wait_is_immediate_in_slice_but_waits_in_a_later_slice.sv)
- [`u10/test_event_wait_off_delta_omitted_110`](../tests/u10/test_event_wait_off_delta_omitted_110.sv)
- [`u10/test_event_wait_off_delta_one_110`](../tests/u10/test_event_wait_off_delta_one_110.sv)
- [`u10/test_event_wait_off_delta_zero_110`](../tests/u10/test_event_wait_off_delta_zero_110.sv)
- [`u10/test_event_wait_on_delta_omitted_110`](../tests/u10/test_event_wait_on_delta_omitted_110.sv)
- [`u10/test_event_wait_on_delta_one_110`](../tests/u10/test_event_wait_on_delta_one_110.sv)
- [`u10/test_event_wait_on_delta_zero_110`](../tests/u10/test_event_wait_on_delta_zero_110.sv)
- [`u10/test_pool_global_event_returned_handle_shares_real_synchronization`](../tests/u10/test_pool_global_event_returned_handle_shares_real_synchronization.sv)
- [`u18/test_mam_description_states_0_90`](../tests/u18/test_mam_description_states_0_90.sv)
- [`u18/test_mam_description_states_1_90`](../tests/u18/test_mam_description_states_1_90.sv)
- [`u18/test_vreg_allocate_exposes_the_selected_array_element_external_address`](../tests/u18/test_vreg_allocate_exposes_the_selected_array_element_external_address.sv)
- [`u18/test_vreg_allocate_relocation_releases_its_previous_region`](../tests/u18/test_vreg_allocate_relocation_releases_its_previous_region.sv)
- [`uB/test_callback_macro_unregistered_add_typewide_82`](../tests/uB/test_callback_macro_unregistered_add_typewide_82.sv)
- [`uB/test_size_version_packer_minimum_capacity_64_83`](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv)
- [`uB/test_size_version_packer_minimum_capacity_8_83`](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv)
- [`uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write`](../tests/uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write.sv)
- [`uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle`](../tests/uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle.sv)
- [`uC/test_typed_resource_scalar_string_queue_values_preserve_copy_semantics_accessor_invariance`](../tests/uC/test_typed_resource_scalar_string_queue_values_preserve_copy_semantics_accessor_invariance.sv)

**Official Icarus Verilog.** For master, all 2,765 tests other than the 61 with `:uvm_dpi: yes` are unsupported with the first diagnostic `sorry: Unpacked structs not supported.`. The runner counts a diagnostic of that form as unsupported. For the stage 0 test and the 100 tests that expect a compile rejection, whose diagnostics were saved with their place, it was at `uvm_object_globals.svh:707` of the pinned UVM. The stage 0 test gave the same result with `-g2017` and `-g2023`. For 13.0, the same 2,765 tests all stopped at a syntax error at `dpi/uvm_svcmd_dpi.svh:81` of the pinned UVM. Both stop in the pinned UVM package before any code of a test is reached, so these results do not measure what the individual tests check. The official build documents no seed option, so it ran once with the default seed. master record (local, `out/issue1/icarus-master-full.json`) · 13.0 record (local, `out/issue1/icarus-v13_0-full.json`)

**Lyra.** The measured executable was built with `bazel build -c opt //:lyra`. Lyra's README builds with `bazel build //:lyra`, which uses Bazel's default compilation mode `fastbuild`. Measured one after the other under the same load, the build of the stage 0 test took 510 seconds with the `fastbuild` executable and 95 seconds with the `-c opt` one. The `-c opt` executable was copied out of Bazel's output directory with its `lyra.runfiles` directory and `lyra.repo_mapping`, and the runner ran the copy. A full run with the `fastbuild` executable was stopped after 912 tests; for all 912, the verdict and the recorded reason are the same as with the `-c opt` executable. The `-c opt` run gave 2,359 `pass`, 400 `fail` and 67 unsupported, and no test timed out. Lyra documents no seed option, so every test ran once with the default seed. Stage 0 record (local, `out/issue1/lyra-opt-stage0.json`) · Record of the 31 representatives (local, `out/issue1/lyra-opt-short.json`) · Full record (local, `out/issue1/lyra-opt-full.json`)

| Stage | Tests | Runtime matches | Expected rejections | Failures | Unsupported |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 (uvm_pkg only) | 1 | 1 | 0 | 0 | 0 |
| 1 (minimal run_test) | 1,036 | 842 | 48 | 122 | 24 |
| 2 (factory) | 102 | 90 | 3 | 8 | 1 |
| 3 (config_db) | 114 | 64 | 31 | 16 | 3 |
| 4 (sequence) | 340 | 274 | 4 | 61 | 1 |
| 5 (TLM) | 252 | 225 | 3 | 24 | 0 |
| 6 (register layer) | 981 | 764 | 10 | 169 | 38 |

The 400 failures are 319 differences in observed lines, 78 failed compilations, 2 undeclared `UVM_ERROR` reports and 1 accepted design. In 26 of the differences in observed lines the program ended with exit code 1; for 7 of them the recorded reason is the runtime error `a member reached through a null object handle` at a line of the pinned UVM. The first error of 71 failed compilations is in a file of the test, and that of 7 in a file of the pinned UVM. Of the 67 unsupported tests, 61 have `:uvm_dpi: yes` and were not run. The other 6 are in `tests/uF`: the first error is `the '%u' conversion is not yet supported` for 4 and `a '$sscanf' output argument other than an integral variable, a string variable or an unpacked array of bytes is not yet supported` for 2. The causes of the failures were not investigated.

Of the 100 tests that expect a compile rejection, 99 matched, the same 99 as for the kirimasim 0.5.0 release. The other one, [`uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction`](../tests/uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction.sv), was accepted, as by kirimasim 0.5.0.

The verdicts by kind of test, split as for iverilog-uvm:

| Kind of test | Tests | Match | Failures | Unsupported |
| --- | ---: | ---: | ---: | ---: |
| Tagged runtime tests | 2,250 | 2,242 | 6 | 2 |
| Tagged compile rejections | 95 | 95 | 0 | 0 |
| Spec-only runtime tests | 476 | 18 | 393 | 65 |
| Spec-only compile rejections | 5 | 4 | 1 | 0 |

For the 393 spec-only runtime tests that fail, the [cause records](known-differences.md#causes-of-the-known-differences) name the library for 326, the interpretation for 61 and the simulator for 6. The 18 that match are 7 of the 8 four-state tests and 11 tests whose cause is the simulator. No cause record and no expectation was changed. The 8 tagged runtime tests that do not match:

- [`u16/test_table_rows_0_93`](../tests/u16/test_table_rows_0_93.sv) and [`u16/test_table_rows_1_93`](../tests/u16/test_table_rows_1_93.sv) fail to compile with `cannot mix strings and integers in a concatenation (use a cast if this is desired) [-Wstring-int-concat]` at line 31 of [`helpers93_table/table_fixture93.svh`](../tests/u16/helpers93_table/table_fixture93.svh).
- [`uF/test_radix_numeric_0_93`](../tests/uF/test_radix_numeric_0_93.sv) and [`uF/test_radix_numeric_1_93`](../tests/uF/test_radix_numeric_1_93.sv) are unsupported with `the '%u' conversion is not yet supported`.
- [`uB/test_size_version_packer_minimum_capacity_64_83`](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv), [`uB/test_size_version_packer_minimum_capacity_8_83`](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv) and [`uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle`](../tests/uC/test_resource_pool_regex_and_scope_methods_dispatch_through_a_base_handle.sv) differ in observed lines. The recorded first difference is the same as for the kirimasim 0.5.0 release and for iverilog-uvm on both seeds.
- [`uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write`](../tests/uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write.sv) differs in observed lines, with the same recorded first difference as iverilog-uvm on both seeds. The kirimasim 0.5.0 release matches it.

On the [2,822 shared inputs](#comparison-on-2822-shared-inputs), official Icarus Verilog master has 2,822 unsupported and 13.0 has 2,761 failures and 61 unsupported. The comparison table omits both builds because they stop in the pinned UVM package.

**Method.** The full runs were taken in parts, 150 tests each for Icarus Verilog and 48 for Lyra, and merged into one record. Before a merge, the runner fingerprint, the build fingerprint and the configuration were checked to be the same in every part, the inputs to be unchanged during the run, and all 2,826 inputs to appear exactly once. The Icarus Verilog full runs used 4 tests at once and 900 seconds per input. The Lyra full run used 16 tests at once, 3,600 seconds per input and a limit of 16 GB on the address space of each process, and took 4 hours 40 minutes. Stage 0 and the 31 representatives of iverilog-uvm and of Lyra were measured with the same runner before the full run, and all 31 matched, for iverilog-uvm on both seeds.

## Interpretation

One test may check several observations, and a required mismatch keeps the whole case from passing even when other rows match; [the judgment rules](faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) explain its recorded status.

To investigate an individual row, [Trace a difference](reading-guide.md#trace-a-difference) connects its result JSON to the source, expected observation and runner condition.

If the identifiers are unfamiliar, [the smoke-test example](reading-guide.md#follow-one-test-through-the-files) shows how a result ID, source filename, UVM class and requirement ID relate to one another.

For a runtime output mismatch, `reason` identifies the first differing selected line, so use [the observation rules](testing.md#what-is-observed) to compare it with the declared expected sequence.

A build failure stops before simulation, while a runtime difference comes from an executed model; [Q14](faq.md#q14-do-two-seeds-prove-determinism-or-four-state-correctness) explains which seed results exist in each case.

95 valid negative expectations match by compiler rejection with the
declared fixture/type/member diagnostic. Five illegal designs remain accepted:
subscriber write, visitor visit, proxy get_immediate_children and adapter accept omissions, and direct construction of the
printed virtual builtin dispatcher. They retain the rejection oracle as known
differences without runtime, even when accepted. The 141 unexpected simulation
builds remain separate. A pass requires the declared expectation.

[The cause record](known-differences.md#causes-of-the-known-differences) assigns causes to these
differences separately from the symptom categories below: 329 library, 67 interpretation,
21 simulator and 57 DPI-condition causes, with no entry unassigned.

The 474 measured two-state spec-only cases retain standard-derived output or compile-diagnostic
expectations; the eight four-state spec-only cases have no Verilator record. Five are illegal compiler acceptances; 469 are simulation cases, two of which Verilator matches only through its own difference from IEEE 1800-2023 and [one of which](known-differences.md#two-processes-waiting-for-one-resource) it matches through its process order.
The simulation cases comprise 328 runtime checks and 141 build failures. The [revised resource pool test](known-differences.md#virtual-methods-of-the-resource-pool) differs at both seeds with the pinned library. The report-handler
reset, unbound sequence library, repeated byte enables, empty byte enables,
read length, polling after cancellation, wide-register byte enables and active
virtual-register region release differ at both seeds. Reconfigured THRIFTY
and NEARBY placement, the region boundary, and the mirror update after a
failed final register-read beat also differ at both seeds, and so does the byte mask of an individually accessible field on an RTL word. [RTL field byte mask](history.md#2026-12-04-a-frontdoor-byte-mask-on-a-real-rtl-word)
The low-history
GREEDY fixture matches at seeds 1 and 73 and differs at seed 2 under the same
conditions. [Report-handler reset measurement](history.md#2026-11-28-report-handler-reset-and-pair-actions) · [Unbound sequence library](history.md#2026-11-29-sequence-library-start-without-a-sequencer) · [Repeated byte enables](history.md#2026-11-29-repeating-byte-enables-in-bus2reg) · [Empty byte enables](history.md#2026-11-29-empty-byte-enables-in-bus2reg) · [Read transfer length](history.md#2026-11-29-read-transfer-length-and-array-capacity) · [Polling after cancellation](history.md#2026-11-29-polling-after-cancellation) · [Wide-register byte enables](history.md#2026-11-29-byte-enables-in-wide-register-prediction) · [Active virtual-register region protection](history.md#2026-11-29-active-virtual-register-region-protection) · [Allocation choices after reconfiguration](history.md#2026-12-02-allocation-choices-after-reconfiguration) · [Memory-region boundary](history.md#2026-12-02-first-offset-past-a-memory-region-boundary) · [Failed register-read beats](history.md#2026-12-02-failed-beats-in-wide-register-reads) · [GREEDY retest](history.md#2026-11-28-greedy-allocation-history)

Forty-three cannot build
because of missing APIs/type names: one time API, fourteen sequence-library APIs,
twelve HDL slice-view cases, one named-concat constructor, five object active-policy API cases,
three catcher message-handle cases, the printed base recording-state getter,
the printed report callback typedef and two builtin type_id cases, plus three typed resource-DB helper cases.

One time-decrement build requires the printed optional secs argument.
Two declaration builds retain incompatible defaults; two retain printed
all_dropped function/task and clone implicit-scalar/map-return conflicts. Three
retain incompatible inherited type_id registry specializations; one of those
stops building on Verilator 5.054 with an internal compiler error; one retains the
protected memory backdoor_read accessibility difference. Two legal extensions, resource-base and listed-only complete core service,
also require unlisted pure hooks. Another 61 request
unlinked DPI: thirty-eight HDL and twenty-three command-line cases. Three additional legal
builds use the literal enum-collection T interpretation. Seven further builds
retain six strict attribute definitions and the printed enum-unpack arity.
Three more builds retain dependent visitor defaults with custom STRUCTURE.
Two qualified virtual-abstraction overview-base inputs retain the wording
conflict; their explicit class-base controls match separately. Three build
failures retain printed return-type conflicts: two dedicated-pool inputs keep
the pool/item conflict, and the phase `get_schedule` input now fails to build
because Verilator 5.054 rejects passing a class handle to a printed string
argument. These 141
simulation builds have no runtime result. Separate command-line evidence has
twenty matches, one quit-warning difference and two regular-expression differences.

One additional legal construction input is rejected as an abstract uvm_vreg_cbs
facade under the pinned virtual declaration; its printed concrete expectation is
retained without runtime.

Four additional bare-packet simulation builds stop at the typed factory result used for predictor type naming; they have no runtime evidence and do not create a mandatory IEEE registration prerequisite.

One additional simulation build reports an undefined UVM_PACKER_MIN_BITS and has no runtime result; the other of the pair, the unsupported enum method for the large flag extension, matched on Verilator 5.054 and is tagged.

The shared-handler reset case retains the severity/ID verbosity value while
general and ID values, action and file return to defaults. The expected reset
and subsequent boundary delivery remain unchanged. This adds one runtime
fixture to the known set; prior severity-override reset differences remain.

The separate VPI condition has thirty-eight fixtures: thirty-seven match both
seeds. Three memory inputs access real array cells through inherited tasks,
split banks and ROM write versus poke; wrappers retain the separate public-read
declaration limitation. Nine primitive force/release inputs check real public
8/40-bit regs/wires and immediate release/read behavior.

Eight new positive-duration force_time inputs observe periods 5/13, interior
force retention, post-period reg/wire state, later updates and dormant/peer
isolation. Calls are sequential in the shared compilation-default time unit;
no exact-expiry ordering, return-time/result or overlapping-argument claim is
made. The backend and both runners are unchanged. Six actual-register inputs cover
public backdoor_read, peek and poke observations for 16/40-bit whole variables
and legal two-variable split references. All thirty-eight current HDL records
are retained unchanged in this increment.

The E.7 inaccessible-path sequence still reports ERROR and attempts reads rather
than the retained warning/no-transfer expectation at seed 1, with no seed 73
result. General types/selects/arrays, cross-unit/rounding, overlapping timed calls,
failure/cancellation and four-state behavior remain open. Do not add overlapping
matches to ordinary results; see [HDL setup](testing.md#verilator-vpi-hdl-subset)
and [known differences](known-differences.md).

In the kirimasim 0.4.0 release measurement, 2,588 cases reached the unsupported type `uvm_object_wrapper`. The runner skipped 61 cases that require DPI and recorded them as unsupported. The 76 failures are the library entries in the slang record. Of the 100 illegal-design checks, 99 matched their expected compiler diagnostic. The remaining design is legal with the pinned library and reached the unsupported type. [Release results by stage](kirimasim-stages.md#full-suite-on-the-040-release) · [slang elaboration](testing.md#slang-elaboration)

`known` and `unsupported` are not passes. A command's exit code alone is not
a suite pass count; the [FAQ](faq.md#understanding-a-result) explains status
and exit-code rules. Two seeds do not prove determinism or four-state correctness.

Two additional simulation builds are the conditional B.4 directional type controls, with assignment-type errors and no runtime; [Q392](faq.md#q392-do-the-type-relation-controls-settle-the-b4-base-wording) explains why they do not establish mandatory ancestry or a library-only cause.

## Evidence assembly

This section explains how existing records can support a combined snapshot; for a first local measurement, use [the single-test command](faq.md#q3-how-can-i-run-one-test-first) and [the JSON-reading example](reading-guide.md#open-the-result-json).

A fingerprint identifies the exact inputs behind a reused record, so [Execution and result records](glossary.md#execution-and-result-records) explains why an old match may not apply after an edit.

Here an unmeasured input has no compatible current record, even if an older version was run; [Q15](faq.md#q15-how-do-i-know-whether-an-old-result-still-applies) explains the checks needed before reusing it.

The snapshot for expansion 124 started from [9601387](https://github.com/kurochan001/kirimasim-uvm-tests/commit/960138734ce23d521c36a645315044e070487cfa), retained the 2755 earlier two-state Verilator records and added one stage-0 input (M1) on 2026-11-09 JST. The seven four-state inputs had no Verilator record.

The profiles below check only their stated conditions, so a match under a different premise cannot pass an original difference; [the requirement-link guide](requirements.md#citations-requirements-and-execution-evidence) explains the recorded direct/control roles.

The 124th expansion implements the external review's seventh item, the
bring-up stages of kirimasim. [`coverage/kirimasim_stages.json`](../coverage/kirimasim_stages.json)
gives every test a stage from 0 (uvm_pkg only) to 6 (register layer), decided
by markers of each part of UVM in the test's own sources, and a short set of
representatives for each stage; `tools/kirimasim_stages.py` checks it in Check
and prints the short sets for the kirimasim runner. At expansion 124 the stages held 1, 1030, 95, 111, 326, 250 and 950 tests. For current counts and outcomes see [the stage guide](kirimasim-stages.md), which also lists representative tests and the SystemVerilog features exercised at each stage.
No test header changes, so no input fingerprint changes.

One new stage-0 input in u01 imports uvm_pkg and names UVM_LOW through the
import and through the package name, without creating a UVM object or calling
run_test. It matches seeds 1/73 before and after tagging from the first freeze,
and one new duty covers it. The total is 4151 AI duties, with all 4150 old
objects and 445 assessments unchanged; 2707 tests have direct links, 158 have
controls and 56 are control-only. All 2755 old ordinary records and 463 old
known inputs remain unchanged. The new input counts as M1.

With the two December 4 additions, the Verilator measurements with UVM 2020.3.1 cover the 2826 tests (2726 simulation/100 elaboration) except the eight four-state inputs. Ordinary results
are 2343 tagged matches: 2248 runtime inputs at both seeds and 95 compiler rejections;
two untagged runtime inputs also match.
Known inputs total 473: 327 runtime differences, 141 simulation builds
and five accepted illegal designs without runtime; spec-only cases total 483
with the two untagged matches and the eight four-state inputs. The command-line condition keeps 23 fixtures
(20 pass, 3 known) and the regex-DPI variant condition 26 (all pass); neither
is added to the ordinary totals.

The primary-focus census has 1158 candidates with zero tests, 763 below the target and 561 with at least two. All 2062 partial identifiers, actual remaining
conditions, original milestone targets, human review and scope/denominator
approval remain open; [the progress guide](reading-guide.md#read-coverage-and-progress)
explains why matching conditions do not supply completion.

The revised TLM2 same-kind connection fixture retained its unsupported verdict on the same kirimasim 0.2.1 build and its recorded Verilator interpretation difference. [November 28 retest](history.md#2026-11-28-tlm2-terminator-fixture-correction)

The revised silent barrier reset fixture matches on seeds 1 and 73 in Verilator 5.054 with pinned UVM. The same kirimasim 0.2.1 build retains its unsupported verdict. [Barrier test review](history.md#2026-11-28-silent-barrier-reset)

Commercial simulator results are excluded under the
[reporting policy](faq.md#commercial-simulator-and-issue-reporting-policy).

The last evidence scope assembled in this workspace is `out/thin-one-hundred-twenty-sixth-a-evidence-scope.json`. The measurements of the 127th and 128th expansions were made in another session, and their files are not in this workspace; the tests added from the 129th expansion on have one batch file for each measurement under `out/`, and no combined record includes them yet.

The fingerprints identify different inputs:

SHA-256 is a digest of recorded content, and [the fingerprint glossary](glossary.md#execution-and-result-records) explains why matching one digest alone does not establish the same execution conditions.

Editing only a requirement's wording calls for a regenerated inventory, while editing a test header changes its test fingerprint and requires compatible execution evidence; [the update procedure](requirements.md#updating-a-test-or-mapping) describes both paths.

| Identity | What it identifies | How to use it |
| --- | --- | --- |
| `inputs_sha256` | Test source, expected files, collected helpers/data and library lock | Compare each record with the current test inputs |
| `runner_sha256` | Selected runner, `suite_results.py` and `uvm_common.py` | Match across batches and require `runner_changed` to be false |
| `uvm_reports` | SHA-256 of `coverage/uvm_reports.json` | Check that the declarations match the record |
| `dpi_backend_sha256` | Compiled regex-DPI and command-line VPI sources and compatibility header | Match the hashes before combining regex-DPI runs |
| `ledger_inputs_sha256` | Canonical scope, requirements, assessments, test index and clause catalog | Identify a generated inventory/backlog, separately from simulation evidence |

The [ledger identity](requirements.md#generated-report-identity) belongs to
generated review reports. Matching input/runner hashes still requires checking
simulator, configuration and library identities before reusing execution records.

Before combining records, check that:

- Verilator IDs cover every current two-state input exactly; the eight
  four-state inputs have no Verilator record. A full kirimasim run must cover all 2829 inputs.
- Each record's `inputs_sha256` matches its current source, expected output,
  associated inputs and library lock as collected by the runner.
- Simulator version, configuration and `runner_sha256` match between batches,
  and `runner_changed` is false.
- Every Verilator-tagged case is `pass`. Count `pass` and `known` separately for untagged two-state cases. The December 27 full Regression recorded four and 470 respectively.

This is compatible recorded evidence over the current inputs; it does not
claim that a single invocation reran the entire suite. The
[development history](history.md) retains increment counts, measurements,
prior smoke tests and build-change details. Refreshed records replace older
ones only after their current input fingerprints are verified.

When
an edit only adds comments or line breaks, [the code-identity check](testing.md#readability-edits)
shows that the edited inputs keep every token, metadata field, directive,
metacomment and absolute line positions in files using `` `__LINE__ ``. Such a record is carried forward to
the new fingerprint, keeps its old one in `carried_from`, and is not a new
measurement. Verilator results of the edited inputs are measured again.

Readability (item 8) is finished in all 22 directories. Each directory's inputs, and every input elsewhere that collects one of its files, were measured again at seeds 1/73 with every status unchanged; their fingerprints moved forward with `tools/code_identity.py` and their guest records were carried forward. The narrowed Regression runs, with the inputs measured again for each directory in parentheses:

| Directories (inputs) | Regression run | Result |
| --- | --- | --- |
| u17 (11) | [42619611363](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42619611363) | matched its 6 tagged checks |
| u11 (20) | [42663897873](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42663897873) | succeeded |
| uG (23) | [42677380895](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42677380895) | succeeded |
| uD (28), u07 (35), u01 (38), u13 (58), u09 (63), u06 (68), u08 (69), uC (72), uE (88), u05 (100), u15 (125) | [42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) | succeeded |
| u10 (144) | [43024352324](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43024352324) | succeeded |
| u14 (147) | [43055148276](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43055148276) | succeeded |
| u19 (170) | [43076690673](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43076690673) | succeeded |
| u16 (188) | [43099407618](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43099407618) | succeeded |
| u12 (205), uF (214), uB (241), u18 (652) | [43119845864](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43119845864) | succeeded |

The [draft ledger](requirements.md) has 4218 AI duties and 0 unassessed
identifiers: 2062 partial/445 assessed. Chapter 10 is 87/29/0; chapter 18 is
393/63/0. Their partial contracts and original targets remain open. Direct
links cover 2773 tests; 56 others have only controls. Scope and denominator remain unapproved.

## Whole-output comparison

The runners judge a test by its `UT: ` lines, which the standard determines. The rest of the output, such as the form of a report, a printer's table or a topology listing, is not determined by the standard and is not judged. With the same library and the same test, a difference in that output between two simulators still comes from the simulators, so it is kept as evidence apart from conformance. [`tools/full_output.py`](../tools/full_output.py) saves the whole standard output of each test and compares two saved sets; it changes no expectation, no oracle and no verdict, and its files are not runner records.

```sh
python3 tools/full_output.py capture --simulator verilator --seed 1 -j 2 --build-jobs 2 --output out/full-verilator
python3 tools/full_output.py capture --simulator kirimasim --kirimasim /path/to/kirimasim --seed 1 -j 8 --output out/full-kirimasim
python3 tools/full_output.py compare out/full-verilator out/full-kirimasim --json out/full-compare.json
```

`capture` uses the simulator's runner and records each fixture's input fingerprint. It replaces checkout paths, including paths relative to the simulation's working directory, and temporary build paths with placeholders. It removes Verilator's run summary. For kirimasim, the capture also records the executable, UVM and runner configuration and verifies them again before saving. `compare` carries that configuration into its result and reports the first differing line for fixtures with matching fingerprints. It reports differing inputs as `inputs differ` and unverifiable fingerprints as `inputs unverified`.

Pass `--seed` to both captures to record an explicit seed for each simulator. By default Verilator uses seed 1, and kirimasim uses its simulator default, recorded as `null` in the capture index.

An earlier check of four Verilator 5.054 fixtures produced identical normalized output on repeated captures at seed 1 and across seeds 1 and 73. On December 4, the stage-0 package import and the report server's severity and ID counts produced identical normalized output in Verilator 5.054 at seed 1 and kirimasim `d9d77154` with its runner defaults. The report source location initially appeared in absolute and relative forms. Both forms now normalize to the same checkout path. Local comparison (`out/kirimasim-uvm-20261204/full-output/comparison-d9d77154.json`)

The stage-0 package import also produced identical normalized output with seed 73 explicitly passed to both simulators. Seed 73 comparison (local, `out/kirimasim-seed-check/comparison-73.json`)

## Reproducing and retaining results

Writing to the same `--json` path replaces that file, so choose a new filename to retain an earlier run when following [the runner commands](testing.md#running-the-suite).

A rerun creates a new local measurement, and [the result-saving guide](testing.md#running-the-suite) explains how to choose an output JSON for that run.

An entry missing from one JSON file supplies no judgment for that case, so [the JSON-reading example](reading-guide.md#open-the-result-json) explains where to find its status and how to check the selected inputs.

To investigate one listed difference, select its source path with [the single-test command](faq.md#q3-how-can-i-run-one-test-first) and retain the same library and backend conditions as the record.

The JSON output is a local record of a selected run, and [Q10](faq.md#q10-where-is-nightly-or-the-public-results-dashboard) explains how it relates to the public Check badge.

Historical `out/` files may be absent in a fresh clone, so [the local-material guide](handoff.md#files-and-local-material) distinguishes reproducible tracked commands from optional measurement artifacts.

A result test ID is the path below `tests/` without `.sv`, so [the layout guide](testing.md#layout) helps locate the source and its declared expected file from a JSON entry.

The [testing guide](testing.md#running-the-suite) documents the commands
and library settings. Request `--json out/<name>.json` to retain
statuses, reasons, configuration and fingerprints. `out/` is ignored by Git,
and Check does not publish these local evidence files. A result from different
inputs, a different runner, executable or library is a separate condition.

## Nightly

![Every day, kirimasim, iverilog-uvm and Xezim, each built from its latest main, run every test. All three compare Accellera UVM with Kirima UVM in fix mode. Losing a previous match on Accellera fails the kirimasim job. The publish job merges the two seeds, so that a test matches only when it matches on both, adds the newest full Regression record of Verilator once, and results_history.py draws the report on the results branch, whose summary chart the README of main shows. Nightly also imports the latest manual Lyra comparison.](images/nightly-flow.svg)

[Nightly](../.github/workflows/nightly.yml) runs every night at 16:47 UTC (01:47 JST), and on manual dispatch, on `main`. It follows the Nightly of kirimasim-tests: it builds the latest `main` of kirimasim, of the UVM fork iverilog-uvm and of [Xezim](https://github.com/aionhw/xezim) from source, at commits resolved for the run, runs all tests with the pinned UVM 2020.3.2 library and DPI disabled, and adds the results to the history on the `results` branch. The conditions are those of the full local runs above: 900 seconds per test, kirimasim with its default seed, iverilog-uvm with one job per library and seed (1 and 73) and Xezim with the same two seeds and both libraries in one job. For each library, [`tools/merge_seeds.py`](../tools/merge_seeds.py) merges each pair so that a test matches only when it matches on both. Xezim joined on December 12; it is built as its own CI builds it, and [the testing guide](testing.md#xezim) describes its runner and what was checked before. The official Icarus Verilog stops in the pinned UVM package and Lyra takes hours to build and run, so Nightly does not run them; the fixed-release Verilator 5.054 checks stay in Check and Regression.

Each simulator runs the same tests with [Kirima UVM v2020.3.2-2 in fix mode](testing.md#reproduce-the-kirima-uvm-comparison). Select `kirimasim_only` on manual dispatch to run just the kirimasim pair. Nightly checks that both records cover the same tests, expectations and settings before publishing the [paired comparison](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#kirima-uvm-fix-vs-accellera-uvm). The history keeps each release separately for each simulator, such as `kirimasim@2020.3.2-kirima-1-fix` for v2020.3.2-1. The report shows one Kirima row per simulator: until a simulator runs with the release in the lock, its row keeps the latest result with an earlier release and names that release’s tag. The comparison table retains each simulator’s last complete pair with its date and run link, even when another simulator runs later. Kirima failures appear under “Other failures” because the cause record covers Accellera.

[`tools/results_history.py`](../tools/results_history.py) keeps the history and writes [the report](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#readme) ([日本語](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)) and its charts on the `results` branch. The README of `main` shows its summary chart, `charts/summary.svg`, so the README shows the latest night without a commit to `main`. The report has, for each simulator's latest result:

- matches (runtime matches and expected compiler rejections), differences and unsupported tests. The count in parentheses is the subset skipped because the runner provides no DPI backend.
- **Fail total** and its breakdown. The report looks up each `fail` in [the cause record](known-differences.md#causes-of-the-known-differences) of the suite commit that ran. The breakdown leaves test statuses and CI decisions unchanged.
  - **Accellera UVM implementation** (`library`) covers differences between the reference implementation and the expectation, including [reported issues](uvm-findings.md) #42 and #43.
  - **Spec interpretation** (`interpretation`) covers expectations that depend on how one reads the standard. The current suite includes the two direct tests for #44 and the [byte-array regression test](uvm-findings.md#regression-tests-for-the-three-reports) in this category.
  - **Other failures** include all remaining failures, including unclassified tests and failures that depend on the runner. Confirming a simulator bug requires individual investigation.
- the tests that newly match and those that no longer match since its previous night;
- the results by [kirimasim bring-up stage](kirimasim-stages.md) and by test directory (the clause or annex of IEEE 1800.2-2020);
- the reasons shared by two or more tests, most frequent first, excluding the implementation and interpretation differences that the cause record already explains.
- the counts of every night, as charts and as a table.

The Nightly runners for kirimasim, iverilog-uvm and Xezim and the Lyra runner skip all 61 tests marked `:uvm_dpi: yes` as `unsupported`. Other runners evaluate these tests under their own conditions. The December 27 ordinary Verilator Regression (`8af47fc7`) recorded all 61 as `known`.

Each category counts failing tests. The cause record reflects AI review of each test. The immediate cause of a failure can vary between runs. In `history.json`, `library_fails` still counts implementation and interpretation differences together. New records also store the interpretation count in `interpretation_fails`. Legacy rows show the combined count when a breakdown is unavailable. A dash means no separate count.

[Lyra comparison](../.github/workflows/lyra-comparison.yml) is a manual workflow. It builds Lyra `3bdf49ae` once and splits the suite into 20 parts. Each part uses the same executable for both libraries. Nightly imports the latest complete `lyra-comparison` artifact from `main` and marks the pair `manual`. Older local measurements are marked `local`. Lyra requires x86-64 Linux and ran once with its default seed on December 5, using suite `2c0bff25` with UVM 2020.3.1. Import a local run with its suite revision checked out so that the test counts, stages and cause ledger match the run.

```sh
git worktree add --detach ../suite-2c0bff25 2c0bff25
python3 tools/results_history.py update --history ../results --source local \
  --suite ../suite-2c0bff25 --time 2026-12-05T13:27:45Z \
  --build lyra=3bdf49ae8016fcde37e60d0a0a3c96fa76b5fe2d out/lyra.json
```

A newer local run replaces the row in the same way.

Each full [Regression](../.github/workflows/regression.yml) measures the two libraries on the same 2,821 two-state tests in 20 shards per library. Both use seeds 1 and 73. Only the Accellera results verify the Verilator tags. A mismatch on a spec-only test remains `known`. The separate command-line and regex DPI checks use the pinned library. The four-state tests are outside both records.

Verilator 5.054 results come from full [Regression](#continuous-integration) runs on `main`. Nightly considers only the newest unexpired `verilator-regression` artifact from that branch. It imports the result if the run is absent from the history and used the pinned UVM release. It counts tests at the commit used by Regression and keeps the measurement date and run link.

If the artifact is missing, already recorded or for a different UVM release, Nightly skips the import without searching older artifacts. An import failure also lets Nightly continue. In all these cases the report keeps the previous Verilator row with its original date and suite commit. The row first appears after a successful import.

The `verilator@5.054` tag marks tests that matched with Verilator 5.054, so the match count serves as a baseline. A spec-only test that differs is a known difference. The eight four-state tests are excluded.

Until December 13, 2026, when UVM 2020.3.2 became the pinned release, Nightly also ran kirimasim and iverilog-uvm on every test with 2020.3.2 beside the pinned 2020.3.1, through [`tools/run_with_uvm.py`](../tools/run_with_uvm.py), which makes the runner use another release and leaves the runner and its fingerprint unchanged. The history keeps those runs as `kirimasim@2020.3.2` and `iverilog-uvm@2020.3.2`; the report no longer shows them, and it names the release in a row measured with a release other than the pinned one, such as that of Lyra until it is measured again. The pinned release comes from accellera.org once and is then kept in the Actions cache by its digest ([`fetch-uvm-release`](../.github/actions/fetch-uvm-release/action.yml)). Until its build `33170598`, which the Nightly of December 12 ran, kirimasim could not compile UVM 2020.3.2, and every kirimasim test with that release was unsupported: its `uvm_reg_bus_op` gives a member a default value, and `uvm_reg_map` keeps a queue of it, which [kirimasim#203](https://github.com/kurochan001/kirimasim/issues/203) asked for. In the Nightly of December 12, with that build, kirimasim matched 2274 tests with 2020.3.2.

The kirimasim job checks the pinned Accellera results against the previous night and fails if a match changes to a failure or becomes unsupported ([`tools/results_ratchet.py`](../tools/results_ratchet.py), copied from kirimasim-tests); the results are published all the same. On the first night after the pinned release moves, the job and the report's changed tests compare with the previous night's results of the newly pinned release, kept as `kirimasim@<release>`, so that the change of the release is not counted as a change of kirimasim. A test that does not match does not fail a job by itself, so a green Nightly does not mean that every test matched. A simulator whose job ends without results is left out of that night, and the report keeps its older results with their own dates. `latest/<simulator>.json` on the branch holds the status of every test, and the job log of the workflow run holds every reason.

Nightly results and the local runs in [Current snapshot](#current-snapshot) each describe the commits they name. Only the [Nightly chart](../README.md#nightly-results) in the README updates automatically. The [kirimasim timeline](../README.md#uvm-progress) shows selected measurements from December 3 through 29.

## Continuous integration

![Check runs on pushes, pull requests, or manually. Regression runs weekly or manually, covers the tagged and separate DPI checks and, in a full run, the spec-only tests, whose record it keeps. Nightly runs daily or manually on kirimasim, iverilog-uvm and Xezim and publishes the results branch. Measure and Compare run on demand.](images/ci-workflows.svg)

A commit identifies a repository revision, so check the revision on a linked workflow run before comparing it with your files; [the handoff snapshot guide](handoff.md#snapshot-and-objective) explains how to establish the workspace's starting point.

A shard runs a disjoint subset of the selected tests, and the final gate requires every shard to succeed; [Q268](faq.md#q268-does-dividing-check-into-shards-reduce-the-required-test-scope) explains how that relates to the test scope.

[Check](../.github/workflows/check.yml) runs on pushes to `main`, pull requests
and manual dispatch. Its tools job checks pinned-library integrity, all Python tool tests discovered under `tools/`,
2829 metadata records, the draft ledger/index, the cause record of the known
differences, the [report declarations](testing.md#time-unit-and-report-declarations) and the [kirimasim bring-up stages](kirimasim-stages.md). Its slang job [elaborates every test with slang](testing.md#slang-elaboration) and compares [the API census](requirements.md#api-census) with the tests; it takes about eight minutes. Its Verilator job runs the
tagged ordinary checks whose recorded inputs changed since the base revision,
the [compatibility check and root diagnostic](accellera-pr1.md) when their inputs change,
plus the canary `tests/u09/test_common_phases_run_in_order.sv`, with runtime
seeds 1/73 ([the selection tool](../tools/ci_select.py)). A push compares against the newest verified ancestor on
`main`. A successful push Check can set that baseline after running all its affected
checks, and a successful full Regression can establish it for the entire suite.
Hand-picked checks, narrowed Regression runs and canary fallbacks leave the
baseline in place. When no verified baseline exists, a global input has changed,
or more than 30 checks are affected, Check runs the canary and asks for a full
Regression. The first full Regression after adopting the baseline marker establishes
the initial comparison point. Another warning names changed files that only a separate DPI condition exercises, which Check does not run. The setup action stops unless the Verilator it restored or built reports release 5.054. The Verilator job also rebuilds the cause
record's ten reproducers. A green Check covers the selected checks only.

[Regression](../.github/workflows/regression.yml) runs on manual dispatch and
weekly (Saturdays 17:23 UTC). It runs all 2347 tagged ordinary checks (2252
runtime cases at seeds 1/73 and 95 compiler rejections without runtime seeds)
and the 474 two-state spec-only tests in 20 disjoint shards (one of 142 and nineteen of 141), at most 4 concurrent so
that Check and other repositories keep hosted job slots, each limited to 360 minutes, the twenty explicit command-line checks in a
separate job under their condition, and the twenty-nine regex-DPI variants in another job. Its gate requires all three. A newer request
waits for a run in progress instead of cancelling it; only one request can wait, so a further request replaces the waiting one. A manual run can be
narrowed to directories under `tests/` (input `directories`); a plan job then
selects the tagged ordinary checks that use files from those directories and allocates one shard per 115 checks, rounded up, with a maximum of 20. The same input-file filter applies to the command-line and regex-DPI jobs, including tests elsewhere that use a shared helper. Setting `directories=compat` selects zero tests. Run the [compatibility check and diagnostic example locally](accellera-pr1.md#running-the-additions). The weekly run is never narrowed.

The plan job of every Regression also compares the pinned Verilator with the release tags of the [Verilator repository](https://github.com/verilator/verilator) ([`tools/verilator_release.py`](../tools/verilator_release.py)). A newer release appears as a warning on the page of the run. It does not fail the run or change the pinned release, and development builds are not considered.

A full run selects the spec-only tests with [`tools/ci_select.py --all`](../tools/ci_select.py), the selection of `run_verilator.py --all`; the runner reports one that differs as `known`, and only a tagged check that differs fails a shard. The eight four-state tests are not run, as Verilator is a two-state simulator. A narrowed run selects only tagged checks. Each shard of a full run keeps its record, even when a tagged check failed, and the last job merges the 20 records with [`tools/merge_parts.py`](../tools/merge_parts.py), which requires every selected test exactly once, into the artifact `verilator-regression`, kept for 90 days. The spec-only tests were added on December 12; until then a full run took about 11.5 hours, and the added tests lengthen each shard by about a fifth.

The former single Check ran the whole selection on every push. Its unsharded
[run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/41976785278)
exceeded the 150-minute job limit, and the 8-shard version did not finish either:
in its one [run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42121591333)
not superseded by a newer push, all eight shards reached the 150-minute limit,
and the other runs after 2026-10-31 were cancelled by newer pushes. The split
keeps seeds 1/73, compiler-rejection judgment, pinned dependencies and runner
fingerprints unchanged; the selection tool is not part of the runner fingerprint.
The shard count is estimated from local build times, so local validation does
not establish a successful hosted Regression result.

The first Regression dispatch, [run 42359747603](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42359747603)
on 42d03ab, was cancelled after its command-line job and three of its twenty
shards had completed. The command-line job succeeded; the three shards matched
334 of 342 checks. All eight differences were checks that depend on constrained
randomization: the hosted image provided no SMT solver on the path, so
`randomize()` failed. Each matches locally with z3, and removing z3 from the
local path reproduced the four differences checked, including the same seed-1
value. Earlier green Check runs selected no check that randomizes. The
[setup action](../.github/actions/setup-verilator/action.yml) now installs z3
in every job, and the cancelled run is not a Regression result for any commit.

After the fix, [run 42372122368](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42372122368) on db06513 matched all 2273 tagged checks in its 20 shards
at seeds 1/73 and passed the seventeen command-line checks. Each shard took 113
to 199 minutes, within the 360-minute limit. This first complete hosted
Regression result covers that commit; later commits need their own Check or
Regression.

Two later Regression runs covered every tagged check of their commits: [run 43216444797](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43216444797) on a3956ce, dispatched after the readability edits, and the weekly [run 43643757165](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43643757165) on 73a73ad; all 24 jobs of each succeeded. [Run 44729525874](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44729525874), dispatched on e37fb89 after the runner began to pass the time scale and check the report declarations, succeeded in all 24 jobs on 2026-11-21, so a Regression with Verilator 5.052 covers the current runner and every check tagged at that commit. Of the fifteen tests added after e37fb89, the fourteen tagged ones were run by Check with Verilator 5.052 in the push that published them. The six tests that the 143rd expansion changed were run by [Measure run 44848496017](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44848496017) with Verilator 5.052 at seeds 1/73: the five tagged ones match, and the spec-only one differs as its record says. These runs cover the 5.052-era suite only. In the 146th expansion's migration, [run 44905474705](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44905474705) ran the 2312 tagged checks, the 20 command-line checks and the 26 regex-DPI variants with Verilator 5.054 and succeeded in all 24 jobs on 2026-11-22 (shards 89 to 151 minutes, about 11.5 hours in all); the results are recorded in the [history](history.md).

The ordinary Verilator job includes two-state spec-only tests in a full Regression. Check covers these tests through slang elaboration. HDL measurements come from local runs. kirimasim measurements come from local runs and [Nightly](#nightly). [Measure](../.github/workflows/measure.yml), a manual workflow, runs up to 30 named `tests/*/test_*.sv` files with the pinned Verilator 5.054 regardless of tag. It prints their statuses and leaves the records unchanged. [Compare](../.github/workflows/compare.yml), another manual workflow, builds iverilog-uvm `ab8fcba0` from source and runs the 31 representatives of the bring-up stages on seeds 1 and 73. Its job fails unless every representative matches on both seeds, and it changes no record. Its first run, [run 47492798698](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/47492798698) on `2e58271a`, matched all 31 on both seeds. The build took about 5 minutes with the runner image's g++ 13.3, and the representatives about 1 minute. The full comparison is measured locally. The README's badge is
the live Check state, separate from these local measurements. A green Check or
Regression does not establish complete UVM conformance or a passing result for
every simulator. Only [Nightly](#nightly) publishes results automatically, on the `results` branch.
