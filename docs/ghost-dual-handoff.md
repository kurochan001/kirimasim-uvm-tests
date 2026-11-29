# Ghost dual-mode verification handoff

[日本語](ghost-dual-handoff.ja.md) · [Handoff index](../HANDOFF.md#english) · [README](../README.md)

On November 27, 2026, Ghost completed all 11,176 trials across the 2,794 tests at suite revision `6a75c747`. Both library and bundled mode used the same fixed build and seeds 1 and 73. [Verification summary (local)](../out/ghost-dual-20261127-073024.RQI6Dl/verified-summary.json)

Routine Ghost regression runs use the pinned library profile. The bundled steps below document how to reproduce the historical results manually. [Testing guide](testing.md#ghost)

![Choose the pinned UVM profile for routine regression and the bundled profile to reproduce earlier bundled runs manually.](images/ghost-modes.svg)

## Verification after the fixes

On November 28, all 92 reproducer trials verified the fixes for the 43 reported issues. Of the 45 original tests, 44 passed on both seeds 1 and 73. The remaining test emitted its intended UVM error. Its expected exit code was 0, and the simulator returned 2 to reflect the reported error. [Issue-by-issue verification (local)](../out/ghost-fix-verification-20261128-010942.LLeYu6/issue-repro-results.json) · [Original tests (local)](../out/ghost-fix-verification-20261128-010942.LLeYu6/issue-original-results.json)

All 2,794 library-mode verdicts matched the earlier run. Each seed had 2,311 passes and 483 failures. [Comparison (local)](../out/ghost-fix-verification-20261128-010942.LLeYu6/comparison.json) · [Seed 1 (local)](../out/ghost-fix-verification-20261128-010942.LLeYu6/pinned-1.json) · [Seed 73 (local)](../out/ghost-fix-verification-20261128-010942.LLeYu6/pinned-73.json)

The current library-mode baseline combines 2,791 matching input fingerprints from that full run with twenty-four targeted measurements on the same binary and seed profiles. Both seeds have 2,324 passes and 491 failures. The RAND, RANDC, ITEM and USER sequence-library tests, the four adapter tests, three sequencer tests, the stale-descriptor reservation test and the revised silent barrier fixture pass. The TLM2 terminator and low-history GREEDY fixtures retain their documented differences. The report-handler action reset test reproduces a pinned UVM difference at both seeds. The cancellation-after-grant test crashed in the November 28 build at both seeds. The baseline build fails the new cancellation-during-poll test and repeats TRY_NEXT_BLOCKED in the bounded replay. The newer build reaches the same pinned-library flag difference as Verilator. Both engines reach the pinned-library guard in the unbound library test. Both drop the repeated half of the two-byte enable pattern, disable all four bytes when the mask is empty, and enable all four stored bytes on the short read. The wide-register predictor also uses the last beat's byte enables in both engines. Both reproduce the pinned manager releasing a region still used by a virtual register array. For the next comparison, use the assembled records and compare matching input fingerprints within each seed. [Item delivery test](history.md#2026-11-28-sequence-library-member-item-delivery) · [Seed 1 baseline (local)](../out/mam-active-vreg/ghost-current-1.json) · [Seed 73 baseline (local)](../out/mam-active-vreg/ghost-current-73.json) · [Action reset measurement](history.md#2026-11-28-report-handler-reset-and-pair-actions) · [ITEM mode test](history.md#2026-11-28-direct-delivery-in-item-mode) · [USER mode test](history.md#2026-11-28-user-mode-selector-and-member-delivery) · [RANDC mode test](history.md#2026-11-29-randc-mode-cycles-and-delivery) · [Cancellation after grant](history.md#2026-11-29-cancellation-after-grant-and-driver-recovery) · [Partial-byte write conversion](history.md#2026-11-29-partial-byte-write-conversion)

On November 29, eight targeted library-mode trials confirmed the fix for the cancellation crash. Eight standalone trials confirmed the related await fix. [Cancellation fix verification](history.md#2026-11-29-sequencer-cancellation-fix-verification) · [Library start without a sequencer](history.md#2026-11-29-sequence-library-start-without-a-sequencer)

A later November 29 build passed 11 of the 15 changed fixtures at both seeds. Four reproduced their recorded library or interpretation differences. The earlier cancellation prototype exposed a class-member wait that resumes after a sibling's `#0`. The standalone reproducer is filed as sukimasim #4011. [Triage and reproducer](history.md#2026-11-29-recent-ghost-failure-triage)

The #4011 fixes pass their standalone checks. The separate nested-fork ordering discrepancy filed as #4026 also passed after its fix, including the earlier cancellation prototype and the current UVM fixture. The 24 retrials used a newer Ghost build than the full comparison baseline. [#4011 follow-up](history.md#2026-11-29-nested-fork-wait-after-the-ghost-fix) · [Fix verification](history.md#2026-11-29-nested-fork-wait-fix-verification) · [Empty byte enables](history.md#2026-11-29-empty-byte-enables-in-bus2reg)

## November 27 full-suite results

- **Library mode with pinned Accellera UVM 2020.3.1** had 2,311 passes and 483 failures per seed. Of the failures, 480 matched the previous findings. The call traces and exit codes for three backdoor tests matched Verilator 5.054 after the fix. The tests still fail because the pinned UVM library does not write back the transformed values. [Evidence for the pinned-library behavior (local, Japanese)](../out/library-retest-20261126/STATUS.ja.md#既存台帳を使った差分確認)
- **Bundled mode** had 618 passes and 2,176 failures per seed. The first difference and exit status are recorded for each failure. Individual causes remain unresolved for 1,915 tests. [Per-test triage (local)](../out/ghost-dual-20261127-073024.RQI6Dl/triage-index.json)
- **43 issues were filed**, 42 for bundled mode and one for library mode. All 43 were closed when checked at 22:07 JST on November 27. [Issue and reproducer index (local)](../out/ghost-dual-20261127-073024.RQI6Dl/issued.json)

## Reproducing the historical comparison

1. Use the issue index to find the fixes and minimal reproducers. Freeze the executable, DPI library, UVM library, and per-seed profiles for the next run. Save the new measurements to a separate location. [Running Ghost](testing.md#ghost)
2. Run the minimal reproducers in the affected mode with seeds 1 and 73. For library mode, fetch `19` into a local variable named `value` with `config_db#(int)::get()`. Verify that `value` stays `19` after a failed `config_db#(bit)::get()` that takes a separate variable. For bundled mode, start with the field macro comparison regression and the `typedef`-aliased callback specializations. Both also have passing controls on an older build. [Issue index (local)](../out/ghost-dual-20261127-073024.RQI6Dl/issued.json)
3. Run the full suite in both modes. Compare matching input fingerprints within each mode and seed. Prioritize pass-to-fail changes and check the first changed observation, exit status, and execution conditions. For compile-rejection tests, check that the diagnostic identifies the intended error. [Verdicts and input fingerprints](results.md#evidence-assembly)
4. Use `triage-index.json` to pick bundled cases whose causes remain unresolved. Check the existing issue history and library-mode observations, then reduce the differences to minimal reproducers. [First observations and exit statuses (local)](../out/ghost-dual-20261127-073024.RQI6Dl/failure-observations.json)

## Saved evidence and related release

The Git-ignored `out/ghost-dual-20261127-073024.RQI6Dl/` directory holds four mode-and-seed result files, the full `attempts.jsonl` log, standalone examples under `repro/`, and targeted runs under `probes/`. On another checkout, use the tracked runner and authorized local configuration to resume measurements. Use the Ghost alias in public records and keep executable details, profiles, and raw diagnostics local. [Ghost results and configuration](testing.md#ghost)

The related `kirimasim` v0.3.0 release was published on November 26 at 22:23 UTC. At the time of verification, remote `main` was at `b1ad0cb9` and the release tag pointed to `f0abaff2`. [v0.3.0 release](https://github.com/kurochan001/kirimasim/releases/tag/v0.3.0) · [Verified main commit](https://github.com/kurochan001/kirimasim/commit/b1ad0cb96a408893f99c78f2131f8e430f37b82a)
