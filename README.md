# kirimasim-uvm-tests

[日本語](README.ja.md) · [Verification handoff](HANDOFF.md#english)

[![Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/check.yml/badge.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/check.yml)
[![Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml/badge.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)
[![License: Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

Check reports an automated workflow run; [the CI scope](docs/results.md#continuous-integration) explains which checks its badge represents. Nightly runs the whole suite with the latest kirimasim, iverilog-uvm and Xezim every night; [its results](#nightly-results) are below.

A simulator conformance test suite for IEEE 1800.2-2020, the Universal Verification Methodology (UVM). It targets
[kirimasim](https://github.com/kurochan001/kirimasim) and complements
[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests), which tests the IEEE 1800-2023 SystemVerilog language.

If UVM is new to you, [the reading guide](docs/reading-guide.md#what-this-repository-tests) connects the simulator, library and test before you interpret the counts below.

An oracle records the expectation's basis: `spec` cites the standard and `verilator@5.054` adds reproduction;
[Standards and expectations](docs/glossary.md#standards-and-expectations) explains spec-only cases.

> **Status: M4 in progress.** 2826 tests: 2726 simulation and 100 elaboration,
> in 22 chapter/annex directories; 2347 tagged oracles and 479 spec-only cases, eight of them four-state.
> All use `:spec_check: ai`, recording AI review as explained in [review terms](docs/glossary.md#standards-and-expectations); none records human review. M1–M3 targets remain open.
> M4 has 4217 [observable-duty drafts](docs/requirements.md#counting-unit-and-scope-proposal) reviewed by AI, 2770 directly linked tests and an index of all 2826.
> 0 tests lack requirement links and 0 drafts lack direct tests; the historical
> [memory-walk interpretation](docs/faq.md#q134-how-is-the-memory-walk-algorithm-interpreted) requires review. 0 identifiers remain unassessed;
> 2062 identifiers remain partial and 445 have AI classifications; [zero unassessed](docs/faq.md#q390-does-zero-unassessed-identifiers-mean-zero-remaining-work) does not establish completion. Scope and denominator remain unapproved.

## Nightly results

Every night, the [Nightly workflow](.github/workflows/nightly.yml) builds the latest `main` of [kirimasim](https://github.com/kurochan001/kirimasim), of the UVM fork [iverilog-uvm](https://github.com/dsellerbrock/iverilog-uvm) and of [Xezim](https://github.com/aionhw/xezim) from source and runs all tests on `main` with the pinned UVM 2020.3.2 library and DPI disabled. kirimasim runs with its default seed; iverilog-uvm and Xezim run with seeds 1 and 73, and a test of theirs counts as a match only when it matches on both. Xezim joined on December 12. The chart below is redrawn by each run, so it always shows the latest night.

[![Latest Nightly results: matches, differences and unsupported tests of each simulator](https://raw.githubusercontent.com/kurochan001/kirimasim-uvm-tests/results/charts/summary.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#readme)

Differences that the pinned library causes, which no simulator can avoid with it, are shown apart from the differences that measure the simulator. The pinned library has been UVM 2020.3.2 since December 13, 2026 ([why and how](docs/history.md#2026-12-13-the-pinned-uvm-moves-to-202032)); until then it was 2020.3.1, and the Nightly also ran kirimasim and iverilog-uvm with 2020.3.2. A row measured with another release names it. kirimasim compiles 2020.3.2 since its build `33170598`, which the Nightly of December 12 ran; before it, every kirimasim test with that release was unsupported ([kirimasim#203](https://github.com/kurochan001/kirimasim/issues/203)). Lyra and Ghost, which the Nightly cannot run, are shown with the dates of their local runs (Ghost on December 14 with 2020.3.2, Lyra on December 5 with 2020.3.1 until it is measured again), and Verilator 5.054 with the date of the latest full weekly Regression. The [report on the `results` branch](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#readme) ([日本語](https://github.com/kurochan001/kirimasim-uvm-tests/blob/results/README.ja.md)) has the trend of every night, the tests whose result changed, the results by kirimasim bring-up stage and by clause, and the most frequent reasons; [the Nightly guide](docs/results.md#nightly) explains how to read them. A match is a check against the standard-derived expectation, not a proof of conformance, and Nightly results do not replace the fixed-release Verilator 5.054 checks of Check and Regression.

## UVM progress

![Timeline of the kirimasim package-import check and stacked bars comparing Verilator, Ghost, kirimasim, iverilog-uvm and Lyra with UVM 2020.3.1](docs/images/uvm-bringup-progress.svg)

The timeline follows the same stage-0 fixture across the December 3–4, 2026 checkpoints. On December 4, kirimasim development build `56bf484f` (0.4.1) passed all 31 representative tests at seeds 1 and 73 with both `vm` and `native` tier settings. All 124 trials ran from source with pinned UVM and DPI disabled and matched the previous `10d5be86` observations. [Stage-0 fixture](tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv) · [Short-set evidence](docs/kirimasim-stages.md#december-4-development-short-sets)

The bars compare 2,822 matching input fingerprints with UVM 2020.3.1, the release pinned then. On those inputs, kirimasim development build `5fc42115`, which was the head of `main` when it was measured on December 6, after the 0.5.0 release, had 97 expected compiler rejections, as many as the 0.4.0 release, matched 2,170 runtime observations, failed 385 and reported 170 as unsupported, 61 of them because the runner passes no DPI. Its row replaces that of the 0.5.0 release commit `f4013f2c`, which had the same counts. Over all 2,826 inputs, the two runs also have the same counts in every stage. Compared with the December 4 development build `56bf484f` on the same inputs, 13 tests that had been unsupported for a class property of virtual interface type now match and 1 fails. Every kirimasim run disabled DPI. [Results and methodology](docs/results.md#current-snapshot) · [5fc42115 full run](docs/kirimasim-stages.md#kirimasim-5fc42115-full-source-run)

On December 5, rows for iverilog-uvm and Lyra were added over the same 2,822 inputs. The UVM fork iverilog-uvm `ab8fcba0` matched 2,243 runtime observations on both seeds 1 and 73, with 2 expected compiler rejections. Of the other tests that expect a rejection, 80 report an error in the test file with the expected words, but the diagnostic has no column and does not match the expected form. The official Icarus Verilog stops in the pinned UVM package, master `df626f7b` at a construct it reports as unsupported and 13.0 at a syntax error. Neither reaches the code of a test, so the figure leaves them out. Lyra `3bdf49ae`, built with `bazel build -c opt //:lyra` and run once with the default seed, matched 2,259 runtime observations, rejected the same 97 tests as kirimasim 0.5.0 as expected, failed 399 and reported 67 as unsupported, 61 of them because the runner passes no DPI. [Comparison details](docs/results.md#icarus-verilog-and-lyra-comparison) · [Issue #1](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1)

The local executable reporting `d9d77154` completed all 2,824 source inputs, with 2,156 runtime matches and 99 expected compiler rejections. Its only verdict difference from the later `f4010fe9` is one test that passed with the executable's work-in-progress `randc` support. [Build provenance and the full comparison](docs/kirimasim-stages.md#december-4-source-runs)

## Contents

The `unassessed` count records unfinished clause review, while `known` records a measured difference; [the progress guide](docs/reading-guide.md#read-coverage-and-progress) and [result definitions](docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) explain the two kinds of remaining work.

- [Nightly results](#nightly-results)
- [Current scope](#current-scope)
- [Running the suite](#running-the-suite)
- [Current results](#current-results)
- [Documentation](#documentation)
- [Plan](#plan), [reporting issues](#reporting-issues) and [license](#license)

## Current scope

Factory controls object creation and phases organize execution, while TLM carries transactions between components; [UVM building blocks](docs/glossary.md#uvm-building-blocks) and [TLM terms](docs/glossary.md#transaction-level-communication) introduce these names before the scope list.

- **M1: 1207 tests (1126 simulation, 81 elaboration).** Objects and policies,
  reporting, factory, hierarchy, phases, synchronization, configuration,
  recording, core services and typed utilities, including [static callback iterators](docs/faq.md#q397-do-the-new-primary-citations-complete-the-iterator-clauses) and [objection cancellation](docs/faq.md#q405-what-is-added-beyond-re-raising-during-drain) and [event delta waits](docs/faq.md#q419-what-do-the-event-delta-profiles-add) and [event cancellation/reuse](docs/faq.md#q422-what-do-the-four-cancellation-profiles-add).
- **M2: 649 tests (641 simulation, 8 elaboration).** Sequences and sequencers,
  request/response lifecycle, callbacks, [recording control](docs/faq.md#q413-what-do-the-recording-disable-profiles-add-beyond-a-flag-query) and [property data](docs/faq.md#q416-what-do-the-property-profiles-add-beyond-transaction-marks) and [independent payload unpack](docs/faq.md#q425-what-do-the-independent-unpack-streams-check), TLM 1 channels and selected TLM 2 transports, including [nested input/ref paths](docs/faq.md#q402-does-a-delay-reference-mean-an-endpoint-can-replace-the-callers-handle); F.2.3 port-role, F.2.4.2 state and F.2.4.3 sequence-library fixtures in uF count as M2 under the [milestone grouping](docs/glossary.md#scope-and-coverage).
- **M3: 970 tests (959 simulation, 11 elaboration).** Register, field, block,
  memory and virtual-register models; access paths, prediction, callbacks,
  coverage, allocation and built-in test sequences; D.3 fixtures in uD and model API profiles in u01 count as M3 under [the functional grouping](docs/faq.md#q381-why-do-profiles-under-the-same-u01-directory-use-three-milestones).

Fourteen RTL integration tests, counted in M1–M3 by their primary clause, run UVM components on small original RTL designs. Five connect a register-file design through clocking blocks, a configuration-database virtual interface, a register model with adapter and predictor, and an analysis-FIFO scoreboard. Five exercise testbench configurations with active and passive agents, parameterized virtual interfaces, independent clocks, reset with a phase jump, and a built-in register sequence on RTL. [Register-file tests](docs/faq.md#q434-what-do-the-rtl-integration-profiles-check) · [Testbench configurations](docs/faq.md#q455-what-do-the-testbench-shaped-tests-of-the-third-review-check)

Four further cases check clean updates, re-enabled mirror checking, reversed RTL responses with a retry, and an unmodeled byte during an individually accessible field write. [November 24 regression tests](docs/history.md#2026-11-24-state-changes-and-outstanding-requests) · [RTL frontdoor byte mask](docs/history.md#2026-12-04-a-frontdoor-byte-mask-on-a-real-rtl-word)
Eight four-state tests (`:fourstate: yes`) check X and Z values in typed events, configuration, resources, TLM FIFOs, pools, queues, recording and field-macro copies. They are spec-only because the two-state oracle cannot represent X or Z, and [the four-state section](docs/testing.md#four-state-paths) lists the paths that the standard leaves unspecified. With Ghost and the pinned library, seven matched at both seeds, with 2020.3.1 on December 4 and with 2020.3.2 on December 14. The queue fixture reproduced its documented pinned-library difference with both.
Five randomization tests judge macro-driven randomization by properties: constraint_mode and rand_mode after creation, inline constraints and their name scope, call order and randc cycles; [Q438](docs/faq.md#q438-what-do-the-randomization-property-profiles-check) describes them.
Five user-package tests place an agent, a sequence, an environment and extension classes in four packages compiled from separate files, and check static factory registration, creation by name, type_id::create and overrides across package boundaries; [Q442](docs/faq.md#q442-what-do-the-user-package-profiles-check) describes them.
One stage-0 test imports uvm_pkg and names one enumeration value without creating a UVM object or calling run_test; it starts [the kirimasim bring-up stages](docs/kirimasim-stages.md), which give every test a stage from 0 (uvm_pkg only) to 6 (register layer).

Frontdoor and backdoor are access routes; the [register glossary](docs/glossary.md#register-model) explains their roles and the distinction from actual HDL access.
Built-in frontdoors use testbench adapter/sequencer/driver connections.
Custom frontdoors model storage in their sequence bodies; passive predictor
fixtures supply observations separately. User backdoors model storage through
`uvm_reg_backdoor` extensions. Thirty-eight separate HDL fixtures use actual public
variables through an original VPI backend; [HDL setup](docs/testing.md#verilator-vpi-hdl-subset) explains the linked implementation needed to reach that storage.
Twenty-three command-line fixtures opt into a separate VPI argument bridge and
pinned UVM regex DPI; twenty match both seeds, one retains a diagnostic
severity difference and two retain regular-expression differences. The [command-line runner](docs/testing.md#verilator-command-line-subset) supplies that bridge; ordinary runs leave it unlinked. Twenty-six ordinary fixtures are also rerun under that DPI condition by [the regex-DPI runner](docs/testing.md#verilator-regex-dpi-variants).

Expected results follow the cited standard, and normative expectations remain when a simulator/library combination differs. The SystemVerilog language itself belongs to kirimasim-tests.

Test counts and clause citations are not a reviewed requirement-coverage
percentage. M4 provides a primary-citation census and explicit requirement links;
normative decomposition and denominator approval remain open. See the
[requirement ledger guide](docs/requirements.md) and [FAQ](docs/faq.md).

## Running the suite

Start with one ordinary-runner test to check your setup; [the first-run notes](docs/reading-guide.md#before-the-first-run) explain prerequisites and seeds, and [choosing a runner](docs/reading-guide.md#choose-an-execution-condition) explains when a separate backend is needed.

Use Python 3.10 or later. The fixed-release oracle requires Verilator 5.054, a C++ toolchain, make and the z3 solver, which Verilator models call for constrained randomization. Run from the repository root:

```sh
python3 tools/fetch_uvm.py
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-smoke.json tests/u09/test_common_phases_run_in_order.sv
```

The fetcher downloads the pinned Accellera UVM 2020.3.2 library from accellera.org and checks it; install the simulator and build tools separately as described in [the environment FAQ](docs/faq.md#q2-what-do-i-need-and-where-does-uvm-come-from). The smoke command selects one test.
To see what that case checks, [follow the worked example](docs/reading-guide.md#follow-one-test-through-the-files) from its source to its expected output and requirement.
The saved JSON lists each case's judgment; [an example for opening it](docs/reading-guide.md#open-the-result-json) shows how to read it. If it reports a difference, [Trace a difference](docs/reading-guide.md#trace-a-difference) shows how to locate the checked expectation and execution conditions.

To run all 2347 tagged checks (2252 runtime, 95 compile rejection):

```sh
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator.json
```

Add `--all` to include all two-state cases, including the 471 spec-only cases.
`known` results do not fail that command; tagged regressions do. `-j` controls concurrent tests and `--build-jobs` controls C++ jobs within each build; [Q13](docs/faq.md#q13-why-is-compilation-heavy-and-what-do-the-two-job-options-control) explains the build cost.
Each runtime model is built once and run in a fresh process for each seed.
All Verilator models use `--timescale 1ns/1ps`; [Time unit and report declarations](docs/testing.md#time-unit-and-report-declarations) explains the permitted default-server `UVM_ERROR`/`UVM_FATAL` lines and their clause basis.

For kirimasim, replace `/path/to/kirimasim` with the installed executable's path; [the runner guide](docs/testing.md#running-the-suite) explains test selection and result files.

```sh
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8 \
  --json out/kirimasim.json
```

To follow kirimasim stage by stage, pass a short set instead, such as `$(python3 tools/kirimasim_stages.py short --upto 1)`; [the short sets](docs/kirimasim-stages.md#short-sets) list the representatives of each stage.

For comparison, `tools/run_iverilog.py` runs the Icarus Verilog builds (the UVM fork iverilog-uvm and the official ones), `tools/run_lyra.py` runs Lyra and `tools/run_xezim.py` runs Xezim. [Icarus Verilog](docs/testing.md#icarus-verilog) and [Lyra](docs/testing.md#lyra) describe how a build is named, the seeds and the judgment.

The kirimasim, Ghost, Icarus Verilog, Lyra and Xezim runners select all cases by default. See the
[testing guide](docs/testing.md#running-the-suite) for library/DPI settings,
Ghost profiles, test metadata, judgment rules and checks. `out/` is ignored
by Git; local results are not published automatically, while
[Nightly](#nightly-results) publishes its own runs on the `results` branch.

## Current results

Simulation matches and compiler rejections are different checks; [the result guide](docs/reading-guide.md#read-a-result) explains the labels and counts below.

The weekly hosted Regression that started on December 5, 2026 (UTC) at `2454c4c2` passed all 24 jobs. It covered 2,345 tagged ordinary checks, 20 command-line DPI checks and 26 regex-DPI variants with Verilator 5.054, using seeds 1 and 73 for runtime tests. The eight four-state cases are spec-only and were measured with pinned UVM in Ghost library mode. [Hosted Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/47581926426) · [Evidence assembly](docs/results.md#evidence-assembly)

The new 48-bit register predictor test matched at seeds 1 and 73 in separate Verilator 5.054 and Ghost library-mode runs. [Three-word read verification](docs/history.md#2026-12-04-three-word-register-reads-in-different-arrival-orders)

The RTL field-write test exposed a pinned-library mask difference in both simulators. The isolated UVM control preserved the adjacent byte. [RTL byte-mask verification](docs/history.md#2026-12-04-a-frontdoor-byte-mask-on-a-real-rtl-word)

Each row names the UVM release it was measured with; the first and the last rows used UVM 2020.3.2, the row of Ghost's bundled archive its own library, and every other row UVM 2020.3.1, the release pinned until December 13, 2026. The three rows of separate conditions had the same results with 2020.3.2, the same tests matching and differing, in a local run on the Mac on December 13.

| Simulator and library | Observed result |
| --- | --- |
| Verilator 5.054, UVM 2020.3.2, ordinary runner, before the switch (WSL2, December 12–13, the inputs of suite `ad860155`) | 2254 runtime matches at seeds 1/73 (on the switched suite, three of them are untagged); 95 expected compile rejections; 466 known differences; 3 failures. After the switch, two of the failures are recorded as differences of 2020.3.2 from the standard, and the third, whose helper lacked the three pure methods that 2020.3.2 adds, matches at seeds 1/73 in a local run. No full Regression has run with 2020.3.2 yet. [The switch](docs/history.md#2026-12-13-the-pinned-uvm-moves-to-202032) |
| Verilator 5.054, UVM 2020.3.1 (pinned until December 13), ordinary runner | 2250 runtime matches at seeds 1/73, two of them untagged; 95 expected compile rejections; 473 known differences |
| Verilator 5.054, UVM 2020.3.1 and 2020.3.2, original VPI HDL backend | Separate 38-case subset: 37 match both seeds; 1 differs |
| Verilator 5.054, UVM 2020.3.1 and 2020.3.2, VPI command-line bridge and its regex DPI | Separate 23-case subset: 20 match both seeds; 3 known differences |
| Verilator 5.054, UVM 2020.3.1 and 2020.3.2, listed ordinary fixtures with regex and command-line DPI | Separate 26-case subset: 26 match both seeds |
| kirimasim development build `da750929` (after 0.6.1), UVM 2020.3.1, [Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253) (December 11, ubuntu-24.04) | 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported across 2,826 inputs at suite revision `43d790df` |
| kirimasim development build `5fc42115` (after 0.5.0), UVM 2020.3.1, full source run | 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported across 2,826 inputs at suite revision `e80f62d1` |
| kirimasim 0.5.0 release `f4013f2c` (the commit "Release kirimasim 0.5.0"; the tag `v0.5.0` points to its descendant `ec31382c`), UVM 2020.3.1, full source run | 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported across 2,826 inputs at suite revision `761b6441` |
| kirimasim 0.4.1 development build `56bf484f`, UVM 2020.3.1, full source run | 2,158 runtime matches, 99 expected compiler rejections, 384 failures and 185 unsupported across 2,826 inputs at suite revision `e8b18aee` |
| kirimasim 0.4.0 release, UVM 2020.3.1, full suite | 99 expected compiler rejections, 2649 unsupported and 76 failures across 2824 inputs, assembled from local runs |
| iverilog-uvm `a5c63134`, UVM 2020.3.1, [Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48786147253) (December 11, ubuntu-24.04) | On both seeds 1 and 73: 2,244 runtime matches, 2 expected compiler rejections, 519 failures and 61 unsupported across 2,826 inputs at suite revision `43d790df` |
| iverilog-uvm `ab8fcba0`, UVM 2020.3.1, full run | On both seeds 1 and 73: 2,244 runtime matches, 2 expected compiler rejections, 519 failures and 61 unsupported across 2,826 inputs at suite revision `761b6441`. [Comparison](docs/results.md#icarus-verilog-and-lyra-comparison) |
| Icarus Verilog master `df626f7b`, UVM 2020.3.1, full run | 2,826 unsupported across the same 2,826 inputs; the UVM 2020.3.1 package stops at an unsupported construct |
| Icarus Verilog 13.0 (`v13_0`), UVM 2020.3.1, full run | 2,765 failures and 61 unsupported across the same 2,826 inputs; the UVM 2020.3.1 package stops at a syntax error |
| Lyra `3bdf49ae`, UVM 2020.3.1, full run | Once with the default seed, with a build made by `bazel build -c opt //:lyra`: 2,260 runtime matches, 99 expected compiler rejections, 400 failures and 67 unsupported across the same 2,826 inputs. [Comparison](docs/results.md#icarus-verilog-and-lyra-comparison) |
| Ghost, bundled UVM archive | 205 match and 872 fail at each seed in 1077 cases; 1749 unmeasured |
| Ghost, UVM 2020.3.1 (pinned until December 13) | 2,334 pass and 492 fail at each seed on the 2,826 inputs of December 4, with one revised diagnostic fixture remeasured separately. [Library-mode results](docs/ghost-dual-handoff.md#december-4-full-library-mode-sweep) |
| Ghost, UVM 2020.3.2 | 2,339 pass and 487 fail at each seed on the 2,826 inputs of `6f72b998`, December 14; 391 of the failures have a pinned-library cause. [Library-mode results](docs/ghost-dual-handoff.md#december-14-full-sweep-with-uvm-202032) |

The 61 unsupported in the iverilog-uvm and 13.0 rows are the tests with `:uvm_dpi: yes`, which are also among the 2,826 of master. `run_iverilog.py` does not run them and reports them as unsupported.

The ordinary evidence includes 327 runtime differences (326 first found at seed 1 and one found in a wider seed sweep), 141 simulation build failures
and five accepted illegal designs without runtime; [the detailed breakdown](docs/results.md#interpretation) explains API/declaration, macro and DPI categories and qualified premises.
The VPI rows measure cases already included in the ordinary row under different conditions, so do not add them to the suite total; see [the measurement scope](docs/results.md#current-snapshot).

Each known difference has one entry in [the cause record](coverage/known_causes.json), checked by `tools/known_causes.py`: 328 library, 65 interpretation, 21 simulator and 57 DPI-condition causes are assigned, and no entry is unclassified. Verilator matches two of them, the packer capacity tests, only through its own difference from IEEE 1800-2023, so they stay untagged. Each interpretation names the basis of its readings: 10 follow a declaration or a name as printed where another part of the standard indicates a misprint, one has the library following the printed text, and 54 are ambiguities of the text. One four-state test has an entry because the pinned library cannot satisfy it. For kirimasim, 2428 inputs measure a simulator against the standard and 398 have a pinned-library or interpretation difference; see [the causes of the known differences](docs/known-differences.md#causes-of-the-known-differences).

Every test also has a [kirimasim bring-up stage](docs/kirimasim-stages.md), recorded in `coverage/kirimasim_stages.json`: 1 test at stage 0, 1036 at stage 1 (minimal run_test), 102 at stage 2 (factory), 114 at stage 3 (config_db), 340 at stage 4 (sequence), 252 at stage 5 (TLM) and 981 at stage 6 (register layer). The 0.4.0 release encountered the unsupported `uvm_object_wrapper` construct at every stage, and no simulation fixture reached runtime in that release measurement. The current results by stage are in the [stage breakdown](docs/kirimasim-stages.md#current-kirimasim-records-by-stage) and, each night, in the [Nightly report](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#by-kirimasim-bring-up-stage).

The stage-0 package-import and report-server count fixtures produced identical normalized full output with kirimasim `d9d77154` and Verilator 5.054. The comparison includes normalization of both absolute and relative report paths. [Whole-output comparison](docs/results.md#whole-output-comparison)

Check also elaborates every test with the pinned `pyslang` release. The 91 exceptions are recorded with their reasons. The API census reports one unused declaration and 29 named only. [Exception record](coverage/slang_frontend.json) · [slang elaboration](docs/testing.md#slang-elaboration) · [API census](docs/requirements.md#api-census)

Every test begins with a comment that says what it checks and how its expected output follows from the cited clauses, and helpers hold one statement on each line, except `tests/uB/helpers81/report_macros81.svh`, which uses `` `__LINE__ `` and keeps its line layout. [Readability edits](docs/testing.md#readability-edits) explains how such an edit is shown to keep the code.

`known` and `unsupported` are not passes. An unmeasured input counts neither as a failure nor as a match. Ghost bundled results do not establish
results for the pinned library.

[Results and methodology](docs/results.md) gives the full execution conditions
and evidence scope. [Known differences](docs/known-differences.md) lists the
library limitations and spec-only tests. [Check](.github/workflows/check.yml)
runs tool, metadata, library, ledger, cause-record, report-declaration and bring-up-stage checks, the slang elaboration and the API census, and, for each push or pull request,
the tagged ordinary Verilator checks whose inputs changed plus one canary.
[Regression](.github/workflows/regression.yml) runs all 2347 tagged ordinary
checks and the 471 two-state spec-only tests in 20 shards, the twenty explicit command-line checks and the twenty-six
regex-DPI variants, manually and weekly; a manual run can be narrowed to directories under `tests/`. Check's ordinary Verilator job selects tagged tests; Regression records a spec-only test that differs as known, without failing, and keeps the merged record of a full run. Check also elaborates spec-only fixtures with slang. Ghost, the HDL runner, the official Icarus Verilog builds and Lyra are measured locally; kirimasim and iverilog-uvm are measured locally and every night by [Nightly](.github/workflows/nightly.yml), which also runs Xezim and publishes its results on the `results` branch. [Compare](.github/workflows/compare.yml), a manual workflow separate from Check and Regression, builds iverilog-uvm `ab8fcba0` from source and runs the 31 representatives on seeds 1 and 73.

## Documentation

Every guide has complete English and Japanese versions. Each page links to
its counterpart; commands and API identifiers retain their original spelling.

| Guide | English | 日本語 |
| --- | --- | --- |
| Reading order and explanations for a first visit | [Reading guide](docs/reading-guide.md) | [読み方ガイド](docs/reading-guide.ja.md) |
| Resuming development and remaining work | [Handoff](docs/handoff.md) · [Claude Code](docs/claude-code-handoff.md) | [ハンドオフ](docs/handoff.ja.md) · [Claude Code](docs/claude-code-handoff.ja.md) |
| Test format, execution and contributions | [Testing guide](docs/testing.md) | [テストと開発のガイド](docs/testing.ja.md) |
| Current measurements and methodology | [Results](docs/results.md) | [実行結果](docs/results.ja.md) |
| Draft scope, requirement links and coverage census | [Requirement ledger](docs/requirements.md) | [要求台帳](docs/requirements.ja.md) |
| Terminology | [Glossary](docs/glossary.md) | [用語集](docs/glossary.ja.md) |
| Behavior and fixture scope | [FAQ](docs/faq.md) | [FAQ](docs/faq.ja.md) |
| Library limitations and spec-only tests | [Known differences](docs/known-differences.md) | [既知差分](docs/known-differences.ja.md) |
| kirimasim bring-up stages, short sets and the language features of each stage | [kirimasim stages](docs/kirimasim-stages.md) | [kirimasimの立ち上げ段階](docs/kirimasim-stages.ja.md) |
| Development and measurement history | [History](docs/history.md) | [開発履歴](docs/history.ja.md) |
| Repository relationship and source attribution | [Provenance](docs/provenance.md) | [出典](docs/provenance.ja.md) |

## Plan

| Stage | Scope | Current state / target |
| --- | --- | --- |
| M0 | Fetcher, runners, metadata/tools checks, Check and smoke test | Infrastructure implemented |
| M1 | Core classes, policies, factory, phases and their graphs, objections, configuration and reporting | 1207 tests; reviewed two-tests-per-clause target open |
| M2 | Sequences, sequencers, TLM and callbacks | 649 tests; target open |
| M3 | Register layer (17–19, D.3, annex E) and shared API rules | 970 tests, including model API profiles under 1.4.2/1.4.3. Target open |
| M4 | Requirement ledger and coverage | In progress: 4217 AI drafts; 4217 requirements link to 2770 tests; denominator unapproved |

M1–M3 group the UVM test areas and M4 maps their requirements, as explained in [the stage definitions](docs/glossary.md#scope-and-coverage). The primary-citation census tracks the two-tests-per-clause target; [the counting explanation](docs/requirements.md#citations-requirements-and-execution-evidence) describes the additional review needed to establish independent checks of required behavior.

M1–M3 remain incomplete; [the milestone glossary](docs/glossary.md#scope-and-coverage) explains why starting M4 does not complete them. Further work covers sequence ownership/lifecycle,
default resources, callbacks and TLM 2 protocol/timing/socket combinations;
register allocation/lifecycle, memory packing/partial beats, error/policy/map/
prediction/frontdoor/callback/HDL and annex E combinations. Library annotations
need standard review. RTL protocol and timing coverage remain separate work.

## Reporting issues

Commercial simulator results, outputs and diagnostics are not used or accepted,
including third-party material, anonymized summaries, attachments and links.
Use the [posting policy](docs/faq.md#commercial-simulator-and-issue-reporting-policy)
and bilingual [Issue form](.github/ISSUE_TEMPLATE/report.yml). Describe expected
behavior using IEEE 1800.2-2020 clauses and an independent reproducer.

## The kirimasim series

This repository is part of the kirimasim series. [kirimasim's README](https://github.com/kurochan001/kirimasim#related-repositories) shows how the repositories relate, and [Revisions run together](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.md) lists the revisions that have been run with each other. [kirima-meta](https://github.com/kurochan001/kirima-meta) manages the revisions, builds and cross-repository reviews of the series' repositories, this one included ([managed repositories](https://github.com/kurochan001/kirima-meta/blob/main/SPEC.en.md#21-managed-repositories)); its [lock](https://github.com/kurochan001/kirima-meta/blob/main/manifest.lock.json) records the baseline combination.

| Repository | What it is |
| --- | --- |
| [kirimasim](https://github.com/kurochan001/kirimasim) | The SystemVerilog simulator |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | Conformance tests of IEEE 1800-2023 for simulators |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | Conformance tests of IEEE 1800.2-2020 (UVM) for simulators (this repository) |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | Regression testing from a verification plan, with Excel reports |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | Speed comparisons of SystemVerilog simulators by one written method |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | The sister project: a SPICE circuit simulator |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | The VPI bridge for mixed-signal simulation with kirimaspice |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | An FMI 3 co-simulation master |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | A handbook of LSI verification whose runnable examples also check kirimasim |
| [kurochan001/slang](https://github.com/kurochan001/slang) | The fork of slang that kirimasim builds its front end from |
| [kirima-meta](https://github.com/kurochan001/kirima-meta) | The meta repository that manages the revisions, builds and cross-repository reviews of the series |

## License

Apache License 2.0 with LLVM Exceptions (`Apache-2.0 WITH LLVM-exception`). [LICENSE](LICENSE) is the original text; [日本語参考訳](LICENSE.ja.md) is a
complete, non-authoritative translation. Source attribution and rights
handling are in [provenance](docs/provenance.md) and the
[testing guide](docs/testing.md#rights-and-sources).
