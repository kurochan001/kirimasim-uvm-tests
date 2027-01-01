# kirimasim-uvm-tests

We use AI to assist development. People decide specifications and acceptance. [AI policy](AI_POLICY.md)

[日本語](README.ja.md)

[Verification handoff](HANDOFF.md#english) · [Reading guide](docs/reading-guide.md) · [FAQ](docs/faq.md)

[![Check](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/check.yml/badge.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/check.yml)
[![Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml/badge.svg)](https://github.com/kurochan001/kirimasim-uvm-tests/actions/workflows/nightly.yml)
[![License: Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

### Use of commercial simulators and other commercial EDA tools

Commercial software licenses may restrict reverse engineering, use of a product to develop competing products, and publication of comparisons and evaluation results.

To avoid license violations, keep development independent and make verification reproducible, this project prohibits the following activities regardless of the license terms of any individual product.

- Running commercial simulators or other commercial electronic design automation (EDA) tools for the purpose of development, investigation, comparison, or verification within this project
- Comparing behavior, performance or results with those of these products
- Reverse engineering these products or investigating how they work internally
- Asking a third party to perform any of the above activities
- Using or posting output or diagnostics from these products

This prohibition also covers third-party results, anonymized excerpts and summaries. Sharing this material through file attachments or external links is also prohibited.

Base implementation and verification on published standards and specifications, minimal examples you create to reproduce the behavior, analytical solutions, independent reference models and [open-source tools approved by the project](docs/OPEN_SOURCE_TOOLS.md).

## Project overview

The badges show workflow status. See [what Check runs](#ci-scope) and [how many tests matched on each simulator](#nightly-results).

A simulator conformance test suite for IEEE 1800.2-2020, the Universal Verification Methodology (UVM). It targets
[kirimasim](https://github.com/kurochan001/kirimasim) and complements
[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests), which tests the IEEE 1800-2023 SystemVerilog language.

The suite supports **Accellera UVM 2020.3.2**. Local runs and CI use this release by default, as pinned in [`third_party/uvm.lock`](third_party/uvm.lock).

[Comparison with the two modes of Kirima UVM](docs/results.md#comparison-with-kirima-uvm) shows what changes when the simulator stays the same and the library changes.

See **[Problems found in the Accellera UVM reference implementation](docs/uvm-findings.md)** for the three issues we reported to Accellera, other findings, results by simulator and tests comparing UVM 2020.3.1 with 2020.3.2.

[Comparison with the 27 cases in Accellera uvm-tests PR #1](docs/accellera-pr1.md) maps each case to existing coverage, two new standard tests, compatibility and diagnostic checks, runner tests or exclusions.

If UVM is new to you, [the reading guide](docs/reading-guide.md#what-this-repository-tests) connects the simulator, library and test before you interpret the counts below.

Each test records the basis for its expectation in `:oracle:`. The `spec` tag refers to the cited standard. The `verilator@5.054` tag also records reproduction on the pinned release. [Standards and expectations](docs/glossary.md#standards-and-expectations)

> **The current suite contains 2,829 tests.** Across 22 chapter and annex directories, 2,729 tests run simulations and 100 check rejection of illegal designs.
> The Verilator tag covers 2,347 tests. The 482 spec-only tests include 474 two-state and eight four-state cases.
> [Two tests added on December 17](docs/accellera-pr1.md) check service selection on the first `uvm_init` call and the total and per-ID error counts. [A third, added on December 18](tests/uB/test_packer_byte_snapshot_preserves_payload_at_minimum_capacity.sv), checks that a byte array restores every byte up to the default packer capacity. The compatibility check and diagnostic example are outside this count.

**M4 is in progress.** All 4,218 [draft requirements](docs/requirements.md#counting-unit-and-scope-proposal) link directly to 2,773 tests. The other 56 tests serve as controls. Every test records AI review (`:spec_check: ai`). Human review remains open, including the [memory-walk interpretation](docs/faq.md#q134-how-is-the-memory-walk-algorithm-interpreted). Of the identifiers, 2,062 are partially decomposed and 445 have AI classifications. [None remain unassessed](docs/faq.md#q390-does-zero-unassessed-identifiers-mean-zero-remaining-work), but the scope and denominator still await approval. M1–M3 targets remain open.

## Nightly results

[Nightly](.github/workflows/nightly.yml) builds the latest `main` of [kirimasim](https://github.com/kurochan001/kirimasim), the UVM fork [iverilog-uvm](https://github.com/dsellerbrock/iverilog-uvm) and [Xezim](https://github.com/aionhw/xezim). It selects every standard test with UVM 2020.3.2 and DPI disabled. kirimasim uses its default seed. The other two require a match at both seeds 1 and 73. All three runners skip the 61 tests that require DPI and count them as unsupported.

**Nightly tests both libraries on kirimasim, iverilog-uvm and Xezim.** Each simulator’s first row uses Accellera UVM 2020.3.2. Rows marked `+ Kirima fix` use [Kirima UVM v2020.3.2-2](https://github.com/kurochan001/kirima-uvm/releases/tag/v2020.3.2-2) with [all fixes enabled](third_party/kirima-uvm-fix.lock) (`KIRIMA_UVM_FIX_ALL`). A row measured before the move to v2020.3.2-2 names v2020.3.2-1. Each pair shares a build, seeds, tests, expectations and a 900-second limit per test. The [paired comparison](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#kirima-uvm-fix-vs-accellera-uvm) lists tests that match with only one library. Kirima failures appear under “Other” without a cause assignment.

In the [December 30 comparison](docs/results.md#paired-nightly-results-on-december-30-2026), 299 Xezim tests matched only with Kirima fixes and ten only with Accellera. On iverilog-uvm with Kirima UVM v2020.3.2-1 in fix mode, all 2,768 attempted tests stopped at the [same package compilation error](docs/results.md#shared-compilation-error-on-iverilog-uvm). The other 61 tests required DPI.

The [January 1 development build on macOS](https://github.com/kurochan001/kirima-uvm/blob/7fbe950cee3cd540babb88d8bf55af1569995469/checks/n5.md) resolved the package error and recovered all ten Xezim cases. The chart below uses released libraries. See the [verification steps](HANDOFF-claude.md#english) and [tracking issue](https://github.com/kurochan001/kirimasim-uvm-tests/issues/5) for the next release.

[![Latest matches, test counts, failure totals and breakdowns, known differences and unsupported tests for each simulator](https://raw.githubusercontent.com/kurochan001/kirimasim-uvm-tests/results/charts/summary.svg?v=20261230-pairs)](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#readme)

**Each row shows that simulator's latest published result.** A [full Regression](.github/workflows/regression.yml) compares both libraries on Verilator’s 2,821 two-state tests with seeds 1 and 73. The [manual Lyra comparison](.github/workflows/lyra-comparison.yml) uses the default seed on x86-64 Linux. Earlier local measurements carry a `local` label. Dates, suite revisions and test counts can differ by row. Open the chart for [run conditions and trends](https://github.com/kurochan001/kirimasim-uvm-tests/tree/results#readme).

Matches include both expected runtime observations and expected compiler rejections. **Fail total** groups failures by their [recorded cause](docs/known-differences.md#causes-of-the-known-differences) at measurement time. The categories are Accellera UVM implementation, spec interpretation and other failures. Older records combine the first two. Other failures include unclassified and runner-dependent differences. A single [reported issue](docs/uvm-findings.md) can affect multiple tests. [Reading the report](docs/results.md#nightly)

## UVM progress

![All 31 representatives passed on December 4. On December 29, kirimasim 0.7.5 matched 2,376 of 2,829 tests with UVM 2020.3.2.](docs/images/uvm-bringup-progress.svg)

On December 4, 2026, kirimasim passed the [31 representatives](docs/kirimasim-stages.md#december-4-development-short-sets), including the [stage-0 package import](tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv), with UVM 2020.3.1. The 124 trials combined seeds 1 and 73 with the `vm` and `native` tiers. The [December 12 build](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/48952383796) also ran UVM 2020.3.2, which [became the pinned release on December 13](docs/history.md#2026-12-13-the-pinned-uvm-moves-to-202032).

In the [December 29 Nightly](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52419806595), **kirimasim 0.7.5 matched 2,376 of 2,829 tests (84.0%)**. These comprised 2,277 runtime matches and 99 expected compiler rejections. The cause record classifies the 392 failures as 325 UVM implementation differences and 67 spec interpretation differences. All 61 unsupported tests required DPI and were skipped. [Breakdown by stage](docs/kirimasim-stages.md#current-kirimasim-records-by-stage)

## Contents

The `unassessed` count records unfinished clause review, while `known` records a measured difference; [the progress guide](docs/reading-guide.md#read-coverage-and-progress) and [result definitions](docs/faq.md#q5-what-do-pass-fail-known-and-unsupported-mean) explain the two kinds of remaining work.

- [Nightly results](#nightly-results)
- [UVM progress](#uvm-progress)
- [Current scope](#current-scope)
- [Running the suite](#running-the-suite)
- [Current results](#current-results)
- [CI scope](#ci-scope)
- [Documentation](#documentation)
- [Plan](#plan), [reporting issues](#reporting-issues) and [license](#license)

## Current scope

Factory controls object creation and phases organize execution, while TLM carries transactions between components; [UVM building blocks](docs/glossary.md#uvm-building-blocks) and [TLM terms](docs/glossary.md#transaction-level-communication) introduce these names before the scope list.

- **M1: 1,210 tests (1,129 simulation, 81 elaboration).** Objects and policies,
  reporting, factory, hierarchy, phases, synchronization, configuration,
  recording, core services and typed utilities, including [static callback iterators](docs/faq.md#q397-do-the-new-primary-citations-complete-the-iterator-clauses) and [objection cancellation](docs/faq.md#q405-what-is-added-beyond-re-raising-during-drain) and [event delta waits](docs/faq.md#q419-what-do-the-event-delta-profiles-add) and [event cancellation/reuse](docs/faq.md#q422-what-do-the-four-cancellation-profiles-add).
- **M2: 649 tests (641 simulation, 8 elaboration).** Sequences and sequencers,
  request/response lifecycle, callbacks, [recording control](docs/faq.md#q413-what-do-the-recording-disable-profiles-add-beyond-a-flag-query) and [property data](docs/faq.md#q416-what-do-the-property-profiles-add-beyond-transaction-marks) and [independent payload unpack](docs/faq.md#q425-what-do-the-independent-unpack-streams-check), TLM 1 channels and selected TLM 2 transports, including [nested input/ref paths](docs/faq.md#q402-does-a-delay-reference-mean-an-endpoint-can-replace-the-callers-handle); F.2.3 port-role, F.2.4.2 state and F.2.4.3 sequence-library fixtures in uF count as M2 under the [milestone grouping](docs/glossary.md#scope-and-coverage).
- **M3: 970 tests (959 simulation, 11 elaboration).** Register, field, block,
  memory and virtual-register models; access paths, prediction, callbacks,
  coverage, allocation and built-in test sequences; D.3 fixtures in uD and model API profiles in u01 count as M3 under [the functional grouping](docs/faq.md#q381-why-do-profiles-under-the-same-u01-directory-use-three-milestones).

Fourteen RTL integration tests, counted in M1–M3 by their primary clause, run UVM components on small original RTL designs. Five connect a register-file design through clocking blocks, a configuration-database virtual interface, a register model with adapter and predictor, and an analysis-FIFO scoreboard. Five exercise testbench configurations with active and passive agents, parameterized virtual interfaces, independent clocks, reset with a phase jump, and a built-in register sequence on RTL. [Register-file tests](docs/faq.md#q434-what-do-the-rtl-integration-profiles-check) · [Testbench configurations](docs/faq.md#q455-what-do-the-testbench-shaped-tests-of-the-third-review-check)

Four further cases check clean updates, re-enabled mirror checking, reversed RTL responses with a retry, and an unmodeled byte during an individually accessible field write. [November 24 regression tests](docs/history.md#2026-11-24-state-changes-and-outstanding-requests) · [RTL frontdoor byte mask](docs/history.md#2026-12-04-a-frontdoor-byte-mask-on-a-real-rtl-word)
Eight four-state tests (`:fourstate: yes`) check X and Z values in typed events, configuration, resources, TLM FIFOs, pools, queues, recording and field-macro copies. They are spec-only because the two-state oracle cannot represent X or Z, and [the four-state section](docs/testing.md#four-state-paths) lists the paths that the standard leaves unspecified.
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
severity difference and two retain regular-expression differences. The [command-line runner](docs/testing.md#verilator-command-line-subset) supplies that bridge; ordinary runs leave it unlinked. Twenty-nine ordinary fixtures are also rerun under that DPI condition by [the regex-DPI runner](docs/testing.md#verilator-regex-dpi-variants).

Expected results follow the cited standard, and normative expectations remain when a simulator/library combination differs. The SystemVerilog language itself belongs to kirimasim-tests.

Test counts and clause citations are not a reviewed requirement-coverage
percentage. M4 provides a primary-citation census and explicit requirement links;
normative decomposition and denominator approval remain open. See the
[requirement ledger guide](docs/requirements.md) and [FAQ](docs/faq.md).

## Running the suite

Start with one ordinary-runner test to check your setup; [the first-run notes](docs/reading-guide.md#before-the-first-run) explain prerequisites and seeds, and [choosing a runner](docs/reading-guide.md#choose-an-execution-condition) explains when a separate backend is needed.

Use Python 3.12 or later. The fixed-release oracle requires Verilator 5.054, a C++ toolchain, make and the z3 solver, which Verilator models call for constrained randomization. Run from the repository root:

```sh
python3 tools/fetch_uvm.py
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-smoke.json tests/u09/test_common_phases_run_in_order.sv
```

The fetcher downloads the pinned Accellera UVM 2020.3.2 library from accellera.org and checks it; install the simulator and build tools separately as described in [the environment FAQ](docs/faq.md#q2-what-do-i-need-and-where-does-uvm-come-from). The smoke command selects one test.
To see what that case checks, [follow the worked example](docs/reading-guide.md#follow-one-test-through-the-files) from its source to its expected output and requirement.
The saved JSON lists each case's judgment; [an example for opening it](docs/reading-guide.md#open-the-result-json) shows how to read it. If it reports a difference, [Trace a difference](docs/reading-guide.md#trace-a-difference) shows how to locate the checked expectation and execution conditions.

Run all 2,347 Verilator-tagged tests (2,252 runtime checks and 95 expected compiler rejections) with this command.

```sh
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator.json
```

Add `--all` to run all 2,821 two-state tests, including the 474 spec-only cases.
A mismatch in a spec-only test is recorded as `known`. A mismatch in a tagged test fails the command. `-j` controls concurrent tests and `--build-jobs` controls C++ jobs within each build; [Q13](docs/faq.md#q13-why-is-compilation-heavy-and-what-do-the-two-job-options-control) explains the build cost.
Each runtime model is built once and run in a fresh process for each seed.
All Verilator models use `--timescale 1ns/1ps`; [Time unit and report declarations](docs/testing.md#time-unit-and-report-declarations) explains the permitted default-server `UVM_ERROR`/`UVM_FATAL` lines and their clause basis.

For kirimasim, replace `/path/to/kirimasim` with the executable path. The example uses the Nightly default seed and 900-second limit per test, including compilation. Omitting `--timeout` gives a 300-second limit. [Runner options and result files](docs/testing.md#running-the-suite)

```sh
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim --timeout 900 -j 8 \
  --json out/kirimasim.json
```

A full run exits with code `1` if any test fails or is unsupported. The 61 skipped DPI tests count as unsupported. After the run, inspect the results by stage.

```sh
python3 tools/kirimasim_stages.py summary --results out/kirimasim.json
```

To follow kirimasim stage by stage, pass a short set instead, such as `$(python3 tools/kirimasim_stages.py short --upto 1)`; [the short sets](docs/kirimasim-stages.md#short-sets) list the representatives of each stage.

For comparison, `tools/run_iverilog.py` runs the Icarus Verilog builds (the UVM fork iverilog-uvm and the official ones), `tools/run_lyra.py` runs Lyra and `tools/run_xezim.py` runs Xezim. [Icarus Verilog](docs/testing.md#icarus-verilog), [Lyra](docs/testing.md#lyra) and [Xezim](docs/testing.md#xezim) describe how a build is named, the seeds and the judgment.

The kirimasim, Icarus Verilog, Lyra and Xezim runners select all cases by default. See the
[testing guide](docs/testing.md#running-the-suite) for library/DPI settings,
test metadata, judgment rules and checks. `out/` is ignored
by Git; local results are not published automatically, while
[Nightly](#nightly-results) publishes its own runs on the `results` branch.

## Current results

### Measurements as of December 29, 2026

The [report on that date](https://github.com/kurochan001/kirimasim-uvm-tests/blob/db684148df8074f93ec33329783220bda065092a/README.md#latest-results-per-simulator) gives the latest record for each simulator. **The first three rows cover the same 2,829 tests.** Measurement dates and conditions vary by row. See the [Nightly chart](#nightly-results) for subsequent results.

| Simulator | Date (UTC) | Tests | Matches | Runtime / rejection | Fail | Known | Unsupported |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| kirimasim 0.7.5 `4e16e400` | 12-29 | 2,829 | 2,376 | 2,277 / 99 | 392 | 0 | 61 |
| iverilog-uvm `998f5bd2` | 12-29 | 2,829 | 2,254 | 2,252 / 2 | 514 | 0 | 61 |
| Xezim 0.11.8 `8138069b` | 12-29 | 2,829 | 2,291 | 2,271 / 20 | 477 | 0 | 61 |
| Verilator 5.054 | 12-27 | 2,821 | 2,351 | 2,256 / 95 | 0 | 470 | 0 |
| Lyra `3bdf49ae` | 12-05 | 2,826 | 2,359 | 2,260 / 99 | 400 | 0 | 67 |

- **Nightly** ran suite `d70d4cfe` with Accellera UVM 2020.3.2 and DPI disabled. kirimasim used its default seed. For iverilog-uvm and Xezim, a match required both seeds 1 and 73.
- **Verilator** ran the [full Regression](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52007844570) at `8af47fc7`, before nine [report declarations](docs/testing.md#time-unit-and-report-declarations) were added. It excluded the eight four-state tests. With UVM 2020.3.2 and runtime seeds 1 and 73, all 2,347 tagged tests and four spec-only tests matched. [Why 470 cases were known differences](docs/results.md#current-snapshot)
- **Lyra** ran locally at `2c0bff25` with UVM 2020.3.1 and its default seed. The [comparison with official Icarus Verilog](docs/results.md#icarus-verilog-and-lyra-comparison) covers different builds from the iverilog-uvm fork above.

Matches exclude `known` and `unsupported` results. Unmeasured tests count as neither matches nor failures. A match rate alone cannot establish conformance. [Earlier measurements and alternate conditions](docs/results.md#current-snapshot) include VPI and DPI checks that rerun existing tests under different conditions, so their counts stay outside the suite total.

### Current tests and known differences

The [test breakdown](docs/images/test-partition.svg) covers the current 2,829 tests. The [cause record](coverage/known_causes.json) classifies the 474 spec-only two-state tests into 329 pinned-library, 67 spec interpretation, 21 simulator and 57 DPI-condition cases. By kind, these are 328 runtime checks, 141 build failures and five accepted illegal designs. The runtime checks include [three packer capacity tests](docs/uvm-findings.md#regression-tests-for-the-three-reports).

One of the eight four-state cases also has a pinned-library difference. `python3 tools/known_causes.py summary` separates the 397 library or interpretation cases from the 2,432 that measure simulator behavior. These categories describe the tests. Actual failures vary by simulator and run conditions. [Causes of the known differences](docs/known-differences.md#causes-of-the-known-differences)

Each test has a [bring-up stage](docs/kirimasim-stages.md#how-a-test-gets-its-stage) based on the UVM features it uses. Stage 0 (`uvm_pkg`) has one test, stage 1 (`run_test`) has 1,038, stage 2 (factory) 103, stage 3 (`config_db`) 114, stage 4 (sequence) 340, stage 5 (TLM) 252 and stage 6 (register layer) 981. [Representative tests by stage](docs/kirimasim-stages.md#short-sets) · [Whole-output comparison](docs/results.md#whole-output-comparison)

## CI scope

[Workflow diagram](docs/images/ci-workflows.svg) · [Detailed run conditions](docs/results.md#continuous-integration)

| Workflow | Trigger | Scope |
| --- | --- | --- |
| [Check](.github/workflows/check.yml) | Push to `main`, PR, manual | Tools, ledger, metadata, slang elaboration of every test and API census. Verilator runs one fixed canary and selects tagged tests, the compatibility check and the diagnostic example when their inputs change. |
| [Regression](.github/workflows/regression.yml) | Weekly, manual | A full run splits 2,821 two-state tests across 20 shards and runs 20 command-line checks and 29 regex-DPI variants in separate jobs. A manual directory filter limits ordinary checks to tagged tests. |
| [Nightly](.github/workflows/nightly.yml) | Daily, manual | Runs the standard suite on three simulators and publishes the report and charts on `results`. |
| [Measure](.github/workflows/measure.yml) | Manual | Measures up to 30 paths matching `tests/*/test_*.sv` with Verilator, regardless of tag. |
| [Compare](.github/workflows/compare.yml) | Manual | Runs the 31 representatives on iverilog-uvm `ab8fcba0` with seeds 1 and 73. |

To rerun the two files in `tests/compat/`, use the [local commands](docs/accellera-pr1.md#running-the-additions). Regression selects zero tests for `directories=compat`, and Measure excludes both filenames.

Check's Verilator [selection](tools/ci_select.py) falls back to the canary alone if the base is unknown, a shared input changes or more than 30 checks are affected. The slang job includes spec-only tests and documents [91 exceptions](coverage/slang_frontend.json). The [API census](docs/requirements.md#api-census) reports one unused declaration and 29 used by name only.

## Documentation

[Open-source tools and approved uses](docs/OPEN_SOURCE_TOOLS.md)

Every guide has complete English and Japanese versions. Each page links to
its counterpart; commands and API identifiers retain their original spelling.

| Guide | English | 日本語 |
| --- | --- | --- |
| Reading order and explanations for a first visit | [Reading guide](docs/reading-guide.md) | [読み方ガイド](docs/reading-guide.ja.md) |
| Resuming development and remaining work | [Handoff](docs/handoff.md) · [Claude Code](docs/claude-code-handoff.md) | [ハンドオフ](docs/handoff.ja.md) · [Claude Code](docs/claude-code-handoff.ja.md) |
| Test format, execution and contributions | [Testing guide](docs/testing.md) | [テストと開発のガイド](docs/testing.ja.md) |
| Current measurements and methodology | [Results](docs/results.md) | [実行結果](docs/results.ja.md) |
| Reports to Accellera and other findings | [UVM library findings](docs/uvm-findings.md) | [UVM ライブラリで発見した問題](docs/uvm-findings.ja.md) |
| Mapping of the 27 cases in Accellera uvm-tests PR #1 | [PR #1 comparison](docs/accellera-pr1.md) | [PR #1 との比較](docs/accellera-pr1.ja.md) |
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
| M1 | Core classes, policies, factory, phases and their graphs, objections, configuration and reporting | 1,210 tests; reviewed two-tests-per-clause target open |
| M2 | Sequences, sequencers, TLM and callbacks | 649 tests; target open |
| M3 | Register layer (17–19, D.3, annex E) and shared API rules | 970 tests, including model API profiles under 1.4.2/1.4.3. Target open |
| M4 | Requirement ledger and coverage | In progress. All 4,218 AI drafts link directly to 2,773 tests. The denominator awaits approval. |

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
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | UVM library based on Accellera 2020.3.2. This suite [compares its compatible and fix modes](docs/results.md#comparison-with-kirima-uvm) |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | Regression testing from a verification plan, with Excel reports |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | Analysis of uncovered points using kirimasim results and code coverage |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | Bounded model checker forked from InFormal |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | Bounded model checker built with slang and Z3 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | Shared tests for the two checkers and counterexample replay in kirimasim |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | VS Code extension for creating verification environments, running checks and viewing results |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | Speed comparisons of SystemVerilog simulators by one written method |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | The sister project: a SPICE circuit simulator |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | The VPI bridge for mixed-signal simulation with kirimaspice |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | An FMI 3 co-simulation master |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | A handbook of LSI verification whose runnable examples also check kirimasim |
| [kurochan001/slang](https://github.com/kurochan001/slang) | The fork of slang that kirimasim builds its front end from |
| [kirima-meta](https://github.com/kurochan001/kirima-meta) | The meta repository that manages the revisions, builds and cross-repository reviews of the series |

The managed projects also include `kirimasim-uvm-template`, a UVM environment template used by `kirimasim-uvm-builder` in a browser and `kirimasim-vscode` in the editor. [Series diagram and links to all repositories](https://github.com/kurochan001/kirimasim#related-repositories)

## License

Apache License 2.0 with LLVM Exceptions (`Apache-2.0 WITH LLVM-exception`). [LICENSE](LICENSE) is the original text; [日本語参考訳](LICENSE.ja.md) is a
complete, non-authoritative translation. Source attribution and rights
handling are in [provenance](docs/provenance.md) and the
[testing guide](docs/testing.md#rights-and-sources).
