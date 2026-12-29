# Testing and contribution guide

[日本語](testing.ja.md) · [README](../README.md) · [FAQ](faq.md)

This guide describes the current test format, library setup, runners and contribution rules.
Current counts and scope are in the [README](../README.md); measurement details are in
[results](results.md), and earlier work is in [history](history.md).

For a first run, go to [Running the suite](#running-the-suite); for a test header, go to [Metadata](#metadata), and use [the file walkthrough](reading-guide.md#follow-one-test-through-the-files) before the specialized helper examples.

## What the suite checks

The simulator runs the language and the UVM library supplies the tested classes; see [What this repository tests](reading-guide.md#what-this-repository-tests) for their roles.

- **Subject:** whether a simulator runs the UVM library so that the results
  are those IEEE 1800.2-2020 sets: the order of the phases, the end of a phase
  by objections, factory overrides, config_db lookups, sequences and
  sequencers, TLM connections, the register layer and so on.
- **Ground of an expected result:** a clause of 1800.2-2020, cited in `:lrm:`.
  A comment at the top of each test says, in our own words, what it checks; no
  text of the standard is copied.
- **Library:** the Accellera UVM library, release 2020.3.2, pinned by
  `third_party/uvm.lock` (see "The UVM library"); until December 13, 2026, it
  was release 2020.3.1. Its `DEVIATIONS.md` lists
  three places where the library differs from the standard (18.2.3.4,
  18.4.3.6 and 13.1.5.1). No expected result depends on them; a test that has
  to touch one records the difference.
- **Out of scope:** the SystemVerilog language itself (kirimasim-tests),
  teaching material for UVM, performance, generators of register models, and
  vendor extensions.

## Layout

The `uNN` directory identifies a standard chapter, while M1–M4 identify development stages; [the scope glossary](glossary.md#scope-and-coverage) explains how these groupings relate to requirements.

```text
tests/uNN/<name>.sv          a test with metadata; NN is the chapter of 1800.2
tests/uNN/<name>.expected    its expected observed lines
tests/u01/                  cross-API common rules
tests/uB/, uC/, uD/          annex tests: macros, configuration, callbacks
tests/uE/                   built-in register/memory test sequences
tests/uF/, uG/              string utilities and command-line queries
tests/compat/                compatibility and diagnostic checks outside the inventory
docs/testing*.md            test format, execution and contribution rules
docs/results*.md            current measurement conditions and evidence
docs/requirements*.md       draft scope, requirement mapping and census
coverage/*.json             versioned scope, requirements, assessments, test index, known-difference causes, kirimasim stages,
                            report declarations, the slang record and the API census
docs/provenance*.md         related repositories and source attribution
docs/glossary*.md            terminology
docs/faq*.md                 common questions
docs/known-differences*.md   current limitations and spec-only expectations
docs/kirimasim-stages*.md   kirimasim bring-up stages, short sets and language features
docs/uvm-findings*.md        reports to Accellera and other library findings
docs/handoff*.md            development handoff and restart workflow
docs/history*.md             earlier increments and measurements
third_party/uvm.lock         the pinned library: release, source, commit, digest
third_party/uvm/<version>/   the library itself, fetched, not committed
tools/fetch_uvm.py           fetches the library and checks its digest
tools/uvm_common.py          how a test is compiled with the library, what is observed
tools/run_kirimasim.py       runner for kirimasim
tools/run_verilator.py       runner for Verilator
tools/run_ghost.py           private-profile runner under the public alias Ghost
tools/run_verilator_hdl.py   Verilator runner for the VPI HDL subset, with tools/uvm_hdl_vpi.cpp
tools/run_verilator_cmdline.py  Verilator runner for the command-line subset, with tools/cmdline_backend/
tools/run_verilator_regex.py Verilator runner that reruns listed fixtures with the regex DPI
tools/run_iverilog.py        comparison runner for Icarus Verilog and iverilog-uvm
tools/run_lyra.py            comparison runner for Lyra
tools/run_xezim.py           comparison runner for Xezim
tools/run_with_uvm.py        runs a runner with another locked UVM release
tools/suite_results.py       judgment and result JSON, copied from kirimasim-tests
tools/lint_metadata.py       checks of the metadata and the form of the tests
tools/requirements.py        validates and inventories the draft requirement ledger
tools/known_causes.py        checks and summarizes the causes of the known differences
tools/kirimasim_stages.py    checks the kirimasim stages and prints the short sets
tools/uvm_reports.py         checks the declarations of the UVM_ERROR and UVM_FATAL lines a test may print
tools/api_census.py          counts the tests that use each declaration the library marks with a clause
tools/slang_elaborate.py     elaborates every test with slang against coverage/slang_frontend.json
tools/full_output.py         saves whole outputs and compares two sets, apart from the verdicts
tools/code_identity.py       checks that a readability edit keeps the code, moves fingerprints
tools/merge_seeds.py         merges the records of one build with different seeds
tools/merge_parts.py         merges the records of disjoint parts of one run
tools/results_history.py     keeps the Nightly history and draws its report
tools/results_ratchet.py     lists the tests that matched in the previous run and no longer do
tools/ci_select.py           selects the changed or sharded tagged checks for CI
tools/ci_baseline.py         finds the newest verified ancestor of HEAD for a push Check
tools/verilator_release.py   warns when Verilator has a newer release than the pinned one
tools/slang-requirements.txt the pinned pyslang of the slang check, with hashes
tools/sv_lifetimes.py        lexical guard for initialized procedural locals
tools/clauses_1800_2.txt     clause numbers of 1800.2-2020 (numbers only)
tools/UPSTREAM               where the copied tool comes from, and what changed
```

Shared `.svh` headers supply fixture code included by a test, rather than separately counted cases, and changes to those helpers require [reviewing every affected input and mapping](requirements.md#updating-a-test-or-mapping).

## Test format

A test pairs observed behavior with an independently derived expectation; [Standards and expectations](glossary.md#standards-and-expectations) explains the oracle and expected-output terms used below.

### Example

The block below shows only a metadata header; [the complete smoke-test source](../tests/u09/test_common_phases_run_in_order.sv) also contains the classes and top module needed to run it.

An override lets a test subtype supply a callback or observation method; [the code-notation glossary](glossary.md#reading-code-notation) explains handles, method calls and type parameters used in the full source.

```systemverilog
/*
:name: test_common_phases_run_in_order
:description: the common phases run in their order, each bottom-up function phase calls the child before its parent, and the run phase lasts while an objection is raised (IEEE 1800.2-2020 Section 9.8.1)
:tags: u09 uvm
:type: simulation
:lrm: 1800.2-2020 9.8.1 9.5 9.6 9.7 10.5.1
:uvm: 2020.3.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:args: +UVM_TESTNAME=t
:expected_exit: 0
:expected_stdout: @test_common_phases_run_in_order.expected
*/
```

The fixture is the test's setup and observers, and a helper is supporting code or data; [the execution glossary](glossary.md#execution-and-result-records) explains these terms before the specialized examples below.

Each helper note below describes setup for a particular test family; for a first test, continue to [metadata](#metadata) and [the observation rules](#what-is-observed) before using those specialized fixtures.

The memory/FIFO increment declares two isolated helper directories:
[listed-API setup](../tests/u18/helpers63/fifo_frontdoor_fixture63.svh) and
[pinned build control](../tests/u18/helpers63_initialized/fifo_initialized_fixture63.svh).
Each opting-in source names its helper in `:files:`; directory contents enter
its input fingerprint. Changing a helper requires remeasurement of every
dependent input. The initialized variant is control-only in the ledger and
does not pass an input under the constructor/configure-only premise.

Core-service declarations likewise keep [listed-only bodies](../tests/uF/helpers64/core_method_bodies64.svh)
and [explicit extra-hook bodies](../tests/uF/helpers64_decl_control/core_decl_control_bodies64.svh)
in separate declared directories. The complete extra-hook input is control-only.
The 26 omission inputs use that hook only to isolate one selected missing pure
method; their final diagnostics must identify that method without another
missing-method error. An unrelated compile rejection cannot pass the oracle.

Field-macro inputs keep literal collection-type arguments and PACK-only flags
separate from element-enum and explicit-UNPACK controls. Each variant has its
own fingerprint and expectation file; control passes do not replace direct
premises. The const-ARG input is an illegal compiler check without runtime.
Compatible packing roundtrips do not prescribe stream encoding or independently
certify every one-way suppression condition.

The [original field-access helper](../tests/u18/helpers66/field_access_fixture66.svh) supplies isolated frontdoor route
buffers and backdoor storage; it is not actual HDL or map-alias coherence
evidence. Physical neighbor values deliberately differ from model resets.
Callback-driven map changes and explicit initial-map controls retain distinct
premises. Any helper change requires new measurements for all dependent inputs.
Separate post rows cannot pass a complete trace with a pre-order difference.
Never reuse a superseded seed log under a current input fingerprint.

The [protection helper](../tests/u18/helpers67/protection_fixture67.svh) uses
original per-register frontdoor/backdoor storage and two byte fields. Callback
guard tests observe ERROR presence, failing status, zero transfers and retained
storage without requiring exact diagnostic text or counts. Opposite directions
and removal histories have separate observations. Rejected read data is not
prescribed. Post-predict distinguishes direct from successful read/write kinds.
Use literal display formats for tagged observation rows; a packed concatenation
is an integral expression. Remeasure all dependent inputs after helper changes.

The [recording helper](../tests/uB/helpers68/recording_fixture68.svh) observes
declared recorder hooks through live transaction handles. Printed three-argument
attributes and four-argument compatibility controls have separate identities.
The six extension-tolerant inputs are control-only; direct small-field API and
enumN controls also have their own direct duties. Scalar macro directions use
public APIs independently and preserve a seven-bit trailer; no raw stream
layout or universal size/error behavior is inferred. See [macro interpretation
and controls](faq.md#recording-and-scalar-macro-conditions) before changing a premise.

The [traversal helper](../tests/uF/helpers69/traversal_fixture69.svh) supplies
original nodes, typed visitors and complete interface bodies. Actual builtin
adapters supply traversal; original bodies only expose declared dispatch or
delegate to that public implementation. Constructor wrappers invoke the actual
base with the selected omitted/explicit argument form. Dependent-default and
explicit-type inputs remain distinct; see [the traversal FAQ](faq.md#traversal-declarations-and-defaults)
before interpreting a type, name or compiler result.

The [virtual-query helper](../tests/u18/helpers70/vreg_query_fixture70.svh)
supplies original block/memory/map setup without storage-transfer handlers.
Explicit dynamic implementation avoids the separately known omitted-memory
resize premise. Region identity uses the sole manager reservation, not its
known owner getter. Gated report observations preserve severity without exact
vendor wording/counts. Constructor/getter chains, literal overview bases and
object-base controls stay qualified; see [the query FAQ](faq.md#virtual-register-queries-and-declaration-boundaries).

The [field-constructor helper](../tests/u18/helpers71/vreg_field_constructor71.svh)
uses factory-created original subtypes and captures the public name immediately
after the actual super.new call. Its captures do not assert a general factory
post-creation naming policy. Dedicated global-pool inputs call the actual static
API after explicit seeding; printed pool receivers remain separate from item
prose and live-state/wait controls. The corrected legacy input keeps its body
and oracle, but its new primary citation needs fresh evidence. See [the lookup
and mapping FAQ](faq.md#dedicated-global-lookups-and-mapping-corrections).

The [recorder-link helper](../tests/u16/helpers72/recorder_link_fixture72.svh) supplies original
in-memory database/stream/recorder callbacks. The error window surrounds only
establish_link after public state checks, and the original catcher terminates
without assuming recovery. This is not external recording-database validation;
see [the lifetime FAQ](faq.md#recorder-link-lifetime) for the close/free boundary.

The [canonical bus helper](../tests/u19/helpers73/busop_fixture73.svh) records actual
reg2bus inputs through an original numeric-word protocol. Read storage is seeded
independently; completed observer rows are sorted by address. The bus2reg count
means in-place return conversions, not separate response packets. Only valid
bits are constrained; see [the bus-operation FAQ](faq.md#canonical-bus-operations).

The [policy-plugin helper](../tests/u16/helpers74/policy_plugin_fixture74.svh) keeps one
object definition and original policy subtypes. Recorders are fresh; pack/unpack
use the same compatible policy and stream type, with observer ticks recording
field/state-handoff order. No stream layout or external database is assumed;
[the policy FAQ](faq.md#policy-substitution-and-typed-object-streams) explains the evidence.

The [printer-attribute helper](../tests/u16/helpers75/printer_columns75.svh) supplies
unique textual name/type/size/value attributes to the public API and checks
visibility. Collection-time versus emission-time settings and default versus
explicit peers remain distinct; see [the emission FAQ](faq.md#printer-attributes-and-emission-controls).

The [adapter parent-context helper](../tests/u19/helpers76/parent_sequence76.svh)
checks the required sequence base through the driver's public parent query and
supplies prototypes through an original clone bridge. This differs from register
item parent metadata; caller parents are omitted, as explained in
[the parent-context FAQ](faq.md#adapter-sequence-contexts).

The [model helper](../tests/u18/helpers79/hdl_models79.svh) and
[view helper](../tests/u18/helpers79/hdl_views79.svh) separate standard get_slices
inputs from explicit nonstandard member controls. Physical inputs do not compile
the view helper, but sibling include-directory contents affect fingerprints, so
all twenty-two inputs were remeasured after correction. [The path FAQ](faq.md#register-hdl-paths-and-observation-premises)
separates getter blockers, ancestor defaults and real HDL observations.

The [coverage-construction helper](../tests/u18/helpers80/coverage80.svh) supplies
full-name/simple-pattern selection, constructor-only additions and original public
sampling observers. Sampler bodies are not covergroups; the actual inherited block
method supplies recursive routing. Two external protected calls are separate
compiler-rejection inputs. Matching availability/enabled masks do not pass a
fixture with a previous-mask return difference; [the coverage FAQ](faq.md#register-coverage-construction-and-sampling)
records the interpretation limits.

The [report-macro helper](../tests/uB/helpers81/report_macros81.svh) observes actual
macro delivery through an original server, separating caller/explicit RO, location,
MSG evaluation, unbraced branches and time. Visible MSG requires a positive count;
filtered INFO requires zero. The initial unnecessary exact-one predicate is corrected
before all eighteen corrected inputs and sixteen final tagged inputs are measured.
[The macro FAQ](faq.md#reporting-macros-and-info-boundaries) records the limits on
default fatal behavior and unspecified evaluation counts.

The [callback-macro helper](../tests/uB/helpers82/callbacks82.svh) uses actual
registration/dispatch macros with original hooks for implicit caller, explicit
mode, type, reference arguments and changes between completed calls. Warning
observations stay separate from the empty delete that terminates before its
observer; [the callback FAQ](faq.md#callback-registration-and-dispatch-macros) explains typedef and METHOD-rejection premises.

Original size/version inputs separate relative flag-width overrides, exact
bit-vector ref compatibility, 32768-bit packer retention and public version
constants. Overrides apply to both UVM package and test. [The size/version FAQ](faq.md#size-defines-and-version-identification)
keeps the large-enum and missing-minimum-macro builds separate from capacity matches.

The [report observer](../tests/uF/helpers84_report/report84.svh) snapshots actual
API severity/verbosity/ID/body/origin without executing default actions; a separate
COUNT-only error input uses the actual default server under a positive quit limit.
The [sequence observer](../tests/uF/helpers84_sequence/states84.svh) reads actual
hook states and stores only original counters, never assigning UVM state. Both helpers
and the other twelve bodies/expected files remain unchanged. Eleven header tags
receive fresh measurements. The [negative-ID input](../tests/uF/test_enum_state_none_negative_id_limit_literal_84.sv)
adds a local exact-message call-window observer and a zero-limit positive control;
its revised source/expected input is freshly measured. The unchanged literal kill
record is retained; [the report/state FAQ](faq.md#report-enums-and-sequence-state)
separates masks, timing and kill callbacks.

The [virtual-backdoor helper](../tests/u18/helpers85/vreg_backdoor_fixture85.svh)
supplies original user storage limited to each declared word width and an owner block; actual-HDL inputs use public
array cells rather than that model storage. Each of two indices and three debug
variants starts with independently reinitialized raw words. [The backdoor FAQ](faq.md#virtual-register-backdoor-observations)
explains the order-independent multiword conditions and remaining failure/recovery work.

The [callback helper](../tests/u18/helpers86/callback_fixture86.svh) supplies
original frontdoor/backdoor storage and actual methods/registered callbacks,
observing first/last events only for the selected read/write kind. Minimal inputs
check type construction separately. The [corrected standalone field input](../tests/u18/test_vreg_callback_field_post_write_standalone_status_86.sv)
aliases active frontdoor/backdoor storage for its observed partial write; [the callback FAQ](faq.md#virtual-register-callback-contracts)
explains route controls and the revised input identities.

The [killed-access helper](../tests/u18/helpers87/killed_access_fixture87.svh) holds
actual access inside an original backdoor, then observes caller kill, a peer on
the same provider, and the other/victim indices after reset. The [frontdoor-query helper](../tests/u18/helpers87/frontdoor_query_fixture87.svh)
uses independent sequence storage in single/multiple maps for null, replacement,
peer, debug-argument and restoration checks; [the access FAQ](faq.md#killed-access-recovery-and-frontdoor-selection)
explains the finite guard and explicit-map conditions.

The [original finish helper](../tests/uF/helpers88/finish_fixture88.svh) and
[guard helper](../tests/uF/helpers88/guard_fixture88.svh) retain stricter expectations;
[positive-time finish](../tests/uF/helpers88_finish_control/finish_fixture88.svh) and
[early-guard controls](../tests/uF/helpers88_guard_control/guard_fixture88.svh) have separate premises.
The [bare predictor helper](../tests/u19/helpers88/predictor_check_fixture88.svh)
retains build refusals, while the [registered helper](../tests/u19/helpers88_registered/predictor_check_fixture88.svh)
observes independent models during actual check phase; [the root/predictor FAQ](faq.md#root-completion-guards-and-predictor-checks)
explains why these do not relabel original inputs.

The [callback helper](../tests/uF/helpers89/apprepend_fixture89.svh) observes
actual typed alternating-insertion traces and an empty peer. The [MAM helper](../tests/u18/helpers89/mam_modes_fixture89.svh)
checks configuration, selected histories/locality and held-endpoint snapshots;
the [rand-field helper](../tests/u18/helpers89_cfg_random/configuration_rand_fixture89.svh)
separately forces opposite-value changes. [The enum/allocation FAQ](faq.md#enum-effects-and-allocation-preferences)
explains the strengthened helper and fresh measurements with unchanged expected rows.

The [policy observer](../tests/u18/helpers90_policy/policy_fixture90.svh)
checks selected randomization hooks and public request context. The
[description observer](../tests/u18/helpers90_description/description_fixture90.svh)
uses qualified state comparisons, while the [live-region observer](../tests/u18/helpers90_region/region_fixture90.svh)
keeps post-release identity open. Original [write](../tests/u18/helpers90_write/write_fixture90.svh)
and [watch](../tests/u18/helpers90_watch/watch_fixture90.svh) bodies establish
printed virtual-task dispatch; [the manager-context FAQ](faq.md#manager-policy-context-and-printed-backdoor-tasks)
explains their limits and the failed-randomization hook difference.

The [port fixture](../tests/uF/helpers91_ports/port_fixture91.svh)
separates typed constructor queries from actual analysis forwarding. Original
[shared-domain](../tests/uF/helpers91_phase/phase_fixture91.svh) and
[prescoped](../tests/uF/helpers91_phase_prescoped/phase_fixture91.svh) phase inputs
retain different lookup premises. The [wait observer](../tests/uF/helpers91_wait/wait_fixture91.svh),
[objection observer](../tests/uF/helpers91_objection/objection_fixture91.svh) and
[topology observer](../tests/uF/helpers91_topology/topology_fixture91.svh)
check selected event/policy effects; [the typed-role FAQ](faq.md#named-roles-wait-operators-and-topology-policies)
explains literal initial-state interpretation and output framing without changing expectations.

[The library fixture](../tests/uF/helpers92_library/library_fixture92.svh) keeps standard mode APIs, constructor-default RAND and explicit legacy-field controls separate.
Original child bodies, a real item driver and an original USER hook observe selected effects without a fixed random trace.
[The independent ALL variant](../tests/uF/helpers92_heartbeat_all/heartbeat_fixture92.svh) reverses watch-list/participation order and changes positive counts.
[The heartbeat fixture](../tests/uF/helpers92_heartbeat/heartbeat_fixture92.svh) retains outsider activity in the original ONE inputs; [the scoped control](../tests/uF/helpers92_heartbeat_scoped/heartbeat_fixture92.svh) removes only that activity.
An original catcher records nonUT public report witnesses and requests termination on a nonINFO report; [the mode/window FAQ](faq.md#sequence-library-modes-and-heartbeat-windows) explains the separate stop and qualified disabled premises.

[The numeric observer](../tests/uF/helpers93_numeric/numeric_fixture93.svh) uses finite constant scanf formats, while [the wide observer](../tests/uF/helpers93_numeric_wide/numeric_fixture93.svh) uses independent digit arithmetic for 65-bit values.
Original [string](../tests/uF/helpers93_string/string_fixture93.svh),[real](../tests/uF/helpers93_real/real_fixture93.svh) and [time/enum](../tests/uF/helpers93_time_enum/time_enum_fixture93.svh) fixtures use appropriate typed scalar macros.
[Live recorder hooks](../tests/uF/helpers93_record/record_fixture93.svh) observe selected metadata/data, and [table rows](../tests/u16/helpers93_table/table_fixture93.svh) use unique caller-supplied cells;[the radix/observer FAQ](faq.md#radix-meanings-and-observer-limits) explains why these boundaries do not certify binary DBs, absolute time units or every printed layout.

The [namespace helper](../tests/uF/helpers94_namespace/namespace_fixture94.sv) supplies two separately compiled lexical packages, while [the root helper](../tests/uF/helpers94_root/root_fixture94.svh) queries actual singleton/base views without constructing a root.
The [registry helper](../tests/uB/helpers94_registry/registry_fixture94.svh) uses only low-level registration and custom names; [the event helper](../tests/uB/helpers94_event/event_fixture94.svh) arms waiters before/after copying without setup event assignments.
Initial helper/compiler failures have superseded fingerprints, and the retained event runtime difference must be read under [the explicit interpretation limits](faq.md#package-access-root-views-and-low-level-macros).

The [scalar packing helper](../tests/uB/helpers95_pack/collection_pack_fixture95.svh) and [scalar unpacking helper](../tests/uB/helpers95_unpack/collection_unpack_fixture95.svh) retain selected static-array one-way observations.
The [paired packing helper](../tests/uB/helpers95_pair_pack/collection_pair_pack_fixture95.svh) checks macro-pair restoration, while [the state-transfer helper](../tests/uB/helpers95_pair_unpack/collection_pair_unpack_fixture95.svh) moves untouched typed state into a fresh compatible policy.
No helper interprets a dynamic-array/queue length header; [the collection FAQ](faq.md#collection-macro-values-and-opaque-state) explains the withdrawn overconstrained flat oracle and the remaining one-way limits.

The [declaration helper](../tests/uB/helpers96_declarations/declaration_packages96.sv) creates the same two suffix names in two lexical packages.
The [put fixture](../tests/uB/helpers96_put/put_fixture96.svh) uses delayed original int handlers, while [the get fixture](../tests/uB/helpers96_get/get_fixture96.svh) observes readiness, rejection status and successful original class handles without prescribing failed outputs.
Both use actual connections and independent casts; [the scope FAQ](faq.md#tlm-declaration-scopes-and-callback-overview) explains why matching routing does not pass the nominal-type difference.

The [random-stability helper](../tests/u01/helpers97/rng_stability97.svh) uses same-implementation opaque state replay and independent no-UVM-call controls for caller streams and selected receiver randomizations.
User construction and warmup precede measurement; [the applicability FAQ](faq.md#random-state-and-api-applicability) explains why inherited queries without overrides and plain-data calls qualify, and why numeric random sequences and serialized state formats are not fixed.

The [return-predicate helper](../tests/u01/helpers98/return_predicates98.svh) constructs original model-only lock hierarchies and map associations, then prints raw predicate values across valid positive and negative states.
It uses explicit maps and statically/dynamically implemented virtual arrays; [the return FAQ](faq.md#boolean-return-conventions-and-model-context) explains why ordinary false results establish neither null-handle recovery nor physical HDL/bus transfer.

The [inherited-API helper](../tests/u01/helpers99/inherited_api99.svh) adds original constructor-only bridge/leaf types and compares names, live identity and selected inherited APIs through multiple views.
It respects the documented component full-name override and retains the qualified setter differences; [the inheritance FAQ](faq.md#inherited-apis-and-documented-overrides) explains why direct-parent layouts, numeric IDs and matching partial rows do not decide whole-case conformance.

[The transaction-parent helper](../tests/u05/helpers100/transaction_parent100.svh)
provides original recorder/stream/database observers and a typed begin-event
callback. It accepts either orientation of the exact parent/child endpoint pair,
with no string-name or numeric-handle oracle; [Q383](faq.md#q383-how-are-transaction-parent-links-observed)
explains the ordering checks and retained recording differences.
[The byte-split helper](../tests/uF/helpers100/split100.svh) uses nonzero byte
separators and reused queues; [Q384](faq.md#q384-do-the-byte-split-profiles-validate-the-old-split-alias)
distinguishes it from a legacy alias or general encoding claim.

The naming profiles use original [component](../tests/u01/helpers101_component/component101.svh),
[pool](../tests/u01/helpers101_pool/pool101.svh),
[sequence](../tests/u01/helpers101_sequence/sequence101.svh) and
[model](../tests/u01/helpers101_model/model101.svh) helpers in separate dependency
directories. Exact case, membership multiplicity, changed keys/parents/names and
the field's explicit bit order are observed without a generic sort oracle.
[Q388](faq.md#q388-do-the-new-profiles-prove-incorrect-case-folding) keeps pre-lock
and qualified root differences separate from a case-folding attribution.

The [named-callback helper](../tests/uB/helpers102_named/named102.svh) uses
original callback arithmetic and four existing component targets. Completed-call
registration and mode changes preserve per-target queues without assuming the
search traversal order; [Q391](faq.md#q391-what-do-the-named-callback-lifecycle-profiles-check)
explains the reference and caller observations. The two separate literal
type-relation controls use no helper or constructor, retain conditional premises
and execute no macro; their build differences do not pass the B.4 ancestry
interpretation or make a direct duty.

The [static callback helper](../tests/u10/helpers103_static/static103.svh) uses
original unrelated callback families, a derived endpoint and exact object/null
contexts. It observes public selected/null flags and opaque caller iterators,
not private positions or queues; [Q395](faq.md#q395-why-keep-null-after-an-exhausted-queue-grows)
explains the distinct completed-growth condition. All expected rows are fixed
before execution, and matching reset rows do not pass an earlier growth mismatch.

The [explicit-access helper](../tests/u18/helpers104_access/access104.svh)
uses actual memory queries with mandatory explicit maps for shared inputs.
The separate [relocation helper](../tests/u18/helpers104_relocation/relocation104.svh)
prints fixed offset/address observations and DIAG104 lookup probes; [Q400](faq.md#q400-do-the-lookup-diagnostics-establish-address-lookup-conformance)
explains why those diagnostics supply no expected oracle or direct coverage.
Nonzero location offsets remain checked despite their known difference.

The [nested transport helper](../tests/u12/helpers105_transport/transport105.svh) uses real ordinary ports, two exports and selected imps after normal resolution; [Q402](faq.md#q402-does-a-delay-reference-mean-an-endpoint-can-replace-the-callers-handle) distinguishes endpoint-local input rebinding from visible object mutations.
Four nonblocking profiles read exact caller phase properties before returning, while blocking profiles use explicit waits. Two rounds check shared/distinct objects, local activation retention, replacements and unselected peers. Endpoint arithmetic and custom phases are setup, and helper edits require fresh evidence for all six dependent inputs.

The [pending-objection helper](../tests/u10/helpers106_objection/objection106.svh) gates the documented objection/registered tasks and observes public counts; [Q405](faq.md#q405-what-is-added-beyond-re-raising-during-drain) explains the named source, ancestor and peer snapshots.
Twelve representative stage/source/count profiles run two completed rounds. No component task substitutes for the printed function signature. Negative-compensation DIAG106 hook rows have no oracle/link, and no callback-tail kill or exact delta order is asserted. Changes to this helper invalidate all twelve dependent inputs.

The [direct translation helper](../tests/u18/helpers107_map_translation/translation107.svh) calls the public map translator without bus transfers. Empty and independently populated maps share one oracle; varying entry widths describe separate direct queries, not a resized registered memory. Prefilled result arrays, repeated queries and an independent local array check the observer setup. Full integral widths stay normative while DIAG107 partial returns stay investigative; [the direct-query FAQ](faq.md#q409-what-does-a-direct-map-query-add-beyond-register-address-queries) explains the remaining conditions.

The [recording-disable helper](../tests/u15/helpers108_recording/recording108.svh) connects actual pull/push traffic, typed transaction-pool callbacks and optional original driver marks. The base disable call precedes first requests; separate driver gates isolate the held observation from delivery order. Peer event counts are DIAG108 only, and [the effect FAQ](faq.md#q413-what-do-the-recording-disable-profiles-add-beyond-a-flag-query) explains why a suppressed automatic mark does not disable explicit transaction operations.

The [automatic-property helper](../tests/u15/helpers109_recording/automatic109.svh) supplies an original in-memory database, streams and recorders with stable distinct request properties. Public component/transaction/global configuration enables the selected recording condition; actual library calls supply the property data. Drivers/coordinator do not call record or begin/end, and exact backend counts remain DIAG109 only; [the property FAQ](faq.md#q416-what-do-the-property-profiles-add-beyond-transaction-marks) explains the evidence and remaining defaults.

The event delta profiles use an [original shared helper](../tests/u10/helpers110_event_delta/event_delta110.svh)
to establish a blocked default waiter, queue an NBA update in a separate module
process, then start a fresh deferred child before the actual wait call. They
compare time and realtime, two reuse rounds and an isolated peer. The helper
inserts no #0; [Q420](faq.md#q420-why-use-both-a-deferred-child-and-a-pending-nba)
explains the scheduler observations and diagnostic-only waiter order.

The cancellation profiles use an [original helper](../tests/u10/helpers111_cancel/event_cancel111.svh)
to hold three actual callers, kill/cancel two via explicit process handles,
then release the survivor. It samples only after each pair, reuses the same
event twice and keeps a peer waiting; [Q422](faq.md#q422-what-do-the-four-cancellation-profiles-add)
explains why these observations are independent of unspecified winner order.

The unpack profiles use an [original typed-stream writer and observer](../tests/u12/helpers112_unpack/payload_unpack112.svh)
without calling payload do_pack or overriding do_unpack. Plain cases check
incoming fields; observed cases calibrate direct setter dispatch, then capture
first visits during inherited unpack. [Q426](faq.md#q426-why-is-setter-order-qualified-when-field-values-match)
explains the qualified interpretation and diagnostic-only exact counts.

The RTL integration profiles compile an [original register-file design and interface](../tests/u19/helpers116_rtl/rf_rtl116.sv)
through `:files:` and include a shared [UVM environment](../tests/u19/helpers116_rtl/rf_env116.svh)
from the u19 helper directory, so tests in uC, u12, u14 and u19 use the same
design. The driver and monitor reach the design only through clocking blocks;
the design rules in the helper, the cited clauses and the 1800-2023
clocking-block timing define the expectations. [Q434](faq.md#q434-what-do-the-rtl-integration-profiles-check)
describes each profile.

The randomization-property profiles share an [original event log, driver and test base](../tests/uB/helpers118_rand/rand118.svh).
Each judges macro-driven randomization by satisfied constraints, call order or
counts, never by particular random values; [Q438](faq.md#q438-what-do-the-randomization-property-profiles-check)
describes each profile.

The user-package profiles compile four [original packages](../tests/u08/helpers120_pkg/agent_pkg120.sv)
(agent, sequence, environment and extension) as separate `:files:` entries in
that order, because 1800-2023 26.3 requires a package to be compiled before
the scopes that import it. Tests in u08 and u15 check static factory
registration, creation by name, type_id::create and overrides across
package boundaries; [Q442](faq.md#q442-what-do-the-user-package-profiles-check) describes each profile.

### Four-state paths

A four-state value can carry X or Z bits. Eight spec-only fixtures declare
`:fourstate: yes` and check paths where the standard defines the result. The
ordinary Verilator runner automatically selects two-state fixtures. Explicit paths bypass that filter. A two-state diagnostic build cannot verify these X/Z expectations.

| Path | Clauses | Defined result checked |
| --- | --- | --- |
| Configuration database and `uvm_config_int` | C.4.2.2.2, C.4.2.3.1 | Lookups return the set bits |
| Typed resource | C.2.5.4.1, C.2.5.4.2 | Reads return the written bits |
| Typed event | 10.1.2.2.2, 10.1.2.2.5 | The waiter retains the first X/Z pattern while the next trigger changes the stored value |
| TLM FIFO and analysis FIFO | 12.2.4.2.2, 12.2.8.3 | Gets return the put bits in order |
| `uvm_pool` missing key | 11.2.2.4 | All X for a four-state element type (1800-2023 Table 7-1) |
| `uvm_queue` out-of-range get and empty pops | 11.3.2.4, 11.3.2.8, 11.3.2.9 | A warning and all X |
| Direct and field-macro recording | 16.4.6.1, 16.4.6.2, B.2.2.1.1 | The hooks receive the bits |
| Field-macro copy and clone | B.2.2.1.1 | The bits are preserved |

The standard leaves these paths unspecified, so no fixture asserts them:

- `uvm_comparer::compare_field`, `compare_field_int` and field-macro comparison (16.3.3.1, 16.3.3.2): whether X and Z bits compare by case equality is not stated.
- `uvm_printer::print_field` and `print_field_int` (16.2.3.8, 16.2.3.9): how X and Z digits are formatted is not stated.
- `uvm_packer` packing and unpacking (16.5.4.8 to 16.5.4.17): whether X and Z survive the packed array, or how they convert for the two-state packed-bit accessors, is not stated.
- `uvm_resource#(T)::write` (C.2.5.4.2): whether a value that matches the stored one except in X or Z bits counts as the same value is not stated.
- `uvm_hdl_read`, `uvm_hdl_deposit` and `uvm_hdl_force` (19.6): `uvm_hdl_data_t` is four-state, but checking it needs a four-state HDL backend; the suite's VPI backend runs with two-state Verilator.
- Register backdoor access (18.4.4.11, 18.4.4.12, 19.5): no operation is specified to carry X or Z into `uvm_reg_data_t`, and `uvm_reg_data_logic_t` (17.2.1.2) has no specified use.
- `set_local` and automatic configuration of logic fields (5.3.12, 13.1.5.1): the resulting field value is not described beyond write access.
- TLM generic payload data and byte enables (12.3.4.2) are two-state byte arrays, so no four-state path exists.

### Metadata

The header tells the runner how to build and judge a case; [Q76](faq.md#q76-does-a-clause-citation-mean-its-requirements-are-tested) explains how its clause citations relate to requirement links.

`:spec_check: ai` records who reviewed the expectation, while `:oracle: spec verilator@5.054` also records fixed-release reproduction; [the expectation glossary](glossary.md#standards-and-expectations) explains why those fields describe separate checks.

The metadata follows kirimasim-tests and sv-tests; the fields below cover UVM settings and common build and judgment settings:

The `2020.3.2` in `:uvm:` identifies an implementation release, while `1800.2-2020` in `:lrm:` identifies the standard it is checked against; [library and standards provenance](provenance.md#library-and-standards) explains the two version schemes.

| Field | Meaning |
| --- | --- |
| `:lrm:` | `1800.2-2020 <clauses>`. A test that also relies on a rule of the language adds `1800-2023 <clauses>` after them. The first clause of 1800.2 sets the directory |
| `:tags:` | the chapter directory `uNN` and `uvm`, as sv-tests tags UVM tests |
| `:uvm:` | the library release the test is written for; it must be the locked one |
| `:uvm_dpi:` | `yes` requests DPI-enabled macros; supplying/linking the implementation is separate; see [compiling](#compiling) |
| `:uvm_defines:` | macros for the library, such as `UVM_ENABLE_DEPRECATED_API` |
| `:uvm_cmdline_backend:` | `vpi` opts into the separate actual-process command-line runner |
| `:uvm_cmdline_oracle:` | `verilator@5.054` selects a reproduced command-line case for default checks |
| `:uvm_hdl_backend:` | `vpi` opts into the separate HDL runner; other runners do not link it |
| `:dpi_c:` | `@../../tools/uvm_hdl_vpi.cpp` declares and fingerprints the original backend |
| `:args:` | run-time arguments such as `+UVM_TESTNAME=…` |
| `:files:` | Test-relative paths: `.sv`/`.v` sources compile first in the listed order; other files supply include directories and headers need explicit inclusion, with changes handled by [the input update procedure](requirements.md#updating-a-test-or-mapping). |
| `:incdirs:` | Additional include directories relative to the test, whose contents affect [input fingerprints](results.md#evidence-assembly). |
| `:defines:` | Compile-time macros written as `NAME` or `NAME=VALUE`, passed before the sources; [library compilation](#compiling) explains the additional UVM macros. |
| `:top_module:` | The SystemVerilog root module to elaborate; omission leaves root selection to the simulator, and [the worked example](reading-guide.md#follow-one-test-through-the-files) distinguishes a module from the UVM class selected by `+UVM_TESTNAME`. |
| `:expected_exit:` | Required in a simulation test: the process exit code, or `nonzero` for a positive error exit rather than termination by a signal; [the observation rules](#what-is-observed) explain the separate output checks. |
| `:expected_stderr_regex:` | A diagnostic-matching regular expression; [compiler-check terms](glossary.md#declaration-defaults-and-compiler-checks) explain why an intended rejection also needs the right diagnostic. |

An `@` value in `:expected_stdout:` names a file relative to the test source, and [Q7](faq.md#q7-why-compare-ut-lines-rather-than-all-uvm-messages) explains which output lines belong in that file.

Options such as `--seeds` configure the Python runner, while `:args:` supplies arguments such as `+UVM_TESTNAME=t` to the simulation process, as shown in [the first-run guide](reading-guide.md#before-the-first-run).

`:oracle:`, `:spec_check:`, `:fourstate:`, `:nondeterministic:`,
`:should_fail_because:`, `:expected_stderr_regex:`, `:expected_exit:`,
`:files:`, `:defines:`, `:incdirs:` and `:top_module:` mean what they mean in
kirimasim-tests; the [tool provenance](provenance.md) identifies the shared implementation.

For a source-level example connecting these settings to the selected UVM class and expectation file, [follow the smoke test through its files](reading-guide.md#follow-one-test-through-the-files).

The `:fourstate: no` declaration says the fixture does not require X/Z values; [Q14](faq.md#q14-do-two-seeds-prove-determinism-or-four-state-correctness) explains the limits of the resulting two-state evidence.

The `:nondeterministic: no` declaration states that the fixture expects reproducible observations; [the seed limits](faq.md#q14-do-two-seeds-prove-determinism-or-four-state-correctness) explain why matching two seeds does not prove that claim for every execution.

The header's `:uvm:` value states the test's library version, while a bundled run uses the supplied library; [Q11](faq.md#q11-what-does-the-ghost-result-cover-and-why-an-alias) explains how to read the actual library condition from its result.

Negative fixtures use `:type: elaboration` and
`:should_fail_because:`. Their `:expected_stderr_regex:` identifies the fixture,
class/method or const-reference diagnostic. They have no expected runtime output
or exit. A match requires compiler rejection plus a matching error; an accepted
design fails without running its binary. Requested seeds apply to simulation,
so no runtime seed is executed for any illegal design, accepted or rejected. The ledger's schema-2
diagnostic form records that declared oracle separately from measurements.

Here `elaboration` labels a compiler-rejection test that runs no UVM phases; [Q199](faq.md#q199-why-does-a-compiler-rejection-count-as-a-match) explains why the intended diagnostic, as well as rejection, is required.

A diagnostic regex is a pattern selecting the expected compiler error, and [the compiler-check glossary](glossary.md#declaration-defaults-and-compiler-checks) explains why an unrelated rejection cannot satisfy that oracle.

Missing-default ownership fixtures deliberately end through a testbench fatal
after catching original UVM_FATAL severity. Their `:expected_exit: nonzero`
and `:expected_stderr_regex:` require a unique fixture sentinel. They do not
fix a library diagnostic or library fatal exit code. Signals still fail; a
nonzero exit alone never establishes the required observation.

A helper declared through `:files:` or an include directory can bring sibling files into the input fingerprint, so follow [the mapping update procedure](requirements.md#updating-a-test-or-mapping) for every affected test when that directory changes.

### What is observed

Only the `UT: ` prefix is shared by observation lines; the labels and values after it are defined by each fixture, whose source and expectation can be followed in [the worked example](reading-guide.md#follow-one-test-through-the-files).

Lines beginning with `DIAG` are investigative output outside the `UT: ` comparison; [the compensation-hook example](faq.md#q406-what-is-asserted-when-the-new-count-is-smaller-than-the-pending-drop) explains why such values do not define an oracle.

An intentional UVM error can be the required observation, so [Q7](faq.md#q7-why-compare-ut-lines-rather-than-all-uvm-messages) explains why an error message alone does not determine the test's status.

1800.2 defines what the methods that build a report do, not the text they
produce: `compose_report_message` (6.5.1.2.15) builds the string from the
severity, the component name, the id and the message, while the layout
`UVM_INFO file(line) @ time: name [id] msg` is the library's. File names, line
numbers and the format of times also depend on the library and the simulator.
So:

- **The default report lines are not compared.**
- **A simulation test prints what it observes on lines that begin with `UT: `**, with
  `$display`, and only the values that the standard fixes: the order of phases,
  counts, values read back, results of comparisons. Only those lines are
  compared with the expected output. A failure of the report machinery then
  does not take down the tests of other chapters.
- **Report counts are read as values**, with `get_severity_count` and
  `get_id_count` of the report server, and printed on `UT: ` lines.
- **Tests of chapter 6 (reporting)** install their own report server or
  report catcher and check, on `UT: ` lines, how the inputs that the standard
  defines (severity, id, verbosity, actions) lead to results.
- A test does not depend on what the standard leaves open: random values, the
  order of processes started at the same time, generated names other than
  those the standard fixes.

The sequencer relevance-bound fixtures count original zero-time callbacks and
accept an unspecified error notification at the selected bound or first excess.
A callback blocks after notification or a bounded fallback, allowing the owner
to finish without assuming recovery. A positive-time first burst is independent
of the time-zero controls. No private counter/reset rule is asserted.

Transaction-event fixtures drive a real pull port and observe named item-pool
events through standard typed callbacks. Disable occurs before the first request;
explicit component marks and custom address/data gates model later completion.
They certify selected notifications/timestamps, not initial pool membership,
database layout or physical DUT behavior.

Builtin-sequence declaration fixtures use actual omitted/explicit constructor
calls, exact static base/target receivers and original legal derived accessors
for protected slots. Minimal illegal probes assess direct virtual construction
and external protected access without runtime. Live factory-child probes compare
the executing child with its declared slot and selected targets; their original
bodies do not certify the builtin access/walk algorithms. Old full-algorithm
controls retain separate citations and execution identities.

## Where the expected outputs come from

A suspected expectation error needs a clause-based correction, so use [Q18](faq.md#q18-how-should-i-report-or-correct-a-wrong-expectation) to distinguish that correction from a simulator or library difference.

1. The expected output is derived from the cited clauses (`:oracle: spec`).
2. The library's source (Apache-2.0) may be read to understand the text of the
   standard, but expected outputs come from the standard. The library's
   `DEVIATIONS.md` and our [known differences](known-differences.md)
   distinguish library limitations from reproduced fixed-release oracles.
   Tests directly checking missing required behavior keep spec-only expectations.
3. Reproduction with fixed releases:
   - Verilator 5.054 builds and runs the library with `UVM_NO_DPI`. A test that
     does not depend on x or z and that Verilator 5.054 reproduces with seeds
     1 and 73 gets `verilator@5.054`, as in kirimasim-tests.
   - Icarus Verilog 13.0 cannot compile the pinned UVM. Icarus Verilog
     measurements are for comparison and never reproduce expected outputs.
     [Icarus Verilog](#icarus-verilog)
4. A disagreement between a simulator and an expected output is never solved
   by copying the simulator's output; the clause decides.

### From a test to a result

The two paths meet at judgment: the cited clauses determine the expectation,
and execution supplies the observation.

![Cited clauses determine expectations; execution supplies observations for runner judgment and result recording.](images/test-to-result.svg)

Build and run failures also receive a result. The library identity remains
part of the execution conditions; a Ghost bundled run uses its supplied UVM.
For status meanings and command exit codes, see the
[FAQ](faq.md#understanding-a-result).

## The UVM library

The simulator and UVM library are separate prerequisites, so check [Before the first run](reading-guide.md#before-the-first-run) before diagnosing a missing executable or package.

### Fetching

A lock file fixes the library version and content used for a run; [the library provenance](provenance.md#library-and-standards) explains why the downloaded tree is kept separate from the suite's sources.

`python3 tools/fetch_uvm.py` fetches the release that `third_party/uvm.lock`
names, UVM 2020.3.2, which Accellera publishes only as an archive on
[accellera.org](https://www.accellera.org/downloads/standards/uvm), into
`third_party/uvm/2020.3.2/` and checks the digest of its extracted files (the
path and SHA-256 of each of its 339 files). The archive itself is not hashed,
as the host may compress it again. `--check` checks the copy that is there.
The library is not committed. In CI, [`fetch-uvm-release`](../.github/actions/fetch-uvm-release/action.yml)
fetches it once and keeps it in the Actions cache under that digest.
[`third_party/uvm-2020.3.1.lock`](../third_party/uvm-2020.3.1.lock) names the
release pinned until December 13, 2026 (tag `2020.3.1` of
[accellera-official/uvm-core](https://github.com/accellera-official/uvm-core),
commit `78c06547a2a0`, 326 files). Fetch it with `--lock`.
[`tools/run_with_uvm.py`](../tools/run_with_uvm.py) accepts the kirimasim, Icarus Verilog and ordinary Verilator runners for comparisons.
The [December 27 comparison with Kirima UVM](history.md#2026-12-27-the-suite-with-the-two-modes-of-kirima-uvm) used a separate lock for each library build. [Nightly](results.md#nightly) uses only the pinned Accellera release.

### Compiling

DPI lets SystemVerilog call external code, and [Q12](faq.md#q12-does-uvm_dpi-yes-automatically-enable-a-working-dpi-build) explains which extra implementation must be linked for a DPI-enabled test.

- Pinned-library runs add the library's `src` include directory and compile
  `src/uvm_pkg.sv` before the test sources. Verilator uses `-I`; kirimasim
  and Ghost use `+incdir+`. Ghost's bundled mode supplies its own package.
- `UVM_NO_DPI` is defined unless the test sets `:uvm_dpi: yes`. The library's
  DPI code for HDL backdoor access has implementations for three commercial
  simulators only. Without DPI the library reads `+UVM_TESTNAME` itself,
  matches names with globs rather than regular expressions, and does not check
  component names; it also warns that support for `UVM_NO_DPI` may be removed.
  A test that depends on regular expressions or built-in HDL backdoor access
  sets `:uvm_dpi: yes` and needs a supported setup where the DPI code can be loaded
  (`UVM_HDL_NO_DPI` leaves out the backdoor alone).
- User-defined `uvm_reg_backdoor` storage handlers work without HDL DPI.
  Commercial simulator execution/results are excluded by the project policy;
  built-in HDL-path/DPI coverage remains open.
- 2768 current cases use `UVM_NO_DPI`; 61 set `:uvm_dpi: yes`, thirty-eight for the HDL backend and twenty-three for the command-line bridge.
  `:uvm_dpi: yes` removes that macro;
  it does not automatically compile or link the C/C++ DPI implementation.
  The current Verilator runner does not add DPI C/C++ sources.
- `:uvm_defines:` can request `UVM_ENABLE_DEPRECATED_API`. There are currently
  no annex H tests or cases requesting this macro.

Here the ordinary runner means `tools/run_verilator.py`; the [HDL runner](#verilator-vpi-hdl-subset) and [command-line runner](#verilator-command-line-subset) explicitly link the implementations required by their selected fixtures.

### Verilator VPI HDL subset

This backend connects UVM's DPI calls to the simulator's public VPI interface; [HDL execution conditions](glossary.md#hdl-execution-conditions) explains the two interfaces and the scope of a backend result.

The separate [HDL runner](../tools/run_verilator_hdl.py) links the original
[backend](../tools/uvm_hdl_vpi.cpp) to actual HDL storage with exactly Verilator
5.054. Thirty-eight fixtures declare `:uvm_dpi: yes`, `:uvm_hdl_backend: vpi` and
`:dpi_c:`; `UVM_REGEX_NO_DPI` and `UVM_CMDLINE_NO_DPI` disable unrelated imports.
The runner rejects HDL-disabling macros and changes to the default 1024-bit
UVM DPI ABI in either defines field.

The ABI defines the SystemVerilog/C call format with a 1024-bit value container, while this backend currently accesses packed objects up to 64 bits; [Q182](faq.md#q182-do-hdl-width-parameter-checks-establish-forcerelease-support) separates width declarations from actual access capability.

```sh
python3 tools/run_verilator_hdl.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-hdl.json
```

Check/read/deposit reach supported packed handles up to 64 bits. Three memory
fixtures use actual 16-bit array words and 8/16-bit split banks with neighboring
cell controls. Two inherited-task fixtures use original public wrappers because
the pinned backdoor_read is protected; the separate legal public-read declaration
probe retains that difference. Wrapper matches do not pass its contract.

Force/release require public forceable packed signals. The backend checks the
documented public capability marker and applies standard VPI flags to the actual
handle; it does not write that marker or mock path/value storage. Public
[extension documentation](https://verilator.org/guide/latest/extensions.html)
describes integration. The original 20-case measurement used Verilator 5.052. The full 38-case HDL subset was later measured on 5.054. Eight 8/40-bit reg/wire inputs check force held across
opposing updates, plain release, immediate release/read and later updates. One
additional input checks missing/uninstrumented targets and a valid control.
Reg retains its forced value until a new procedural assignment; a driven wire
immediately returns its resolved value, as explained in [the HDL FAQ](faq.md#hdl-force-and-release-conditions).

See [public VPI documentation](https://verilator.org/guide/latest/connecting.html#verification-procedural-interface-vpi)
for visibility/evaluation constraints. Deposit/force observations allow
reevaluation; release/read samples the returned value immediately. General
arrays/selects/types, broader force_time conditions involving cross-unit
conversion, rounding, overlap or failures, four-state values, finer permissions
and vendor overlays remain open. No simulator implementation source
is read.

Ordinary runs do not link the backend and all thirty-eight retain `:oracle: spec`.
The distinct `verilator_hdl` identity, `runner_sha256` and backend configuration
use the same expectations. Thirty-seven match both seeds; the E.7 warning/
no-transfer case differs at seed 1 and strict mismatches fail. Twenty-eight
older records are retained. Six new physical register inputs use the unchanged
backend for public backdoor_read, peek and poke with 16/40-bit whole variables
and legal two-variable split representations. [The register-path FAQ](faq.md#register-hdl-paths-and-observation-premises)
separates these observations from symbolic member controls and the missing
standard concat getter. Keep the overlapping thirty-eight ordinary DPI-link
failures separate.

Algorithm detail absent from current IEEE text may carry an explicitly qualified
AI interpretation. [Q134](faq.md#q134-how-is-the-memory-walk-algorithm-interpreted)
records the memory-walk historical reference and review limits; copied algorithm
implementations or measured output do not define its oracle.

### Verilator command-line subset

This condition observes actual process arguments with an extra linked bridge, so [the command-line FAQ](faq.md#actual-command-lines-and-separate-execution-conditions) explains why ordinary-runner results cannot substitute for it.

The [separate runner](../tools/run_verilator_cmdline.py) uses an original
[argument bridge](../tools/cmdline_backend/uvm_cmdline_vpi.cpp) over standard VPI.
The [regex wrapper](../tools/cmdline_backend/uvm_cmdline_regex.cpp) compiles the
pinned Apache-2.0 UVM regex implementation; the [portable header](../tools/cmdline_backend/malloc.h)
provides standard allocation declarations on hosts without a malloc header.
No UVM parser is copied into the bridge and no simulator implementation source
is used. These are actual process arguments, not a synthetic argument list.

Fixtures set `:uvm_dpi: yes`, `:uvm_cmdline_backend: vpi`,
`:uvm_defines: UVM_HDL_NO_DPI`, declare the bridge through `:dpi_c:` and the
wrapper/header through `:files:`. Directory contents and the library lock are
fingerprinted. Backend validation rejects disabled command-line/regex DPI,
missing declarations, another backend and four-state cases. HDL access remains
disabled. No arbitrary regex, invalid-option or four-state completeness is claimed.

```sh
python3 tools/run_verilator_cmdline.py --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator-cmdline.json
python3 tools/run_verilator_cmdline.py --all --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator-cmdline-all.json
```

The default selects twenty reproduced fixtures through
`:uvm_cmdline_oracle: verilator@5.054`. `--all` adds the spec-only quit-warning
case and the two regular-expression cases and records their differences as `known`, which is not a pass. Regressions in
selected reproduced cases are `fail` and cause a nonzero exit. One model build
runs in fresh processes at both seeds. The separate `verilator_cmdline` result
identity hashes its runner independently; generic expected output is shared.
The twenty-three overlapping ordinary records fail to link DPI. Keep both conditions
separate. Regression runs the twenty default command-line checks, not the known cases.

### Verilator regex-DPI variants

[The regex-DPI runner](../tools/run_verilator_regex.py) rebuilds ordinary
two-state fixtures listed in [the variant list](../coverage/regex_dpi_variants.txt)
without UVM_NO_DPI. It defines UVM_HDL_NO_DPI and links the pinned regex wrapper
and the original command-line VPI bridge, so name matching uses the library's
regular-expression DPI and arguments such as +UVM_TESTNAME arrive through the
command-line DPI. Fixture files and expected output are unchanged; a listed
line ending in `verilator@5.054` is a check that matched in this condition.
Four-state, illegal-design and DPI-selecting fixtures are refused.

```sh
python3 tools/run_verilator_regex.py --seeds 1 73 --build-jobs 2 -j 2 \
  --json out/verilator-regex.json
```

The separate `verilator_regex` result identity hashes its runner independently,
so changing it does not invalidate ordinary records. All 29 listed fixtures
match both seeds, and Regression runs them in their own job after the
command-line job, so the run uses no more hosted job slots at once.

## Running the suite

The ordinary, HDL and command-line runners supply different linked implementations, so use [the runner-selection guide](reading-guide.md#choose-an-execution-condition) to choose the environment for your fixture.

Paths such as `/path/to/kirimasim` are placeholders for your installed executable; [the prerequisites](faq.md#q2-what-do-i-need-and-where-does-uvm-come-from) explain what to prepare before copying the commands.

The Verilator exit code summarizes tagged regressions, so [Q6. Why can Verilator exit successfully with KNOWN results?](faq.md#q6-why-can-verilator-exit-successfully-with-known-results) explains why individual statuses still matter when including spec-only cases.

`--all` expands selection within the chosen runner; it does not link the [HDL backend](#verilator-vpi-hdl-subset) or [command-line bridge](#verilator-command-line-subset), which require their separate runners.

After fetching UVM, choose the command for the simulator you installed; [the single-test example](faq.md#q3-how-can-i-run-one-test-first) is a smaller starting point than the full-suite commands below.

```sh
python3 tools/fetch_uvm.py
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8 --json out/kirimasim.json
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 2 --json out/verilator.json
```

A test with `:uvm_dpi: yes` is not run by `run_kirimasim.py`, which passes no DPI back end, and is reported as unsupported; the runner passes `--timescale=1ns/1ps`, as the Verilator runners do, and requires exit code 0 unless `:expected_exit:` says otherwise.

With `--json`, kirimasim's result configuration identifies the executable, the locked UVM revision and contents, and the report and frontend records. The runner verifies the configuration before and after execution. A change yields exit code 2 and no new JSON record.

`--timeout SECONDS` sets the wall-clock limit for one test, including compilation and simulation. The kirimasim runner defaults to 300 seconds. To match [Nightly](results.md#nightly), pass `--timeout 900` and omit `--seed`. The result configuration records the chosen limit as `timeout_seconds`.

`--seed N` passes the seed to kirimasim and records it in the result configuration. Omitting it uses the simulator's default seed.

For a simulation, `:expected_stderr_regex:` checks stdout followed by stderr. Factory inventory tests use this to recognize reports emitted on either stream.

The runners need Python 3.10 or later. The results JSON has the form of
kirimasim-tests (`tools/suite_results.py`), so its history and report tools
can read it. `run_verilator.py` builds each test, including the whole UVM
package. `-j` controls concurrent tests; `--build-jobs` controls C++ build jobs
per test (0, the default, uses every hardware thread). Each model's C++ build
can use several GiB of memory, so on a shared host with little free memory use
`--build-jobs 1` and a smaller `-j`. It does not use ccache: Verilator builds
the large model with a precompiled header that records the absolute path of
its build directory, and a header that ccache kept from another directory
breaks the build.

For runtime cases, `--seeds 1 73` builds once and runs a fresh process for
each seed. All requested runtime seeds must match. `--seed N` remains available for a single seed.
The JSON configuration records either `seed` or `seeds` accordingly.

By default, Verilator selects 2347 tagged two-state checks: 2252 runtime
cases and 95 expected compiler rejections. To include
the 474 two-state spec-only cases as well, add `--all`. A mismatch in an untagged case
is `known` and does not fail the command; a tagged mismatch does.
Explicit test paths select only those tests. For a single smoke test:

```sh
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 1 \
  --json out/verilator-smoke.json tests/u09/test_common_phases_run_in_order.sv
```

The seed list accepts several values, so keep an option such as `--build-jobs` between `--seeds 1 73` and a source path as shown in [the single-test example](faq.md#q3-how-can-i-run-one-test-first).

### Time unit and report declarations

All four Verilator runners build every model with `--timescale 1ns/1ps`. This supplies the default for design elements that would otherwise lack a time scale. IEEE 1800-2023 §3.14.2.3 allows modules to specify different time units and precisions. An error occurs when some design elements have a specified time unit and precision while others in the same design lack them.

[`coverage/uvm_reports.json`](../coverage/uvm_reports.json) declares which severities the default report server may print for each test. By default, both `UVM_ERROR` and `UVM_FATAL` are forbidden. A declaration allows a severity without requiring the line or checking its ID or count. Run `python3 tools/uvm_reports.py summary` to count the permissions. After the December 27 updates, 33 tests allow only `UVM_ERROR`, four allow only `UVM_FATAL` and four allow both, for a total of 41 tests.

Normally, `basis` cites the clauses requiring the report, as in the [seven expected reports](history.md#2026-12-27-declarations-for-the-seven-expected-reports). In [five allocation tests](history.md#2026-12-27-declarations-for-the-two-allocation-policy-tests), the clauses specify the null result. The library also prints `UVM_ERROR [RegModel] Unable to randomize policy`. The suite allows this error even though the clauses do not require it. `python3 tools/uvm_reports.py check` verifies that each citation appears in the test's `:lrm:` field. Deciding what the cited text requires takes a separate review.

The four Verilator runners and the kirimasim, Icarus Verilog, Lyra and Xezim runners check the `UVM_ERROR ` and `UVM_FATAL ` prefixes in stdout and skip summary rows such as `UVM_ERROR :`. A catcher or custom server can suppress the line before the runner sees it. A matching prefix with an undeclared severity fails the check. Each runner uses its own result labels and records the declarations digest in `configuration`. Ghost checks the fixture’s output, exit and diagnostic conditions. Pinned profiles can also check [per-test report IDs and counts](#per-test-options-for-the-pinned-library) when an expected error affects the exit code.

For a runtime mismatch, follow the selected test header's `:expected_stdout:` path and compare its `UT: ` lines using [the result-reading guide](reading-guide.md#read-a-result).

The JSON records each case under `tests`, including its `status`, any `reason` and its input fingerprint; [the result-reading guide](reading-guide.md#read-a-result) explains how to use those fields alongside the command exit code.

To print the saved test IDs and judgments without a separate JSON tool, use [the Python example](reading-guide.md#open-the-result-json) after the command completes.

Each run uses a temporary build directory. `out/` is ignored by Git; Check
does not publish these JSON files. See the [FAQ](faq.md) for result
statuses, exit codes and fingerprint interpretation.

### Icarus Verilog

The Icarus Verilog runner measures for comparison. It is not used to reproduce expected outputs (oracle tags). It runs external executables that the user provides; this repository includes neither their sources nor their binaries.

```sh
python3 tools/run_iverilog.py --variant iverilog-uvm \
  --iverilog /path/to/iverilog-uvm/bin/iverilog --seed 1 -j 4 --json out/iverilog-uvm-seed-1.json
python3 tools/run_iverilog.py --variant icarus \
  --iverilog /path/to/icarus/bin/iverilog -j 4 --json out/icarus.json
```

`run_iverilog.py` records the official Icarus Verilog (`--variant icarus`) and the UVM fork iverilog-uvm (`--variant iverilog-uvm`) under separate names. Only the fork lists `--uvm-home` in `iverilog -h`, so the runner refuses an executable that does not match the given name. It uses the `vvp` in the same directory as `iverilog`.

Both builds compile the pinned UVM's `uvm_pkg.sv` with `-DUVM_NO_DPI` before the test and run with `vvp -n`. The fork's `-uvm`, `--uvm-home` and `--uvm-no-dpi` are not used, and its bundled UVM is not read. iverilog has no option for a default time scale, so the runner passes first a file that holds only `` `timescale 1ns/1ps``. The language generation is `-g2012` unless `--generation` names another. The runner does not pass `-u`, so all files form one compilation unit.

`--seed N` passes `+ntb_random_seed=N`, the plusarg the fork documents, to `vvp`. The official build documents no seed option, so `--variant icarus` refuses `--seed` and runs once with the default seed. Such a result is not called a two-seed result.

A compilation whose first diagnostic is `sorry:`, the form in which Icarus Verilog reports a construct it does not implement, is unsupported. Other compilation errors fail. A test that expects a compile rejection passes only when the error is at the place `:expected_stderr_regex:` names; an error elsewhere, such as in the library, does not count.

A test with `:uvm_dpi: yes` is reported as unsupported without running, and only the generic `:expected_stdout:` is compared. `--timeout` limits one test, compilation and run together, and defaults to 300 seconds. With `--json`, the record holds a SHA-256 over `iverilog`, `vvp` and every file in `lib/ivl`, the build name, the language generation, the time scale, any given seed, the UVM lock and the report declarations. If any of these change during the run, the runner exits with code 2 and writes no record.

The runner sets no memory limit. In the December 5 measurement of iverilog-uvm, `vvp` kept allocating memory in three tests, so the runner ran under a limit on the address space of each process (`ulimit -v`). [Measurement record](results.md#icarus-verilog-and-lyra-comparison)

The manual workflow [Compare](../.github/workflows/compare.yml) runs this runner on GitHub Actions. It builds the fork at commit `ab8fcba08ac9` with the packages and steps of the fork's README (`./configure --enable-libveriuser`). It then runs the 31 representatives (`tools/kirimasim_stages.py short --upto 6`) with `--seed 1` and with `--seed 73`, under `ulimit -v 4194304`, and prints the statuses of each representative on both seeds. The job fails unless all 31 match on both seeds. It keeps no built file of the simulator, changes no record, and is not part of Check or Regression. The full run is not in CI.

### Lyra

The Lyra runner also measures for comparison. It is not used to reproduce expected outputs (oracle tags). It runs an executable that the user built from source; this repository includes neither Lyra's source nor a binary.

If you know the source revision of this binary, set `LYRA_REVISION` to the commit ID recorded at build time (7–40 lowercase hexadecimal digits). The runner cannot verify this ID. The command omits `--revision` when the variable is unset or empty.

```sh
python3 tools/run_lyra.py --lyra /path/to/lyra/bazel-bin/lyra --cxx clang++ \
  ${LYRA_REVISION:+--revision="$LYRA_REVISION"} -j 4 --json out/lyra.json
```

`run_lyra.py` runs `lyra build` in a temporary directory for each test, passes the pinned UVM's `uvm_pkg.sv` with `-DUVM_NO_DPI` before the test, and runs the program that the build writes. There is no `lyra.toml`, and only the files on the command line are compiled, so the port of UVM that Lyra ships is not read. A build of the stage 0 test opened 165 SystemVerilog files of the pinned UVM and the one test, and no other. The default time scale is passed as `--timescale 1ns/1ps`. The cache is in the test's temporary directory, so no program of an earlier run is reused. Only the tests that `coverage/slang_frontend.json` lists as `single-unit` get `--single-unit`.

`--cxx` is the host C++ compiler that Lyra compiles and links a program with. The runner does not follow a link and runs the compiler under the name it was given. Where `clang++` is a link to `clang`, running it under the name of its target links no C++ library, and every build fails.

Lyra documents no option that sets the random seed of a run, so the runner has no `--seed` and runs once with the default seed. Such a result is not called a two-seed result.

A build whose first error is `… is not yet supported`, the form in which Lyra reports a construct it does not carry out yet, is unsupported. Other build errors fail. A test that expects a compile rejection passes only when the error is at the place `:expected_stderr_regex:` names. A build that ends with a line that holds `internal error:`, or with exit code 2, is a failure of the compiler itself and fails. A test with `:uvm_dpi: yes` is reported as unsupported without running, and only the generic `:expected_stdout:` is compared.

The runner's commands, messages and exit codes were checked on 2026-12-05 against a build of commit `3bdf49ae`.

- This build has no `--version`. A record names Lyra by the first 12 digits of the executable's SHA-256, and also holds the commit given with `--revision`, as a statement of the person who built it. The runner cannot verify that commit.
- A rejected design, an unsupported construct and an unusable command line all ended with exit code 1. No failure of the compiler itself occurred, and exit code 2 was not observed, also in the full run of December 5.
- Diagnostics go to standard error as `file:line:column: error: …`. A file is named relative to the working directory, so the runner removes the path to the checkout from a reason.
- The `bazel build //:lyra` of Lyra's README uses Bazel's default compilation mode `fastbuild`. With that executable, a build of the stage 0 test took about 6.5 minutes on one core and about 1.8 GB of memory, and one trial that built another test with the same cache still took about 6 minutes. With an executable from `bazel build -c opt //:lyra`, the same build took 95 seconds, against 510 seconds for the `fastbuild` executable measured right after it under the same load. Both used about 1.8 GB. The December 5 full run used the `-c opt` executable.
- A copy of the executable alone could not find its runfiles. The full run used a copy with its `lyra.runfiles` directory and `lyra.repo_mapping`.

`--timeout` limits one test, build and run together, and defaults to 1800 seconds. With `--json`, the record holds the SHA-256 of the Lyra executable and of the C++ compiler, the compiler's version, the time scale, the UVM lock, the report declarations and the `--single-unit` list. If any of these change during the run, the runner exits with code 2 and writes no record.

### Xezim

The Xezim runner also measures for comparison. It is not used to reproduce expected outputs (oracle tags). [Xezim](https://github.com/aionhw/xezim) is an open-source SystemVerilog simulator written in Rust (Apache-2.0). [Nightly](results.md#nightly) builds its latest `main` and runs every test with seeds 1 and 73; this repository includes neither Xezim's source nor a binary.

If you know the source revision of this binary, set `XEZIM_REVISION` to the commit ID recorded at build time (7–40 lowercase hexadecimal digits). The runner cannot verify this ID. The command omits `--revision` when the variable is unset or empty.

```sh
python3 tools/run_xezim.py --xezim /path/to/xezim/target/release/xezim \
  ${XEZIM_REVISION:+--revision="$XEZIM_REVISION"} --seed 1 -j 4 --json out/xezim-seed-1.json
```

`run_xezim.py` runs Xezim once for each test, in a temporary directory: Xezim parses, elaborates and simulates in one command. The pinned UVM's `uvm_pkg.sv` comes before the test, with `-D UVM_NO_DPI`; Xezim's own `-uvm` option, which adds the library that the environment variable `XEZIM_UVM_DIR` names, is not used. Xezim's design cache is off by default, and `--no-cache` keeps it off even where `XEZIM_ENABLE_CACHE` is set, so that no run reuses a design that an earlier run stored. `--timescale 1ns/1ps` gives the default time scale that the Verilator runner passes. Xezim stops a simulation after 100 ms of simulated time unless `--max-time` names another limit; the runner passes `--max-time 1000000000s`, so that a run ends with its own `$finish` as with the other simulators, and the per-test timeout still bounds the wall-clock time. `--seed N` passes `+seed=N`; without it, Xezim uses its default seed, which its help gives as 1.

The Xezim runner skips tests with `:uvm_dpi: yes` and records them as `unsupported`. An illegal design (`:should_fail_because:`) passes when Xezim rejects it before simulation and an error line matches `:expected_stderr_regex:`. Acceptance or a missing matching diagnostic gives `fail`. For a simulation test, compilation or elaboration failure also gives `fail`. The runner compares output against the generic `:expected_stdout:`.

Some elaboration errors of Xezim name their place after the message, as in `Simulation error: Illegal access to protected member 'new' at tests/uF/….sv:35:47 (member of class 'uvm_root')`; Xezim's source gives there the place of the offending code, as it does when the place comes first. Before it checks or quotes the messages, the runner moves such a place to the front, in the form `Simulation error: file:line:column: message (…)` of Xezim's other elaboration errors, and changes nothing else: the words, the place and the rest of the line are Xezim's. An error without any place, such as `Simulation error: Cannot instantiate abstract class 'uvm_object'`, still does not match a test that names the place of the error. In the Nightly of 2026-12-12, which ran Xezim `d79a26a4` before this change, the move would have turned seven failures into expected rejections at both seeds: six illegal accesses to a protected member (`create_item`, `add_coverage`, `build_coverage`, `reg_seq`, `mem_seq` and `new`) and one assignment to a `const` property.

The runner's commands, messages and exit codes were checked on 2026-12-11 against a build of commit `d79a26a4` (0.11.7) on `ubuntu-24.04`, in a temporary workflow that also ran the whole suite once with seed 1.

- The build needs clang, `llvm-ar` and `llvm-ranlib`, which Xezim's `.cargo/config.toml` names; Xezim's own CI installs them with `apt-get install clang llvm`. The repository commits no `Cargo.lock`, and its front end comes from the Git repository `aionhw/xezim-core` (the build of `d79a26a4` used its commit `20470226`). `cargo build --release` took about 10 minutes on four cores.
- `xezim -V` prints `xezim version 0.11.7` and a line `git d79a26a (…)`, and a record names the build by both. `--version` is not an option of this build.
- A run that Xezim could not parse or elaborate ended with exit code 1 and without the closing line `Simulation finished at time N`. Parse errors had the form `file:line:column: error: …`, and elaboration errors began with `Simulation error:`, with a place before the message, a place after it (`… at file:line:column`) or none. A run that simulated ended with that closing line.
- The whole suite took 11 minutes with four tests at a time.

`--timeout` is the limit for one test, 900 seconds by default. The `--json` record holds the SHA-256 of the executable, the time scale, the time limit, the pinned UVM lock, the report declarations, the seed and, if supplied, the unverified `--revision` value. A change to the executable, the library or the configuration during the run yields exit code 2 and no record.

### Ghost

Ghost is the public alias for an authorized private simulator, and [Q11](faq.md#q11-what-does-the-ghost-result-cover-and-why-an-alias) explains the library modes used by its results.

Use `uvm_mode: pinned` in the private profile for routine Ghost regression runs.
Check exercises the Ghost runner with a pinned profile and a simulated executable.
Use bundled profiles for manual reproduction.

![Routine Ghost regression uses the pinned UVM package. For manual reproduction with simulator-supplied UVM, use bundled mode and compare results under the matching UVM source.](images/ghost-modes.svg)

```sh
python3 tools/run_ghost.py --simulator /path/to/private/simulator \
  --profile /path/to/private-profile.json -j 2 --json out/ghost.json
```

The private JSON profile supplies `arguments` (a list of strings),
`environment` (a mapping of strings) and an explicit `uvm_mode`:

- `pinned`: the runner includes and compiles the locked UVM package before
  the test sources. The profile must disable any automatic bundled package.
- `bundled`: the profile and simulator supply UVM; the runner does not compile
  another package. Such a run compares the same spec expectations but is
  **not evidence for the pinned library**. No bundled-library version is
  inferred from the test's `:uvm:` field.

Bundled profiles also provide `uvm_library_dir`, the private directory tree
containing the library's source and headers. The profile's arguments must
select that same library. For a library whose code and headers are actually
embedded in the executable, use `uvm_embedded: true` instead. Exactly one
identity is required; paths are never copied into results.

Public JSON records `uvm_source`, `uvm_pinned`, the test's library release
(`test_uvm`) and SHA-256 fingerprints of the executable and profile. Pinned
and directory-backed bundled runs also record the library's content digest
and file count. Pinned mode verifies the actual tree against the lock before executing.
When the profile supplies `--uvmhome` or `-uvmhome`, the runner checks that
library against the same lock too. Use an absolute path to the locked tree or
its `src` directory. An identical copy of the tree also works.

For JSON evidence, each library selected by `--lib` or `--library` needs an absolute
path. A profile may map a library name to that path in `dependency_files`, for example
`{"dependency_files":{"bridge":"/absolute/path/libbridge.so"}}`. The runner passes
the mapped path to the simulator. Use the same map to declare other files the
profile loads, including automatically loaded DPI libraries and file lists.
`configuration.dependency_sha256` records content hashes. The executable, profile,
UVM tree and dependencies are checked again before the runner writes the result.
Simulator identity, paths, profile contents and diagnostics stay private.

#### Per-test options for the pinned library

The following fields are optional in a private pinned profile. Omitting them preserves the original behavior. Bundled profiles reject them.

| Field | Where it applies |
| --- | --- |
| `negative_test_flag` | Add a strict diagnostic option only to tests with `:should_fail_because:`. A match requires both rejection and the expected error line. |
| `cmdline_dash_prefix` | For `:uvm_cmdline_backend: vpi`, prefix each dash argument from `:args:` with this option. Keep the supplied arguments in order and preserve their values. |
| `hdl_counter_library` | Absolute path of the shared library built from the [VPI counter implementation](../tools/uvm_hdl_vpi.cpp). Replace the single library passed by `--lib` or `--library` only for `:uvm_hdl_backend: vpi` tests importing `uvm_test_hdl_reset_counts`. Other HDL tests retain the original library. Both files are fingerprinted. |
| `counted_report_exit` and `report_count_pattern` | Use `2` and a regular expression matching the entire final error-count line with one capture for the count when UVM errors affect the simulator exit code. |

The last option lets an exit of 2 match only for tests with `:expected_exit: 0` and an entry in [Ghost's report expectations](../coverage/ghost_report_exits.json). The runner checks the standard-derived `UT:` lines, required diagnostics, severity, report ID, any specified message prefix, individual counts and the final total. UVM summaries do not contribute individual reports. An extra report, a missing total or a crash fails the check.

The sole `count_only` entry covers [two errors with display disabled](../tests/uF/test_enum_state_error_count_continuation_84.sv). The test checks both the error and quit counters. The runner requires no individual error lines and a final total of two. The [report declarations for the other simulators](../coverage/uvm_reports.json) stay unchanged.

#### Running Ghost at two seeds

Set `GHOST_EXE` and `GHOST_PROFILE` to the paths of the executable and private profile. Remove the seed from the profile's `arguments` and use the same profile for both runs. The per-test `--timeout` defaults to 300 seconds.

```sh
mkdir -p out
run_dir=$(mktemp -d out/ghost-XXXXXX) || exit 2
for seed in 1 73; do
  python3 tools/run_ghost.py --simulator "$GHOST_EXE" --profile "$GHOST_PROFILE" \
    --seed "$seed" --timeout 600 -j 2 --json "$run_dir/$seed.json" || test "$?" -eq 1 || exit 2
done
python3 tools/merge_seeds.py --output "$run_dir/merged.json" "$run_dir/1.json" "$run_dir/73.json"
```

Runs with differences return 1 and still write a record. A merged match requires both seeds to match. The JSON `configuration` records the seed, timeout and the digest of the report expectations when enabled.

#### Investigating a Ghost failure

![Match run conditions, reproduce the first difference, then record a pinned UVM difference, review the expected behavior, or file a confirmed Ghost defect after checking existing issues.](images/ghost-failure-triage.svg)

1. Save the old and new results separately. Match the UVM source, input fingerprint, seed, and backend before comparing builds. Use the same profile for each corresponding seed. [Evidence assembly](results.md#evidence-assembly)
2. Append the failing `.sv` path to the [two-seed command](#running-ghost-at-two-seeds) and use the same profile at both seeds. For a simulation, compare the first differing `UT: ` line, exit status and required reports. For a compile rejection, check whether the diagnostic matches `:expected_stderr_regex:`. [What is observed](#what-is-observed)
3. Look up the test ID and input fingerprint in the cause record. When Ghost and an applicable reference simulator disagree with the same expectation, inspect the pinned implementation or use an isolated control to establish whether UVM causes the difference. For a qualified interpretation, read the cited clauses and check which part of the behavior they require. [Causes of the known differences](known-differences.md#causes-of-the-known-differences)
4. To report a Ghost defect, reproduce it on the current build, reduce it to a minimal example, and check the existing private Ghost issues. Include the command, expected and observed behavior, and the original test reference. Keep uncertain results with the investigation until the cause is established. [Issue reporting policy and form](provenance.md#issue-reporting-policy-and-form)

The November 30 retest shows how to compare a recent selection with earlier results, including a control that changes only the pinned library. [Library-mode retests from November 30 to December 4](ghost-dual-handoff.md#library-mode-retests-from-november-30-to-december-4)

## Checks

Python unit tests check the runner and validation code, while SystemVerilog fixtures check UVM behavior; [the CI scope](results.md#continuous-integration) explains how Check combines them.

The library check expects an existing fetched copy, so if that copy is absent, follow [Fetching](#fetching) before running these validation commands.

```sh
python3 tools/fetch_uvm.py --check
python3 -m unittest discover -s tools -p 'test_*.py'
python3 tools/lint_metadata.py
python3 tools/requirements.py check
python3 tools/known_causes.py check
python3 tools/uvm_reports.py check
python3 tools/kirimasim_stages.py check
python3 tools/slang_elaborate.py check
python3 tools/api_census.py check
```

The last two need the pinned `pyslang` ([slang elaboration](#slang-elaboration)). The unittest command reports the current number of tool tests. Metadata validation checks all
2829 tests (2729 simulation, 100 elaboration). The [ledger check](requirements.md) validates the draft
scope, explicit oracle links and input fingerprints without claiming coverage. [Check](../.github/workflows/check.yml) runs on pushes to
`main`, pull requests and manual dispatch. Its Verilator job, like the
[Regression](../.github/workflows/regression.yml) shards, uses
5.054, `UVM_NO_DPI` and seeds 1 and 73 for the tagged cases. Each model is
built once for the two executions. A green run establishes the checks it
selected, not that every UVM requirement or every simulator passes.

[The cause check](known-differences.md#causes-of-the-known-differences) keeps one entry with the
current input fingerprint for each known difference, so a changed spec-only test needs a new
diagnosis, unless [the code-identity check](#readability-edits) shows that the change keeps its code. Check also rebuilds the record's reproducers, which use no UVM, with
`python3 tools/known_causes.py reproduce`.

[The stage check](kirimasim-stages.md#keeping-the-stages-current) requires every test to have the
kirimasim bring-up stage that the markers and overrides of `coverage/kirimasim_stages.json` give,
so a new or changed test, or a changed helper, needs `python3 tools/kirimasim_stages.py update`
and a review of the change. Each short set must keep tagged simulation tests of its own stage.

Check runs a canary and selects tagged tests and the two files in
[`tests/compat/`](accellera-pr1.md#running-the-additions) whose recorded inputs changed.
When Check cannot cover a change, it warns and runs the canary alone.
Regression runs all 2347 tagged checks and the 474 two-state spec-only tests in 20 disjoint shards, the 20
command-line checks and the 29 regex-DPI variants, manually and weekly. [The CI section](results.md#continuous-integration)
gives the fallbacks and limits, and why the earlier 8-shard Check never finished.
Changes to the ordinary Verilator runner, the library lock or `coverage/uvm_reports.json` affect the whole selection. For these changes or a large batch of changed inputs, use a full Regression to check all two-state cases. A manual Regression can be narrowed to
directories under `tests/` (input `directories`, such as `u17 uG`). The ordinary
job then selects tagged tests that use a file from those directories, with one
shard per 115 checks and at most 20 shards. Setting `directories=compat` selects
zero tests. Use the [local commands for the compatibility check and diagnostic
example](accellera-pr1.md#running-the-additions) to run those two files.

### slang elaboration

Check elaborates every test with the pinned upstream `pyslang` release and the options in the frontend record, including the runners' default time scale. The kirimasim development build pins its own slang fork, which includes a patch for matching class specializations. [Frontend record](../coverage/slang_frontend.json) · [kirimasim's slang pin](https://github.com/kurochan001/kirimasim/blob/d9d771544d5579a976824dc7eb6d4f119ba50a24/docs/notes/slang-patches.md)

```sh
python3 -m pip install pyslang==12.1.0
python3 tools/slang_elaborate.py check
python3 tools/slang_elaborate.py summary
```

Use `check --json out/slang-errors.json` to save the first error for each selected test. An error may lack a source location. If a slang process times out, the command identifies the affected test and exits before writing a result file.

A legal test must elaborate without an error, and an illegal design must be rejected with an error line that matches its `:expected_stderr_regex:`. The record lists the 91 exceptions, each with a reason, its first error and a note in both languages: 76 `library` (the test follows the standard where the pinned library differs; one of them Verilator builds and slang rejects), 10 `warning-as-error` and 3 `suspected-limit` (code that the cited clause of 1800-2023 allows), 1 `single-unit` (the test needs every file in one compilation unit, and `tools/run_kirimasim.py` and `tools/run_lyra.py` pass `--single-unit` for it) and 1 `accepted-illegal`. The check fails when an unlisted test has an error, when a listed test loses or changes its first error, or when an entry does not fit the cause record. The `suspected-limit` entries are not reported upstream without the user's decision, and whether the slang commit that kirimasim pins behaves the same is not confirmed.

## Adding or correcting a test

A watchdog limits how long a blocking observation may wait; [the execution glossary](glossary.md#execution-and-result-records) explains how it makes a missing completion observable.

Changing a source, helper or expectation changes the input identity, so follow [Updating a test or mapping](requirements.md#updating-a-test-or-mapping) before reusing old results.

Commercial simulator results, outputs and diagnostics are excluded from test
expectations, implementation decisions and Issue reports, including private,
third-party or anonymized material. Use the
[posting policy](faq.md#commercial-simulator-and-issue-reporting-policy) and
[Issue form](../.github/ISSUE_TEMPLATE/report.yml); do not run commercial products
for a report. Execution evidence in a report is limited to Verilator, kirimasim
and Icarus Verilog results, including the fork iverilog-uvm; Ghost results are not used in reports.

Derive observations from the cited standard before running the simulator.
Keep each test independent, print only prescribed results on `UT: ` lines,
and retain normative expectations when a simulator/library pair differs.
Use explicit lifetimes for initialized procedural locals (SystemVerilog 6.21),
keep shared fork state alive, and bound blocking observations with watchdogs.
Run metadata and tool checks; reproduce new fixed-release oracles at both
seeds before adding the tag. A new or changed test must also elaborate with slang ([slang elaboration](#slang-elaboration)), state `:expected_exit:`, have a declaration in `coverage/uvm_reports.json` if a cited clause makes it print a `UVM_ERROR` or `UVM_FATAL` line ([report declarations](#time-unit-and-report-declarations)), and have its bring-up stage and, when it starts to use a listed declaration, the API census updated. A spec-only test needs an entry in the cause record. The standard PDFs remain local and ignored by Git.

### Readability edits

A comment or a line break changes the input fingerprint of every test that
collects the edited file, although no simulator reads it. Such an edit is
checked, and the records are moved forward, with the base revision it starts
from:

```sh
python3 tools/code_identity.py check --base BASE
python3 tools/code_identity.py refresh --base BASE
python3 tools/code_identity.py carry --base BASE --record OLD.json --output NEW.json
```

`check` requires every edited file under `tests/` to keep its tokens without
comments and whitespace, its metadata fields, its compiler-directive lines, its
metacomments (comments that a tool may read, such as `// verilator ...`) in their
place among the tokens, the raw text of every macro use with arguments, and, in a
file that uses `` `__LINE__ ``, the absolute line of every token. Any
other file must be unchanged, and so must every input outside `tests/`.
`refresh` then moves the fingerprints of `coverage/test_index.json` and
`coverage/known_causes.json` that were current at the base, and `carry` does
the same for a runner JSON that cannot be measured again, marking each moved
record. Verilator results of the edited inputs are measured again; [evidence
assembly](results.md#evidence-assembly) gives the rule for the guest records.

When the release that the expectations are recorded with changes, the
simulator tags of `:oracle:` and `:uvm_cmdline_oracle:` change in many tests at
once. `--retag` lets the three commands accept that change and nothing else in
the metadata. No simulator reads these tags, and the kirimasim and Ghost runners
do not use them, so a guest record stays a record of the same input; a Verilator
record follows the tag and is measured again.

## Rights and sources

The suite's license, the fetched library's license and the cited standards apply to different material; [the provenance guide](provenance.md#library-and-standards) identifies each source before the contribution rules below.

- No text, figure or example code of 1800.2 is copied; clauses are cited by
  number and described in our own words.
- The UVM library is Apache-2.0. It is fetched, not committed; if it is ever
  committed, its `LICENSE.txt` and `NOTICE.txt` go with it.
- The sources of GPL or LGPL simulators (Icarus Verilog, iverilog-uvm, Verilator) are not read.
- The name, version, profile and paths of the unreleased simulator are not
  published.

## Documentation maintenance

At a term's first important use, add a brief explanation and a link to the relevant section of [the glossary](glossary.md), [FAQ](faq.md) or [reading guide](reading-guide.md), so readers can continue from that point.

Place a one-sentence explanation beside commands, metadata examples and result tables where a reader may need it, linking directly to the explanatory heading in the same language.

Maintain an English `.md` and Japanese `.ja.md` version of every project
guide, with corresponding headings, facts, commands, tables, diagrams and
links. Update both in the same change. API names, metadata, command options,
expected output and other machine-readable literals retain their spelling.
The original [LICENSE](../LICENSE) has a complete, non-authoritative
[Japanese reference translation](../LICENSE.ja.md).

Keep paired SVG assets in `docs/images/` (`.svg` and `.ja.svg`), with translated
labels, a `title` and a `desc`. The SVG source is directly editable; keep the
two versions' nodes, arrows and method names aligned. Give each embedded image
descriptive Markdown alt text in its language.

Link only to public repositories, and cite a Ghost issue by its number alone.
[`test_public_names.py`](../tools/test_public_names.py) checks the links to the
owner's repositories and the simulator names. Add a repository to its list
once it is public.

Keep the README about the current project: scope, prerequisites, commands,
results and open work. Put increment narratives and superseded measurements
in [history](history.md), current measurement methodology in [results](results.md),
and source origins in [provenance](provenance.md). Check both languages'
local links and anchors after moving sections.
