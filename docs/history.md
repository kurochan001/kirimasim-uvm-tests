# Development history

[日本語](history.ja.md) · [README](../README.md)

Counts on this page belong to the time of each change, so use [the current snapshot](results.md#current-snapshot) when you need the present suite size or execution scope.

These records cover M1, fifteen M2 increments, nine M3 increments,
three M4 increments and 112 cross-milestone thin-area expansions, including the
existing-test requirement-link backlog checkpoint (2723 tests: 2624 simulation and 99 elaboration). The earlier 349-test checkpoint is
[500f22e](https://github.com/kurochan001/kirimasim-uvm-tests/commit/500f22e10c3ce62a497df929232a562b78952fc5).
Counts, measurements and statements about missing tests describe each
increment at that time. Current scope and commands are in the README;
current library limitations are in [known differences](known-differences.md).

Use these entry points to trace why an area was added, and [the handoff priorities](handoff.md#remaining-work-and-suggested-order) to choose current work.

- [M1: core UVM](history.md#m1-increments)
- [M2: sequences and TLM](history.md#m2-increments)
- [M3: register model](history.md#m3-register-model-foundations-2026-11-01)
- [M4: requirement ledger](history.md#first-m4-increment)
- [Cross-milestone expansions](history.md#thin-area-expansion-across-m1m4)
- [Traversal declarations and defaults](history.md#sixty-ninth-thin-area-expansion-traversal-declarations-and-defaults)

The [memory access and relocation increment](#104th-thin-area-expansion-memory-access-restrictions-and-relocation-units) records the added profiles, and [the memory FAQ](faq.md#q398-why-can-memory-rights-and-effective-access-differ) explains the query contracts used in that record.

The [nested transport increment](#105th-thin-area-expansion-nested-transport-input-handles-and-live-phases) records the input/ref observations, and [the phase FAQ](faq.md#q403-why-read-the-callers-phase-before-the-transport-call-returns) explains why their timing within a call matters.

The [pending objection increment](#106th-thin-area-expansion-pending-objection-cancellation-and-net-counts) records cancellation and count compensation, and [the net-count FAQ](faq.md#q406-what-is-asserted-when-the-new-count-is-smaller-than-the-pending-drop) explains the public observations.

Historical `out/` paths identify local artifacts that may no longer exist; [the handoff file guide](handoff.md#files-and-local-material) points to maintained tools for resuming work without those files.

An increment is a batch of development work rather than a completed milestone; [the current plan](../README.md#plan) shows which M1–M4 targets remain open.

Before reusing a historical measurement for current files, apply [the evidence compatibility checks](results.md#evidence-assembly) to its recorded inputs and execution conditions.

## Ghost bundled-library measurements

A bundled run used the UVM library supplied with the simulator.

The initial M1 bundled-library runs match 18 of 27 tests with both seeds 1
and 73; the same nine cases differ. The pinned-library smoke test does not
match on that private executable, including with preprocessing enabled.
These differences are recorded as failures. They do not change expectations
or establish whether the cause is the simulator or its bundled library.
With the second M1 increment, bundled runs match 31 of 61 tests with both
seeds; the same 30 cases differ. The third increment matches 41 of 101
tests with both seeds, with the same 60 differences. After the fourth
increment, both seeds match 45 of 133 tests, with the same 88 differences. The sixth
increment matches 49 of 157 tests with both seeds, with the same 108 differences.
The seventh increment matches 53 of 181 tests with both seeds, with the same
128 differences. The eighth increment matches 54 of 205 tests with both
seeds, with the same 151 differences. The ninth increment matches 57 of 229
tests with both seeds, with the same 172 differences. The first M2
increment matches 73 of 253 tests with both seeds, with the same 180
differences. The second M2 increment matches 79 of 277 tests with both
seeds, with the same 198 differences. The third M2 increment matches
82 of 301 tests with both seeds, with the same 219 differences. The fourth
M2 increment matches 92 of 325 tests with both seeds, with the same 233
differences. The fifth M2 increment matches 93 of 349 tests with both seeds,
with the same 256 differences.

## M1 increments

Each increment checks behavior under the conditions it describes, and [the test-to-requirement walkthrough](reading-guide.md#follow-one-test-through-the-files) shows how to find the exact observations behind a topic mentioned here.

The first increment adds 26 independent tests to the original phase smoke
test. Expected observations are written before running the simulator:

- Object names, renaming, cloning and independence of cloned data: four tests.
- Factory type-override replacement and instance-override scope/priority:
  four tests.
- Build traversal and bottom-up connect traversal: two tests, in addition to
  the original common-phase test.
- Objection counts, partial drops and propagation to a parent: two tests.
- Configuration lookup scope, types, build precedence and runtime writes:
  four tests.
- Report severity/ID counts and verbosity filtering: two tests.
- Copier, comparer, printer and packer policies: two tests each. Printer
  tests capture policy inputs rather than built-in formatting; packer tests
  check values and sizes rather than an implementation-specific byte layout.

The second increment added another 34 tests, bringing the suite to 61:

- Object ID lifetime, static/dynamic wrappers, copy policy selection and
  comparison hook/results: eight tests.
- Report action and verbosity precedence, including NO_ACTION suppression:
  four tests.
- Factory type/instance aliases and override/registration queries: six tests.
- Common-phase lookup and ordering: two tests.
- Objection drain time and re-raising during drain: two tests.
- Configuration scope globs and blocked `wait_modified` notifications:
  four tests, with watchdogs for the blocking cases.
- String comparison/reset, string packing boundaries, nested deep copying
  and copier-hook state, and printer controls: two tests each.

The clause-number inventory also includes the previously omitted 6.3.5.2,
verified against the standard. ID tests compare identity relationships,
not particular numeric IDs; string packer tests check round trips without
prescribing an implementation's stream representation.

The third increment added 40 tests, bringing the suite to 101:

- Object pack/unpack through bit, byte, int and longint streams, including
  policy reuse and default selection, plus field-operation state and hook
  suppression: eight tests.
- Report-server severity counters, independent server state, quit limits
  and current-count updates: four tests.
- Object/component registry creation with parent and explicit contexts:
  four tests.
- Task-phase thread termination and completion while an objection is held:
  two tests.
- Objection source listing, zero-count removal and global clearing:
  four tests.
- Policy-side active-object stacks, comparer type/reference controls,
  printer file/default selection, and array/time/real packing: fourteen tests.
- Configuration presence, diagnostic spell checking and independent updates
  by field and scope: four tests.

Array packer tests use bit counts for explicit sizes and compare decoded
values. The empty-array unpack explicitly requests zero bits. Printer file
checks use a custom emission string; they do not prescribe a built-in layout.
Task-phase checks hold objections for positive delays and inspect child
state after the child would otherwise have resumed.

The fourth increment added 32 tests, bringing the suite to 133:

- Transaction lifecycle timestamps, hooks, identifiers, initiators and named
  events, including the normative initial inactive state: six tests.
- Report file selection and independent updates, severity-override precedence
  and replacement, and shared/replaced handlers: six tests.
- Registry convenience methods for relative instance overrides and type
  override replacement: four tests.
- Phase callback states, ready-to-end objections, iteration limits and state
  waiters: four tests.
- Objection event waiters for raised, dropped and all-dropped events, with
  callback/drain timing and target-object isolation: four tests.
- Real comparisons, ordered copy/compare histories, history reset and
  integer-array packing boundaries: eight tests.

Transaction cases disable recording before acceptance, keeping their
observations independent of recording backends. Blocking phase/objection
cases have watchdogs and positive delays before producer events. The phase
state observer holds a run objection until it has observed main ending.
Initialized procedural locals in this increment use automatic lifetime,
following SystemVerilog 6.21, so their initialization executes at block entry.
The phase-limit test samples its class default in an executable statement
after static initialization.

The fifth increment completes the initialized-local lifetime audit of all
133 cases. Across 84 earlier tests, 202 declarations now use `automatic`.
Four initialized variables in the two guarded-fork configuration tests
instead use static storage with separate block-entry assignments, keeping
shared state alive across the branches. All 206 initializations therefore
execute at block entry, including constructor and getter calls. The static
storage also avoids Verilator's rejection of potentially escaping automatic
references in those two cases. The tests cite SystemVerilog 1800-2023 6.21.
No expected file changes.
The other cases already use explicit lifetime, use automatic class methods,
or have no initialized procedural locals. The two module-level helper
functions are explicitly automatic.

The metadata check now uses `tools/sv_lifetimes.py` to catch the same implicit
lifetime pattern in initial/always begin/fork blocks. Its regression cases
cover nested scopes, parameterized/scoped types, arrays, comments, strings,
and explicit automatic/static declarations. It is a lexical source check;
it does not expand macros, parse subroutine lifetime, or inspect the pinned
library. Compiler execution remains part of validation.

The fifth increment kept 133 UVM tests and increased tool unit tests from
30 to 41. Changed cases were rebuilt with both Verilator seeds. Unchanged
execution evidence is reused only when input and runner fingerprints match.

The sixth increment adds 24 tests, bringing the suite to 157:

- Policy extension insertion, dynamic type keys, replacement, individual/all
  deletion, policy isolation, flush preservation, and use by copy/compare
  hooks: twelve tests.
- Configured object handle identity, class-type specializations, null values
  and replacement while old handles remain valid: four tests.
- Local phase schedule append, constrained insertion, parallel branches and
  adjacent-node queries: four tests, without executing the local schedules.
- Report-handler reset, report ID sets, and independent statistics snapshots:
  four tests. The severity-ID reset expectation is retained as spec-only.

Extension tests observe registered wrapper keys and handle relationships,
without depending on storage layout. Hook code handles absent extensions
explicitly. Report ID and graph-neighbor checks compare membership rather
than iteration order. Counter snapshots are populated through report calls,
without implementation-only ID counter setters.

The seventh increment adds 24 tests, bringing the suite to 181:

- Shared UVM seeding controls, disabled-reseed RNG state preservation,
  virtual object creation and default/custom string conversion: eight tests.
- Packer state transfer through bit, byte, int and longint snapshots,
  comparer reporting controls, printer array windows and element-stack
  push/pop/flush behavior: twelve tests.
- Task-phase objection forwarding and independent node counts, plus errors
  for invalid objection operations on function phases: four tests.

RNG state is compared only for equality on the same object; its encoding and
random values are not prescribed. Packer snapshots come from the matching
getter on a compatible implementation, without inspecting stream layout.
Printer stack accessors are exposed by a test subclass. Old element handles
are not inspected after flush, as they may be recycled. Function-phase error
cases discard invalid return values and check reports without fixing their
wording or identifiers. The local schedules are not executed.

The eighth increment adds 24 tests, bringing the suite to 205:

- Report-message common fields, independent action/file updates,
  infrastructure references, message isolation and calling-thread RNG
  preservation by the creation helper: eight tests.
- Field-operation names and types, accessor preconditions, repeated set
  calls and invalid combinations of operation flags: eight tests. The two
  accessor-precondition cases retain the required errors as spec-only.
- Factory registration and wrapper lookup, exact type/name queries,
  independent factory instances and selection through the core service:
  eight tests.

Message tests inspect assigned fields and handle identities without emitting
those messages or depending on descriptor values. RNG state is observed from
an initial process as an opaque equality comparison. Field-operation error
cases discard invalid return values and flush before reuse. Local factories
keep registration checks independent of globally registered built-in types;
selection tests restore the saved global factory handle.

The ninth increment selects previously untested API clauses before adding
24 tests, bringing the suite to 229:

- Wrapper object/component creation and represented type names: six tests,
  two each for 8.3.2.2.1, 8.3.2.2.2 and 8.3.2.2.3. The `test_wrapper_*`
  cases in `tests/u08/` call through the common proxy handle.
- Packer object round trips, non-consuming null queries, incompatible null
  targets, operation/hook order, active-object state and hook suppression:
  eight tests for 16.5.4.2, 16.5.4.3 and 16.5.4.4, with at least two
  focused cases for each clause.
- Printer element construction and field updates, plus immediate-child
  queries, queue-prefix preservation, leaves and repeated appends: ten
  tests. These cover 16.2.8.2.1 through 16.2.8.2.6 and 16.2.9.2.1 through
  16.2.9.2.2, with at least two focused cases for each clause.

These 14 reviewed API clauses now meet the two-test target. This is a
focused mapping, not a complete M1 requirement inventory. Other clauses
still need review: metadata citations can describe setup or structural
clauses, so citation counts alone do not establish requirement coverage
or an exact remaining test count.

Object streams come from the same packer implementation; marker widths and
encodings are not prescribed. After an incompatible null-target error, no
further unpack operation is attempted. Child relationships are constructed
through standard printer stack operations. Proxy cases compare membership
and preserved queue entries without assuming sibling order or using
implementation-specific child mutation APIs. They do not inspect handles
after printer flush. Virtual overrides use the base declaration's argument
names, including `op` for `do_execute_op`.

## M2 increments

M2 starts with 24 TLM 1 tests in `tests/u12/`, bringing the suite to 253:

- Bounded/unbounded FIFO capacity, occupancy and availability, arrival order,
  non-consuming peeks, rejected writes, flush and independent storage:
  eight tests, centered on 12.2.8.2 and the methods of 12.2.4.2.
- Blocking FIFO get/put wait until data/space becomes available: two tests.
- Analysis FIFO write order, unbounded capacity, interleaved reads/writes,
  peeks, flush and independent instances: six tests for 12.2.8.3.
- Analysis-port broadcast to two receivers, object-handle preservation,
  zero-subscriber writes and forwarding through an analysis export:
  four tests for 12.2.10.
- Blocking/nonblocking put and combined get-peek ports connected to FIFO
  exports: four tests for 12.2.5.1 and 12.2.8.1.3/12.2.8.1.4.

Port tests run normal UVM elaboration before observing resolved bindings.
Analysis receivers are inspected after write returns; no subscriber-call
order is prescribed and subscribers do not mutate transaction objects.
Blocking tests hold objections, use positive delays to observe the waiting
state, keep shared values in the test object and include watchdogs. Stateful
operations execute in separate statements before their results are printed.
Unavailable-read cases observe return status and queue state; they do not
claim to cover the required preservation of output arguments on failure.

The first 24 M2 cases match Verilator 5.052 with seeds 1 and 73.

The second M2 increment adds 24 cases in `tests/u14/` and `tests/u15/`,
bringing the suite to 277:

- Sequence-item context assignment/replacement, parent/depth/root/path
  queries, sequence-info flags, inactive sequencer references and virtual
  item/sequence classification: eight tests for 14.1.2.
- Sequence execution hooks and states, optional pre/post-body suppression,
  parent hooks, priorities, restart, state waiters, randomization-enable
  controls and starting-phase/automatic-objection controls: eight tests
  for 14.2.
- Sequencer arbitration and request/response-buffer size controls, explicit
  item acknowledgements, peek/get consumption, two-item transfers and
  response routing via item_done/put: eight tests for 15.3 and 15.5.

The 24 new cases also match Verilator 5.052 with both seeds. Handshake cases
connect the driver's pull port to the sequencer export during normal UVM
elaboration and exercise it in run phase, with automatic item recording
disabled. Shared request/response handles live in the test object. Positive delays make pending acknowledgements
observable and let response waiters settle; watchdogs bound blocking cases.
Responses copy routing IDs with set_id_info. Only explicitly assigned
transaction IDs are printed, never allocated sequence IDs. Counters are
initialized explicitly, and the standalone state-wait test uses a module
handle with a positive body delay.

Control-setting cases do not claim to cover automatic randomization,
automatic phase objections, arbitration among competing sequences or buffer
contents.

The third M2 increment adds 24 cases, bringing the suite to 301:

- Callback enable transitions, ignored mode values, append/prepend execution
  order, instance-local registration/deletion, required duplicate/removal
  warnings, typewide registration/deletion and get_all membership: twelve
  tests for 10.7, with type-pair and execution macros from B.4.
- Forward/reverse callback traversal, disabled-entry filtering, current
  callback identity, independent iterator positions and object contexts:
  four tests for D.1.
- Request/response channel FIFO order, independent bounds, non-consuming
  peeks, unbounded queues, accepted-write analysis notifications, combined
  master/slave interfaces and blocking transport waits/reuse: eight tests
  for 12.2.9, using int requests and string responses.

These 24 cases also match Verilator 5.052 with both seeds. Callback enable
values are assigned explicitly. Execution checks use documented
append/prepend order, while get_all checks compare membership and preserved
queue prefixes. The fixture type is named user_callback to avoid collision
with the macro-local cb identifier; expected values do not depend on that
type name. Iterators are not used to mutate callback registrations.

Channel tests use public typed ports/exports after normal elaboration,
without inspecting the protected FIFOs. Analysis monitors are read after
accepted writes. Transport tests keep shared values in the test object,
use positive delays to observe waiting and include watchdogs. That increment
did not cover TLM 1 nonblocking transport or callback name-based
registration/inheritance.

The fourth M2 increment adds 24 cases, bringing the suite to 325:

- TLM 2 generic-payload command/address accessors, unsigned data and
  byte-enable array copies/replacement, response predicates, streaming width
  and DMI hint settings: eight tests for 12.3.4.2.
- Generic-payload extension keys, handle retrieval, replacement, selective
  removal, payload isolation and clear/reuse: four tests for 12.3.4.2 and
  12.3.4.5.
- Blocking sockets with read completion and payload reuse, nonblocking
  forward completion, and an accepted forward request completed through a
  backward response with a phase-reference update: four TLM 2 transport
  tests for 12.3.2 and 12.3.5/12.3.6/12.3.8.
- Exact/glob callback registration and deletion within a search root,
  superclass typewide callback inheritance/deletion, and early exit on
  true/false callback results: eight tests for 10.7 and B.4.

These 24 cases match Verilator 5.052 with both seeds. Payload array and
length settings are kept consistent; mismatched independent lengths are not
covered. Data and byte-enable checks use accessor values rather than member
layout. DMI and streaming cases inspect settings without claiming actual DMI
access or target streaming behavior. Extension keys are compared through
base handles without prescribing numeric IDs.

Transport tests run after normal elaboration and compare transaction/delay
handle identity, result status and phase updates. Blocking targets fill
explicit two-byte READ requests. Nonblocking cases use IGNORE transactions
and complete one request either immediately or through a backward response.
Delay annotations are passed through without asserting their numeric
resolution or time-conversion behavior. Watchdogs bound the phase tests.

Name-based callback cases match full component paths and include matching
objects outside the chosen root. Inheritance uses the standard superclass
registration macro; early-exit cases verify that later callbacks are not
called. No expected result depends on hierarchy search enumeration order.

The fifth M2 increment adds 24 cases, bringing the suite to 349:

- Response-handler and queue defaults, per-instance controls, FIFO and
  transaction-ID retrieval, handler delivery and switching back to queues,
  clear/reuse, enabled/suppressed overflow errors, unbounded storage and
  undersized depth changes: 12 tests for 14.2.7 and 14.3.3.3.
- Sequence/sequencer current-item lifetimes through `item_done` and `get`,
  request/response history, response analysis-port routing, `execute_item`,
  idle `try_next_item`, single-candidate USER arbitration and child ancestry:
  eight tests for 14.3.3.2 and 15.3/15.4/15.5.
- Automatic starting-phase objections enabled/disabled, inherited child
  priority and a relevance gate that blocks the driver's request: four tests
  for 14.2.3/14.2.4/14.2.5.

Of these 24 cases, 19 match Verilator 5.052 with both seeds. The other five
retain the required response-error default, depth-change errors and USER
arbitration callback as spec-only expectations, with known seed 1 differences.
Expectations come from the standard; the pinned library differs at these points.

Response tests complete real driver requests and copy their IDs into replies.
Queued responses arrive before retrieval is allowed, making FIFO, selective
retrieval and handler switching deterministic without internal queue access.
Overflow tests observe the error control without prescribing which reply is
retained. History tests inspect values and explicit transaction IDs without
assuming snapshots or handle identity. The out-of-range history index is
strictly greater than the configured size.

Current-item and direct-execution tests observe the pending request before
acknowledgement. The relevance test uses a positive delay before opening the
gate; phase objections are checked on an isolated task-phase node inside
sequence callbacks and after natural completion. Waiting tests have watchdogs.

Current simulator totals combine fresh runs of these 24 cases with the
unchanged 325-case baseline after verifying test inputs, runner fingerprints
and simulator configurations.

M1's six spec-only cases and remaining clause coverage are retained;
starting M2 does not mark M1 complete. More sequence/sequencer and callback
behavior, TLM 1 nonblocking transport and broader TLM 2 timing/protocol
coverage remain M2 work. M2 is not complete.

### Sixth M2 increment

This increment adds 24 tests, bringing the suite to 373:

- Eight competing-sequence arbitration cases: FIFO request arrival with
  unequal priorities, reversed arrival order, STRICT_FIFO priority and
  equal-priority arrival, STRICT_RANDOM unique highest priority, USER selection
  of either lower-priority candidate, and RANDOM delivery membership.
  They cover 15.3.2.19, F.2.4.1 and the USER APIs of 15.3.2.3/15.3.2.4.
- Eight lock/grab cases: sequence APIs, sequencer APIs and cross-release,
  nested parent/child ownership and restoration, and blocked acquisitions
  that transfer after unlock. They cover 14.2.5.5–14.2.5.10 and
  15.3.2.8–15.3.2.13/15.3.2.15/15.3.2.16.
- Eight TLM 1 nonblocking transport cases: absent immediate response,
  full request storage, nonblocking and combined transport ports, slot reuse,
  independent channels, recovery after retiring a failed call, and request/reply
  object handles. They cover 12.2.9.2.2 and 12.2.4.2.11 through public interfaces.

All 24 match Verilator 5.052 with seeds 1 and 73. No new spec-only cases are
added; the suite has 362 tagged matches and eleven retained seed 1 differences.
Combined Ghost bundled runs have 95 matches and 278 failures with each seed;
the same tests fail at both seeds. kirimasim reports all 373 unsupported at
`uvm_object_wrapper`. Totals combine fresh runs of these 24 tests with the
fingerprint-verified unchanged 349-case baseline.

Arbitration request arrivals are separated by a positive delay before the
driver starts, so candidates are already pending. RANDOM output checks both requests
occur exactly once, without fixing their order or claiming a distribution test.
USER cases require a callback with two candidates; the single-candidate
requirement remains a separate spec-only case.

Lock queries use explicitly associated sequence objects on an idle sequencer.
Nested cases check the child can acquire under a parent lock, blocks its
parent while owning, then restores parent eligibility. Waiting acquisitions
are observed after a positive delay and before a delayed release. These are
ownership and blocking-API tests, not queued lock-versus-item ordering tests.

Immediate transport responses are computed synchronously from accepted-request
analysis and sent through the public response put port. Successful requests
are retired through the public request get interface, allowing slot reuse.
Failure cases do not prescribe the response output argument or partial queue
effects; recovery drains any residual request without asserting whether one
was queued. Object cases compare typed handle values and payloads. Blocking
tests retain watchdogs; no protected FIFO or arbitration queue is accessed.

### Seventh M2 increment

This increment adds 24 cases, bringing the suite to 397:

- Eight item-exclusion and availability cases: owner streams under lock/grab,
  lock waiting for an already granted item, FIFO lock ordering, child traffic
  under a parent lock, parent blocking under a child grab, and
  `has_do_available` transitions for lock and relevance gates.
- Eight termination cases: bound/unbound kill, lock cleanup, stopping two
  active bodies, flushing a driver-held request and accepting a fresh one,
  required post-kill hooks, and automatic-objection drop on kill.
- Eight default phase sequence cases: instance identity with randomization
  disabled, wrapper creation and randomization hooks, factory instance-override
  context, separate phase resources, higher-precedence null disabling,
  kill at phase end and two invalid wrapper types requiring errors.

Eighteen new cases match Verilator 5.052 with seeds 1 and 73. Six retain known
seed 1 differences: two lock-ordering cases, two missing post-kill-hook cases
and two invalid-default error cases. Their normative expected files remain
unchanged. Together with the fingerprint-verified 373-case baseline, totals
are 380 matches and seventeen known differences. Ghost bundled runs have
96 matches and 301 failures with each seed, with identical failing sets;
kirimasim reports all 397 unsupported at `uvm_object_wrapper`.

The driver acknowledges only live requests. After `stop_sequences` flushes
a held request, the test retrieves a fresh item before calling `item_done`.
Kill tests sample stopped state and start return after settling, then retain
an objection beyond the original delayed body action to expose surviving work.
Automatic objections are observed on an isolated task-phase node.

Default sequences run in the real runtime schedule. Phase objections leave
time for natural completion; a longer run objection also exposes a missing
phase-end kill. Randomization is checked through pre/post hooks, without
printing random values. Factory override paths follow the required sequencer
context and wrapper type name. Null-disabling uses build-time root versus
test precedence, not insertion-order assumptions. Invalid-type cases count
errors without prescribing diagnostic text.

M1 and M2 remain open. Queued ownership interactions, hierarchical stop and
response cleanup, further default-resource selection and broader callback/TLM
protocol coverage still need review and tests.

### Eighth M2 increment

This increment adds 24 cases, bringing the suite to 421:

- Eight stop cases: parent/child, siblings and a three-level tree; parent lock
  plus child grab cleanup; independence of another sequencer; automatic
  objections on standalone and nested sequences; and cancellation of an
  active `get_response` wait.
- Eight response-route cases: queue and handler rejection after natural
  finish, kill or stop; a live route surviving another sequence's kill; and
  a fresh route rejecting an old reply with the same explicit transaction ID.
- Eight default-resource cases: a nonmatching name; higher-precedence wrong
  types, including an unrelated null object; wrapper/instance precedence in
  both directions; null-wrapper disabling; and both equal-precedence queue
  orders with an interposed wrong-type entry.

Twenty-two match Verilator 5.052 at seeds 1 and 73. Two retain required
automatic-objection drop as spec-only seed 1 differences. The pinned stop
path leaves the root count raised; nested child kill drops only the child.
After observing counts, the tests clear the isolated objection. With the
fingerprint-verified 397-case baseline, totals are 402 matches and nineteen
known differences. Ghost bundled runs have 98 matches and 323 failures at
each seed, with the same failing sets. kirimasim reports all 421 unsupported
at `uvm_object_wrapper`.

Hierarchy probes inspect state and per-object hooks without assuming sibling
termination order. Independent work is allowed to finish normally after the
selected sequencer is stopped. Delayed body flags are sampled beyond their
original deadlines. The automatic-objection node is isolated from the phase
schedule, allowing its required count to be checked even on the known path.

Late responses copy routing IDs from real acknowledged requests. The warning
is checked through the severity counter. Queue probes wait for a bounded time
and cancel their own reader; handler probes inspect call counts. A stale
response must not contaminate a fresh route that reuses its transaction ID.
These cases do not claim that every already-delivered response queue is
cleared by stop.

Default resources are exercised in the real main phase. Root/test build
contexts establish distinct precedence. Equal-precedence cases use separate
resources and the public low-priority pool insertion API; filtering must
preserve the first valid entry's position. Constructor markers and identity
checks distinguish wrapper creation from an instance. Randomization checks
use hook counts rather than random values. M1 and M2 remain open.

### Ninth M2 increment (2026-11-01)

This increment adds 24 cases, bringing the suite to 445:

- Eight canonical-time cases: explicit and default names, the standard
  default-resolution API, absolute-unit conversion and replacement, reset
  across resolutions, scaled increment/decrement, alias mutation and a
  blocking annotation update with no simulation-time advance.
- Eight nonblocking socket cases: pass-through initiator and target paths,
  paired paths and nested paths, immediate completion and accepted requests
  with automatic backward completion or an updated phase.
- Eight callback iterator cases: static forward/backward exhaustion and
  reset, typewide context, independent integer positions and object contexts,
  and facade restart with valid current-callback observations.

Twenty-one new cases match Verilator 5.052 at seeds 1 and 73. Three retain
spec-only expectations: the constructor name differs at seed 1, the standard
time setter is missing at build time, and nested initiator backward routing
fails at seed 1. The suite has 423 matches and 22 known differences after
combining the fresh increment with the fingerprint-verified 421-case baseline.
Of the known records, 21 are runtime seed 1 differences and one is a build
failure without a runtime seed. Ghost bundled results have 103 matches and
342 failures with each seed; kirimasim has 444 unsupported and one missing-API
failure. The failing Ghost sets match across seeds.

Time comparisons use real tolerances and explicit unit conversions. The
scaled-operation case uses a 100-second scale literal so it is nonzero at
every legal time unit; it does not wait for that interval. Values stay within
canonical range and do not test sub-resolution rounding or negative times.
The standard setter is kept under its normative name rather than replaced
with the library's legacy API.

Socket cases use normal elaboration and parent-port/child-export hierarchy.
Connect methods supply the backward wiring; a manual workaround would hide
the nested initiator difference. Payload and delay identities, annotations,
phase references and statuses are observed, not internal port storage.
These cases do not establish full TLM 2 protocol or timing coverage.

Iterator positions stay opaque. Registration is completed before traversal;
disabled entries and instance-only entries are excluded where required.
Facade `get_cb` is observed after valid accesses, without prescribing its
value after exhaustion. M1 and M2 remain open.

### Tenth M2 increment (2026-11-01)

This increment adds 24 cases, bringing the suite to 469:

- Eight push-sequencer/driver cases: typed connections and hierarchy,
  blocking completion, ordered repeated requests, response routing and IDs,
  common request/response histories, response handlers and handle mutation.
- Eight sequence-action macro cases: item and child creation/context,
  unrandomized sends, randomized item and child sends, disabled child
  randomization, and combined item creation/randomization/execution.
- Eight generic-payload packing cases: public decoding in prescribed field
  order, scalar round trips, active data and byte-enable prefixes, fatal
  reports for short arrays, omitted source extensions and preserved
  destination extensions.

Twenty-one new cases match Verilator 5.052 at seeds 1 and 73. Three retain
spec-only expectations for repeated push delivery and its request/response
histories. The library leaves a completed request in its FIFO, so sending the
next request is rejected. No manual FIFO drain or pull acknowledgement is
added to make the push tests pass.

The suite has 444 matches and 25 known differences after combining the fresh
increment with the fingerprint-verified 445-case baseline. Of the known
records, 24 are runtime seed 1 differences and one is a build failure without
a runtime seed. Ghost bundled results have 105 matches and 364 failures with
each seed, with the same failing sets. kirimasim has 468 unsupported cases at
`uvm_object_wrapper` and one missing-time-API failure.

Push timing checks sample inside a positive blocking delay. Responses use
real request IDs and distinct request/response types. Macro randomization
uses singleton constraints and callback counts; item sends also check the
driver's received handle. Child hook checks distinguish `body` from the
optional pre/post hooks. Payload tests use public packer operations rather
than raw stream encodings or object markers. Fatal probes request termination
inside the report catcher and do not prescribe post-fatal payload contents.
README, glossary, FAQ and known-difference pages are updated in both
languages. M1 and M2 remain open.

### Eleventh M2 increment (2026-11-01)

This increment adds 24 cases, bringing the suite to 493:

- Eight library-registration cases: single/bulk duplicate suppression,
  enumeration after a caller prefix, local removal, absent-type warnings,
  typewide additions for future instances and static removal propagation.
- Eight library-selection/control cases: direct default-selector wrap and
  independent positions; standard mode defaults/updates, count-bound
  defaults/constraints, and initial/active/completed execution counts.
- Eight macro cases: combined child actions and alternate context, item and
  child factory overrides, randomized/unrandomized item hook order, field
  `rand_mode` after creation and typed-sequencer variable declaration.

Sixteen new cases match Verilator 5.052 at seeds 1 and 73. Two spec-only
removal cases differ at seed 1: absent removal does not warn, and static
removal does not update another existing instance. Six further spec-only
cases cannot build because seven standard sequence-library methods are
absent. Required calls are not replaced with legacy fields.

The suite has 460 matches and 33 known differences after combining the fresh
increment with the fingerprint-verified 469-case baseline. Known records
comprise 26 runtime seed 1 differences and seven build failures with no
runtime seed. Ghost bundled results have 107 matches and 386 failures with
each seed and identical failing sets. kirimasim has 486 unsupported cases at
`uvm_object_wrapper` and seven missing-API failures: one time setter and six
sequence-library cases.

Registration probes use public enumeration and membership counts without
assuming insertion order. Typewide additions are tested before and after
construction; removal checks distinguish local from static registration.
Selector calls store results in separate statements. Direct hook calls do
not establish a USER-mode execution result, and missing API cases do not
claim an executed counter observation.

Macro constraints have one legal result. Hook traces distinguish parent
`pre_do`/`mid_do`/`post_do`, randomization callbacks and driver receipt.
Factory probes inspect the created subtype and context; field-disabled
randomization still checks its callback. The typed declaration probe uses an
explicit cast before subtype access. Both README languages, glossary, FAQ
and known differences are updated. M1 and M2 remain open.

### Twelfth M2 increment (2026-11-01)

This increment adds 24 cases, bringing the suite to 517:

- Eight TLM 1 cases: blocking/nonblocking and combined master/slave imps
  delegate to distinct request/response siblings; combined exports preserve
  that routing. Integer requests and string responses exercise capacity,
  availability, peek retention and storage reuse.
- Eight low-level sequence cases: waiting for driver demand, default send
  without rerandomization, explicit rerandomization, delayed acknowledgement,
  selective transaction completion, implicit completion through `get`, a
  grant lock request and forwarding priority/origin to the current sequencer.
- Eight TLM 2 cases: blocking export completion, nested zero-wait annotation,
  repeated payloads, nonblocking forward/backward phase updates, a round trip
  with both paths explicitly connected, and nested exports carrying custom
  transaction/phase types in each direction.

All 24 new cases match Verilator 5.052 at seeds 1 and 73. After combining the
fresh increment with the fingerprint-verified 493-case baseline, the suite
has 484 matches and 33 known differences. The known records remain 26 runtime
seed 1 differences and seven missing-API build failures with no runtime seed.
Ghost bundled results have 107 matches and 410 failures at each seed, with
identical failing sets. kirimasim has 510 unsupported cases at
`uvm_object_wrapper` and seven missing-API failures.

The split imp's parent supplies no transfer implementation: its constructor
selects sibling FIFO components for the two directions. Failed reads do not
assert unspecified output arguments. Low-level send follows grant without
consuming time; explicit-ID waits start before the corresponding completion.
Positive acknowledgement delays expose the waiting state, and the grant
observer delegates to real sequencer arbitration.

Ordinary TLM 2 exports use normal parent-to-child hierarchy. The round trip
connects forward and backward paths separately. Targets expose shared handle
identity and canonical annotations, while the blocking test samples inside
a positive target delay. Custom phase types test generic propagation rather
than claiming a base-protocol exchange. Both README languages, glossary, FAQ
and current result counts are updated. M1 and M2 remain open.

### Thirteenth M2 increment (2026-11-01)

This increment adds 24 cases, bringing the suite to 541:

- Eight FIFO-analysis cases: blocking/nonblocking put and get fanout,
  blocking/nonblocking peek notifications, rejected puts and availability
  queries, and object-handle identity on both analysis paths.
- Eight `start_item` cases: explicit/item/parent sequencer precedence,
  nonnegative and negative priority selection, plus required ERROR and early
  return for null items, non-item sequences and missing sequencer context.
- Eight explicit-object callback macro cases: context switching, dispatcher
  exclusion, disable/reenable, typewide plus local membership, true/false
  early exit, traversal without a match and an empty external context.

Nineteen new cases match Verilator 5.052 at seeds 1 and 73. Five retain
spec-only expectations at seed 1: the library omits two kinds of FIFO peek
notification and emits FATAL instead of ERROR for three invalid `start_item`
inputs. The suite has 503 matches and 38 known differences after combining
the fresh increment with the fingerprint-verified 517-case baseline.
Known records comprise 31 runtime seed 1 differences and seven missing-API
build failures without runtime seeds. Ghost bundled results have 108 matches
and 433 failures at each seed, with identical failing sets. kirimasim has
534 unsupported cases at `uvm_object_wrapper` and seven missing-API failures.

FIFO observers keep separate histories, without assuming an order among
subscribers. Peek tests check retained occupancy independently from required
notification counts. Failed-read output arguments are ignored, and rejection
or availability queries do not add transactions to observer histories.

Sequencer-selection probes use real requests on three separately connected
drivers and observe normal arbitration and pre/mid/post hooks. Invalid-input
probes count the original report severity in a catcher without rewriting it,
then inspect the early return and absence of `pre_do`.

Callback macros receive stable external contexts and function callbacks.
Boolean matches stop before later callbacks. No-match and empty-context
cases inspect invocation counts without prescribing a return or fallthrough
policy. Both README languages, glossary, FAQ and known differences are
updated. M1 and M2 remain open.

### Fourteenth M2 increment (2026-11-01)

This increment adds 24 cases, bringing the suite to 565:

- Twelve put/get/peek/get-peek declaration families: blocking, nonblocking
  and combined interfaces route to two independently suffixed handlers.
- Six master/slave declaration families: integer requests and string
  responses retain the selected suffix in both directions.
- Three transport declaration families and the analysis declaration:
  request/response pairs and per-input histories reach their selected methods.
- Two additional cases preserve class handles on generated analysis inputs
  and bind generated master imps to separate request/response siblings.

All 24 new cases match Verilator 5.052 at seeds 1 and 73. Combined master,
slave and split-master cases also exercise successful nonblocking writes
after rejection and storage reuse, plus readiness before and after reads.
Their final sources were rerun on every runner. After combining this evidence
with the fingerprint-verified 541-case baseline, the suite has 527 matches
and 38 known differences: 31 runtime seed 1 differences and seven missing-API
build failures without runtime seeds. Ghost bundled results have 110 matches
and 455 failures at each seed, with identical failing sets. kirimasim has
558 unsupported cases at `uvm_object_wrapper` and seven missing-API failures.

Each generated imp is exercised through an ordinary port. Implementations
provide suffixed methods without unsuffixed transfer methods. Different lane
data and availability expose routing mistakes; delayed blocking handlers
verify completion before the call returns. Failed outputs are ignored.
The split case puts no transfer methods on the imp's parent and supplies
the request/response implementation handles explicitly.

B.5.11 has a heading and class description for nonblocking get/peek, while
its displayed invocation uses the peek-only spelling. That case explicitly
follows the heading and described class. The source comment and FAQ retain
this interpretation as a review item; fixed-release reproduction alone does
not resolve the spelling discrepancy. All tests remain `spec_check: ai`.
Both README languages, glossary, FAQ and current results are updated.
M1 and M2 remain open.

### Fifteenth M2 increment (2026-11-01)

This increment adds 24 cases, bringing the suite to 589:

- Eight library cases: static registration on two instances or two types,
  inherited membership and local additions, plus default RAND execution
  with one/two eligible types and singleton constraints on either type.
- Eight extension cases: polymorphic type-key/name identity, renaming,
  insertion/replacement/clearing through keys, and shared payload state
  through the `uvm_tlm_gp` alias.
- Eight finish-item cases: explicit completion IDs, virtual submission/wait
  dispatch, ordered mid-do mutation and post-do acknowledgement, and three
  required invalid-input guards.

Thirteen new cases match Verilator 5.052 at seeds 1 and 73. Eleven preserve
normative expectations at seed 1: four static-library construction cases,
two virtual-dispatch cases, two completion-ID cases and three input guards.
The guard paths terminate before their expected normal return. Combined
with the fingerprint-verified 565-case baseline, the suite has 540 matches
and 49 known differences: 42 runtime seed 1 differences and seven build
failures without runtime seeds. Ghost bundled results have 112 matches and
477 failures per seed with identical failing sets. kirimasim has 582
unsupported cases at `uvm_object_wrapper` and seven missing-API failures.

Library construction uses the standard subtype constructor pattern and
required macros without an extra implementation-specific initialization
call. Positive execution probes use instance registration and retain the
legal default count of ten. Forced choices find indices by public enumeration
and constrain the standard selection variable; unforced execution checks
only the total, without a distribution or order requirement. These probes
do not call or replace the missing standard control/counter APIs.

Finish-item observers delegate to real sequence/sequencer APIs and
acknowledge actual driver requests after positive delays. Required method
calls and transaction IDs are observed separately from successful data
transfer. The matching hook case snapshots mutation at submission and
checks post-do after acknowledgement. Invalid guards require ERROR and
return before mid-do; no post-fatal continuation is prescribed.

Extension probes dispatch through common base handles and compare type
identity without numeric IDs or literal qualified-name formatting. Names
of instances and types remain distinct concepts. Both README languages,
glossary, FAQ and known differences are updated. M1 and M2 remain open.

## M3: register model foundations (2026-11-01)

The first M3 increment adds 24 chapter 18 cases, bringing the suite to 613.
M1 remains at 229 cases and M2 at 360. Both retain open clause targets.

- Eight field cases: configured identity/layout and volatility, desired versus
  mirrored values, direct prediction of RO state, RO and W1C set policies,
  HARD/SOFT reset values and deletion of one reset kind.
- Eight register/block cases: rounded byte width and parent identity,
  LSB-ordered fields, desired-value slicing, aggregate prediction and reset,
  update need, recursive block reset, default-map selection and model locking.
- Eight map cases: byte/word units, little/big-endian address arrays,
  local/external addresses, independent map rights, base relocation, and
  hierarchical offsets with the narrowest bus width.

Twenty new cases match Verilator 5.052 at seeds 1 and 73. Four retain
spec-only differences at seed 1: pre-lock field lookup, pre-lock bus width,
the physical-address translation byte count, and hierarchical width/byte counts.
Pre-lock probes also observe the corresponding successful lookup/width after
locking; address arrays are checked separately from returned transfer widths.
Combined with the fingerprint-verified 589-case baseline, there are 560 matches
and 53 known differences: 46 runtime differences at seed 1 and seven
missing-API build failures without runtime seeds. Ghost bundled results have
116 matches and 497 failures per seed with identical failing sets. kirimasim has 606
unsupported cases at `uvm_object_wrapper` and seven missing-API failures.

The model-only operations do not read, write or reset a DUT. Direct prediction
ignores access policy, whereas set applies it. Physical address arrays follow
least-significant data order, including descending numbers for the big-endian
case. Multi-map register checks specify their map arguments; the library's
declared memory multi-mapping and null-map resolution deviations remain
outside the matching scenarios. No deprecated API or DPI is requested.

Both README languages now describe M3 as started. The glossary and FAQ explain
model values, map units and the remaining interaction work, and known
differences retain their normative expectations. Tool tests, metadata,
library integrity, evidence fingerprints and documentation links were checked.
All tests remain `spec_check: ai`; M1, M2 and M3 remain open.

## Second M3 increment: memory, prediction and map controls (2026-11-01)

This increment adds 24 cases, bringing the suite to 637 and M3 to 48.
M1 remains at 229 and M2 at 360; all three stages retain open targets.

- Eight memory cases: dimensions, map membership, indexed offsets and
  addresses, wide big-endian and word-addressed locations, relocation,
  effective access and registration on two independent interface maps.
- Eight field prediction cases: RC/RS reads, W1C/W1S/W1T and W0C/W0S writes,
  and write-once protection across SOFT versus HARD reset.
- Eight map cases: register/submap relocation, scoped default SOFT reset,
  preserved address arrays on rejection, shared RO/WO addresses, invalid
  submap lookup, conflicting permissions and independent auto-predict flags.

Twenty-two additions match Verilator 5.052 at seeds 1 and 73. Two retain
normative memory expectations at seed 1: location-specific offsets and
single-map effective access. The first ignores the location despite correct
external addresses; the second omits the map's RO access restriction.
Combined with the fingerprint-verified 613-case baseline, there are 582 matches
and 55 known differences: 48 runtime differences at seed 1 and seven missing-API
build failures without runtime seeds. Ghost bundled results have 134 matches
and 503 failures per seed with identical failing sets. kirimasim has 630
unsupported cases and seven missing-API failures.

The executable fingerprint for Ghost changed since the baseline. All 637
cases were therefore rerun at both seeds for its bundled library. A first
attempt discarded results when execution inputs changed again. The accepted
run uses a private snapshot of the executable and profiles. Its older
pinned-library smoke result is historical; the sampled build has no
pinned-mode measurement. Verilator and kirimasim retain compatible baseline
conditions.

The rights/access case follows 18.6.4.5's unshared-memory RW rights contract
separately from 18.6.4.6's effective map access. The two-interface memory case
matches the cited add_mem rule with no error.
That narrow setup does not resolve the release's multiple-map note or establish
shared-map hierarchy behavior. Memory tests do not store mirrors or access
DUT data. READ/WRITE predictions use synthetic observations, and auto-predict
flags do not establish automatic prediction during real traffic. Lookup
relocation cases use zero root bases; original report severity and required
return/output preservation are observed for the negative paths.

Both README languages, glossary, FAQ and known differences are updated.
Tool tests, metadata, pinned-library integrity, evidence fingerprints and
local documentation links were checked. All cases use UVM_NO_DPI, retain
spec_check: ai and request no deprecated API. M1, M2 and M3 remain open.

## Third M3 increment: adapters, predictors and frontdoor (2026-11-01)

This increment adds 24 cases, bringing the suite to 661 and M3 to 72 across
chapters 18–19. M1 remains at 229 and M2 at 360; all three stages remain open.

- Seven TLM adapter cases and one operation-descriptor array case: command,
  address, byte length/enables, allocation, response conversion, callback
  scope and prescribed array resize behavior.
- Eight predictor cases: metadata publication, RW/RO and RC/W1C policies,
  complete wide-word accumulation in both endian modes, ignored observations
  and target/value redirection.
- Eight frontdoor paths: read/write auto-prediction settings, a separate
  response, wide writes, big-endian read reconstruction and adapter context.

Twenty-two additions match Verilator 5.052 at seeds 1 and 73. Two retain
runtime differences at seed 1: predictor target redirection and big-endian
frontdoor read reconstruction. Combined with the verified 637-case baseline,
there are 604 matches and 57 known differences: 50 runtime seed 1 differences
and seven missing-API builds without runtime seeds. Ghost uses the same
executable/profile snapshot as the baseline; combined results have 140
matches and 521 failures per seed with identical failing sets. kirimasim
was measured over the whole suite on a newly frozen build, with corrected
cases refreshed, giving 654 unsupported cases and seven missing-API failures.

Frontdoor fixtures use real sequencer/driver handshakes and positive-delay
acknowledgements against testbench storage. Passive predictor fixtures use
separately supplied observations. They do not claim RTL or integrated bus
monitor coverage. Uniform TLM data bytes avoid a numeric byte-order mapping;
failed-read data and unspecified transfer order are left unconstrained.
The big-endian frontdoor read uses the standard TLM adapter and repeated payload bytes.
Virtual overrides match base argument names and extensions use a concrete token.

Both README languages, glossary, FAQ and known differences are updated, with
a diagram distinguishing active and passive fixtures. Tool tests, metadata,
pinned-library integrity, current input/runner/configuration fingerprints,
documentation links and diagram rendering were checked. All cases retain
spec_check: ai, UVM_NO_DPI and no deprecated API.

## Fourth M3 increment: memory transfers and register access hooks (2026-11-01)

This increment adds 24 chapter 18 cases, bringing the suite to 685 and M3
to 96: 79 in chapter 18 and 17 in chapter 19. M1 remains at 229 and M2 at
360; all three stages remain open.

- Eight memory frontdoor paths: nonzero location selection, separate
  responses, little-endian wide reads/writes, word addressing and full-width
  burst reads/writes.
- Eight register cases: clean/dirty update, W1C/W1S update commands, mirror
  checking and disabled comparison, and read/write bus-error propagation
  followed by successful retry.
- Eight access-hook cases: pre-write value replacement, pre-access rejection,
  post-read data and post-access status replacement, and register/field
  pre-read/pre-write order.

Twenty additions match Verilator 5.052 at seeds 1 and 73. Four retain
spec-only expectations: two for register hooks preceding field hooks and
two for physical memory burst beats using READ/WRITE kinds. Fixed UVM
reverses the hook order and passes abstract burst kinds to the adapter. Combined with the unchanged 661-case baseline
at 256d873, there are 624 matches and 61 known differences: 54 runtime seed 1
differences and seven missing-API builds without runtime seeds. The same
fixed executable/profile snapshots give Ghost 145 matches and 540 failures
per seed, with identical failing sets, and kirimasim 678 unsupported cases
plus seven missing-API failures. Input, runner, version and configuration
fingerprints were checked before combining evidence.

The memory burst fixtures align memory, bus and data-array element widths
at 64 bits; they do not establish narrow-memory packing or partial-beat
behavior. Failed-read data and the failed-operation mirror boundary are
unconstrained. The storage driver is not an RTL DUT or UVM memory mirror.
Access-hook cases override inherited methods without registering callback
objects. Broader memory/error/policy conditions and integrated prediction
remain open.

Both README languages, glossary, FAQ and known differences are updated.
Tool tests, metadata, pinned-library integrity, evidence fingerprints and
local documentation links were checked. All cases retain spec_check: ai,
UVM_NO_DPI and no deprecated API.

## Fifth M3 increment: custom frontdoors, callbacks and virtual layout (2026-11-01)

This increment adds 24 cases, bringing the suite to 709 and M3 to 120:
95 in chapter 18 and 25 in chapter 19. M1 remains at 229 and M2 at 360;
all three stages remain open.

- Eight custom frontdoor cases: register/memory data and status, an unmapped
  register, operation and sequencer context, and map-specific replacement.
- Eight registered callback cases: value/status changes, early rejection,
  removal, same-register method/callback order and field post-prediction.
- Eight virtual-register/field foundations: parent/unimplemented state,
  static packing/stride, map/address queries, field layout/order/name lookup
  and byte width rounded to the implementing memory.

Twenty-three additions match Verilator 5.052 at seeds 1 and 73. One retains
the memory-rounded byte width required by 18.9.1.2.9 as spec-only. Combined
with the unchanged 685-case baseline at 7206861, there are 647 matches and
62 known differences: 55 runtime seed 1 differences and seven missing-API
builds without runtime seeds. The same fixed executable/profile snapshots
give Ghost 149 matches and 560 failures per seed with identical failing sets,
and kirimasim 702 unsupported cases plus seven missing-API failures. Input,
runner, version and configuration fingerprints were checked before merging.

The custom sequence models storage in its body; it does not exercise the
adapter/driver path. Registered callback cases distinguish inherited methods
from registration and supply one field prediction without bus traffic.
Virtual-register cases query static model layout without data transfers,
dynamic allocation or reservation-ownership checks. A bilingual FAQ table
explains memory-word stride and external-address calculation.

Both README languages, glossary, FAQ and known differences are updated.
Tool tests, metadata, pinned-library integrity, evidence fingerprints and
local documentation links were checked. All cases retain spec_check: ai,
UVM_NO_DPI and no deprecated API.

## Sixth M3 increment: virtual transfers and memory regions (2026-11-01)

This increment adds 24 chapter 18 cases, bringing the suite to 733 and M3
to 144: 119 in chapter 18 and 25 in chapter 19. M1 remains at 229 and M2 at
360; all three stages remain open.

- Eight frontdoor cases: packed/padded virtual array access, partial-field
  preservation and cross-location reads, wide memory over a narrow bus,
  region-relative read/write and virtual-read error/retry.
- Eight virtual implementation cases: region geometry, movement within and
  between memories, release/reuse, static release rejection, overlap
  rejection, omitted-memory resize and region-owner lookup.
- Eight memory-manager cases: rounded reservation geometry, overlap/bounds,
  individual/all release, order-independent iteration/reset, compatible
  reconfiguration and a singleton allocation policy.

Twenty-two additions match Verilator 5.052 at seeds 1 and 73. Two retain
required results as spec-only: resizing without a memory argument and the
region's implementing virtual-array owner. Combined with the unchanged
709-case baseline at 92ee613, there are 669 matches and 64 known differences:
57 runtime seed 1 differences and seven missing-API builds without runtime
seeds. The same fixed executable/profile snapshots give Ghost 150 matches
and 583 failures per seed with identical failing sets, and kirimasim 726
unsupported cases plus seven missing-API failures. Input, runner, version
and configuration fingerprints were checked before merging.

Transfers use the adapter, sequencer and positive-delay testbench driver,
without an RTL DUT or virtual-register mirror. Failed-read data is left
unconstrained. Dynamic cases release through the virtual register; direct
manager release protection and virtual-register random allocation remain
open. Iteration does not prescribe address order, reconfiguration checks
values, and the request policy has one legal start location. A bilingual
FAQ diagram distinguishes dynamic and static implementation lifecycles.

Both README languages, glossary, FAQ and known differences are updated.
Tool tests, metadata, pinned-library integrity, evidence fingerprints,
local documentation links and the new diagram rendering were checked.
All cases retain spec_check: ai, UVM_NO_DPI and no deprecated API.

## Documentation organization (2026-11-01)

Both README files now describe current scope, prerequisites, commands,
results and open work. Increment narratives remain in this history.
Detailed test/development instructions, current evidence methodology and
source provenance have paired guides. All guides have corresponding English
and Japanese content, and glossary entries use the same order. The original
LICENSE is unchanged; a complete, non-authoritative Japanese translation is
available. tools/UPSTREAM points to the paired provenance guides in both
languages. This changes documentation only: 733 tests, 669 tagged oracles,
64 spec-only cases and the recorded measurements remain unchanged.

## Seventh M3 increment: allocation, virtual callbacks and user backdoors (2026-11-01)

This increment adds 24 cases, bringing the suite to 757 and M3 to 168:
135 in chapter 18 and 33 in chapter 19. M1 remains at 229 and M2 at 360;
all three stages remain open.

- Eight virtual-allocation cases: supplied policy, region/array geometry and
  address, release/reuse, same-memory and cross-memory relocation,
  contradictory-policy and static rejection, and wide-memory units.
- Eight virtual callback cases: register data/status, field-slice changes,
  parent write-hook order and standalone field post-write order.
- Eight user backdoor cases: raw poke/peek, RO/W1C write and RC read effects,
  memory locations, block/local handler precedence and error/retry.

Twenty-two additions match Verilator 5.052 at seeds 1 and 73. The standalone
field post-write callback order retains its required `cM` result as spec-only;
the library runs `Mc`, while the parent-operation control matches. The RC user-
backdoor case also retains a zero post-read mirror with explicit auto-prediction;
the library instead mirrors the sampled value despite correctly clearing storage. Compatible
733-case baseline records at ac008b6 combine with fresh measurements to give
691 matches and 66 known differences: 59 runtime seed 1 differences and seven
missing-API builds without runtime seeds. The same fixed snapshots give the
project's guest Ghost 150 matches and 607 failures per seed with identical
failing sets, and kirimasim 750 unsupported cases plus seven missing-API
failures. Input, runner, version and configuration fingerprints are checked.

The allocation policies have one legal start and establish controlled
handoff rather than statistical allocation behavior. User backdoors model
storage with required pre/post helper calls and keep UVM_NO_DPI; they do not
exercise a vendor backend or HDL path. Failed-read data is unconstrained.

The reporting policy and bilingual Issue form follow kirimasim-tests:
commercial simulator execution/comparison and reuse of third-party outputs,
diagnostics or anonymized summaries are excluded. The form includes required
confirmation; blank issues are disabled for ordinary contributors. It is
not an automatic content filter. Guest Ghost publication and privacy remain
separate from commercial-product results; the alias is not a posting bypass.

README stays current-state only. Results, testing guide, FAQ, glossary,
known differences, provenance and this history are updated in both languages.
Tool tests, metadata, library integrity, evidence fingerprints, bilingual
structure, links and Issue-form YAML were checked. No commercial simulator
results were used. All tests retain spec_check: ai and no deprecated API.

## Eighth M3 increment: annex E register and memory test sequences (2026-11-01)

This increment adds the first 24 annex E cases in a new directory, bringing
M3 to 192 and the suite to 781 in 15 chapter/annex directories. Chapters 18
and 19 remain at 135 and 33 cases; annex E has 24. M1 remains at 229 and M2
at 360. All stages retain open targets.

Six cases each exercise hardware-reset checking, bit bash, register access
and memory walk. They cover selected single/block sequences, available maps,
hierarchy and exclusion resources. Register access shares storage between
custom frontdoors and user backdoors; other families use custom frontdoors.
All handlers use positive delays without RTL, HDL paths, DPI or vendor backends.
Reset storage is initialized before the sequence; physical DUT reset behavior
remains untested. Expected outputs constrain traffic, data consistency and
fault detection rather than internal patterns, order or diagnostic wording.

Each data-fault case has a clean run first: wrong reset value, a stuck
register bit, disagreement between access paths and a stuck memory bit.
Exact-scope exclusions include peer or directly selected controls. Observation
counters restart before each fault or direct control. The
block-scoped memory-walk exclusion remains spec-only: E.6.2 names
NO_MEM_WALK_TEST, while the pinned wrapper checks NO_MEM_ACCESS_TEST instead.
The direct single-memory control still works.

Twenty-three additions match Verilator 5.052 at seeds 1 and 73. Compatible
757-case baseline evidence at 4c7f452 combines with fresh final measurements
to give 714 matches and 67 known differences: 60 runtime seed 1 differences
and seven missing-API builds without runtime seeds. The same fixed snapshots
give guest Ghost 152 matches and 629 failures per seed with identical failing
sets, and kirimasim 774 unsupported cases plus seven missing-API failures.
The two annex E guest matches observe skip behavior without transfers.
Current input, runner, version and configuration fingerprints were checked.

README remains focused on current scope. Both languages of results, testing,
FAQ, glossary, known differences and this history are updated. A paired FAQ
table maps sequence families to their observations. Checks cover tool tests,
metadata, pinned-library integrity, bilingual structure, local links, public
privacy and staged whitespace. No commercial simulator results were used.
All cases retain spec_check: ai, UVM_NO_DPI and no deprecated API.

## Ninth M3 increment: memory/shared access and test selection (2026-11-01)

This increment adds 24 annex E cases, bringing M3 to 216 and the suite to
805 in 15 chapter/annex directories. Chapters 18 and 19 remain at 135 and 33;
annex E reaches 48. M1 remains at 229 and M2 at 360. All stage targets stay open.

Six cases each cover memory frontdoor/backdoor access, shared-register
access, shared-memory access and dispatcher selection. The fixtures check
four memory locations, two/three maps and directed writer/reader observations,
hierarchy, exact-scope exclusions and read-data faults after clean controls.
Observation windows clear counts, masks and last-writer metadata without
changing shared storage. Random payloads and internal access order/counts
are not printed as oracles. No RTL, HDL DPI or vendor backend is involved.

The dispatcher uses a subclass of the standard's virtual base. It checks the
default 64-bit all-tests mask without running all selections, zero selection
with a reset control, individual reset/register-access/memory-access flags,
and ORed bit-bash/memory-walk flags in the order specified by 17.2.2.10.
The combined access wrapper and HDL-path sequence remain open.

Twenty-three additions match Verilator 5.052 at seeds 1 and 73. One retains
E.5.1's NO_MEM_SHARED_ACCESS_TEST exclusion as spec-only; pinned UVM checks
NO_MEM_ACCESS_TEST instead. A separately scoped memory remains a successful
control. Compatible 781-case records at c253fc9 combine with final fresh
measurements to give 737 matches and 68 known differences: 61 runtime seed 1
differences and seven missing-API builds without runtime seeds. The same fixed
snapshots give guest Ghost 153 matches and 652 failures per seed with identical
failing sets, and kirimasim 798 unsupported cases plus seven missing-API failures.
Guest annex E matches cover only skip conditions. Current
input, runner, version and configuration fingerprints were checked.

Both languages of README, results, FAQ, glossary, known differences and
history are updated. The FAQ table covers all eight selected sequence groups;
remaining work and guest measurement scope are explicit. Checks include
41 tool tests, 805 metadata records, pinned-library integrity, bilingual
structure, local links, historical preservation, privacy and staged whitespace.
No commercial simulator results were used. All tests retain spec_check: ai,
UVM_NO_DPI and no deprecated API.

## First M4 increment

The following entries describe earlier ledger formats; [the current versioned-data guide](requirements.md#versioned-data-and-generated-inventory) gives the schema and update rules to use today.

Start the [requirement ledger](requirements.md), retaining all M1–M3 targets
as incomplete. Index all 805 unchanged tests and the existing 2,504 clause
identifiers. Propose candidate roots 5–19/B–G (2,479 identifiers), context
roots 1–4 (16) and deferred deprecated annex H (9). This is a scope proposal,
not denominator approval. Normative decomposition remains incomplete and
no percentage is published.

Add 36 original bilingual AI-drafted obligations across core UVM, reporting,
factory, phases, objections, configuration, policies, callbacks, TLM,
sequences/sequencers, register models and annex E, plus unlinked candidates
for databases, pools, agents, HDL deposit, string splitting and command-line
arguments. Thirty requirements link directly to existing tests; one separate
parent-register test is a control, leaving 774 tests without requirement links.
Thirty-five clause identifiers have partial decompositions and 2,469 remain
unassessed. No entry is marked human-reviewed or complete.

The census distinguishes 356 primary-focus identifiers from 814 identifiers
with any UVM citation. For candidate identifiers it reports 2,123 with zero
primary tests, 157 with one and 199 with at least two. These placement counts
are not a normative denominator or a sufficiency judgment. Explicit oracle
anchors are not measured passes; direct links retain known differences.

Add validation, inventory and index-proposal commands. Reject malformed or
non-bilingual data, duplicate IDs/keys, unknown references, absent oracle
anchors, stale input fingerprints and unsupported approval claims. Preserve
linked snapshots during sync until reassessment; keep controls separate and
protect canonical inputs from generated outputs. Add the ledger check to CI
and update the paired guides, FAQ and glossary.

Validation passes 61 tool unit tests, 805 metadata records, the 36-entry ledger
and pinned-library integrity. Verify bilingual structure, local links,
historical preservation, canonical license, privacy and whitespace. Existing
805-case input/runner fingerprints still match the recorded Verilator,
kirimasim and guest evidence; simulation sources, expectations, runners and
library lock are unchanged. No new simulation or commercial result is used.

## Second M4 increment

Add 139 original bilingual AI-drafted obligations, bringing the ledger to
175. There are 163 requirements with direct links to 190 distinct tests,
12 without direct tests, one separate control test and 614 tests with no
requirement link. The 36 original entries retain their identities and text.
The scope remains proposed and the normative inventory incomplete: 115 clause
identifiers are partially decomposed and 2,389 unassessed. No denominator,
percentage, human review or stage completion is asserted.

Map all existing primary-focus tests in chapter 5 (42), annex B (54), annex C
(16), annex D (6) and annex E (48). Split object lifecycle time/event rules,
invalid field-operation accessors and callback traversal operations into
separate obligations. Use multiple fixtures where conditions differ and allow
several independent obligations to share one test. Distinguish each exclusion
resource's actual name and element/block scope. Preserve known library
expectations and B.5.11's conflicting-invocation interpretation for review.

Keep six new annex E obligations unlinked: register-access block exclusion,
the combined access wrapper, HDL-path accessibility, the walking-ones
algorithm and two unknown-policy skip rules. Existing location masks are
linked only to a necessary access property, not promoted to full algorithm
verification. An empty unmapped-test queue does not finish decomposition.

Add root totals and a backlog command with an optional exact-root filter.
Separate requirements without direct tests, tests without either role and
unassessed identifiers, retaining context/deferred scope. Assign requirement
roots by their own clauses and test roots by primary citation, including
cross-root links from chapter 17 to annex E. Validate the whole ledger before
filtering; protect generated-output destinations. Extend the regression suite
with eight checks for these distinctions and update the paired guides.

Validation passes 69 tool unit tests, 805 metadata checks, all 175 ledger
entries and pinned-library integrity. Check generated full/root reports,
root/global totals, local links, bilingual structure, history and privacy.
Simulation inputs, runners, expectations and lock are unchanged; recorded
Verilator, kirimasim and guest input/runner fingerprints still match all
805 cases. No new simulation run or commercial result is used.

## Third M4 increment

Add 180 original bilingual AI-drafted requirements for reporting, factory,
phasing, objections/callbacks and policies. The ledger now has 355 entries:
331 requirements directly linked to 374 tests, 24 without direct tests, one
separate control and 430 tests with neither link role. Partially decomposed
clause identifiers increase to 257, with 2,247 unassessed. Scope and denominator
remain unapproved and every requirement review remains AI-only.

Map all existing primary-focus tests in chapters 6 (28), 8 (32), 9 (19),
10 (36) and 16 (80), in addition to the five roots mapped previously. Refine
the existing callback-mode requirement's conditions/expectations and add an
out-of-range-argument fixture rather than duplicating its contract. Keep the
other 174 earlier entries unchanged. Cross-root links assign print/sprint
requirements to chapter 5, inheritance to annex B and phase-retry behavior
to chapter 13, without changing the tests' primary focus.

Separate configuration witnesses from behavior: report-statistic merging,
quit termination, ready-to-end cap enforcement, clear without dropped
callbacks, null active-object pushes, object-side active-policy synchronization,
comparer message caps, reference-mode copy errors, array/name output controls
and oversize integral rejection form 12 newly unlinked obligations. Getter
values, one retry, successful boundary tests and policy-side stacks are not
promoted to those claims. Retain a default-ready-accessor spelling conflict
as an explicit interpretation for review. Cross-check quit-action wording
against the declared UVM_COUNT and root termination clauses rather than
introducing an undeclared action. Repeated identical expected lines
are anchored once while the runner continues to check the full sequence.

Add ledger_inputs_sha256 to generated inventory/backlog JSON. Hash normalized
scope/ledger/index objects plus catalog identity, including existing test
fingerprints. Full and filtered views share the input identity; formatting,
Japanese escaping and repository location do not change it. Semantic edits,
review/link changes and accepted snapshot changes do. The identity approves
neither coverage nor execution success and is distinct from runtime evidence.

Validation passes 74 tool unit tests, including five new identity regressions,
805 metadata checks, 355 ledger entries and pinned-library integrity. Reconcile
root/global queues, generated identities, bilingual structure, local links,
history, privacy and whitespace. The 805 simulation inputs, expectations,
runners and lock are unchanged; recorded Verilator, kirimasim and guest
input/runner fingerprints still match. No simulator rerun or commercial result
is used. Update README, the paired guides, FAQ and glossary to this state.

## Thin-area expansion across M1–M4

Add 20 fixtures where draft requirements lacked direct tests or execution
conditions were thin. M1 adds ten cases for database connection hooks, distinct
pool-key counts, agent activity, string splitting and command-line suffix
queries, opening chapter/annex directories 7, 11, 13, F and G. M2 adds four
cases that stop established pending lock/grab waiters, check another waiter's
survival and complete fresh transfers. M3 adds six cases for the combined
register/memory access wrapper, register-access block exclusion and registered
custom-policy skips. Stage allocations become M1 239, M2 364 and M3 222;
there are 825 simulations in 20 directories.

Recheck the affected standard clauses before mapping expectations. Database
fixtures control connection hooks without streams or a real backend. Empty
string fields retain delimiter boundaries, and argument tests compare suffix
membership without imposing order. Queued ownership tests use positive delays,
public state and actual driver traffic, without private queue inspection.
Combined access fixtures share frontdoor/user-backdoor storage, including a
child hierarchy, and use location masks rather than exact randomized data.
Skip tests restart observation windows and retain independent working controls.

Map all 20 new cases and 24 selected existing FIFO fixtures, 23 of which
previously had no requirement link. Add 21 requirement drafts and supply direct
tests for nine formerly unlinked drafts. The ledger becomes 376 AI drafts:
361 directly linked requirements, 417 directly linked tests, 15 requirements
without direct tests, one separate control and 407 tests with neither link role.
The catalog has 274 partially decomposed and 2,230 unassessed identifiers;
363 have primary-focus tests and 840 have any citation. Candidate primary-focus
counts are 2,116 zero, 159 one and 204 at least two. Preserve all 805 existing
index snapshots and add only the 20 new input identities after reassessment.
Scope, inventory and M1–M4 remain incomplete; no denominator is approved.

Measure new final inputs with unchanged runners and fixed simulator snapshots.
Sixteen new cases match Verilator 5.052 at seeds 1 and 73. Two command-line
cases differ under the pinned library's empty no-DPI argument enumeration.
The combined wrapper's block exclusion still permits memory accesses, and
single bit bash accesses a registered custom-policy register; both keep the
standard skip expectation. Combined with the unchanged 805-case baseline at
[a7522cc](https://github.com/kurochan001/kirimasim-uvm-tests/commit/a7522cc1345dc80babca37d55c0b255f2df01350),
there are 753 matches and 72 known differences: 65 runtime seed-1 differences
and seven missing-API builds without runtime seeds. Do not weaken expectations
to match these differences.

New Ghost bundled runs have five matches and fifteen failures at each seed;
the failing sets agree. Combined results are 158 matches and 667 failures.
The new matches are one pool-count case, two agent cases and both argument
queries; no new annex E transfer claim is established. kirimasim adds twenty
unsupported results, for 818 unsupported and seven missing-API failures overall.
Input, runner, configuration, executable/profile identities are checked before
combining batches. Guest identity and raw diagnostics remain private; commercial
simulator results are not used.

Update all current paired guides, add four FAQs and four glossary terms
(84 FAQs and 96 terms), and preserve previous history. Validate 74 tool tests,
825 metadata records, 376 ledger entries, pinned-library integrity, bilingual
structure, local links, canonical license, evidence fingerprints and whitespace.

## Second thin-area expansion across M1–M4

Add twenty simulations: ten M1 cases for cumulative report-server statistics,
objection clear without dropped callbacks, null active-object pushes,
reference-mode copy errors and oversize integral-pack errors; four M2 cases
for unavailable FIFO get/peek output preservation with two-state values and
object handles; and six M3 cases for sub-byte/byte-aligned partial memory
transfers and failure/retry status. Stage totals become M1 249, M2 368 and
M3 228, with 845 simulations in the same twenty directories.

Each negative contract has independent working controls. Server setup uses
public message execution and explicit severity setters, without global server
replacement. Clear checks both method and registered callback probes, with
positive delays and normal partial drops. Null pushes observe stack depth,
top and real pops. Invalid copy operands/results and invalid packed state
remain uninspected; fresh objects or policies prove valid deep-copy/64-bit
boundary operation. Diagnostic IDs/text and undefined recovery are unconstrained.

FIFO cases retain the standard's unchanged-output postcondition, while flagging
the declared output formal and SystemVerilog 13.5 copy-out semantics as a
signature/prose interpretation issue. Successful get/peek controls still
check delivery and occupancy. For 20-bit memory on an 8-bit bus, separate
address, direction and data observations from the logical-bit width expectation
8, 8 and 4; the pinned run reports 8, 8 and 8. Keep the sub-byte interpretation
open for review, without assigning a confirmed library bug. The 24-bit/16-bit
bus controls expect and reproduce byte-aligned widths 16 and 8. They prepare
storage through public address lists rather than independently certifying
translation. Upper padding, failed-read data and general burst-array packing
remain unconstrained or unassessed.

Map all twenty new cases and thirty-four previously unlinked register/memory,
virtual-register/field and custom-frontdoor fixtures. Add thirty requirements
and provide direct tests for five previously unlinked drafts. The ledger has
406 AI drafts, 396 directly linked requirements, 471 directly linked tests,
ten requirements without direct tests, one separate control and 373 tests
with neither link role. There are 292 partial and 2,212 unassessed identifiers;
363 have primary-focus tests and 843 have any citation. Candidate primary-focus
counts are 2,116 zero, 156 one and 207 at least two. No stage, normative inventory,
review target, scope or denominator is declared complete/approved.

Correct three existing read fixtures whose primary citation and description
named the write clause. Their bodies and expected outputs stay unchanged;
reassess the index and rerun all three at both seeds. Preserve all other 822
baseline input snapshots. Compatible evidence combines those unchanged records
from [2100ad5](https://github.com/kurochan001/kirimasim-uvm-tests/commit/2100ad5315fe595c262be4f8040912cef82ebd55)
with measurements of twenty new and three citation-corrected final inputs,
using unchanged runners and fixed executable/profile snapshots.

Twelve new cases match Verilator 5.052 at seeds 1 and 73. Eight remain known:
two required oversize-pack errors are missing, four FIFO output cases retain
the signature/prose tension, and two sub-byte width cases retain the logical-bit
interpretation. The 24-bit controls match. Including the baseline, there are
765 matches and eighty known differences: 73 runtime differences at seed 1
and seven missing-API builds with no runtime seed. Standard-derived and explicitly stated
interpretation oracles are not replaced with backend output.

New Ghost bundled runs match the four FIFO sentinel cases and fail sixteen
other cases at each seed; the failing sets agree. The three citation-corrected
cases retain their previous two matches/one failure. Combined results are
162 matches and 683 failures; these do not identify simulator/library causes,
confirm the pinned library or establish new annex E transfers. kirimasim adds
twenty unsupported records, for 838 unsupported and seven missing-API failures.
Guest identity and raw diagnostics remain private; commercial results are unused.

Update current paired guides and retain all earlier historical records. Add
three FAQs and three glossary terms, reaching 87 questions and 99 terms.
Validate 74 tool tests, 845 metadata records, 406 ledger entries, library integrity,
609 local links, language-pair structure, canonical license, whitespace and all
current input/runner/configuration fingerprints before combining evidence.

## Third thin-area expansion across M1–M4

Add twenty cases: twelve M1 cases for printer field/array emission, comparison
message caps, no-override factory queries, finite quit limits and actual
ready-iteration caps; four M2 cases for targeted/empty/duplicate-ID response
retrieval and live sequence-route isolation; four M3 cases for interleaved
wide-register prediction and write/read byte enables. Stage totals become
M1 261, M2 372 and M3 232, with 865 simulations in twenty directories.

Printer membership checks use built-in table/line emitters, real field-macro
arrays, unique values and reuse controls. Finite-window middle omission remains
optional. Comparison probes count individual reports inside the hook, without
short-circuiting fields or counting later rollups; all mismatch results remain
visible and a cap-five control proves the report path. Factory lookup is
compared with real ordinary creation for object/component wrappers. The
no-override name query and zero comparer cap retain normative expectations.

Quit-limit cases use UVM_COUNT, actual pre_abort traversal and a delayed guard
against later-time continuation. They do not impose same-evaluation ordering
after a simulator finish request. Interpret the undeclared UVM_QUIT wording
using F.2.2.2/F.7.3.2; the actual component hook is 13.1.4.6, despite F.7.3.2's
printed reference to 13.1.4.1.6. Ready callbacks always pair their raise with a
delayed drop, which would keep re-arming without the configured cap. Limits
two/three bound the real callback count and reach phase_ended; permanent
undropped objections and sibling-phase conditions remain unassessed.

Response fixtures establish waits with positive delays and copy both routing
IDs from real acknowledged requests. Nonmatching arrivals do not complete a
targeted wait; duplicate matching IDs are checked by membership without a tie
order. Empty waits re-arm after consumption. Equal transaction IDs across two
live sequences still route separately. Predictor fixtures interleave two wide
registers on little/big-endian maps, including reversed address arrival, without
private pending-map access. Two byte-aligned fields exercise low/high/disabled
lanes for RW writes and RO reads, with active prediction off. Pending-check
reporting, sub-field masks, RTL timing and all protocol/policy combinations
remain open.

Add 31 draft requirements, map all twenty new cases and the remaining 23
unmapped existing chapter 19 tests, and provide direct links for six previously
unlinked core drafts. The ledger has 437 AI drafts: 433 directly linked
requirements, 514 directly linked tests, four requirements without direct tests,
one separate control and 350 tests with neither link role. Chapter 19's 37
primary-focus tests all have links, while its decomposition is still partial.
Value-array defaults/prefix/zero growth, adapter context and conversion,
prediction/publication and backdoor access/policies have explicit observations.

The catalog has 305 partial and 2,199 unassessed identifiers; 365 have primary
focus and 853 any citation. Candidate primary-focus counts are 2,114 zero,
156 one and 209 at least two. Preserve every existing test/index snapshot,
runner and library lock. Object-side policy synchronization, HDL deposit,
HDL-path accessibility and the full memory-walk algorithm remain without direct
tests. Scope, denominator, normative inventory and milestone targets stay open.

Seventeen new final inputs match Verilator 5.052 at seeds 1 and 73; three
retain known differences: two no-override name lookups and the zero comparer
cap. No expectation is copied from backend output. Combined with the unchanged
845-case baseline at [9112476](https://github.com/kurochan001/kirimasim-uvm-tests/commit/91124768db9f537c763d1ca67afc88feec66f65b),
there are 782 matches and 83 known differences: 76 runtime seed-1 records and
seven missing-API builds without runtime seeds. This is compatible evidence,
not a single rerun of all cases.

New Ghost bundled runs match both no-override queries and the duplicate-ID
response membership case, and fail seventeen others at each seed. Failing sets
agree, giving 165 matches and 700 failures overall. kirimasim adds twenty
unsupported cases, for 858 unsupported and seven missing-API failures.
Executable/profile/configuration and current input/runner identities are checked
before combining. Guest identity and raw diagnostics stay private; commercial
simulator results are not used.

Update paired guides, add four FAQs and four glossary terms (91 questions,
103 terms), and retain all earlier history. Validate 74 tool tests, 865 metadata
records, 437 ledger entries, pinned-library integrity, language-pair structure,
local links, canonical license, whitespace and current evidence fingerprints.

## Fourth thin-area expansion across M1–M4

This increment adds twenty simulations to the 865-case baseline at
[b77962b](https://github.com/kurochan001/kirimasim-uvm-tests/commit/b77962bb48072147a5b196e5afbf3401538cc1d8),
reaching 885 cases: 271 M1, 376 M2 and 238 M3. All prior test inputs remain
unchanged. M1 adds ten pool/queue fixtures for traversal endpoints/cursors,
global sharing, insertion boundaries, empty pops and repeatable waiting.
M2 adds four FIFO concurrency fixtures: flush with a blocked producer,
two consumers, two peeking observers and independent analysis-FIFO wakeups.
M3 adds six memory hook fixtures for data/offset/map changes, abort/retry,
post-read composition and post-write order/status.

Verilator 5.052 with pinned UVM matches sixteen new cases at seeds 1 and 73.
Four retain spec-only expectations: front/back empty-pop warnings, memory
pre-read map redirection and memory post-write callback order. The compatible
full snapshot has 798 matches and 87 known differences (80 runtime records
first differ at seed 1; seven missing-API builds have no runtime seed results).
Ghost bundled matches five additions and differs on fifteen at each seed;
the full set is 170 matches and 715 differences, with identical failing sets.
kirimasim marks all twenty additions unsupported, reaching 878 unsupported
and seven missing-API failures. Executable/profile snapshots and runner/library
fingerprints remain compatible; no new pinned-mode Ghost result is claimed.

M4 adds 53 AI drafts and maps all twenty additions plus 21 existing
memory/register-map query fixtures. The ledger has 490 drafts, 486 with direct
links to 555 tests, one additional control and 329 unmapped tests. Of 2,504
identifiers, 354 have partial decomposition and 2,150 remain unassessed.
There are 381 primary-focus identifiers and 874 with any citation. The 2,479
candidate identifiers have a primary-focus census of 2,098 zero, 170 one and
211 at least two. Four drafts still lack direct tests. Scope remains proposed;
no human review, denominator approval or conformance percentage is implied.

The update preserves all baseline input fingerprints, all runner/tool/library
inputs and earlier history. Validation includes 74 tool unit tests, 885 metadata
records, ledger/index integrity, current-input evidence binding and complete
English/Japanese guides. The glossary has 107 entries and the FAQ 94 answers.
README describes the current state; this section retains increment details.

## Fifth thin-area expansion across M1–M4

Twenty simulations extend the 885-case baseline at
[631c6a4](https://github.com/kurochan001/kirimasim-uvm-tests/commit/631c6a43977444e741ddb38ed17e8cbd515c3bc4)
to 905 cases: 279 M1, 380 M2 and 246 M3. All baseline test inputs remain
unchanged. M1 adds eight event/barrier cases for persistent on/off state,
fresh versus same-slice trigger data, default data, threshold rounds,
auto-reset, lowered thresholds and reset reuse. M2 adds four delayed TLM 2
socket histories: four phases, returned phase updates, backward completion
with reuse and reversed responses for two outstanding contexts. M3 adds eight
prediction histories across nine additional field policies, including
complementary zero-selected write/read effects and adjacent-field controls.

All twenty additions match Verilator 5.052 with pinned UVM at seeds 1 and 73.
The compatible full snapshot has 818 matches and the unchanged 87 known
differences: 80 runtime records first differ at seed 1 and seven missing-API
builds have no runtime seed results. Ghost bundled matches twelve additions
and differs on eight at each seed; the full set is 182 matches and 723
failures with identical failing sets. kirimasim reports all twenty additions
unsupported, reaching 898 unsupported and seven missing-API failures.
Executable/profile snapshots, library and runner identities remain compatible;
no pinned-mode Ghost result is added.

M4 adds 53 AI drafts and maps all twenty additions plus twenty existing
chapter 14 fixtures. The ledger contains 543 drafts, 539 with direct links
to 595 tests, one additional control and 309 unmapped tests. There are 386
partially decomposed and 2,118 unassessed clause identifiers, 389 primary-focus
identifiers and 892 with any citation. For 2,479 candidates, the primary-focus
census is 2,090 zero, 176 one and 213 at least two. Four drafts retain no
direct test. Scope remains proposed, reviews remain AI-only and no denominator
or percentage is approved.

Validation covers 74 tool unit tests, 905 metadata records, canonical
ledger/index integrity, final-input execution fingerprints and complete
English/Japanese guides. The glossary reaches 111 entries and the FAQ 97
answers, including a paired four-phase diagram. Control getters are separated
from their untested side effects, and explicit prediction from physical
traffic. README retains the current state; this section records the increment.

## Sixth thin-area expansion across M1–M4

Twenty simulations extend the 905-case baseline at
[8437db3](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8437db393929aaa45d80a74f5021f68e1e8a1d0b)
to 925 cases in 21 directories: 287 M1, 384 M2 and 254 M3. All baseline test
inputs remain unchanged. M1 adds eight component-hierarchy cases for parent,
name/depth, child queues, direct membership, cursor boundaries and lookup.
M2 adds four indexed TLM 1 transfer cases, including a parent-port fanout.
M3 adds eight symbolic HDL-description cases: two standard concat APIs and
six kind/default/block-path cases. Chapter 17 now has its first two primary
fixtures; neither attempts HDL or DPI access.

Verilator 5.052 with pinned UVM matches seventeen additions at seeds 1 and 73.
Two concat API fixtures cannot build and one block-default inheritance case
retains a runtime difference at seed 1. The compatible full snapshot has
835 matches and 90 known differences: 81 runtime first differences at seed 1
and nine missing-API builds without runtime seed results. Ghost bundled
matches six additions and differs on fourteen at each seed; the full set is
188 matches and 737 failures with identical failing sets. kirimasim reports
18 additions unsupported and two missing-API failures, reaching 916 unsupported
and nine failures. Runner, executable/profile and library identities remain
compatible. No pinned-mode Ghost measurement is added.

M4 adds 61 AI drafts and maps all twenty additions plus 21 existing payload/
extension fixtures. The ledger contains 604 drafts, 600 with direct links to
636 tests, one additional control and 288 unmapped tests. Of 2,504 identifiers,
438 have partial decomposition and 2,066 remain unassessed; 402 have primary
focus and 931 any citation. The 2,479-candidate primary census is 2,077 zero,
186 one and 216 at least two. Four drafts still lack direct tests. Scope is
proposed, human review is absent and no denominator or percentage is approved.

Validation includes 74 tool unit tests, 925 metadata records, ledger/index
integrity, final-input evidence binding and complete English/Japanese guides.
The glossary has 115 entries and the FAQ 100 answers, including a parent-port
fanout diagram. Symbolic HDL paths remain distinct from backend accessibility;
payload/control state remains distinct from target execution. README records
the current state and this section preserves increment details.

## Seventh thin-area expansion across M1–M4

Twenty simulations extend the 925-case baseline at
[b392959](https://github.com/kurochan001/kirimasim-uvm-tests/commit/b392959c512df803680f5b2030d6d78ca0f97956)
to 945 cases in 21 directories: 295 M1, 388 M2 and 262 M3. All 925 baseline
inputs remain unchanged. M1 adds eight typed event callback, wakeup reset,
killed-waiter cancellation and dedicated event/barrier pool cases. M2 adds
four blocking TLM 2 cases for overlapping calls, independent socket channels,
error/reuse and a custom transaction through nested exports. M3 adds eight
register-model introspection cases for parent handles, local/recursive
membership and simple-name searches, including nested regfile placement.

Seventeen additions match Verilator 5.052 at seeds 1 and 73. Three retain
runtime differences at seed 1: disabled callback dispatch, wakeup reset and
block register-name lookup. Reset's simulator/library cause remains
unassigned. Ordinary post-lock register lookup works as a control; nested
regfile lookup still differs. The compatible full snapshot has 852 matches
and 93 known differences: 84 runtime first differences and nine missing-API
builds without runtime seed results. Ghost bundled matches 5 additions and
differs on 15 at each seed, reaching 193 matches and 752 failures with
identical failing sets. kirimasim reports all twenty additions unsupported,
reaching 936 unsupported and nine missing-API failures. Final measurements
follow corrections to virtual callback argument names; superseded input
records are not used. Runner/executable/profile/library identities remain
compatible, with no new pinned-mode Ghost claim.

M4 adds 47 AI drafts and maps all twenty additions plus twenty existing
sequencer controls, histories and pull/push transfer fixtures. The ledger
contains 651 drafts, 647 directly linked requirements and 676 directly linked
tests, one additional control and 268 unmapped tests. Of 2,504 identifiers,
480 are partially decomposed and 2,024 unassessed; 417 have primary focus and
954 any citation. The 2,479-candidate primary census is 2,062 zero, 201 one
and 216 at least two. Four drafts still lack direct tests. Chapter 15 retains
56 unmapped primary fixtures and 64 unassessed identifiers. All reviews are
AI, scope proposed and denominator/percentage unset.

Validation covers 74 tool unit tests, all 945 metadata records, ledger/index
integrity, final-input evidence fingerprints and complete English/Japanese
guides. The glossary has 119 entries and the FAQ 103 answers. Callback enable
state, reset wakeup, cancellation accounting, endpoint-defined blocking
behavior and model-only queries are distinguished from broader coverage.
README records current state; increment history is retained here.

## Eighth thin-area expansion across M1–M4

Twenty simulations extend the 945-case baseline at
[888203c](https://github.com/kurochan001/kirimasim-uvm-tests/commit/888203cdc404b75cc7a64abdf6cd004558da5894)
to 965 cases in 21 directories: 303 M1, 392 M2 and 270 M3. All 945 baseline
inputs remain unchanged. M1 adds eight recording stream/link cases using
local hooks, covering lifecycle, metadata, enumeration, handles, warnings and
endpoint dispatch. M2 adds four directional request/response blocking cases.
M3 adds eight field access, compare/volatility, reset metadata/state and
maximum-width cases, without physical resets or bus transfers.

Seventeen additions match Verilator 5.052 at seeds 1 and 73. Three retain
runtime differences at seed 1: implicit database opening, stream-count return
and pre-initialization warnings. The stream-count case is a queue-size prose
versus one-bit unsigned signature interpretation requiring review, not a
confirmed library/simulator bug. The compatible full snapshot has 869 matches
and 96 known differences: 87 runtime first differences and nine missing-API
builds without runtime seed results. Ghost bundled has 196 matches and
769 failures at each seed, with identical failing sets. kirimasim has
956 unsupported cases and nine missing-API failures. Measurements bind to
final inputs after the link fixture uses a concrete endpoint subtype; all
runner/executable/profile/library identities remain compatible. No current
pinned-mode Ghost claim is added.

M4 adds 54 AI drafts and maps all twenty additions plus twenty existing TLM 1
analysis, bound-port, split-imp and channel fixtures. The ledger contains
705 drafts, 701 directly linked requirements and 716 directly linked tests,
one additional control and 248 unmapped tests. Of 2,504 identifiers, 524 are
partially decomposed and 1,980 unassessed; 432 have primary focus and 985 any
citation. The 2,479-candidate census is 2,047 zero, 212 one and 220 at least
two. Four drafts still lack direct tests. Scope is proposed, all review is
AI and denominator/percentage remain unset.

Validation covers 74 tool unit tests, all 965 metadata records, ledger/index
integrity, final-input evidence fingerprints and complete English/Japanese
guides. The glossary has 123 entries and the FAQ 106 answers, including a
stream lifecycle diagram. Recorders, external database contents, physical
field effects and concurrent response matching remain outside these fixtures.
README contains current state; increment details remain here.

## Ninth thin-area expansion across M1–M4

Twenty simulations extend the 965-case baseline at
[8482f3f](https://github.com/kurochan001/kirimasim-uvm-tests/commit/8482f3f137671d1abbafdceda07f41151c671e8d)
to 985 cases in 21 directories: 311 M1, 396 M2 and 278 M3. All 965 baseline
inputs remain unchanged. M1 adds eight recorder admission, metadata,
close/free/handle, stream cascade and scalar-hook cases. M2 adds four socket
constructor and forbidden-target-connect cases. M3 adds eight equal-width
indirect-register cases for selected transfers, reselection, latest index,
independent pairs, error/retry and optional regfile placement. Recording is
local and modeled bus storage is separate from prediction; no RTL/DPI is used.

All twenty additions match Verilator 5.052 at seeds 1 and 73, adding no new
spec-only case. The compatible full snapshot has 889 matches and 96 known
differences: 87 runtime first differences at seed 1 and nine missing-API
builds without runtime seed results. Ghost bundled differs on all twenty
additions at both seeds, reaching 196 matches and 789 failures with identical
failing sets. kirimasim reports all twenty additions unsupported, reaching
976 unsupported and nine missing-API failures. The regfile placement fixture
supplies its required null regfile-parent argument before final measurement.
All runner/executable/profile/library identities remain compatible, and no
current pinned-mode Ghost measurement is added.

M4 adds 55 AI drafts and maps all twenty additions plus twenty existing
sequencer arbitration, ownership and availability fixtures. The ledger has
760 drafts, 756 directly linked requirements and 756 directly linked tests,
one additional control and 228 unmapped tests. Of 2,504 identifiers, 565 have
partial decomposition and 1,939 remain unassessed; 443 have primary focus and
1,020 any citation. The 2,479-candidate census is 2,036 zero, 220 one and 223
at least two. Four drafts still lack direct tests. Scope remains proposed,
all review is AI and denominator/percentage remain unset.

Validation covers 74 tool unit tests, all 985 metadata records, ledger/index
integrity, final-input evidence fingerprints and complete English/Japanese
guides. The glossary has 127 entries and the FAQ 109 answers, including an
indirect-access diagram. Earlier stream-only descriptions now distinguish
separate recorder coverage. Random selection is not statistical coverage;
constructor bounds are not resolved traffic. README keeps current state,
while increment details remain here.

## Tenth thin-area expansion across M1–M4

Twenty simulations extend the 985-case baseline at
[dcc6330](https://github.com/kurochan001/kirimasim-uvm-tests/commit/dcc6330034e652830fd05c4e50153d6c7017aac5)
to 1005 cases in 21 directories: 319 M1, 400 M2 and 286 M3. All 985 baseline
inputs remain unchanged. M1 adds eight local phase-graph metadata, identity,
lookup and ordering cases. M2 adds four custom-transaction socket cases:
blocking parent/explicit implementation delivery and nonblocking single
initiator/target pass-through forward/backward routing. M3 adds eight
coverage-control, sampling-order and recursive-value-hook cases. There are
no covergroups or functional coverage percentages, RTL accesses or DPI.

Sixteen additions match Verilator 5.052 at seeds 1 and 73. Four retain
normative spec-only differences: current-node find returns an implementation
instead of the node, and two coverage-control fixtures return new rather
than previous enabled masks. Memory sampling additionally visits an extra
location for each one-location access. The mask fixtures retain matching
availability, recursive control and peer observations. Four initial socket
fixtures are corrected to annotate canonical time using get_abstime/set_abstime;
final evidence uses those corrected calls. The compatible snapshot has
905 matches and 100 known differences: 91 runtime first differences at seed 1
and nine missing-API builds without runtime seed results. Ghost bundled
has 198 matches and 807 failures at each seed, with identical failing
sets. kirimasim has 996 unsupported cases and nine missing-API failures.
All runner/executable/profile/library identities remain compatible; no
current pinned-mode Ghost claim is added.

M4 adds 51 AI drafts and maps all twenty additions plus twenty existing
register/field set, reset, prediction and update fixtures. The ledger has
811 drafts, 807 directly linked requirements, 796 directly linked tests,
one additional control and 208 unmapped tests. Of 2,504 identifiers, 592 have
partial decomposition and 1,912 remain unassessed; 458 have primary focus and
1,046 any citation. The 2,479-candidate census is 2,021 zero, 232 one and 226
at least two. Four drafts still lack direct tests. Scope remains proposed,
all review is AI and denominator/percentage remain unset.

Validation covers 74 tool unit tests, all 1005 metadata records, ledger/index
integrity, final-input evidence fingerprints and complete English/Japanese
guides. The glossary has 131 entries and the FAQ 112 answers, including a
phase-graph diagram. Model state, bus masks and hook counters remain distinct
from physical DUT behavior. README keeps current state; increment details
remain here.

## Eleventh thin-area expansion across M1–M4

Twenty simulations extend the 1005-case baseline at
[34b4ba0](https://github.com/kurochan001/kirimasim-uvm-tests/commit/34b4ba002f28005aa38a8d56e686aa24febf4d75)
to 1025 cases in 21 directories: 327 M1, 404 M2 and 294 M3. All 1005 baseline
inputs remain unchanged. M1 adds eight component recording controls,
database/stream cache, null guards, timestamp/hooks and property-recording
lifecycle cases. M2 adds four sequence reporting-context, verbosity,
message-construction and handler-routing cases. M3 adds eight map check-on-read
cases for defaults, toggles, submaps, independent interfaces, field masks and
RC ordering. Local storage/hooks establish no external recording format,
component-event wakeup, passive predictor integration, RTL access or DPI.

Nineteen additions match Verilator 5.052 at seeds 1 and 73. One preserves
13.1.7.10's fresh-stream requirement: free_tr_stream uses the wrong type key
and the pinned release retains the old cache entry. The enabled-recording
fixture obtains its actual stream through the recorder handle supplied to
the component hook, avoiding an assumption about the internally chosen type.
The compatible snapshot, dated 2026-11-02, has 924 matches and 101 known
differences: 92 runtime first differences at seed 1 and nine missing-API
builds without runtime seed results. Ghost bundled has 199 matches and
826 failures at each seed, with identical failing sets. kirimasim has
1016 unsupported cases and nine missing-API failures. Runner, executable,
profile and library identities remain compatible; no current pinned-mode
Ghost claim is added.

M4 adds 54 AI drafts and maps all twenty additions plus twenty existing
sequence start/finish/grant/submission fixtures. The ledger has 865 drafts,
861 directly linked requirements, 836 directly linked tests, one additional
control and 188 unmapped tests. Of 2,504 identifiers, 612 have partial
decomposition and 1,892 remain unassessed; 470 have primary focus and 1,068
any citation. The 2,479-candidate census is 2,009 zero, 242 one and 228 at
least two. Four drafts still lack direct tests. Scope remains proposed,
all review is AI and denominator/percentage remain unset. Existing invalid-input
severity, finish virtual-dispatch and completion-ID differences are retained.

Validation covers 74 tool unit tests, all 1025 metadata records, ledger/index
integrity, final-input evidence fingerprints and complete English/Japanese
guides. The glossary has 135 entries and the FAQ 115 answers, including a
read-check/prediction diagram. Report construction probes remain distinct
from real handler execution. Discrepancy reports, returned data, predicted
mirror state and bus completion are separate observations. README contains
current state and this history retains the increment details.

## Twelfth thin-area expansion across M1–M4

Twenty simulations extend the 1025-case baseline at
[c731bc9](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c731bc919f105ed8aa6c71ff19257a98b1aaf2c9)
to 1045 cases in 21 directories: 335 M1, 408 M2 and 302 M3. All 1025 baseline
inputs remain unchanged. M1 adds eight core-service policy/default-fallback,
service replacement/restoration and seed-immutability cases. M2 adds four
sequence-library wrapper-index, range, instance and removal cases. M3 adds
eight register transaction-order policy queries and bus integrations across
endiannesses, directions, interface isolation, replacement and clearing.

Seventeen additions match Verilator 5.052 at seeds 1 and 73. Three preserve
normative spec-only differences. The little-endian read follows the requested
bus order but reconstructs data in execution order. Big-endian write/read
also expose the existing full-width byte-swap limitation, with the read
combining both causes. Policy dispatch and requested geometry/order remain
separate from failed data preservation. The compatible snapshot has 941
matches and 104 known differences: 95 runtime first differences at seed 1
and nine missing-API builds without runtime seed results. Ghost bundled
has 203 matches and 842 failures at each seed, with identical failing sets.
kirimasim has 1036 unsupported cases and nine missing-API failures. Runner,
executable, profile and library identities remain compatible; no current
pinned-mode Ghost claim is added.

M4 adds 50 AI drafts and maps all twenty additions plus twenty existing
sequence-library registration, selection, bounds, counter and default-RAND
execution fixtures. The ledger has 915 drafts, 911 directly linked
requirements, 876 directly linked tests, one additional control and 168
unmapped tests. Of 2,504 identifiers, 645 have partial decomposition and
1,859 remain unassessed; 482 have primary focus and 1,084 any citation.
The 2,479-candidate census is 1,997 zero, 251 one and 231 at least two.
Four drafts still lack direct tests. Scope remains proposed, all review is
AI and denominator/percentage remain unset. Standard API omissions and
existing static-removal/warning differences remain explicit limitations.

Validation covers 74 tool unit tests, all 1045 metadata records, ledger/index
integrity, final-input evidence fingerprints and complete English/Japanese
guides. The glossary has 139 entries and the FAQ 118 answers, including an
order-policy diagram. Default handle selection, type lookup, physical
ordering and logical reconstruction are separate observations. No external
database, custom core initialization, memory burst, partial bus word or
arbitrary concurrent access is claimed. README retains current state and
this history preserves the increment.

## Thirteenth thin-area expansion across M1–M4

Twenty simulations extend the 1045-case baseline at
[fdfbd57](https://github.com/kurochan001/kirimasim-uvm-tests/commit/fdfbd57d235a9fc19ede9163f23f8e9b255f5e0a)
to 1065 cases in 21 directories: 343 M1, 412 M2 and 310 M3. All 1045 baseline
inputs remain unchanged. M1 adds eight visitor/proxy/traversal and core
visitor-selection cases. M2 adds four blocking transport channel cases.
M3 adds eight register-sequence convenience API cases, separating data
behavior from the implicit parent and explicit transaction metadata.

The compatible snapshot has 961 Verilator 5.052 matches at seeds 1/73
and 104 known differences: 95 runtime first differences at seed 1 and nine
missing-API builds without runtime seed results. Ghost bundled has 207
matches and 858 failures at each seed, with identical failing sets.
kirimasim has 1056 unsupported cases and nine missing-API failures.
Runner, executable, private profile and pinned library identities remain
compatible. No current pinned-mode Ghost result is inferred.

M4 adds 46 AI drafts and maps all twenty additions plus twenty existing
default-sequence resource selection and retired-response routing fixtures.
The ledger has 961 drafts, 957 directly linked requirements, 916 directly
linked tests, one additional control and 148 unmapped tests. Of 2,504
identifiers, 663 have partial decomposition and 1,841 remain unassessed;
496 have primary focus and 1,109 any citation. The 2,479-candidate census
is 1,983 zero, 263 one and 233 at least two. Four drafts still lack direct
tests. Scope is proposed, all review is AI and denominator/percentage are
unset. Existing invalid-wrapper severity differences remain spec-only.

Validation covers 74 tool unit tests, all 1065 metadata records, ledger/index
integrity, final-input evidence fingerprints and full English/Japanese
guides. The glossary has 143 entries and the FAQ 121 answers. Traversal
asserts required partial orders without sibling order. Blocking transport
uses one caller per channel, with sequential reuse, prequeued reply and
independent-channel controls. Register wrappers run as virtual sequences;
backdoors use modeled storage without HDL/DPI. No cyclic graph, same-channel
concurrent calls, arbitrary BASE specialization or translation body is
claimed. README retains current state; this history preserves the increment.

## Fourteenth thin-area expansion across M1–M4

Twenty simulations extend the 1065-case baseline at
[101405a](https://github.com/kurochan001/kirimasim-uvm-tests/commit/101405abac10d45544cb9c372548cacf22c1524e)
to 1085 in 21 directories: 351 M1, 416 M2 and 318 M3. All 1065 baseline
inputs remain unchanged. M1 adds four simplified-matching and four enum-name
conversion cases. M2 adds matching-ID waits and response queue clearing,
peer isolation and capacity/control retention. M3 adds eight descriptor
metadata, bulk array and invalid-index cases without physical DUT access.

Eighteen additions match Verilator 5.052 at seeds 1/73; simplified plus
and descriptor index handling retain two normative differences. The
compatible snapshot has 979 matches and 106 known differences: 97 first runtime differences at seed 1
and nine missing-API builds. Ghost bundled has 207 matches and 878 failures
at each seed, with identical failing sets. kirimasim has 1076 unsupported
and nine missing-API failures. Two fixture issues were corrected before
final evidence: enum name lookup uses a typed value, and extension tokens
use a concrete subclass. Final records match all current input hashes;
runner, executable, private profile and library identities are compatible.
No current pinned-mode Ghost or DPI-enabled matching result is inferred.

M4 adds 60 AI drafts and maps twenty new plus twenty existing stop/response
fixtures. The ledger has 1021 drafts, 1017 directly linked requirements,
956 directly linked tests, one additional control and 128 unmapped tests.
Of 2,504 identifiers, 684 are partially decomposed and 1,820 unassessed;
504 have primary focus and 1,114 any citation. The 2,479-candidate census
is 1,975 zero, 267 one and 237 at least two. Eighteen roots have no unmapped
primary fixtures, including chapter 15. Four drafts lack direct tests;
scope is proposed, all review is AI and denominator/percentage remain unset.
Existing singleton USER, automatic-objection and response-default differences
retain normative expectations. Shared anchors do not imply independent coverage.

Validation covers 74 tool unit tests, 1085 metadata records, ledger/index,
final-input evidence, 9 complete English/Japanese pairs and local links.
The glossary has 147 entries and FAQ 124 answers. README retains current
state; this history preserves the increment. Failed enum output, undefined
initial descriptor fields, POSIX/DPI behavior, duplicate-ID order and
concurrent clear/delivery races remain outside these fixtures.

## Fifteenth thin-area expansion across M1–M4

Twenty simulations extend the 1085-case baseline at
[e58bd5a](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e58bd5afbe1d9cda33c7a9db3e065a8710eeca92)
to 1105 in 21 directories: 359 M1, 420 M2 and 326 M3. All baseline inputs
remain unchanged. M1 adds eight root component-search cases, M2 four
state-mask/wait cases, and M3 eight memory sequence poke/peek integrations.
All twenty additions reproduce with Verilator 5.052 at seeds 1/73. The
compatible snapshot has 999 pass and 106 known: 97 runtime first differences
at seed 1 and nine missing-API builds. No additional known case is added.

Temporary kirimasim/Ghost executable/profile snapshots and compatible local
replacements were unavailable. Prior records for 1085 unchanged current
inputs are retained: kirimasim has 1076 unsupported and nine fail; Ghost
bundled has 207 pass/878 fail at each seed, with identical failing sets.
The twenty new guest cases are explicitly unmeasured. No fresh full-suite
guest run, pinned-mode Ghost result or substitute configuration is claimed.
The evidence-scope JSON records missing IDs separately from measured results.

M4 adds 42 AI drafts and maps twenty new plus twenty existing chapter-14
fixtures. The ledger has 1063 drafts, 1059 directly linked requirements,
996 directly linked tests, one additional control and 108 unmapped tests.
Of 2,504 identifiers, 692 are partially decomposed and 1,812 unassessed;
507 have primary focus and 1,116 any citation. The 2,479-candidate census
is 1,972 zero, 266 one and 241 at least two. Nineteen roots have no unmapped
primary fixtures, including chapters 14/15. Remaining unmapped tests are
62 in chapter 18 and 46 in chapter 12. Four drafts lack direct tests;
all review is AI, scope is proposed and denominator/percentage remain null.

Validation covers 74 tool unit tests, all 1105 metadata records, ledger/index,
library integrity, final-input evidence and ten complete language pairs.
The glossary has 151 definitions and FAQ 127 answers. The handoff is refreshed
with the current backlog and partial guest scope. Chapter-18 prose totals
are corrected to the canonical 182 drafts. Fixture syntax and direct field
waits were corrected before final measurements, without changing expectations.
No sibling ordering, ambiguous multiple-match winner, failed-read data,
default backdoor-kind resolution or physical DUT access is inferred.

## Existing-test requirement-link backlog cleared

On 2026-11-03, all 108 remaining unlinked fixtures received explicit
requirement/expected-observation mappings: 46 in chapter 12 and 62 in
chapter 18. The original simulation inputs remain unchanged. TLM mappings
cover split implementations, nonblocking replies, exports/socket relays,
payload packing and canonical time. Register mappings cover metadata,
methods/callbacks, virtual-array allocation/lifecycle and memory regions.

One original policy/object synchronization fixture checks two nested policy
pushes and pops through the standard object-side getter. It directly links
the previously untested push-synchronization draft and a new pop-restoration
draft. The pinned library lacks the getter; the new case remains spec-only
with a known build failure. No legacy getter or policy-only substitute is used.

The suite has 1106 cases: M1 360, M2 420 and M3 326. Verilator 5.052 retains
999 matches at seeds 1/73 and has 107 known cases: 97 runtime first differences
at seed 1 and ten missing-API builds. All 1105 prior records match unchanged
current inputs. Guest execution snapshots remain unavailable; the previous
1085-case records are retained, with 21 current cases explicitly unmeasured.
Ghost bundled remains 207 pass/878 fail per seed; kirimasim remains 1076
unsupported/nine fail on that subset. No new guest result is claimed.

The ledger adds 100 AI drafts, reaching 1163: 1160 have direct links to 1105
tests and one additional test is a control. Unlinked tests decrease from
108 to zero across all 21 primary-focus roots. Three drafts still lack direct
tests: HDL deposit, HDL-path accessibility and the full memory-walk algorithm.
The catalog retains 2,504 identifiers, with 735 partially decomposed and
1,769 unassessed. Primary-focus identifiers remain 507, any-citation identifiers
are 1,119 and the candidate census remains zero 1,972 / one 266 / at least two 241.
Scope remains proposed; every review is AI and the denominator/percentage
remain null. This clears a mapping queue, not M1–M4 completion.

Current bilingual guides and the handoff are refreshed; repeated increment
narratives in the requirement guide give way to current totals and explicit
remaining observations. The FAQ has 128 answers, including the distinction
between zero unlinked tests and complete normative coverage; the glossary
retains 151 terms. Validation covers 74 tool unit tests, all metadata,
ledger/index, library integrity, final-input evidence and all ten language pairs.

## Sixteenth thin-area expansion across M1–M4

On 2026-11-03, nine original standard-derived fixtures add port-base names,
parents, roles/type names, default/explicit bounds, connection membership and
export fanout queries; export default-index selection/reselection; and actual
HDL deposit/read/path checks. A dedicated constructor omits base bounds so
the default probe observes the standard API rather than a wrapper default.
The suite reaches 1115 cases: M1 364, M2 421 and M3 330.

A separate original VPI HDL backend/runner accesses actual public 8/40-bit
variables without commercial results or simulator implementation source.
It supports check/read/deposit on packed variables up to 64 bits under the
standard 1024-bit UVM DPI ABI. Force/release, arrays, other types, four-state
values and fine-grained permissions remain outside scope. Nine regression
tests cover opt-in, ABI guards, backend fingerprints and seed judgments.
Ordinary runner inputs are unchanged, preserving all 1106 prior records.

The ordinary Verilator 5.052 snapshot has 1002 matches at seeds 1/73 and
113 known cases: 99 runtime first differences at seed 1, ten missing-API builds
and four unlinked-DPI builds. Generic type names omit the prescribed prefix,
and the tested export default-index setter does not redirect calls. The
separate VPI condition matches three cases at both seeds; E.7 instead reports
ERROR and attempts reads under the retained warning/no-transfer interpretation.
Its one failure stops at seed 1. The two overlapping conditions are not summed.
The unchanged 1085 guest records remain, with thirty current cases unmeasured.

Twenty AI drafts raise the ledger to 1183: 1182 requirements link directly to
1114 tests and one additional test is a control. Unlinked tests remain zero.
Actual-storage HDL fixtures reduce drafts without direct tests from three to
one: the full memory-walk algorithm. Of 2,504 identifiers, 751 are partially
decomposed and 1,753 unassessed. Primary focus reaches 515 identifiers, any
citation 1,135, and candidate counts are zero 1,964 / one 273 / at least two 242.
Scope remains proposed, all reviews AI and denominator/percentage null.

Current English/Japanese guides, handoff, FAQ and glossary are refreshed,
including separate evidence conditions and remaining limitations. There are
130 FAQ answers and 153 terms. Validation covers 83 tool unit tests, all
1115 metadata records, ledger/index and library integrity, final-input evidence,
all ten language pairs and local references. M1–M4 remain incomplete.

## Seventeenth thin-area expansion across M1–M4

On 2026-11-03, sixteen original fixtures add eight container cases, three
bidirectional export cases, four HDL representation/zero-time wrapper cases
and an instrumented memory-walk observer. The suite reaches 1131 cases:
M1 372, M2 424 and M3 335. All twelve new no-DPI cases match Verilator 5.052
at seeds 1/73. Four new HDL cases match under the unchanged VPI condition.

Container checks use explicit type aliases and receiver mutations to observe
default specializations and storage sharing, plus names, replacement, membership,
ordered insertion/removal, occupancy and valid/invalid retrieval. Numeric failure
values use a two-state bit-vector type; object failure values are null.
Nine bidirectional export constructors are queried concretely, avoiding an
invalid common-base cast across reversed slave interfaces. Delivery checks
separately use nested exports, custom request/response objects, blocking return,
nonblocking status, failure and reuse. Two unchanged mixed master/slave fixtures
receive explicit directional export links.

The final memory-walk gap receives a candidate direct test under the historical
interpretation documented in Q134. It checks address/data and ordering relations
on two maps, with independent observer code. This is not copied implementation
output, an IEEE amendment or approval of missing detail. Frontdoor protection
warnings are outside the algorithm oracle; ERROR and relationships remain checked.

Twenty-nine AI drafts bring the ledger to 1212, all with direct links to 1130
tests; one additional test is a control. Both unmapped-test and missing-direct-test
queues are zero. Of 2,504 identifiers, 768 are partially decomposed and 1,736
unassessed. Primary focus is 524 identifiers, any citation 1,142 and the candidate
census zero 1,955 / one 277 / at least two 247. Every review remains AI, scope
proposed and denominator/percentage null. Zero queues do not complete M1–M4.

Ordinary evidence retains all 1115 prior inputs and adds the sixteen final inputs:
1014 match both seeds and 117 are known (99 runtime first differences at seed 1,
ten missing-API builds, eight unlinked-DPI builds). The separate VPI record retains
four earlier inputs and adds four, reaching seven pass and one E.7 fail. These
conditions overlap and are not summed. Guest records remain on 1085 unchanged
inputs, with 46 current cases explicitly unmeasured.

All paired current guides and handoff are refreshed, with 134 FAQ answers and
155 glossary terms. Validation covers 83 tool unit tests, 1131 metadata records,
ledger/index, library integrity, compatible evidence, ten language pairs and
local links. Existing tests, runners and the VPI backend remain unchanged.

## Eighteenth thin-area expansion across M1–M4

Fourteen simulation fixtures add six component configuration conditions, four
TLM binding/report cases and four memory-policy cases. The suite is 1145:
M1 382, M2 424 and M3 339. Nine additions match Verilator 5.052 at seeds 1/73;
five retain normative runtime differences. Default configuration skips custom
resources; strict builds find them but omit the UVM_SET hook. A zero-valued
relationship resource still enables actionable warnings. Fixture corrections
used the public resource-pool insertion API and concrete component subclasses;
report probes exclude UVM_NO_ACTION. No expectation was copied from output.

The compatible ordinary snapshot retains all 1131 prior inputs and adds these
measurements: 1023 pass, 122 known. The latter are 104 runtime seed-1 differences,
ten missing-API and eight unlinked-DPI builds. The separate eight-case VPI
condition remains unchanged at seven pass/one fail. Guest evidence retains
1085 compatible inputs and sixty new cases remain unmeasured.

Twenty-three AI drafts bring the ledger to 1235, all directly linked to 1144
tests; one additional control leaves zero unlinked tests. A new canonical
assessment file records six individually read identifiers: five structural,
one contextual linked to existing requirements. Validations reject conflicting
requirements, unknown/duplicate references, missing bilingual rationale,
unreviewed application and output overwrite. Five meaningful tool tests were
added. Inventory/backlog schema is 2; canonical schemas remain 1 and the report
digest now binds classifications. There is no automatic heading classifier.

The catalog retains 2,504 identifiers: 776 partially decomposed, six explicitly
assessed and 1,722 unassessed. Primary-focus identifiers are 529, cited identifiers
1,148; the candidate census is 1,950 zero, 276 one and 253 at least two. Chapter
11 has no unassessed identifiers, but its requirements remain partial. Scope,
denominator, human review and complete M1–M4 coverage remain open.

All guides are paired, with 157 glossary terms and 136 FAQs. Validation includes
88 tool tests, all 1145 metadata records, ledger/classification/index checks,
library integrity, bilingual references and evidence fingerprints. Simulation
runners, existing tests, VPI backend and earlier history remain unchanged.

## Nineteenth thin-area expansion across M1–M4

Fourteen fixtures add four registry singleton/initialization conditions, four
sequencer-history cases and six register-block lock/search cases. The suite
reaches 1159: M1 386, M2 428 and M3 345. Registry tests distinguish per-type/name
proxies, constructor-free retrieval and initialization against a newly selected
factory. History tests combine zero/re-enabled capacity with actual handshakes,
exact handles and peer isolation. Block cases distinguish structural locks,
offset rebuilding, waits, root membership and absolute/relative glob searches.
Response fixtures run normal UVM build/connect before traffic. Waiter checks
are limited to registrations before completion because a new post-completion
wait is not explicitly specified by the cited clause.

All fourteen additions match Verilator 5.052 at seeds 1/73. Compatible ordinary evidence retains all 1145 prior inputs and adds
these measurements: 1037 pass, 122 known. The separate eight-case VPI evidence
is unchanged at seven pass/one fail. Guest evidence retains 1085 compatible inputs;
74 new cases remain unmeasured.

Twenty-six AI drafts bring the ledger to 1261, all directly linked to 1158 tests;
one additional control leaves zero unlinked tests. Eight individually read
structural headings bring classifications to fourteen (thirteen structural,
one contextual). No classifier, parent rollup, human approval or approved
denominator is introduced. Of 2,504 identifiers, 798 are partly decomposed,
fourteen classified and 1,692 unassessed, down thirty: twenty-two by new
requirement decomposition and eight by explicit structural assessment.
Primary-focus identifiers are 542 and cited identifiers 1,162. The candidate
census is 1,937 zero, 288 one and 254 at least two.

All guides are paired, with 160 glossary terms and 139 FAQs. Validation covers
88 tool tests, all 1159 metadata records, ledger/classification/index checks,
library integrity, bilingual links and evidence fingerprints. Existing simulation
inputs, runners, HDL backend, requirements and earlier history are preserved.
M1–M4 remain incomplete; zero mapping queues do not establish conformance.

## Twentieth thin-area expansion across M1–M4

Fifteen fixtures add seven abstract-registry conditions, two sequence ID/parent
cases and six block map/door/removal cases. The suite reaches 1174: M1 393,
M2 430 and M3 351. Virtual types exercise singleton/default names, selected
factory initialization, concrete/scoped overrides and unimplemented callbacks.
Two live sequences verify copied response routing and transaction values while
preserving payload/names. Reparenting checks current hierarchy after earlier
observations. Map cases check configuration, defaults, explicit doors, removal
of registers/memories/static overlays and same-named child preservation.

Thirteen additions match Verilator 5.052 at seeds 1/73. Two retain runtime
seed-1 differences: a parentless abstract-component diagnostic dereferences
null, and calculated sequence depth remains cached after parent changes.
The parent-present callback control matches. Compatible ordinary evidence
retains all 1159 earlier inputs and adds the fifteen measurements: 1050 pass,
124 known (106 runtime first differences, ten missing-API builds and eight
unlinked-DPI builds). The separate eight-case VPI condition stays seven pass/
one fail. Guest evidence retains 1085 compatible inputs with 89 unmeasured additions.

Forty AI drafts bring the ledger to 1301, all directly linked to 1173 tests;
one additional control leaves zero tests without links. Eight individually
read structural headings bring classifications to twenty-two (twenty-one
structural, one contextual). Of 2,504 identifiers, 827 have partial requirements,
twenty-two are classified and 1,655 unassessed. The decrease of thirty-seven is
twenty-nine new requirement decompositions plus eight explicit classifications.
Primary focus is 554 identifiers; any citation 1,186; candidate census 1,925 zero,
298 one and 256 at least two. Scope, human review and denominator remain open.

All guides are paired, with 163 glossary terms and 142 FAQs. Validation covers
88 tool tests, all 1174 metadata records, ledger/classification/index checks,
library integrity, bilingual links and evidence fingerprints. Existing simulation
inputs, runners, backend, earlier requirements/classifications and history are
preserved. Zero mapping queues do not complete M1–M4 or establish conformance.

## Twenty-first thin-area expansion across M1–M4

Fourteen fixtures add four recording callback/failure cases, four sequence
hook/phase reuse cases and six model hierarchy/map cases. The suite reaches
1188: M1 397, M2 434 and M3 357. Recording observes failure/retry, null-result
initialization gates, exact metadata and link identity. Sequence cases separate
optional body hooks from parent/start callbacks and change phase/objection
controls only between completed starts. Model cases check virtual-field
membership, simple-name scope and map content removal with exact peer identity.

Twelve additions match Verilator 5.052 at seeds 1/73. Two retain runtime
seed-1 differences: child-block map names not connected as local submaps are
missed, and a simple grandchild block name is missed from the root despite
direct-child controls. Only valid simple-name inputs define that oracle.
Compatible ordinary evidence retains all 1174 previous records and adds the
fourteen measurements: 1062 pass, 126 known (108 runtime first differences,
ten missing-API and eight unlinked-DPI builds). The separate eight-case VPI
condition stays seven pass/one fail. Guest evidence retains 1085 compatible
inputs with 103 additions explicitly unmeasured.

Fifty AI drafts bring the ledger to 1351, all directly linked to 1187 tests;
one additional control leaves zero unlinked tests. Four unchanged hook
fixtures gain seven explicit callback links without new execution evidence.
Fourteen individually read structural headings bring assessments to thirty-six
(thirty-five structural, one contextual). Of 2,504 identifiers, 853 are partly
decomposed, thirty-six assessed and 1,615 unassessed. The decrease of forty is
twenty-six new requirement decompositions and fourteen structural assessments.
Primary focus is 568, any citation 1,197; the candidate census is 1,911 zero,
312 one and 256 at least two. No human review or approved denominator is added.

All guides are paired, with 166 glossary terms and 145 FAQs. Validation covers
88 tool tests, all 1188 metadata records, ledger/assessment/index checks,
library integrity, bilingual references and evidence fingerprints. Existing
simulation inputs, runners, backend, earlier requirements/assessments and
history are preserved. Empty mapping queues do not complete M1–M4.

## Twenty-second thin-area expansion across M1–M4

Thirteen fixtures add four recording constructor/link cases, three sequence
constructor cases and six register-file cases. The suite reaches 1201:
M1 401, M2 437 and M3 363. Naming cases distinguish omitted base arguments,
explicit names and explicit empty names. Prefilled links retain specified
default names and independent handles. Register files add configuration,
local/full symbolic paths, multiple abstractions, clearing, nearest defaults,
Cartesian alternatives and flattened scopes without HDL/DPI transfers.

Eleven additions match Verilator 5.052 at seeds 1/73. Two retain runtime
seed-1 differences in register-file default inheritance and omitted-kind full
paths under a flattened parent. Explicit RTL/GATE and local override controls match.
Presence/local-path APIs are separately interpreted using the nearest enclosing
default, as the standard specifies. Compatible ordinary evidence retains all
1188 prior records and adds thirteen final measurements: 1073 pass, 128 known
(110 runtime first differences, ten missing-API and eight unlinked-DPI builds).
The separate VPI condition remains seven pass/one fail. Guest records cover
1085 unchanged inputs, with 116 current cases explicitly unmeasured.

Forty-four AI drafts bring the ledger to 1395, all directly linked to 1200
tests; one additional control leaves zero unlinked tests. Five unchanged M2
fixtures gain five explicit obligations without new measurements. Ten
individually read structural headings bring assessments to forty-six
(forty-five structural, one contextual). Of 2,504 identifiers, 874 are partly
decomposed and 1,584 unassessed. The decrease of thirty-one is twenty-one
new decompositions and ten structural assessments. Primary focus is 581,
any citation 1,212; the candidate census is 1,898 zero, 325 one and 256 at
least two. Human review and denominator approval remain open.

Paired guides retain the SVG diagrams and add API-specific explanations,
169 glossary terms and 148 FAQs. Validation covers 88 tool tests, all 1201
metadata records, ledger/assessment/index checks, library integrity,
documentation parity and evidence fingerprints. Existing simulation inputs,
runners, backend, previous ledger records and historical sections are preserved.
Empty mapping queues do not complete M1–M4.

## Twenty-third thin-area expansion across M1–M4

Thirteen fixtures add five heartbeat cases, three base-typed payload-accessor
cases and five abstract register-FIFO cases. The suite reaches 1214:
M1 406, M2 440 and M3 368. Heartbeats cover explicit mode selection/query,
missing/replaced/reused events and healthy ALL_ACTIVE participant changes.
Payload overrides observe fourteen selected virtual methods. FIFO cases cover
constructor dimensions, public queue views, non-popping get, debug arguments,
instance isolation and inline/subtype constraint conditions without DUT access.

Ten additions match Verilator 5.052 at seeds 1/73. Three retain seed-1 runtime
differences. A running omitted heartbeat event is dereferenced while forming
an error, after stopped/default and explicit same-event controls match. An
exact-capacity FIFO inline randomize succeeds with an empty queue; its
oversized inline request is correctly rejected. A declared exact-capacity
subtype matches, while a declared oversized subtype reports success. The FIFO
observations do not assign cause to simulator or library. Compatible ordinary
evidence retains 1201 prior records and adds thirteen final measurements:
1083 pass, 131 known (113 runtime first differences, ten missing-API and eight
unlinked-DPI builds). Separate VPI evidence remains seven pass/one fail.
Guest records cover 1085 unchanged inputs, with 129 current cases unmeasured.

Fifty-six AI drafts bring the ledger to 1451, all directly linked to 1213
tests; one additional control leaves zero unlinked tests. Seven unchanged
fixtures add six transaction hook/time obligations and eleven payload setter
obligations without fresh measurements. Seven structural classifications and
one contextual payload-member introduction bring assessments to fifty-four
(fifty-two structural, two contextual). Of 2,504 identifiers, 903 are partly
decomposed and 1,547 unassessed. The decrease of thirty-seven is twenty-nine
new decompositions and eight explicit classifications. Primary focus is 588,
any citation 1,225; the candidate census is 1,891 zero, 329 one and 259 at least
two. Human review and denominator approval remain open.

Paired guides retain all six SVG assets and add scoped explanations, a FIFO
constraint comparison, 172 glossary terms and 151 FAQs. Validation covers
88 tool tests, all 1214 metadata records, ledger/assessment/index checks,
library integrity, bilingual references and evidence fingerprints. Existing
simulation inputs, runners, backend, previous ledger records and historical
sections are preserved. FIFO transfer/compare/setup and broader heartbeat,
payload protocol and requirement-decomposition work remain open.

## Twenty-fourth thin-area expansion across M1–M4

Twelve original fixtures add five catcher helper/issue paths, three default
sequence req/rsp printing conditions and four separate adapter-response paths.
The suite reaches 1226 cases: M1 411, M2 443 and M3 372. Helper reports bypass
both catchers; current-message issue is distinguished from normal emission
through CAUGHT/THROW and changed IDs. Typed print hooks observe current,
replaced and cleared fields without formatted-text expectations. Fresh routed
responses override contradictory request state across write, repeated read,
failed-write retry and failed-memory-read recovery.

All twelve final-input measurements match seeds 1 and 73. Compatible ordinary
evidence retains all 1214 prior records: 1095 pass and 131 known, including
113 runtime first differences, ten missing-API builds and eight unlinked-DPI
builds. The overlapping VPI condition remains seven pass and one fail.
Guest evidence still covers 1085 unchanged inputs; 141 current cases are
unmeasured. No commercial simulator results or simulator implementation
sources are used.

Thirty-four AI drafts bring the ledger to 1485, all directly linked to 1225
tests, with one additional control test and zero tests without links. Four
individually read organizing headings bring classifications to fifty-eight:
fifty-six structural and two contextual. Of 2,504 identifiers, 914 are partially
decomposed and 1,532 unassessed. The decrease of fifteen is eleven newly
partially decomposed identifiers plus four explicit classifications. M4 stays
in progress; scope/denominator approval and human review remain open.

All ten guide pairs are refreshed; three FAQ answers and three glossary entries
bring totals to 154 and 175. Validation covers 88 tool unit tests, all 1226
metadata records, ledger/index/library checks, bilingual links and current-input
evidence fingerprints. Existing fixtures, runners, VPI backend, lock, scope,
licenses and six SVG assets remain unchanged.

## Twenty-fifth thin-area expansion across M1–M4

Twelve original fixtures add six catcher mutation/getter cases, three
sequence-side release cases and three individual/fallback field-access cases.
The suite reaches 1238: M1 417, M2 446 and M3 375. Catcher fields propagate to
later callbacks without leaking into a fresh explicit report. Sequence default
and explicit release targets, peer blocking and cross-release are distinct.

Ten final-input cases match seeds 1 and 73. Two retain seed-1 differences:
with byte-enable support and byte-isolated fields sharing a 16-bit bus word,
the pinned library rejects individual access and uses a full-word mask.
Low write changes the live high byte from 0xab to mirror 0x12; high read
updates the low mirror to 0xcd instead of retaining 0x34. Required byte-only
expectations remain spec-only. The no-byte-enable full-register fallback
matches both seeds, including use of a peer mirror after live storage changes.
Only permitted Apache UVM source was used to diagnose that bus-width grouping;
no simulator implementation source or commercial simulator results were used.

Compatible ordinary evidence retains all 1226 prior inputs and adds twelve
final measurements: 1105 pass, 133 known (115 runtime first differences,
ten missing-API builds and eight unlinked-DPI builds). The separate VPI condition
remains seven pass and one fail. Guest evidence covers 1085 unchanged inputs;
153 current cases are unmeasured.

Forty-four AI drafts bring the ledger to 1529, all directly linked to 1237
tests, plus one control test. Three unchanged kill-hook fixtures gain explicit
do_kill links without new measurements or changes to their post-hook results.
Four individually read methods headings bring assessments to sixty-two:
sixty structural, two contextual. Of 2,504 identifiers, 937 are partly
decomposed and 1,505 unassessed. The decrease of twenty-seven is twenty-three
newly decomposed identifiers plus four classifications. Primary-focus identifiers
are 606, any citation 1,247; the candidate census is 1,873 zero, 343 one and
263 at least two. Scope approval, human review and the denominator remain open.

All ten guide pairs are checked and current totals refreshed. Three FAQ answers
and three glossary entries bring totals to 157 and 178. Validation covers
88 tool unit tests, metadata for all 1238 tests, ledger/index/library checks,
bilingual references and current-input evidence. Existing simulation inputs,
runners, VPI backend, scope, lock, licenses and six SVG assets remain unchanged.

## Twenty-sixth thin-area expansion across M1–M4

Twelve fixtures add four preformed/admission reporting cases, four missing-default
sequence ownership API cases and four field-layout/endian cases. Totals are
1250 simulations: M1 421, M2 450 and M3 379. Eight final inputs match both seeds;
three cannot build because the standard catcher get_report_message is absent;
one first differs at seed 1 in narrow-bus big-endian field addresses/data.
Little-endian, shared-byte and byte-crossing controls match. Fatal probes use
their own intentional fatal sentinel, declared nonzero exit and unique fixture
diagnostic after observing the required severity. Earlier termination attempts
were fixture diagnostics, not retained conformance differences.

Compatible evidence retains 1238 previous records: 1113 pass, 137 known
(116 runtime differences, thirteen missing-API builds and eight unlinked-DPI
builds). The overlapping VPI condition stays seven pass and one fail. Guest
records cover 1085 unchanged inputs; 165 are unmeasured. Forty-six AI drafts
bring the ledger to 1575, directly linked to 1249 tests plus one control test.
Three unchanged priority/introspection fixtures gain explicit links without
remeasurement. Four individually read headings bring classifications to
sixty-six: sixty-four structural and two contextual. Of 2,504 identifiers,
951 are partially decomposed and 1,487 unassessed; the decrease of eighteen
is fourteen new decompositions plus four classifications. Primary focus is
609, any citation 1,250; candidate census is 1,870 zero, 341 one, 268 at least two.

Ten language pairs are checked, with 160 FAQ answers and 181 glossary entries.
Validation covers 88 tool tests, 1250 metadata records, canonical ledger/index,
library integrity, bilingual links and compatible evidence. Prior simulation
inputs, runners, VPI backend, scope, lock, licenses and six SVG assets are
unchanged. Scope/denominator approval and human review remain open.

## Twenty-seventh thin-area expansion across M1–M4

Eleven fixtures add four actual handler-dispatch cases, three multi-request or
restarted relevance cases and four standard TLM-adapter cases. All final inputs
match seeds 1 and 73. The suite reaches 1261: M1 425, M2 453 and M3 383.
Handler identity, source fields, sharing and replacement are checked through
public processing arguments without the missing catcher getter. Adapter cases
cover fresh payloads, five negative statuses, operation reuse and active
frontdoor reads with scoped context. Uniform bytes avoid imposing numeric byte
order. An unsupported inverse n_bits assertion was removed before final inputs;
valid-bit reconstruction remains open rather than copying an observed count.

Compatible ordinary evidence retains all 1250 previous inputs: 1124 pass,
137 known (116 runtime differences, thirteen missing-API builds, eight unlinked
DPI builds). Separate VPI remains seven pass/one fail. Guest records cover
1085 unchanged inputs; 176 current IDs are unmeasured. Fifty-one AI drafts
bring the ledger to 1626, all directly linked to 1260 tests plus one control.
Three unchanged configuration fixtures gain links without remeasurement.
Four individually read headings bring classifications to seventy: sixty-eight
structural, two contextual. Of 2,504 identifiers, 961 are partly decomposed and
1,473 unassessed; the decrease of fourteen is ten new decompositions plus four
classifications. Primary focus is 612, any citation 1,252; candidate census is
1,867 zero, 342 one and 270 at least two.

Ten guide pairs are checked, with 163 FAQ answers and 184 glossary entries.
Validation covers 88 tool tests, all 1261 metadata records, ledger/index/library
checks, bilingual links and current-input evidence. Prior simulation inputs,
runners, backend, scope, lock, licenses and six SVG assets remain unchanged.
Human review and scope/denominator approval remain open.

## Twenty-eighth thin-area expansion across M1–M4

Thirteen fixtures add four object type/name/printing cases, four sequence-report
cases, four nonuniform TLM-adapter cases and one hierarchical report-file case.
The annex D file case extends M1 reporting. The suite reaches 1274: M1 430,
M2 457 and M3 387. Twelve final inputs match seeds 1 and 73; one retains the
sequence-interface admission interpretation of 14.1.3.3. All explicit HIGH
enabled queries are false, but non-INFO calls reach virtual processing in the
pinned library. An at-limit control admits all four severities after a fixture
counter reset. This is separate from report-object 6.3.3.3. Roundtrips compare
nonuniform valid bits and masks without claiming independent one-way byte
order, padding or inverse n_bits. Hierarchical file ID selection is observed
before pair priority; a fixture ordering mistake was fixed before final input.

Compatible ordinary evidence retains all 1261 previous inputs: 1136 pass,
138 known (117 runtime differences, thirteen missing-API builds, eight unlinked
DPI builds). Separate VPI remains seven pass/one fail. Guest records cover
1085 unchanged inputs; 189 current IDs are unmeasured. Sixty-eight AI drafts
bring the ledger to 1694, all directly linked to 1273 tests plus one control.
Three unchanged object/printing fixtures gain links without remeasurement.
Three structural and one contextual record bring classifications to seventy-four:
seventy-one structural, three contextual. Manual standard checks restore three
missing catalog identifiers, B.2.1.2, B.2.1.3 and D.2.2.3. The catalog grows
from 2,504 to 2,507; the heading-shaped scan is not a completeness certificate.
There are 970 partly decomposed identifiers and 1,463 unassessed. The net
unassessed decrease of ten is three restored identifiers minus nine new
decompositions and four classifications. Primary focus is 616, any citation
1,257; candidate census is 1,866 zero, 343 one and 273 at least two.

Ten guide pairs are checked, with 167 FAQ answers and 188 glossary entries.
Validation covers 88 tool tests, all 1274 metadata records, ledger/index/library
checks, bilingual links and current-input evidence. Prior simulation inputs,
runners, backend, scope, lock, licenses and six SVG assets remain unchanged.
Human review and scope/denominator approval remain open.

## Twenty-ninth thin-area expansion across M1–M4

The user activates a persistent goal to eliminate M1–M4 gaps. The first
iteration focuses on the sparsely tested register-global chapter. Nine new
M3 fixtures bring the suite to 1283: M1 430, M2 457 and M3 396. They cover
default/configured typedef widths, enum symbols, coverage-set composition,
public slice fields and standard concat construction/replacement/append. Six
match final inputs at seeds 1 and 73. Three retain missing-API builds: one
named constructor and two standard slice-accessor cases. No legacy interface
substitutes for the standard. Declaration evidence does not establish X/Z
storage, downstream enum-controlled operations, invalid-input rejection,
stored-name observability or real HDL access.

Compatible evidence preserves all 1274 previous inputs: 1142 pass and 141
known (117 runtime first differences, sixteen missing-API builds, eight
unlinked-DPI builds). Separate VPI remains seven pass/one fail. Guest records
cover 1085 unchanged inputs; 198 current IDs are unmeasured. Forty-one AI
drafts bring the ledger to 1735, directly linked to 1282 tests plus one control.
Six individually read structural headings and two contextual records bring
assessments to eighty-two: seventy-seven structural and five contextual.
Chapter 17 now has 22 partial and eight assessed identifiers, with zero
unassessed. Four macro clauses also gain partial decomposition. Overall,
991 of 2,507 identifiers are partial, 82 assessed and 1,434 unassessed, a
decrease of 29 from activation. Primary focus is 624, any citation 1,272;
candidate census is 1,858 zero, 350 one and 274 at least two.

The goal remains active; zero unassessed chapter material is not completed
coverage. The handoff records the full completion audit. Ten guide pairs,
170 FAQ answers and 191 glossary entries are checked along with 88 tool tests,
all 1283 metadata records, ledger/index/library and current-input identities.
Previous simulation inputs, runners, catalog, backend, scope, lock, licenses,
Issue policy, six SVG assets and VPI records remain unchanged. Human review
and scope/denominator approval remain open.

## Thirtieth thin-area expansion across M1–M4

The second persistent-goal iteration adds eighteen command-line fixtures:
seventeen M1 cases and one actual phase-default-sequence M2 case despite its
annex G location. Totals are 1301: M1 447, M2 458 and M3 396. A new independent
runner uses an original VPI process-argument bridge and compiles pinned
Apache-2.0 UVM regex code through a wrapper and portable allocation header.
No simulator implementation, commercial overlay or implementation-derived
oracle is used. Selected observations cover construction/inheritance/singleton,
argument filters, literal/extended-regex matches, suffixes and all nine built-in
option clauses, including timed settings, scoped actions/severity, actual
factory types, numeric-base config values and default-sequence execution.

Seventeen final inputs match both seeds. One retains G.2.6's required WARNING
for a rejected non-overridable quit-count change; the pinned server correctly
keeps seven but emits INFO. The YES control accepts nine. A separate metadata
marker selects the seventeen reproduced cases for default checks and CI;
all-case execution keeps the difference as known. The ordinary runner does
not link the backend, so its eighteen new records are unlinked-DPI builds.
Compatible ordinary evidence preserves all 1283 previous inputs: 1142 pass,
159 known (117 runtime differences, sixteen missing-API builds, 26 unlinked-DPI
builds: eight HDL and eighteen command-line). Separate HDL VPI remains seven
pass/one fail. Guest records cover 1085 unchanged inputs; 216 current IDs are
unmeasured. No overlapping native pass count is added to the ordinary total.

Forty-four AI drafts bring the ledger to 1779, directly linked to 1300 tests
plus one control. Four individually read headings bring assessments to 86:
81 structural and five contextual. Annex G now has eighteen partial identifiers
and four structural assessments, zero unassessed. Its broader conditions remain
open. Overall, 1008 of 2,507 identifiers are partial, 86 assessed and 1,413
unassessed, 21 fewer this iteration and 50 fewer since goal activation. Primary
focus is 639, any citation 1,294; candidate census is 1,843 zero, 363 one and
276 at least two. The goal remains active without scope/denominator approval.

Validation includes 101 tool tests, all 1301 metadata records, ledger/index,
library integrity, bilingual guides and compatible evidence. Ten guide pairs,
173 FAQ answers and 194 glossary entries are checked. The ordinary, HDL and
guest runners, prior inputs, catalog, scope, lock, licenses, Issue policy,
six SVG assets and prior evidence remain unchanged. CI adds the seventeen
separate command-line checks and increases its timeout to 150 minutes.

## Thirty-first thin-area expansion across M1–M4

The third persistent-goal iteration adds twelve M2 fixtures: four inheritance/
type-parameter cases, two standard protected-counter cases, three cyclic-index
cases, two relevance-wait kills and one nested sequencer stop with fresh traffic.
All final inputs match seeds 1 and 73. The suite reaches 1313: M1 447, M2 470
and M3 396. Initial probe issues were corrected without changing expected
observations: fork-owned storage is static, inherited field randomization is
named inside a subtype method, and counter libraries use a real bound sequencer.
No public getter or mode API is substituted with a legacy field. Protected
counter probes observe zero, active-child exclusion, completed prefixes, final
ten-count and peer isolation. Randc probes observe width, legal indices, two
nonrepeating cycles, singleton reuse and a subtype-constrained subset without
fixing order. Kill/stop cleanup uses actual requests, gates, public states/hooks
and subsequent real driver completion; required post-hook differences remain.

Twenty-three AI drafts bring the ledger to 1802, directly linked to 1312 tests
plus one control. Six existing requirements gain nine direct links while
preserving all prior links; one limitation clarifies the earlier manual two-count
getter fixture versus the new default-ten protected-field probes. Three unchanged
RAND fixtures gain introduction-level mappings without remeasurement. Five
individually read introductions/example sections bring assessments to 91:
81 structural and ten contextual. Chapter 14 now has 89 partial identifiers,
17 assessments and zero unassessed. Overall, 1015 of 2,507 identifiers are
partial, 91 assessed and 1,401 unassessed: twelve fewer this iteration and
62 fewer since activation. Primary focus is 645, any citation 1,305; the
candidate census is 1,837 zero, 367 one and 278 at least two. All remain partial
review evidence, without scope/denominator or human approval.

Compatible ordinary records retain all 1301 prior inputs: 1154 pass and
159 known (117 runtime first differences, sixteen missing-API builds and
26 unlinked-DPI builds). Separate command-line evidence remains seventeen
pass/one known; HDL VPI remains seven pass/one fail. Guest records retain
1085 unchanged inputs with 228 current IDs unmeasured. Validation covers
101 tool tests, all 1313 metadata records, ledger/index/library identities,
compatible evidence and ten guide pairs with 176 FAQ answers and 197 glossary
entries. Previous inputs, all runners/tools, CI, catalog, backend, scope, lock,
licenses, Issue policy, six SVG assets and separate VPI records are unchanged.
The goal remains active, including the remaining partial obligations.

## Thirty-second thin-area expansion across M1–M4

The fourth persistent-goal iteration adds thirteen M3 fixtures: four item/
adapter name/type/conversion cases, one backdoor name/type case, three default
read/callback cases, two original write cases and three predictor type/config
cases. All final inputs match seeds 1 and 73. The suite reaches 1326: M1 447,
M2 470 and M3 409. The initial predictor packet setup lacked a correctly typed
factory registration; adding it fixes the pinned library type-name path
without changing expected observations. Default read invokes an original
function, with exact descriptor identity, pre/post order, current callback
registration and success/failure status. Write hooks pass transformed data
through protected helpers to original storage via a real register model.
Independent configured maps/decoders affect real mirror and publication values.

Twenty-six AI drafts bring the ledger to 1828, directly linked to 1325 tests
plus one control. All earlier drafts remain unchanged. Six structural and
seven contextual individual assessments bring the total to 104: 87 structural
and 17 contextual. Chapter 19 has 70 partial, 15 assessed and 26 unassessed
identifiers. Overall, 1038 of 2,507 identifiers are partial, 104 assessed and
1,365 unassessed: 36 fewer this iteration and 98 fewer since goal activation.
Primary focus is 653, any citation 1,318; the candidate census is 1,829 zero,
375 one and 278 at least two. Decomposition, milestone targets, scope and
human review remain incomplete; no percentage or approval is invented.

Compatible ordinary evidence retains all 1313 prior inputs: 1167 pass and
159 known (117 runtime first differences, sixteen missing-API builds and
26 unlinked-DPI builds). Separate command-line evidence remains 17 pass/
1 known and HDL VPI 7 pass/1 fail. Guest evidence retains 1085 unchanged
inputs; 241 current IDs are unmeasured. Validation covers 101 tool tests,
1326 metadata records, ledger/index/library identity, compatible execution
records and ten guide pairs with 179 FAQ answers and 200 glossary entries.
All runners/tools, prior simulation inputs, CI, catalog, scope, library lock,
licenses, Issue policy, six SVG assets and separate VPI records are unchanged.
The active goal retains task-read boundary conditions, encode/decode arrays,
default formatter completeness, printed write visibility/virtuality,
parent-sequence do_clone, predictor diagnostic severity and all remaining
partial obligations.

## Thirty-third thin-area expansion across M1–M4

The fifth persistent-goal iteration adds seventeen M3 fixtures: two delayed
task reads, five callback pipeline/default-control cases, three sequence/
frontdoor type/name cases, three direct/layered translation cases, a super-body
warning/nonreturn case, a virtual model-selection case and two HDL-parameter
cases. Thirteen match final inputs at seeds 1 and 73. Four encode/decode
propagation fixtures first differ at seed 1 with no seed 73 result. The suite
reaches 1343: M1 447, M2 470 and M3 426. Callback order matches while array
changes fail to reach later callbacks/final storage or returned values. The
normative transformed values are retained, using two noncommuting operations
and two memory values without test-side writeback repair. The actual default
callback no-change control passes. Real translation uses upstream and bus
sequencers, an original adapter and delayed driver, including write failure/
retry. A selected invalid super-body call warns and does not return before
cleanup. Parameter probes compare the macro-derived declared integer value,
without fixing its implementation numeric default or asserting HDL execution.

Twenty-eight AI drafts bring the ledger to 1856, directly linked to 1342 tests
plus one control. All earlier drafts remain unchanged. Four structural and
five contextual individual assessments bring the total to 113: 91 structural
and 22 contextual. Chapter 19 has 81 partial, 24 assessed and six unassessed
identifiers. Overall, 1051 of 2,507 identifiers are partial, 113 assessed and
1,343 unassessed: 22 fewer this iteration and 120 fewer since activation.
Primary focus is 664, any citation 1,327; the candidate census is 1,818 zero,
381 one and 283 at least two. Partial obligations, milestone targets, scope
and human review remain incomplete, with no invented percentage or approval.

Compatible ordinary evidence retains all 1326 prior inputs: 1180 pass and
163 known (121 runtime first differences, sixteen missing-API builds and
26 unlinked-DPI builds). Separate command-line evidence remains 17 pass/
1 known and HDL VPI 7 pass/1 fail. Guest evidence retains 1085 unchanged
inputs; 258 current IDs are unmeasured. Validation covers 101 tool tests,
1343 metadata records, ledger/index/library identity, compatible execution
records and ten guide pairs with 182 FAQ answers and 203 glossary entries.
All runners/tools, prior simulation inputs, CI, catalog, scope, library lock,
licenses, Issue policy, six SVG assets and separate VPI records are unchanged.
The active goal retains the four callback propagation differences and all
remaining applicability, partial-obligation and interpretation work.

## Thirty-fourth thin-area expansion across M1–M4

The sixth persistent-goal iteration adds fourteen M1 fixtures: five constructor/
type cases, initial event-pool membership, two raw wait cases, accepted time/
state, two data cases, mixed-waiter reset and two barrier cases. Eleven match
final inputs at seeds 1 and 73; three first differ at seed 1 with no seed 73
result. The suite reaches 1357: M1 461, M2 470 and M3 426. A public pre-trigger
query confirms an early raw waiter, but it resumes only on the second trigger
in the measured condition; the late caller correctly waits for a fresh one.
Default event reset reports zero waiters while three callers remain blocked;
a fresh trigger still releases all three. Required event-pool names are absent
before lazy get. Their normative expectations remain spec-only. Separate
persistent-wait, barrier threshold/reset, scalar-copy and live-object-alias
controls match. The barrier silent-reset case uses bounded observation and
cleanup so a stranded-process condition would not hide its public result.

Thirty-six AI drafts bring the ledger to 1892, directly linked to 1356 tests
plus one control. All earlier drafts remain unchanged. Seven structural and
seven contextual individual assessments bring the total to 127: 98 structural
and 29 contextual. Chapter 10 has 65 partial, 15 assessed and 36 unassessed
identifiers. Overall, 1072 of 2,507 identifiers are partial, 127 assessed and
1,308 unassessed: 35 fewer this iteration and 155 fewer since activation.
Primary focus is 676, any citation 1,339; the candidate census is 1,806 zero,
391 one and 285 at least two. Both pool get_global declaration/prose conflicts,
partial obligations, milestone targets, scope and human review remain open.

Compatible ordinary evidence retains all 1343 prior inputs: 1191 pass and
166 known (124 runtime first differences, sixteen missing-API builds and
26 unlinked-DPI builds). Separate command-line evidence remains 17 pass/
1 known and HDL VPI 7 pass/1 fail. Guest evidence retains 1085 unchanged
inputs; 272 current IDs are unmeasured. Validation covers 101 tool tests,
1357 metadata records, ledger/index/library identity, compatible execution
records and ten guide pairs with 185 FAQ answers and 206 glossary entries.
All runners/tools, prior simulation inputs, CI, catalog, scope, library lock,
licenses, Issue policy, six SVG assets and separate VPI records are unchanged.
The goal remains active, including the remaining partial obligations.

## Thirty-fifth thin-area expansion across M1–M4

The seventh persistent-goal iteration adds thirteen fixtures: nine M1 objection/
heartbeat cases and four M2 generic-callback cases. Twelve match final inputs
at seeds 1 and 73; one first differs at seed 1 with no seed 73 result. The
suite reaches 1370: M1 470, M2 474 and M3 426. Actual default objection hooks
reach component methods and explicitly enabled registered callbacks with the
original source/description/count. Positive drain precedes delayed source
hooks, root total remains held during each and reaches zero after completion.
Raised/draining mode changes produce ERROR and preserve mode, with later idle
success. Callback declarations, explicit enabled queries and optional-CB
add/delete have positive checks. The initial objection-callback constructor
setup was corrected to supply its explicit name without changing expected
identity/state output or claiming an omitted subtype constructor guarantee.
Mode zero routes callbacks correctly but omits intermediate descendant totals;
the two/one expectation remains spec-only. The omitted callback_mode default
conflict remains unresolved and explicit arguments are used throughout.

Twenty-eight AI drafts bring the ledger to 1920, directly linked to 1369 tests
plus one control. All earlier drafts remain unchanged. Seven structural and
seven contextual individual assessments bring the total to 141: 105 structural
and 36 contextual. Chapter 10 has 85 partial, 29 assessed and two unassessed
identifiers, both pool get_global declaration/prose conflicts. Overall, 1092
of 2,507 identifiers are partial, 141 assessed and 1,274 unassessed: 34 fewer
this iteration and 189 fewer since activation. Primary focus is 687, any
citation 1,354; the candidate census is 1,795 zero, 401 one and 286 at least
two. Partial obligations, milestone targets, scope and human review remain open.

Compatible ordinary evidence retains all 1357 prior inputs: 1203 pass and
167 known (125 runtime first differences, sixteen missing-API builds and
26 unlinked-DPI builds). Separate command-line evidence remains 17 pass/
1 known and HDL VPI 7 pass/1 fail. Guest evidence retains 1085 unchanged
inputs; 285 current IDs are unmeasured. Validation covers 101 tool tests,
1370 metadata records, ledger/index/library identity, compatible execution
records and ten guide pairs with 188 FAQ answers and 209 glossary entries.
All runners/tools, prior simulation inputs, CI, catalog, scope, library lock,
licenses, Issue policy, six SVG assets and separate VPI records are unchanged.
The goal remains active, including the remaining partial obligations.

## Thirty-sixth thin-area expansion across M1–M4

The eighth persistent-goal iteration adds thirteen M2 fixtures: interface
parameters/dispatch, FIFO-base construction, three port-default/constructor
cases and eight FIFO/transport/analysis cases. Twelve match final inputs at
seeds 1 and 73; one fails at build with no runtime seed evidence. The suite
reaches 1383: M1 470, M2 487 and M3 426. The REQ-only bidirectional fixture
retains the standard independent integer RSP default; pinned RSP=REQ fails
the exact string/int base argument check. All-int defaults and explicit packed
request/response transport controls match. This new declaration-default build
category is separate from missing APIs and unlinked DPI. FIFO state, object
head availability, public exports, blocking/nonblocking forwarding and analysis
broadcast are observed. Zero-capacity is_full and summary alias/imp-parameter
wording remain open. Constructor probes do not establish resolved binding.
Formatting/name adjustments precede final measurement without changing oracles.

Thirty-five AI drafts bring the ledger to 1955, directly linked to 1382 tests
plus one control. One unchanged indexed-imp fixture gains a direct requirement
mapping; its earlier source/evidence is retained. All earlier drafts remain
unchanged. Eleven structural and thirteen contextual individual assessments
bring the total to 165: 116 structural and 49 contextual. Chapter 12 has
108 partial, 28 assessed and 78 unassessed identifiers. Overall, 1113 of
2,507 identifiers are partial, 165 assessed and 1,229 unassessed: 45 fewer
this iteration and 234 fewer since activation. Primary focus is 699, any
citation 1,359; the candidate census is 1,783 zero, 412 one and 287 at least
two. Partial obligations, milestone targets, scope and human review remain open.

Compatible ordinary evidence retains all 1370 prior inputs: 1215 pass and
168 known (125 runtime first differences, sixteen missing-API builds, one
response-default declaration build and 26 unlinked-DPI builds). Separate
command-line evidence remains 17 pass/1 known and HDL VPI 7 pass/1 fail.
Guest evidence retains 1085 unchanged inputs; 298 current IDs are unmeasured.
Validation covers 101 tool tests, 1383 metadata records, ledger/index/library
identity, compatible execution records and ten guide pairs with 191 FAQ
answers and 212 glossary entries. All runners/tools, prior simulation inputs,
CI, catalog, scope, library lock, licenses, Issue policy, six SVG assets and
separate VPI records are unchanged. The goal remains active, including the
remaining partial obligations.

## Thirty-seventh thin-area expansion across M1–M4

Thirteen M2 fixtures add channel default/type inheritance and constructor
identity, omitted/fixed one-slot queue capacities, analysis type/constructor
metadata, direct imp delivery and nested export fanout. TLM 2 probes cover
exact default/custom interface types and virtual paths, inherited constrained
rand fields, payload names/sequence-item inheritance/initial incomplete status,
and virtual response queries for seven statuses. Original interface algorithms
are setup; no full bus target or complete protocol is certified.

All thirteen additions and one citation-revised command fixture match seeds
1 and 73. A predicate counter initially constrained internal OK-query calls
made by the error query; a guard now counts only external selected calls,
without changing normative output, and was remeasured. The ordinary snapshot
retains 1382 unchanged old records and reaches 1396: 1228 pass/168 known,
with M1 470, M2 500 and M3 426. Separate HDL and command-line conditions remain
7 pass/1 fail and 17 pass/1 known. All runners/library/other old inputs remain.

Forty-six drafts reach 2001; all 1955 prior requirements remain unchanged.
Six individual assessments are added. Re-reading 12.2.9.2 found distinct
fixed-capacity duties, so its prior contextual classification is removed and
two direct requirements replace it. There are 1141 partial, 170 assessed
(119 structural/51 contextual) and 1196 unassessed identifiers. Chapter 12 is
136/33/45. Persistent-goal iteration nine reduces unassessed by 33, or 267
since activation. TLM 1 has no unassessed identifier, while its partial
obligations and all milestone targets remain open.

One metadata-revised command input invalidates its old guest fingerprint.
The historical 1085-record files remain; current compatible copies retain
1084 inputs. Ghost is 207 pass/877 fail per seed; kirimasim 1075 unsupported/
nine fail. There are 312 unmeasured inputs, including 311 additions and the
revised old fixture. No guest run is claimed. All 101 tool tests, metadata,
ledger/library checks and bilingual documentation checks pass. Scope and
denominator remain unapproved; the goal stays active.

## Thirty-eighth thin-area expansion across M1–M4

Twelve M2 fixtures add legal/default extension construction, all eight socket
declarations, ordinary port/export/imp defaults, actual default imp binding,
explicit/parent socket implementation selection, custom-phase two-way relays,
blocking relay completion/reuse and selected legal/forbidden provider connects.
Nine match seeds 1 and 73. Three qualified interpretation probes first differ
at seed 1, without seed 73: printed nonblocking provider lists under blocking
headings are rejected; same-kind initiator connects report ERROR yet keep raw
direct entries. Targets leave none. These are reviewable interpretations,
not proven defects. Operational blocking controls match. Initial packed-string
label padding was corrected and both seeds rerun without changing the oracle.

All 1396 prior inputs/records, 2001 drafts and 170 assessments remain unchanged.
The suite reaches 1408: M1 470, M2 512, M3 426; ordinary 1237 pass/171 known,
including 128 runtime first differences and 43 build records. Separate HDL
and command-line evidence remains 7 pass/1 fail and 17 pass/1 known. The guest
subset remains 1084 compatible inputs: Ghost 207 pass/877 fail per seed,
kirimasim 1075 unsupported/nine fail. There are 324 unmeasured current inputs,
323 additions plus the earlier citation-revised command input. No guest run
is claimed; runners/library/schema/catalog are unchanged.

Eighty-three AI drafts reach 2084, and twelve individual structural
assessments reach 182 (131 structural/51 contextual). Normative overviews stay
partial rather than being excluded. Chapter 12 is 169 partial/45 assessed/
zero unassessed. Overall totals are 1174 partial, 182 assessed and 1151
unassessed. Goal iteration ten reduces unassessed by 45, or 312 since
activation. Zero unassessed in chapter 12 does not complete its remaining
obligations. All 101 tool tests, metadata, ledger/library, compatible evidence
and bilingual documentation checks pass. Scope and denominator stay
unapproved; the M1–M4 goal remains active.

## Thirty-ninth thin-area expansion across M1–M4

Ledger schema 2 adds compile-diagnostic links alongside unchanged output
anchors. A compile stage, exact valid declared regex and genuine illegal
elaboration metadata are required; runtime/mixed expectations are rejected.
Schema 1 remains readable. Nine new meaningful regressions bring the tool
suite to 110; reports add test-kind counts and explicit ledger schema version.
The counting unit, scope and existing stale-input protections stay unchanged.

Eight new elaboration fixtures check direct construction of virtual
transaction, report catcher, wrapper, component, TLM extension base, typed
sequence, frontdoor and backdoor classes. All reject with the targeted compiler
error and execute no binary/runtime seed. Eight unchanged concrete/proxy
runtime controls remain separate. All 1408 earlier fixture inputs and records,
2084 requirement objects and 182 assessments are preserved. Eight drafts
reach 2092. Four unassessed declarations become partial; four existing partial
clauses gain negative conditions. Totals: 1178 partial/182 assessed/1147
unassessed. Goal iteration eleven reduces unassessed by four, or 316 since
activation; the full M1–M4 goal stays active.

The suite is 1416 fixtures: 1408 simulation and eight elaboration. M1 is 474
(470/4), M2 514 (512/2), M3 428 (426/2), in runtime/elaboration order. Ordinary
Verilator has 1237 two-seed runtime matches plus eight expected compiler
rejections (1245 pass), and 171 known simulation differences. Guest evidence
stays at 1084 compatible runtime inputs; 332 inputs are unmeasured (324 runtime,
eight elaboration). Separate HDL and command-line evidence is unchanged.

All runner/library/catalog identities remain unchanged. Workflow comments
and the step label, both bilingual measurement diagrams and the guides now
distinguish compiler rejection from runtime execution. Four SVGs were rendered
and visually checked. All 110 tool tests, metadata, ledger/library, compatible
evidence and bilingual document checks pass. Scope and denominator remain
unapproved; no new human review or guest measurement is claimed.

## Fortieth thin-area expansion across M1–M4

Fourteen negative elaboration fixtures isolate each of four database hooks,
four link hooks, catcher catch, subscriber write, visitor visit, two adapter
converters and adapter const-reference mutation. Twelve reject with the
required diagnostic. The subscriber/visitor omissions compile successfully;
both remain spec-only with the rejection oracle unchanged. No illegal design
executes a binary/runtime seed. Initial regex escaping/category errors were
corrected before the final run, without changing the normative expectation.

Three positive fixtures inherit concrete implementations: recording hooks
through public wrappers, subscriber delivery through the typed analysis export,
and adapter converter signatures/reference effects. All match seeds 1/73.
Their original payload algorithms are setup, not prescribed library behavior.
All 1416 prior inputs/records, 2092 requirements and 182 assessments remain.
Twenty-nine bilingual AI drafts reach 2121; one individually read methods
heading is structural. Seven previously unassessed normative identifiers become
partial. Totals: 1185 partial/183 assessed/1139 unassessed. Goal iteration twelve
reduces unassessed by eight, or 324 since activation; the goal stays active.

The suite is 1433 fixtures: 1411 simulation/22 elaboration. M1 is 485 (471/14),
M2 516 (513/3), M3 432 (427/5). Ordinary Verilator is 1260 pass: 1240 two-seed
runtime matches and 20 compiler rejections; 173 known comprise 171 simulation
differences and two illegal compile acceptances. Guest evidence retains 1084
compatible runtime inputs, with 349 unmeasured (327 simulation/22 elaboration).
Separate HDL and command-line evidence remains unchanged. All 110 tool tests,
metadata, ledger/library, current-input evidence and bilingual docs pass.
Runner/library/catalog, schemas, workflow and SVGs are unchanged. No guest
run, human review or scope/denominator approval is claimed.

## Forty-first thin-area expansion across M1–M4

Thirteen M1 fixtures add reporting constructors/default configuration, shared
reset/filter interaction, catcher/compose/execute ordering, message database
handles, used-severity queues, global server statistic transfer, fatal/warning
helper bypass/default fields, actual file routes, summary destination/default
arguments and direct abstract-server construction. Eleven runtime fixtures
match seeds 1/73 and the abstract construction rejects with its targeted error,
without runtime. One shared reset retains severity/ID verbosity, first differing
at seed 1 without seed 73; its default-restoration oracle stays unchanged.
Initial constructor/global setup/startup-count fixture errors were corrected.
An extra original ID-count setter only satisfies the pinned pure interface,
without asserting a nonstandard API requirement. Custom hook bodies are setup.

All 1433 prior fixture input identities/records and earlier assessments remain.
Fifty-six bilingual AI drafts reach 2177. Three older entries retain their
original links and gain direct anchors/clarified limits. Seven grouping headings
and one contextual overview are individually assessed, preserving normative
overviews as partial. Overall totals are 1218 partial/191 assessed/1098
unassessed; chapter 6 is 96/19/2 with two do_print clauses and partial conditions
still open. Goal iteration thirteen reduces unassessed by 41, or 365 since
activation; M1–M4 completion remains unproven and the goal stays active.

The suite is 1446 fixtures: 1423 simulation/23 elaboration. M1 is 498 (483/15),
M2 516 (513/3), M3 432 (427/5). Ordinary Verilator has 1272 pass: 1251 two-seed
runtime matches and 21 compiler rejections; 174 known comprise 129 runtime
differences, 43 simulation build differences and two illegal compile acceptances.
Guest evidence retains 1084 compatible runtime inputs; 362 are unmeasured
(339 simulation/23 elaboration). Separate HDL/command-line evidence is unchanged.
All 110 tool tests, metadata, ledger/library, current evidence and bilingual
docs pass. Schema, runners/library/catalog, workflow and SVGs remain unchanged.
No guest run, human review or scope/denominator approval is claimed.

## Forty-second thin-area expansion across M1–M4

Twenty-six M1 fixtures add message/handler print observers, printer field/user
hook and history order, disabled hooks, recursion/depth, scalar/array structure,
radix controls/values, root-name selection, prefixes, constructors/base types,
default-instance recovery and format-specific flush/separator conditions.
Sixteen runtime cases match seeds 1/73 and two virtual constructions reject
with the targeted error without runtime. Eight printer cases first differ at
seed 1 without seed 73: SHALLOW, entry-depth boundaries, already-exceeded scope,
disabled radix prefix, root default and three format-control flush fixtures.
The equality reading stays qualified; the above-bound probe is independent.
Original observers accept raw integers and decimal generic values; no private
field name or default text layout becomes an oracle.

All 1446 earlier fixture input identities/records and assessments remain.
Ninety-seven bilingual AI drafts reach 2274, after removing two overlapping
drafts. One prior constructor entry gains a direct link, preserving previous
links and fields. Eleven grouping headings and two representational introductions
are individually assessed; contextual entries name concrete related duties.
Totals: 1273 partial/204 assessed/1030 unassessed. Chapter 6 is 98/19/0 and
chapter 16 is 132/13/63; 16.2.10 remains unassessed. Partial duties remain open.
Goal iteration fourteen reduces unassessed by 68, or 433 since activation;
the full M1–M4 goal stays active.

The suite reaches 1472: 1447 simulation/25 elaboration. M1 is 524 (507/17),
M2 516 (513/3), M3 432 (427/5). Ordinary Verilator has 1290 pass: 1267 two-seed
runtime and 23 compiler rejection matches; 182 known comprise 137 runtime,
43 simulation builds and two illegal compiler acceptances. Guest evidence stays
at 1084 compatible runtime inputs; 388 are unmeasured (363 simulation/25
elaboration). Separate HDL/command-line evidence remains unchanged. All 110 tool
tests, metadata, ledger/library, compatible evidence and bilingual docs pass.
The earlier packer link label is corrected to its actual 128-bit fixture width;
that fixture and its evidence are unchanged. Schema, runners/library/catalog,
workflow and SVGs remain unchanged. No new guest run, human review or scope/
denominator approval is claimed.

## Forty-third thin-area expansion across M1–M4

Twenty-nine M1 fixtures add comparer/copier/packer constructors, base/type
identity and default wrappers, wide comparison and packing, comparer messages
and thresholds, copy ownership, field/user/history order, recorder configuration,
open-record flush, default object hooks, attribute overrides and seven isolated
abstract/pure-hook declaration prohibitions. Fifteen runtime cases match seeds
1/73; seven compiler rejections match without runtime. Seven runtime cases
first differ at seed 1: copier naming, comparer/copy reset, SHALLOW child
compare/copy, wide-size error and recorder radix reset. The SHALLOW/default-field
flag reading stays qualified. Original observer errors were fixed before final
measurement; no mismatch replaces a normative expected value.

All 1472 prior inputs/records and 204 assessments remain unchanged. Seventy-four
new bilingual drafts reach 2348; eight older duties gain direct links with
their other fields and prior links retained. Thirteen structural and five
contextual assessments retain explicit rationales and related duties. Totals
are 1315 partial/222 assessed/970 unassessed. Chapter 16 is 174/31/3; remaining
chapter, table-format and recorder-lifecycle/link overviews are open. Goal
iteration 15 reduces unassessed by 60 this increment and by 493 since activation.

The suite is 1501 (1469 simulation/32 elaboration): M1 553 (529/24), M2 516
(513/3), M3 432 (427/5). Ordinary Verilator is 1312 pass (1282 two-seed runtime,
30 expected compiler rejections), 189 known (144 runtime, 43 simulation builds,
two illegal compile acceptances). Guest evidence retains 1084 compatible
runtime inputs with 417 unmeasured (385 simulation/32 elaboration). Separate
VPI evidence is unchanged. All 110 tool tests and metadata, ledger/library,
evidence and bilingual checks pass. Schema, runner/library/catalog, workflow
and SVGs are unchanged. No guest execution, human review, denominator approval
or goal completion is claimed.

## Forty-fourth thin-area expansion across M1–M4

Seventeen M3 runtime fixtures add memory-manager/memory identity, region
descriptor units and byte rounding, inclusive boundaries, persistent
reservation, invalid foreign/double release with independent controls,
iteration, configuration queries/shrink, repeated default-policy randomization,
failed requests and six transfer delegation methods. All match seeds 1/73
with final metadata. Original observer construction/signatures were corrected;
failed read data is not asserted. Transfer spies establish wrapper delegation,
not a physical storage/backend. The memory burst-write offset omission and
region burst-read output/ref discrepancy remain qualified.

All 1501 prior inputs/records and 222 assessments are retained. Forty-four
new bilingual AI drafts reach 2392; eight old duties gain direct links with
their other fields and prior links unchanged. Six structural and one contextual
assessment bring totals to 1337 partial/229 assessed/941 unassessed. Chapter 18
is 227/25/204. MAM has six unassessed identifiers, including mode/locality
semantics, textual state and region overview; all partial conditions stay open.
Goal iteration 16 reduces unassessed by 29, or 522 since activation.

The suite is 1518 (1486 simulation/32 elaboration): M1 553 (529/24), M2 516
(513/3), M3 449 (444/5). Ordinary Verilator is 1329 pass (1299 two-seed runtime,
30 compiler rejections), with 189 known unchanged (144 runtime, 43 simulation
builds, two illegal compile acceptances). Guest evidence retains 1084 current
runtime inputs with 434 unmeasured (402 simulation/32 elaboration). Separate
VPI records are unchanged. All 110 tool tests, metadata, ledger/library,
evidence and bilingual checks pass. Schema, runner/library/catalog, workflow
and SVGs are unchanged. No guest execution, human review, denominator approval
or goal completion is claimed.

## Forty-fifth thin-area expansion across M1–M4

Twenty-two M2 fixtures add sequencer types/names/parents, direct abstract
prohibitions, real typed pull connectors, virtual interface request/response
methods, recording disable across traffic, base grant/send/completion and
common queries. Seventeen runtime additions match seeds 1/73; two abstract
constructions reject without runtime. Two new builds retain the interface
request-default and printed-getter differences; a qualified wait_for_sequences
probe differs at seed 1 without seed 73. Observer capture was made explicit
without weakening the blocking contract before final measurement.

One existing rerandomization fixture now accepts at least one callback instead
of exactly one, with its stable ID/expected line retained. It is remeasured at
both seeds. Its old guest record is excluded; all other guest records remain.
The original 1085-record source files remain intact. Fifty-one new bilingual
drafts reach 2443 after removing two duplicate history proposals. Four older
duties gain links and the older rerandomization expectation/limitation is
corrected. All prior IDs remain. Seven structural and seven contextual
assessments reach 1366 partial/243 assessed/898 unassessed. Chapter 15 is
65/18/2, retaining the interface-introduction inconsistency and zero-time
relevance guard. Goal iteration 17 reduces unassessed by 43, or 565 since activation.

The suite is 1540 (1506 simulation/34 elaboration): M1 553 (529/24), M2 538
(533/5), M3 449 (444/5). Ordinary Verilator has 1348 pass (1316 two-seed runtime,
32 compiler rejections) and 192 known (145 runtime, 45 simulation builds,
two illegal compile acceptances). The 1517 unchanged older native records
remain, alongside the corrected input. Guests retain 1083 compatible inputs:
Ghost 207 pass/876 fail per seed, kirimasim 1074 unsupported/nine fail, with
457 unmeasured (423 simulation/34 elaboration). These changed subset totals
are filtering, not new execution or improvement. Separate VPI records remain.
All 110 tool tests and metadata, ledger/library, evidence and bilingual checks
pass. Schema, runners/library/catalog, workflow and SVGs remain unchanged.
No human review, denominator approval or goal completion is claimed.

## Forty-sixth thin-area expansion across M1–M4

Twenty M1 fixtures strengthen chapter 13 components: family constructors and
nominal types, five abstract direct constructions, environment defaults,
permitted names and duplicate errors, child printing, domain selection/definition,
user protocol dispatch, exact driver endpoints/default put, string agent
configuration, common/runtime phase callbacks and exit/pre_abort direction.
The error observers terminate themselves without assuming invalid-call recovery.
Phase chains are preconstructed; function direction is checked while concurrent
task entry order stays unspecified. Suspend/resume observes only user dispatch.

Fifteen runtime fixtures match Verilator 5.052 seeds 1/73 and five targeted
compiler rejections execute no runtime. All 1540 earlier fixtures/input hashes,
records, 2443 requirements and 243 assessments remain unchanged. Seventy-seven
new AI drafts reach 2520; seven structural and ten contextual assessments reach
260 (183/77). Chapter 13 is 80 partial/18 assessed/12 unassessed. Overall is
1416/260/831, reducing unassessed by 67 this increment and 632 across eighteen
goal iterations. All partial conditions and milestone targets remain open.

The suite is 1560 (1521 simulation/39 elaboration): M1 573 (544/29), M2 538
(533/5), M3 449 (444/5). Ordinary Verilator has 1368 pass (1331 two-seed runtime,
37 compiler rejections) and the unchanged 192 known. Compatible guest files
remain byte-identical with 1083 records; 477 inputs are unmeasured (438/39),
including both earlier revised inputs. Separate HDL and command-line evidence
remain unchanged at 7/1 and 17/1. No new guest run is claimed.

Validation covers 110 tool tests, metadata, ledger/index/library identities,
native raw results and compiler diagnostics, compatible retained evidence and
ten bilingual guide pairs with 239 glossary terms and 218 FAQs. Schema, runners,
library/catalog, workflow and six SVGs remain unchanged. Scope stays proposed,
inventory incomplete, denominator/percentage null, AI reviews and active goal.
No human approval or goal completion is claimed.

## Forty-seventh thin-area expansion across M1–M4

Seventeen M1 runtime fixtures strengthen phase task/fork and callback-thread
lifetimes, a printed all_dropped function declaration, named test selection,
six factory convenience methods, hierarchical verbosity/actions/maximum,
actual selected log files and virtual recording setters. Eleven match both
Verilator 5.052 seeds. Five runtime differences retain task termination,
ready-thread completion and typed/named replace-zero/name-creation expectations.
One printed function/task conflict cannot build and executes no runtime seed.
No confirmed cause is assigned. WARNING verbosity is ignored explicitly;
configuration-query and actual-report observations are separate. An original
empty constructor default avoids imposing a user fallback-name policy.

Fifty-one new AI drafts reach 2571. Three component objection-hook duties reuse
compatible existing propagation evidence without a new run. All 2520 older
requirements, 260 assessments, 1560 fixtures and prior native records remain
unchanged. Four contextual assessments reach 264 (183/81). Overall is 1434
partial/264 assessed/809 unassessed. Chapter 13 is 87/21/2, retaining error/event
recording identifiers; annex D is 18/1/28. Unassessed falls by 22, or 654 across
nineteen goal iterations. All partial conditions remain open.

The suite is 1577 (1538 simulation/39 elaboration): M1 590 (561/29), M2 538
(533/5), M3 449 (444/5). Ordinary evidence has 1379 pass (1342 runtime at both
seeds and 37 compiler rejections) and 198 known (150 runtime, 46 simulation
builds, two illegal acceptances). The new signature build is distinct from
17 missing APIs, two type-default builds and 26 unlinked-DPI builds.
Guest files remain byte-identical with 1083 records and 494 unmeasured inputs
(455/39), including both earlier revised inputs. Separate HDL/command-line
evidence stays 7/1 and 17/1. No new guest measurement is claimed.

Validation covers 110 tool tests, metadata, ledger/index/library identities,
raw native/compile evidence and ten bilingual guide pairs with 244 glossary
terms and 220 FAQs. Schema, runners/library/catalog, workflow and six SVGs
remain unchanged. Scope stays proposed, inventory incomplete, denominator/
percentage null and reviews AI. The persistent goal remains active.

## Forty-eighth thin-area expansion across M1–M4

Thirteen M1 fixtures add original error/event backend observations, direct
object.record null/delegation checks, abstract recording declarations, base
constructor/object views, same-name link role dispatch, exact callback aliases
and forbidden iterator type_id access. Eight runtime cases match both seeds;
four targeted compiler rejections execute no runtime. One printed report_db
alias is missing and stays a qualified build difference without runtime.
Timestamp interpretation is backend-qualified; returned tokens, strings and
keep-active handle use remain application-specific. Alias null values are
compile markers, and user-hook suppression maps to recorder 16.4.7.7.

Forty-two new AI drafts reach 2613. All 2571 prior IDs remain; only two default
constructor-name duties gain direct links. All 1577 old fixtures/native records
and 264 earlier assessments stay unchanged. Eleven contextual/four structural
assessments reach 279 (187/92). Totals are 1461 partial/279 assessed/767
unassessed, decreasing by 42 this increment and 696 across twenty goal iterations.
Chapters 7/13 are 50/20/0 and 89/21/0; annex D is 35/7/5. Zero unassessed does
not close partial conditions or the original milestone targets.

The suite is 1590 (1547 simulation/43 elaboration): M1 603 (570/33), M2 538
(533/5), M3 449 (444/5). Ordinary evidence has 1391 pass (1350 runtime at both
seeds and 41 compiler rejections), 199 known (150 runtime, 47 simulation builds,
two illegal acceptances). Missing API/type names are 18; the two default-type,
one printed signature and 26 unlinked-DPI builds stay separate. Guest files
remain byte-identical with 1083 records; 507 inputs are unmeasured (464/43),
including both earlier revised inputs. Separate HDL/command-line stays 7/1
and 17/1. No new guest result is claimed.

Validation covers 110 tool tests, all metadata, ledger/index/library identities,
native/raw compile evidence and ten language pairs with 249 glossary terms and
222 FAQs. Schema, runners/library/catalog, workflow and six SVGs are unchanged.
Scope remains proposed, inventory incomplete, denominator/percentage null,
reviews AI and the persistent goal active.

## Forty-ninth thin-area expansion across M1–M4

Nine M3 runtime fixtures add four named register/memory forwarding probes, two
actual frontdoor storage paths and three block aggregation checks. All nine
match both Verilator 5.052 seeds. Genuine configured lookup, default/explicit
arguments, blocking completion, selected data/status and debug-only functional
invariance are observed. Failed read data and exact debug text forwarding are
not prescribed. Block cases observe dirty/clean local and descendant state,
full-width minimum writes, clean no-write behavior and mirror refresh/checking
without assigning sibling order. No new known result is added.

Sixty-five new AI drafts reach 2678; all 2613 earlier requirements, 279
assessments and 1590 fixtures/native records remain unchanged. D.3 and its
18.1.5.7 cross-reference receive individual contextual assessments. Overall is
1468 partial/281 assessed/758 unassessed; annex D is 39/8/0 and chapter 18
230/26/200. Unassessed falls by nine, or 705 across twenty-one goal iterations.
All partial conditions and original milestone targets remain open.

The suite is 1599 (1556 simulation/43 elaboration): M1 603 (570/33), M2 538
(533/5), M3 458 (453/5). Six D.3 fixtures reside in uD by metadata convention
and count as register-layer M3; the other three reside in u18. Ordinary evidence
has 1400 pass (1359 runtime at both seeds, 41 compiler rejections) and the
unchanged 199 known. Guest files keep 1083 byte-identical records, with 516
unmeasured inputs (473/43), including both earlier revised inputs. Separate
HDL/command-line remains 7/1 and 17/1; no guest run is claimed.

Validation covers 110 tool tests, metadata, ledger/index/library identities,
native/raw compile evidence and ten language pairs with 254 glossary terms and
224 FAQs. An English no-DPI note is corrected from stale elaboration count 34
to 43. Schema, runners/library/catalog, workflow and six SVGs remain unchanged.
Scope stays proposed, inventory incomplete, denominator/percentage null,
reviews AI and the persistent goal active.

## Fiftieth thin-area expansion across M1–M4

Ten M3 runtime fixtures cover block constructors/object views, default and
explicit coverage availability, flattened HDL paths, exact-scope coverage
construction, constructor-only coverage unions, all-requested enabled queries,
backdoor inheritance/replacement and arbitrary HDL kind selection. Nine match
both Verilator 5.052 seeds. The inherited HDL-kind presence probe retains a
seed-1 difference without seed 73 and keeps its nearest-ancestor oracle.
Actual inherited register poke/peek selects original root/child/register-local
storage under debug and failure/retry controls. Metadata is not covergroup
measurement or physical HDL transport, and no initial enabled default is inferred.

Thirty-eight AI drafts reach 2716; all 2678 earlier requirements, 281 assessments
and 1599 fixtures/native records remain unchanged. 18.1 and 18.1.6 receive
individual contextual assessments. Overall is 1481 partial/283 assessed/743
unassessed; chapter 18 is 243/28/185. Subclause 18.1 has no unassessed identifier,
but partial conditions remain open. Unassessed falls by 15, or 720 across
twenty-two goal iterations; original M1–M4 targets remain open.

The suite is 1609 (1566 simulation/43 elaboration): M1 603 (570/33), M2 538
(533/5), M3 468 (463/5). Ordinary evidence has 1409 pass (1368 runtime at both
seeds, 41 compiler rejections) and 200 known (151 runtime/47 build/2 illegal
acceptances). Guest files keep 1083 byte-identical records, with 526 unmeasured
inputs (483/43), including both earlier revised inputs. Separate HDL/command-line
stays 7/1 and 17/1; no guest run is claimed.

Validation covers 110 tool tests, metadata, ledger/index/library identities,
native/raw compiler evidence and ten language pairs with 258 glossary terms and
226 FAQs. Schema, runners/library/catalog, workflow and six SVGs are unchanged.
Scope remains proposed, inventory incomplete, denominator/percentage null,
reviews AI and the persistent goal active.

## Fifty-first thin-area expansion across M1–M4

Fifteen M3 runtime fixtures add map names/object views and singleton identity,
local/system bus settings, actual nested sequencer/adapter replacement, six
map-specific enumeration families, byte/word memory lookup boundaries and
unmapped memory logical frontdoor access. Thirteen match both Verilator 5.052
seeds. Empty/populated map width cases keep seed-1 differences without seed 73:
local width eight is returned instead of root-path minimum two. They are
applicability fixtures, not two isolated defects. The word-unit interpretation
remains qualified and does not isolate a unit defect from this width mismatch.

Fifty-seven AI drafts reach 2773; all 2716 earlier requirements, 283 assessments
and 1609 fixtures/native records remain unchanged. 18.2 is individually assessed
as contextual and 18.2.5 as structural. Overall is 1498 partial/285 assessed/724
unassessed; chapter 18 is 260/30/166. 18.2.3.12 remains unassessed pending a
sound clone contents/rights observation route from its printed API. Unassessed
falls by 19, or 739 across twenty-three goal iterations; partial duties and
original M1–M4 targets remain open.

The suite is 1624 (1581 simulation/43 elaboration): M1 603 (570/33), M2 538
(533/5), M3 483 (478/5). Ordinary evidence has 1422 pass (1381 runtime at both
seeds, 41 compiler rejections) and 202 known (153 runtime/47 build/2 illegal
acceptances). Guest files keep 1083 byte-identical records, with 541 unmeasured
inputs (498/43), including both earlier revised inputs. Separate HDL/command-line
stays 7/1 and 17/1; no guest run is claimed.

Validation covers 110 tool tests, metadata, ledger/index/library identities,
native/raw compiler evidence and ten language pairs with 262 glossary terms and
228 FAQs. Schema, runners/library/catalog, workflow and six SVGs are unchanged.
Scope remains proposed, inventory incomplete, denominator/percentage null,
reviews AI and the persistent goal active.

The current known-build summary is corrected to eighteen missing API/type-name cases, two type-default declarations, one printed hook-signature case and 26 unlinked DPI cases. All 47 prior build records remain unchanged; separate HDL and command-line conditions remain 7/1 and 17/1.

## Fifty-second thin-area expansion across M1–M4

Sixteen M3 simulation fixtures add register constructor/placement, membership
and unregister views, local-map resolution, captured maximum widths, gapped
field order, reset-kind metadata, model-only getters, gated busy state and clone
call/declaration controls. Thirteen match both Verilator 5.052 seeds. Two retain
seed-1 differences without seed 73: sole-map null/default selection and pre-lock
field names. A qualified literal clone scalar-return override cannot build
against the available map return and has no runtime. Public clone call/source
preservation matches separately; new-map content/rights remain open.

Fifty-eight AI drafts reach 2831; all 2773 earlier requirements, 285 assessments
and 1624 fixtures/native records remain unchanged. Five individually read
assessments add two contextual and three structural entries. Overall is 1516
partial/290 assessed/701 unassessed; chapter 18 is 278/35/143. 18.2/18.3 have
no unassessed identifiers, without completing their partial duties. Unassessed
falls by 23, or 762 across twenty-four goal iterations; original targets remain open.

The suite is 1640 (1597 simulation/43 elaboration): M1 603 (570/33), M2 538
(533/5), M3 499 (494/5). Ordinary evidence has 1435 pass (1394 runtime at both
seeds, 41 compiler rejections) and 205 known (155 runtime/48 build/2 illegal
acceptances). The 48 builds retain 18 missing API/type names, two type defaults,
two qualified printed signatures and 26 unlinked DPI cases. Guest files keep
1083 byte-identical records, with 557 unmeasured inputs (514/43), including both
earlier revised inputs. Separate HDL/command-line stays 7/1 and 17/1; no guest run.

Validation covers 110 tool tests, metadata, ledger/index/library identities,
native/raw compiler evidence and ten language pairs with 266 glossary terms and
230 FAQs. Schema, runners/library/catalog, workflow and six SVGs are unchanged.
Scope remains proposed, inventory incomplete, denominator/percentage null,
reviews AI and the persistent goal active.

A stale Japanese summary of unexpected simulation builds is corrected from 45 to the current 48, and both language summaries now distinguish the two printed signature conflicts. This changes documentation only; every prior build record is preserved.

## Fifty-third thin-area expansion: phase state, domain and proxy contracts (2026-11-04)

Twenty-two M1 fixtures add nineteen simulations and three elaboration checks.
Fifteen simulations match seeds 1/73; three direct constructions of virtual
phase classes match their expected rejection without runtime. Four simulations
retain seed-1 differences without seed 73: required initial domain entries,
premature task lifetime and qualified literal get_imp/get_schedule statements.
The latter signature/prose conflicts remain explicit; a string receiver alone
was strengthened with `$typename` before the current measurement.

Initial fixture problems were corrected before assembling current evidence:
a reserved variable name in the registry probe, and standalone traversal
contexts without the applicable component domain. Their obsolete results are
excluded from the current snapshot. Domain-attached top-down/bottom-up traversal
matches, with ancestor order and no sibling-order assumption.

Other matching controls cover callback descriptors/scope/defaults, backward
jump run counts/targets, deferred target selection, constructor/base views,
single-parent names, duplicate-domain ERROR and runtime insertion, asynchronous
task proxy arguments and one twenty-one-row predefined getter matrix. The
matrix maps three generic 9.8 duties, not complete delegate coverage.

Fifty-six AI drafts reach 2887; twelve structural and six contextual assessments
reach 308 (203/105). Overall is 1556 partial/308 assessed/643 unassessed;
chapter 9 is 67/18/31 and annex F 33/0/104. All 2831 earlier requirements,
290 assessments and 1640 fixture inputs/native records remain unchanged.
The goal's twenty-fifth iteration reduces unassessed by 58, retaining partial
obligations and all original milestone targets.

Current totals are 1662 (1616 simulation/46 elaboration): M1 625 (589/36),
M2 538 (533/5), M3 499 (494/5). Ordinary native evidence is 1453 pass
(1409 runtime/44 compiler rejections) and 209 known (159 runtime/48 simulation
builds/two illegal acceptances). Guest 1083 records and separate HDL/command-line
conditions remain byte-identical; 579 inputs are unmeasured (533 simulation/46
elaboration), including two revised old inputs. No guest run is claimed.

Metadata, ledger/index, library integrity, 110 tool tests, current native/compiler
identities and paired documentation checks pass. All review remains AI; scope
is proposed, denominator/percentage unset and the persistent goal active.
Schema, runners/library/catalog, workflow and six SVGs are unchanged.

## Fifty-fourth thin-area expansion: delegates, timing and domain execution (2026-11-04)

Fifteen M1 simulations all match seeds 1/73. Two shared matrices exercise
selected virtual delegates for eight common function phases and thirteen task
phases, preserving context and distinguishing peers/other hooks. Direct task
proxies await delayed return; execute forking remains a separate contract.

Review strengthened the runtime concurrency fixture from an entry marker to
active run-node state and advancing original-task heartbeats, sampled two units
apart. The current remeasured input replaces the earlier weaker record.

Real-engine controls check pre-run time zero, run/final endpoint equality,
twelve-phase runtime order/nonoverlap and start/extract boundaries, and run
concurrency. Locked absolute timeout produces FATAL at its retained limit;
default-overridable calls permit a later limit. The actual timeout definition
F.7.3.3 is cited despite the run paragraph's F.7.2.3 cross-reference.

Task traversal covers STARTED/EXECUTING/READY_TO_END/ENDED with original delayed
proxies on a domain-attached subtree. Specialized component proxies preserve
per-type singleton identity and homogeneous phase views. Six domain fixtures
separate independence, same/different-phase synchronization, selected/all/explicit
removal and retained relationships. A parallel jump restarts both related active
branches while an independent peer completes once. No new known difference is added.

Forty-seven AI drafts reach 2934. Four contextual assessments reach 312
(203 structural/109 contextual). Overall is 1584 partial/312 assessed/611
unassessed; chapter 9 is 94/22/0 with 138 drafts; annex F is 34/0/103. All
2887 earlier requirements, 308 assessments and 1662 input/native records remain
unchanged. The goal's twenty-sixth iteration reduces unassessed by 32, without
certifying every partial condition or original milestone target.

Current totals are 1677 (1631 simulation/46 elaboration): M1 640 (604/36),
M2 538 (533/5), M3 499 (494/5). Ordinary evidence is 1468 pass (1424 runtime/
44 compiler rejection) and 209 known (159 runtime/48 simulation builds/two
illegal acceptances). Guest 1083 records and HDL/command-line conditions remain
byte-identical; 594 inputs are unmeasured (548 simulation/46 elaboration),
including two revised old inputs. No guest execution is claimed.

Metadata, ledger/index, library, 110 tool tests, native/compiler identities and
paired documentation checks pass. The duplicate phase-definition glossary entry
is consolidated and synchronization terminology added; total remains 268 terms.
All review is AI, scope proposed and denominator/percentage unset. The goal is
active. Schema, runners/library/catalog, workflow and six SVGs are unchanged.

## Fifty-fifth thin-area expansion: factory inventory and builtin registry contracts (2026-11-05)

Nineteen M1 factory fixtures add eighteen simulations and one elaboration.
Twelve simulations match seeds 1/73, and virtual uvm_factory construction matches
compiler rejection without runtime. Four legal simulations cannot build: missing
transaction/report-server type_id and incompatible inherited subscriber/sequence
registry specializations. Two unknown-name fixtures return null and create their
registered controls but observe no required ERROR at seed 1, without seed 73.
The independent sequence-base probe matches and does not borrow the blocked
matrix's result. Seven category fixtures plus two isolated probes select fourteen
unique builtin declarations, not all eight categories or every package type.
Review strengthens the declared-alias checks to static assignments in both
directions without a runtime cast; the current versions are remeasured.

Four print selections check zero/default/one/two without fixed table syntax.
Both stdout and stderr are independently framed and the runtime message regex
checks their union, including split content. UT markers alone cannot pass a
content omission. Fifty-two local predicate checks reject empty/missing/forbidden
content and names outside the frames. Original proxies observe registration
without represented construction and by-name/by-type dispatch, names and parents.
Valid unknown-name controls are moved before invalid requests to avoid an
unprescribed post-error registry-state oracle. ERROR/null expectations stay.
The default-factory extension matches after a reserved variable name in the
initial fixture is corrected; its obsolete build is excluded. The global active
view retains a qualified interpretation of the overview's one-instance wording.

Twenty-eight AI drafts reach 2962. Six structural and two contextual assessments
reach 320 (209/111). Overall is 1592 partial/320 assessed/595 unassessed;
chapter 8 is 60/12/0 with 83 drafts. All 2934 prior requirements, 312 assessments
and 1677 fixture inputs/native records remain unchanged. The goal's twenty-seventh
iteration reduces unassessed by sixteen; partial duties and original milestone
targets remain open.

Current totals are 1696 (1649 simulation/47 elaboration): M1 659 (622/37),
M2 538 (533/5), M3 499 (494/5). Ordinary evidence is 1481 pass (1436 runtime/
45 compiler rejection) and 215 known (161 runtime/52 simulation builds/two
illegal acceptances). Guest 1083 and separate HDL/command-line records remain
byte-identical; 613 inputs are unmeasured (566 simulation/47 elaboration),
including two revised old inputs. No guest execution is claimed.

Metadata, ledger/index, library, 110 tool tests, print predicate checks,
native/compiler identities and paired docs pass. All review is AI, scope proposed
and denominator/percentage unset. The goal remains active. Schema, runners/library/
catalog, workflow and six SVGs are unchanged.

## Fifty-sixth thin-area expansion: memory selection and actual HDL arrays (2026-11-05)

Seventeen M3 memory fixtures add concrete constructor/default checks, a captured
maximum-width baseline, public allocation-manager contiguous/vreg reservations,
exact local virtual-register/field enumeration and lookup isolation. Per-map
custom frontdoors retain independent storage under debug metadata, while
inherited/local user backdoors exercise actual modeled access, rejection and
retry. ROM modeled writes preserve storage while poke deposits directly.
Concat coordinates/duplicates, ancestor path cross products and hierarchical
coverage-resource selection are independent metadata probes.

Eleven ordinary fixtures match both seeds. Two first differ at seed 1 without
seed 73: a local-only lookup returns a previously inherited cached backdoor,
and coverage setters return the new rather than previous mask. One legal
public-read declaration build is blocked by protected accessibility; its task
body is never executed. The independent public-write declaration matches.
Three actual-array ordinary builds lack linked DPI and have no runtime result.

Those three physical fixtures separately match both seeds through the unchanged
original VPI backend: selected 16-bit memory words, 24-bit split banks and ROM
write versus poke/read/peek. Original derived wrappers reach inherited base
tasks without repairing the public-read contract. Earlier eight HDL records
remain unchanged, giving ten matches/one retained E.7 difference in eleven.
These narrow two-state array results do not imply general HDL support.

The initial maximum-width fixture used a reserved variable; an initial path setup
also included an empty ancestor path. Both setup issues were corrected and
remeasured before current inclusion. No valid expectation was replaced with
observed failing output. Current inputs are fingerprinted after oracle tagging.

Thirty-one bilingual AI drafts reach 2993; seven individually read structural
headings reach 327 assessments (216/111 structural/contextual). Chapter 18 is
298 partial/42 assessed/116 unassessed with 606 drafts. Overall is 1612/327/568.
The goal's twenty-eighth iteration reduces unassessed by 27, leaving original
milestone targets and all partial obligations open. All 2962 earlier requirements,
320 assessments and 1696 ordinary inputs/records remain unchanged.

Totals reach 1713 (1666 simulation/47 elaboration): M1 659 (622/37), M2 538
(533/5), M3 516 (511/5). Ordinary results are 1492 pass (1447 runtime/45 expected
compiler rejections) and 221 known (163 runtime/56 simulation builds/two illegal
compiler acceptances). Guest 1083 and command-line records remain byte-identical;
630 inputs are unmeasured (583 simulation/47 elaboration), including two revised
old inputs. No guest run is claimed.

All 110 tool tests, metadata, ledger/index, library, current-input/native/compiler
identities and paired docs pass. Guides add two FAQs and two terms: 237/271.
No human review, denominator approval or completion is claimed. Schema,
runners/library/catalog, backend, workflow and six SVGs are unchanged. Goal active.

## Fifty-seventh thin-area expansion: package contracts and run callbacks (2026-11-05)

Eighteen M1 package/run-test callback fixtures add thirteen two-seed runtime
matches, one expected compiler rejection and four seed-1 runtime differences
without seed 73. Generic reports use observed WARNING 200/ERROR 100 instead of
the required NONE 0; the warning helper also uses 200 instead of 0. Explicit
message/debug/context fields still match through the original root handler.

Callback membership return values match, but deleting a later handle produces
incorrect delivery counts and the removed handle still receives hooks. An
independent fixture without deletion receives both hooks yet observes
UVM_CORE_INITIALIZED in pre-run callbacks instead of UVM_CORE_PRE_RUN; its
post-run state matches. These are separate requirements and known inputs.
Abort notifications, component-before-callback ordering and final ABORTED state
match in a separate direct-die fixture. No peer callback order is prescribed.

Matching controls also cover macro-selected signed bitstreams, signed 64-bit
integrals, action one-hot/capacity, actual file/MCD storage, standard handles,
global reporter/enabled queries, prechecked and preformed report delegation,
subsequent initialization, constructor names and virtual-base rejection.
The signed-shift fixture was corrected to store the shift before unsigned
comparison context; its obsolete difference is excluded, not assigned to UVM.
Four-state preservation, first nonnull initialization, every registry hook and
full abort/report/termination combinations remain separate audits.

Package auditing adds 38 AI drafts for eighteen M1 fixtures. It separates
selected type/macro contracts, action-vector capacity, FD/MCD and standard
handles, global reporting defaults/delegation, repeated initialization,
callback membership versus actual delivery, run-state boundaries and abort.

The two report-default fixtures retain their parameter-value differences;
explicit fields do not pass those whole inputs. Membership return values do not
certify which callback was removed. A separate no-deletion fixture isolates the
pre-run state difference from that delivery defect. Direct die uses the explicit
F.7.3.2 sequence; F.2.10's ABORTED wording about post_run callbacks remains a
separate interpretation issue. No observed library implementation defines an oracle.

Thirteen individually read grouping headings are structural and the callback
introduction is contextual with related hook/registration duties. Annex F is
56 partial/14 assessed/67 unassessed with 91 drafts. B.6.2 gains two selected
macro duties; annex B is 39 partial/zero assessed/105 unassessed with 50 drafts.
Overall is 1635 partial/341 assessed/531 unassessed (229 structural/112
contextual). All 2993 earlier requirements and 327 assessments remain unchanged.
Type X/Z behavior, all enum semantics, first nonnull initialization, registry
hooks, callback mutation/reentrancy and complete run/abort paths remain open.
Current totals: 1731 (1683 simulation/48 elaboration), M1 677 (639/38), M2 538
(533/5), M3 516 (511/5). Ordinary evidence: 1506 pass (1460 runtime/46 compiler
rejections), 225 known (167 runtime/56 simulation builds/two illegal acceptances).
All 1713 earlier ordinary records, 2993 requirements and 327 assessments remain
unchanged; guest 1083/HDL 11/command-line 18 records are byte-identical. Guest
unmeasured is 648 (600 simulation/48 elaboration), including two revised inputs.

The goal's twenty-ninth iteration removes 37 unassessed identifiers, leaving 531
and all partial obligations open. All 110 tool tests, metadata/ledger/library,
evidence identities and paired docs pass. FAQ/terms reach 239/273. Schema,
runners/library/catalog/backend, workflow and six SVGs are unchanged. No guest
run, human review, denominator approval or completion is claimed. Goal active.

## Fifty-eighth thin-area expansion: resources, scopes and typed storage (2026-11-05)

Thirty-two M1 resource fixtures add twenty-four two-seed runtime matches,
four expected compiler rejections, three seed-1 runtime differences without
seed 73 and one legal extension build without runtime. Missing-name lookup
omits the required default warning. Both independently measured local and
global pool cases retain assigned precedence 3/9 but return the first resource
by name instead of the required maximum; type priority and its queue match.
The local public-constructor/singleton boundary remains explicitly qualified.

The original extensions declare separate direct base-constructor calls with an
explicit name and argument omission. They implement the standard-listed pure
type hook but cannot compile because the pinned library also requires unlisted pure helpers.
That legal declaration stays spec-only. A separate missing-type-hook negative
uses original compatibility bodies to isolate the required get_type_handle
rejection; it does not repair the legal extension. Other negative fixtures
reject direct virtual-base construction and incompatible typed read/write
contexts, each without a runtime seed and with independent legal controls.

Matching controls cover exact queue/DB aliases, default resource/DB types,
constructor names, static/polymorphic tokens, scalar/string/queue copying and
object-handle identity, read-only ERROR/storage, equal/rejected-write notification
suppression, all pending waiters on a changed write, scope replacement/deletion,
null insertion warnings, separate name/type/both priorities and overrides,
first-maximum queues, core-service pool/default selection, and DB values,
identity, failed-read sentinels and shared-scope writes.

Initial accessor setup mistakenly constructed abstract uvm_object directly.
Original concrete accessor classes now replace it and are remeasured; obsolete
setup builds are excluded rather than assigned to UVM. Expected outputs stay
standard-derived. Constructor prose/prototype differences, lookup_type's queue/
convenience-text conflict, type-priority versus broader lookup wording and the
type-write paragraph's name-based references remain explicit interpretations.
No successful-write return value is invented.

Resource auditing adds 63 AI duties for thirty-two M1 fixtures. Constructor
and declaration surfaces, exact aliases/type tokens, selected payloads and type
safety, read-only and notifications, pool ownership/scopes/maps/precedence,
core defaults and typed DB operations have independent conditions/observations.
Equal and rejected writes retain pending waiters; a changed write releases both.
Name/type/both priorities and overrides are six separate fixtures, not one row
borrowed from an obstructed shared matrix.

Three runtime differences and the unlisted-pure-hook legal build remain. The
pure-hook negative's extra original compatibility bodies isolate rejection of
the standard hook; they do not turn the unqualified extension into a pass.
The assigned numeric precedences are observed independently of name selection.
Global and local pool results are separate current inputs; interpretation
boundaries in the singleton/constructor and lookup/type/write prose remain.

Ten individually read headings are structural and two introductions are
contextual with related duties. Annex C is 52 partial/12 assessed/20 unassessed
with 68 drafts. Four core-service duties bring annex F to 60/14/63 with 95
drafts. Overall is 1687 partial/353 assessed/467 unassessed (239 structural/
114 contextual). All 3031 earlier requirements and 341 assessments are unchanged.
Remaining C work includes overview/printing contracts, sort ties, regex/scope
collections, typed highest-precedence filtering, static DB/config inheritance
and convenience aliases, invalid precedence arguments and every partial
lifecycle/concurrency condition. No number establishes complete conformance.
Totals: 1763 (1711 simulation/52 elaboration), M1 709 (667/42), M2 538 (533/5),
M3 516 (511/5). Ordinary results are 1534 pass (1484 runtime/50 compiler
rejections), 229 known (170 runtime/57 simulation builds/two illegal acceptances).
All 1731 prior ordinary records, 3031 requirements and 341 assessments remain
unchanged; guest 1083/HDL 11/command-line 18 records are byte-identical. Guest
unmeasured is 680 (628 simulation/52 elaboration), including two revised inputs.

The goal's thirtieth iteration reduces unassessed by 64 to 467; all partial
obligations and original targets remain open. All 110 tool tests, metadata,
ledger/library, evidence identities and paired docs pass. FAQs/terms reach
242/275. Schema, runners/library/catalog/backend, workflow and six SVGs are
unchanged. No guest run, human review, denominator approval or completion is
claimed. Goal active.

## Fifty-ninth thin-area expansion: sequencer bounds and transaction events (2026-11-05)

Nine M2 sequencer fixtures add eight two-seed runtime matches and one seed-1
runtime difference without seed 73. The relevance guard matches at time zero
with the omitted ten, explicit two and twelve, and a virtual base-view setter.
At time three, setting three before a fresh zero-time burst notifies only on
callback five. The retained qualified oracle permits notification at the bound
or first excess (three/four), so this remains spec-only. Raw callback/time
observations are separate from the boundary predicate; ERROR or FATAL is accepted
as the unspecified error notification, without an exact severity/ID/text rule.
No counter-reset, negative-limit or post-error recovery behavior is invented.

Real pull-port transfers match automatic named begin/end notifications and
timestamps, suppression after disabling before the first request, explicit
component recording that gates modeled pipelined completion, and separate
custom address/data events. Standard typed callbacks observe transaction-pool
entries; attaching them does not prove initial pool membership. No physical
DUT completion, recorder handle layout or database format is certified.
The interface overview's inheritance wording conflicts with the actual class
declarations and remains unresolved rather than becoming a new ancestry rule.

One new library-utils duty maps four unchanged macro fixtures. Each extension,
including the derived subtype, already invokes the required macro with its
own exact type. Their empty-static-membership differences remain unchanged;
no extra implementation initialization helper or new execution is claimed.

Sequencer auditing adds sixteen AI duties for nine M2 fixtures and four
unchanged library-macro inputs. Default/explicit/positive-time relevance bounds
and virtual dispatch have independent conditions. Actual pull traffic separates
automatic events/times, disable side effects, early acknowledgement versus
modeled completion, and custom address/data notification gates. The positive-time
bound difference remains a qualified result; all other new fixtures match both
seeds. No exact error identity or recovery policy is assumed.

B.3.2.2 now has a direct static-list duty linked to existing joint B.3.2.1/
B.3.2.2 observations. The derived type already includes its required macro.
Two individually read headings are structural and two introductions contextual;
the normative 15.2.1 overview remains partial, including its ancestry conflict.
Chapter 15 is 67 partial/18 assessed/0 unassessed with 131 drafts; annex B is
40/4/100 with 51 drafts. Zero unassessed chapter-15 identifiers does not complete
its remaining conditions. Overall is 1690 partial/357 assessed/460 unassessed
(241 structural/116 contextual). All 3094 earlier requirements and 353 assessments
remain unchanged. Original M1–M4 targets and every partial duty remain open.

Totals: 1772 (1720 simulation/52 elaboration), M1 709 (667/42), M2 547
(542/5), M3 516 (511/5). Ordinary results are 1542 pass (1492 runtime/50 compiler
rejections), 230 known (171 runtime/57 simulation builds/two illegal acceptances).
All 1763 prior ordinary records, 3094 requirements and 353 assessments remain
unchanged; guest 1083/HDL 11/command-line 18 records are byte-identical. Guest
unmeasured is 689 (637 simulation/52 elaboration), including two revised inputs.

The goal's thirty-first iteration reduces unassessed by seven to 460 (1003
since activation); all partial obligations and original targets remain open.
An initial report-catcher citation typo and generated indentation are corrected
before final-input remeasurement; no setup error is called a library difference.
All 110 tool tests, metadata, ledger/library, evidence identities and paired docs
pass. FAQs/terms reach 245/277. Schema, runners/library/catalog/backend, workflow
and six SVGs remain unchanged. No guest run, human review, denominator approval
or completion is claimed. Goal active.

## Sixtieth thin-area expansion: builtin sequence declarations and live child slots (2026-11-05)

Twenty-nine M3 fixtures add twenty-four two-seed runtime matches, two expected
protected-access rejections, two seed-1 constructor-name differences without
seed 73, and one accepted illegal direct construction without runtime.
The single-memory access/walk constructors retain their listed default-name
expectations; explicit nonempty/empty names and target controls are separate
observations. The printed virtual builtin dispatcher is accepted when directly
constructed. Legal concrete extensions do not replace that rejection duty.

Selected checks cover fifteen builtin constructor/declaration surfaces, exact
register-sequence ancestry, public model/register/memory target handles,
replacement/peer isolation, a 64-bit selection field, abstraction-queue storage,
and six exact protected child slots. External access is rejected in two selected
wrappers. Five live factory-child probes check the executing slot and selected
targets; their original child bodies certify routing only, without standing in
for builtin access/walking algorithms. Existing full-algorithm controls and
unchanged reset/dispatcher body records remain separate evidence.

An initial direct comparison between different concrete extension handle types
failed in generated C++ compilation. The control now uses common builtin-base
views for the same identity predicate and is remeasured. That obsolete build is
not counted as a UVM difference. Two access routing probes initially lacked
backdoor eligibility; original per-target storage backdoors now provide that
precondition and the corrected inputs are remeasured. Their initial skip is a
fixture setup issue, not a UVM difference. Initial citation/format preflight errors were
also corrected before measurement. No standard-derived expectation is replaced.
The req_seq headings versus reg_seq prototypes and the printed E.6.3 numbering
remain explicit; no extra public accessor, child default/retention rule or
allocation/sibling order is invented.

Annex-E auditing adds 62 AI duties for twenty-nine new M3 fixtures and
unchanged body/control inputs. Fifteen constructor/name and ancestry surfaces,
thirteen target variables, six protected child declarations, selected visibility
negatives, seven body duties, dispatcher selection/width and abstraction queues
have explicit conditions. Matching original delegation probes do not prove the
underlying builtin payload algorithms; uncited old algorithm fixtures are control
links only. Initial-name and virtual-declaration differences remain spec-only.

Sixteen headings are individually structural and four introductions contextual
with related duties. All 77 formerly unassessed E identifiers are addressed:
the annex is 74 partial/20 assessed/0 unassessed with 114 drafts and 88 primary
fixtures (85 simulation/3 elaboration). This does not complete the 74 partial
contracts, physical DUT reset/access, historical walking-ones interpretation,
skip/error/abort/concurrency combinations or original milestone targets.

Overall is 1747 partial/377 assessed/383 unassessed (257 structural/120 contextual).
All 3110 earlier requirements and 357 assessments remain unchanged. Scope remains
proposed with null denominator/percentage; no clause state means complete.

Totals: 1801 (1746 simulation/55 elaboration), M1 709 (667/42), M2 547
(542/5), M3 545 (537/8). Ordinary results are 1568 pass (1516 runtime/52 compiler
rejections), 233 known (173 runtime/57 simulation builds/three illegal acceptances).
All 1772 prior ordinary records, 3110 requirements and 357 assessments remain
unchanged; guest 1083/HDL 11/command-line 18 records are byte-identical. Guest
unmeasured is 718 (663 simulation/55 elaboration), including two revised inputs.

The goal's thirty-second iteration reduces unassessed by 77 to 383 (1080 since
activation); all partial obligations and original targets remain open. All 110
tool tests, metadata, ledger/library, evidence identities and paired docs pass.
FAQs/terms reach 248/279. Schema, runners/library/catalog/backend, workflow and
six SVGs remain unchanged. No guest run, human review, denominator approval or
completion is claimed. Goal active.

## Sixty-first thin-area expansion: base-class conditions

Based on [58ba1c5](https://github.com/kurochan001/kirimasim-uvm-tests/commit/58ba1c5782c0a47980539b0d8a7ca9501f2be296); 2026-11-05 JST. Thirty-six M1 fixtures add nineteen matches: fifteen runtime cases at seeds
1/73 and four expected compiler rejections. Seventeen retain known differences:
twelve runtime cases at seed 1 without seed 73 and five legal builds without
runtime. These cover object/void/port declarations, constructor omissions and
names, transaction recording controls/handles/events, object policy hooks and
active policies, canonical time units/defaults and field-operation lifecycle.

The five legal builds are four missing object active-policy API builds and the printed
optional secs argument of time decr, which the library requires. Explicit-seconds
decrement and caller-unit scaling controls match independently. Twelve runtime
cases retain initial transaction activity, recording default-on wording,
four illegal recording-control interval notifications, two record-object routes,
time/port default names and field-operation hook queries before set/after flush.
Matching handle/registry/free and hierarchy observations do not pass those cases.
The explicit-DEEP recorder confirms its selected recursion mode before checking
the subject callback. Error probes require ERROR/FATAL notification without
fixing diagnostic text, ID, count or unspecified recovery.

One existing printer fixture is repaired to use the standard virtual-argument
names value and size under SystemVerilog 8.20. Its unchanged expected output
matches both seeds on the revised input. Initial override-name and caller-unit
time setup errors are corrected before final measurement; their obsolete
results are not counted as current UVM differences. User-defined print/compare,
direct record and named-resource set_local probes check selected extension
routes, not all builtin formatting, automatic field configuration or macros.
The printed pure-method/default-body wording and transaction-constructor comma
conflict remain explicit interpretation boundaries.

Chapter-5 auditing adds 60 AI duties for thirty-six new M1 fixtures and
selected existing controls. Eight headings are individually structural; one
active-policy introduction is contextual with related push/pop/get duties.
All 48 formerly unassessed identifiers are addressed: chapter 5 is 99 partial,
12 assessed and zero unassessed, with 168 drafts and 92 primary fixtures
(87 simulation/5 elaboration). This does not complete its remaining conditions.

Object/void ancestry and construction, virtual extension routes, transaction
recording controls/handles/events, generic port defaults, canonical time units
and field-operation hook lifecycle have explicit conditions. Missing APIs,
the secs argument-default build and twelve runtime differences remain spec-only.
Existing initiator/ID and field-operation controls are mapped narrowly; initiator
print/record, automatic configuration and broader error/lifecycle combinations
remain partial. Pure-method/default-body and constructor punctuation conflicts
are retained rather than silently resolved by the library.

Overall is 1786 partial/386 assessed/335 unassessed (265 structural/121 contextual).
All 3172 earlier requirements and 377 assessments remain unchanged. There are
1836 directly linked tests, one control-only test and 42 tests with control
links. Scope is proposed with null denominator/percentage; no clause state means
complete. One existing printer input/index/record is deliberately refreshed after
correcting override argument names and remeasurement; its oracle is unchanged.

The final suite is 1837 (1778 simulation/59 elaboration): M1 745 (699/46),
M2 547 (542/5), M3 545 (537/8). Ordinary evidence is 1587 pass (1531 runtime
at both seeds/56 expected rejections) and 250 known (185 seed-1 runtime,
62 legal builds and three accepted illegal constructions). Other 1800 prior
ordinary records and all 55 prior compiler records remain unchanged. The 1083
guest records and separate eleven HDL/eighteen command-line records are unchanged;
754 guest inputs are unmeasured (695 simulation/59 elaboration), comprising
752 post-original additions and two revised original inputs. The printer was
already outside the guest subset. Initial time/override setup failures and the
premature generic-port tag are corrected; final fingerprints bind every new
or revised record. No GPL/LGPL simulator implementation or commercial result
is used. Library integrity, 110 tool tests, metadata, ledger/index, raw/evidence
and bilingual docs checks pass. The persistent goal stays active: iteration 33
reduces unassessed from 1463 to 335 (1128), with no completion or human approval.

## Sixty-second thin-area expansion: resource collection and config types

Based on [c9d01f3](https://github.com/kurochan001/kirimasim-uvm-tests/commit/c9d01f36f61881dd9c36750c5808cab4961e6b4e); 2026-11-05 JST. Twenty-one M1 resource/config fixtures add fifteen matches: fourteen runtime
cases at seeds 1/73 and one expected pool-to-object assignment rejection. Six
retain known differences: three runtime inputs at seed 1 without seed 73 and
three legal builds without runtime. The missing typed resource-DB maximum helper
is called directly for mixed types, first-maximum ties and its default object
specialization. An untyped pool helper or testbench filter cannot replace it.

Distinct-precedence sorting and resorting after a change match. Equal precedence
retains a difference under the explicit interpretation of most-recently-set as
observed insertion history; that interpretation requires review. It is distinct
from the first-maximum selection rule. Literal regex lookup, exact named sets,
named/unnamed scope collection and scope replacement match without imposing
traversal order. Anchored alternation differs under the ordinary no-DPI condition.
The printed virtual regex/scope calls through a base view also differ; original
overrides test dispatch only and cannot certify builtin collection algorithms.

Config default/inherited static interfaces and four exact aliases have selected
set/get checks, including high bitstream bits, empty strings, shared/replaced
object handles and factory proxy handles. Positive-time component requests use
an explicit get, not an automatic-configuration oracle. Typed virtual-interface
resources retain live original instances. The resource-base print probe assesses
only inherited virtual dispatch. One supporting bitstream citation is corrected,
and final tag/detail/named-membership changes are remeasured; no standard-derived
expectation is replaced. These conditions do not close all resource contracts.

Annex-C auditing adds 30 AI duties for twenty-one new M1 fixtures. Nineteen
formerly unassessed identifiers receive partial decomposition. The type-interface
introduction is individually contextual with its retained static/polymorphic
accessor duties. All twenty previously unassessed identifiers are addressed:
C is 71 partial/13 assessed/0 unassessed, with 98 drafts and 69 primary fixtures
(64 simulation/5 elaboration). Its partial conditions remain open.

Sort order/recency, mixed-type maximum selection, regex/scope collection,
virtual declarations, priority enum meanings, config inheritance/defaults and
four aliases, positive-time component access, virtual-interface values and
resource-base print dispatch have explicit selected observations. The three
missing typed-helper builds and three runtime differences stay spec-only.
Recent-set semantics and lookup_type/overview conflicts remain qualified.

Overall is 1805 partial/387 assessed/315 unassessed (265 structural/122 contextual).
All 3232 earlier requirements, 386 assessments, 1837 test snapshots and ordinary
execution records remain unchanged. There are 1857 directly linked tests, one
control-only test and 43 tests with control links. Scope is proposed with null
denominator/percentage; no state certifies completion of M1–M4.

The final suite is 1858 (1798 simulation/60 elaboration): M1 766 (719/47),
M2 547 (542/5), M3 545 (537/8). Ordinary evidence is 1602 pass (1545 runtime
at both seeds/57 expected rejections) and 256 known (188 seed-1 runtime,
65 legal builds and three accepted illegal constructions). All 1837 prior
ordinary inputs/records and 59 compiler records are unchanged. Guest 1083,
HDL eleven and command-line eighteen records are unchanged; 775 guest inputs
remain unmeasured (715 simulation/60 elaboration), comprising 773 additions
and two revised original inputs. Final sources preserve the standard oracles,
correct an initial supporting citation and remeasure every tag/detail change.
Library integrity, 110 tool tests, metadata, ledger/index, raw/evidence and
paired documentation checks pass. No GPL/LGPL simulator implementation or
commercial result is used. The goal remains active: iteration 34 reduces
unassessed from 1463 to 315 (1148), without human approval or completion.

## Sixty-third thin-area expansion: memory maps and special-register FIFOs

Based on [b95b8a8](https://github.com/kurochan001/kirimasim-uvm-tests/commit/b95b8a891128bdcf2c7639a820d1edd428873b2c); 2026-11-05 JST. Thirty-seven M3 inputs add nineteen two-seed runtime matches and eighteen
seed-1 runtime differences without seed 73. Twenty-five use the listed APIs,
including an independent ordinary-register bus control; twelve additional
control-only inputs explicitly initialize the pinned FIFO with its unlisted
build method. They have separately indexed fingerprints and expected observations.
Seven initialized controls match; five retain differences. No control result
passes the constructor/configure-only premise of a direct requirement.

Memory address defaults select the sole member or shared parent-default map.
Unrelated-map address/offset/address-array warnings match, including minus-one
and unchanged caller-array duties. The rights query returns RW but generates
no required warning. Original delayed backdoor reads see external adjacent-word
changes. Memory/indirect/FIFO builtin factory exceptions retain legal registered
extension controls; indirect omitted/explicit constructors and register-base
write/read routing match.

Twelve constructor/configure-only FIFO inputs stop on a null internal field
before completing set/predict, transfer/update or compare/mirror observations.
After expectations were fixed, diagnosis in the pinned Apache-2.0 UVM identified
its unlisted build initializer. This is an explicit premise/interpretation
boundary, not an invented IEEE prerequisite or proof of independent library bugs.
The separately initialized controls reach the selected algorithms: set/full,
write/read prediction, the four comparison gates and omitted compare default
match. Direct write is rejected with Needs Update despite no external FIFO set;
external observation then duplicates abstract state without a bus write. Update
duplicates the two preloads into four entries/transfers; repeated update also
retains four entries. A checked matching public FIFO/DUT pair pops both queues
but reports an internal zero-mirror mismatch. The public-queue expectation is
qualified and remains open for review.

The final write control returns after its rejected write, avoiding a cascading
empty-original-DUT read. Its standard-derived expectation remains unchanged.
Two isolated declared helper directories preserve the original 1858 input
identities. Source/metadata preflight corrections are fixture work, not UVM
differences. All other earlier ordinary/compiler/guest/backend records remain
unchanged; no guest rerun or completion is claimed.

Memory/indirect/FIFO auditing adds 45 AI duties and one individually read
structural Methods heading. The fifteen previously unassessed identifiers in
18.6–18.8 receive fourteen partial decompositions and that assessment. Chapter 18
is 312 partial/43 assessed/101 unassessed with 651 drafts and 369 primary tests.
These three subclauses have zero unassessed identifiers, with remaining contracts
and the original milestone targets still open.

Thirty-seven new inputs consist of 25 direct/reference probes and twelve
explicitly initialized, pinned-library control-only variants. Their control
links do not replace the listed-API premise. Across the suite, 1882 tests have
direct links, thirteen have only controls and 56 have control links. Separate
normal-register transfer, constructor-only FIFO stops and initialized algorithm
observations preserve their distinct evidence and applicability.

Overall is 1819 partial/388 assessed/300 unassessed (266 structural/122 contextual).
All 3262 earlier requirements, 387 assessments, 1858 indexed inputs/ordinary
records and 60 compiler records remain unchanged. No known difference is changed
to a pass through the build control, and no state approves the proposed scope,
denominator, human review or completion.

The final suite is 1895 (1835 simulation/60 elaboration): M1 766 (719/47),
M2 547 (542/5), M3 582 (574/8). Ordinary is 1621 pass (1564 runtime at both
seeds/57 expected compiler rejections) and 274 known (206 seed-1 runtime,
65 legal builds and three accepted illegal constructions). All prior 1858
ordinary inputs/records and 60 compiler records remain unchanged, as do 1083
guest, eleven HDL and eighteen command-line records. Guest-unmeasured is 812
(752 simulation/60 elaboration): 810 additions and two revised original inputs.
The twelve new initialized cases have only control links; thirteen total inputs
are control-only, with 56 control-linked tests. No input is left unlinked.
Library integrity, 110 tool tests, metadata/ledger/index, raw/evidence and paired
documentation checks pass. The active goal reaches iteration 35: 1463 initial
unassessed identifiers fall to 300, a decrease of 1163. No completion, human
review or denominator approval is claimed.

## Sixty-fourth thin-area expansion: core declarations, phase limits and seeding

Based on [89b06ab](https://github.com/kurochan001/kirimasim-uvm-tests/commit/89b06ab55ee9970712d61e628265960a2e6650c7); 2026-11-05 JST. Thirty-five M1 inputs add 27 expected compiler rejections and five two-seed
runtime matches. Three retain differences: two seed-1 runtime inputs and one
legal simulation build without runtime. The 26 omission probes each implement
all other printed pure methods plus the pinned release's extra phase-hopper
hook. Each final compiler diagnostic identifies exactly the selected missing
method. Direct construction of the virtual core-service base is also rejected.

The original service implementing all 26 printed methods is rejected because
the pinned library additionally requires get_phase_hopper. A separately indexed,
control-only variant supplies that hook; all 26 exact-signature methods then
dispatch once through the base view with original arguments and return handles.
That control does not pass the listed-only constructor premise, install a new
global service or certify any builtin facility algorithm. Expectations were
derived before Apache-source diagnosis; no extra IEEE requirement is invented.

Default core-service construction, legal extension and base ancestry match.
Selected core/root/report-object handles agree and retain a real concrete
child's live state. Core seeding starts enabled and shares changes with two
object classes. Core disable preserves two renamed object RNGs and the calling
process state; three later random payloads match independently seeded references.
No random number or serialized state format is prescribed.

Core ready-to-end maximum changes to seven/nine do not reach the phase default
or new node: they retain twenty. In real main phasing, a core-selected maximum
of three still gives twenty ready callbacks. Explicit per-node state remains
separate. The final delayed-drop count is diagnostic only. The root probe's
initial direct abstract-component construction is corrected to a concrete
extension, and all edited/tagged inputs are remeasured. Prior inputs and
ordinary/compiler/guest/backend records remain unchanged.

Core-service auditing adds 74 bilingual AI duties and two individually read
structural headings. Fourteen previously unassessed identifiers become twelve
partial decompositions and those two assessments. Annex F is 72 partial,
16 assessed and 49 unassessed, with 163 drafts and 89 primary tests (60 simulation,
29 elaboration). Global state is 1831 partial/390 assessed/286 unassessed
(268 structural/122 contextual). All original milestone targets remain open.

All 3381 duties have direct tests; 1916 tests have direct links, fourteen others
have only controls and 57 have control links. The new extra-hook control does
not certify the listed-only complete service or builtin algorithms. Each of the
26 negative inputs implements that hook solely to isolate its selected pure
declaration. No test or duty is left unlinked. All 3307 previous duties,
388 assessments and 1895 indexed inputs/ordinary records remain unchanged;
the previous 60 compiler records remain unchanged within the new 87-case set.
No scope/denominator approval, human review or completion is claimed.

The final suite is 1930 (1843 simulation/87 elaboration): M1 801 (727/74),
M2 547 (542/5), M3 582 (574/8). Ordinary evidence is 1653 pass (1569 runtime
at seeds 1/73 and 84 expected compiler rejections), 277 known (208 seed-1
runtime, 66 legal builds, three illegal acceptances). All 1895 prior ordinary
inputs/records and 60 compiler records are preserved, as are guest 1083,
HDL eleven and command-line eighteen records. Guest-unmeasured is 847
(760 simulation/87 elaboration): 845 additions and two revised original inputs.
One new input is control-only; the suite has fourteen control-only tests and
57 control-linked tests. Library integrity, 110 tool tests, metadata/ledger/index,
raw/evidence and paired-doc checks pass. Goal iteration 36 reduces unassessed
from the initial 1463 to 286, a decrease of 1177. Completion remains unproven.

## Sixty-fifth thin-area expansion: typed fields and operation flags

Based on [80a8bdf](https://github.com/kurochan001/kirimasim-uvm-tests/commit/80a8bdf631334668107f42328acd6af395d69fe7); 2026-11-05 JST. Forty-two M1 inputs add 37 two-seed runtime matches and one expected
compiler rejection. Four retain differences: three legal simulation builds and
one seed-1 runtime input without seed 73. Four separately indexed controls match
but have only control links; they do not replace the original premises.

Thirty-three typed field probes cover scalar, static/dynamic array, queue and
string/integral-key associative properties. Selected copy and positive/negative
comparison observations preserve 72-bit data, signed/unsigned/high/wide keys,
collection sizes, removal of stale entries and unregistered peer isolation.
Six object-valued shapes explicitly select DEEP and retain distinct copied
handles and source state after target mutation. No user copy/compare hook
substitutes for field automation; no traversal order is imposed.

Enum collection probes use the collection typedef literally described by the
printed T prose. Their static/dynamic/queue builds fail; three separate controls
pass the element enum type while keeping collection storage unchanged. This
is an explicit interpretation boundary, not a proven count of library defects
or a resolution of the wording. The original expectations remain unchanged.

NOCOPY/NOCOMPARE precedence and omitted/DEFAULT/ALL_ON copy/compare observations
match. PACK alone fails the paired-unpack expectation; explicitly adding UNPACK
in a separate control matches. Compatible roundtrip and target-sentinel results
do not prove every independent one-way packing duty or a stream layout.
Manual field-utils create/type-name/clone observations match without automatic
factory registration. The const-ARG prohibition rejects with its declared
diagnostic and executes no runtime seed. Final tagged inputs are remeasured;
all earlier source/evidence records remain unchanged.

Field-macro auditing adds 125 bilingual AI duties without new identifier
classifications. Forty-five previously unassessed identifiers receive partial
decompositions: 41 in B and four in F. Annex B is 81 partial/4 assessed/59
unassessed with 164 drafts and 96 primary tests (95 simulation/one elaboration).
Annex F is 76/16/45 with 174 drafts. Global state is 1876 partial/390 assessed/
241 unassessed (268 structural/122 contextual). All original targets remain open.

All 3506 duties have direct tests; 1954 tests have direct links, eighteen have
only controls and 61 have control links. The new enum-type and explicit-UNPACK
controls do not pass the original premises. Copy and comparison duties sharing
one observation are not independent test counts. All 3381 prior duties,
390 assessments, 1930 indexed inputs/ordinary records and 87 compiler records
remain unchanged; the compiler set now has 88 inputs. No scope/denominator
approval, human review or completion is claimed.

The final suite is 1972 (1884 simulation/88 elaboration): M1 843 (768/75),
M2 547 (542/5), M3 582 (574/8). Ordinary evidence is 1691 pass (1606 runtime
at seeds 1/73 and 85 expected compiler rejections), 281 known (209 seed-1
runtime, 69 legal builds, three illegal acceptances). All 1930 prior ordinary
inputs/records and 87 compiler records are preserved, as are guest 1083,
HDL eleven and command-line eighteen records. Guest-unmeasured is 889
(801 simulation/88 elaboration): 887 additions and two revised original inputs.
Four new inputs are control-only; the suite has eighteen control-only tests
and 61 control-linked tests. Library integrity, 110 tool tests, metadata/ledger/
index, raw/evidence and paired-doc checks pass. Goal iteration 37 reduces
unassessed from the initial 1463 to 241, a decrease of 1222. Completion remains
unproven; no human review or denominator approval is invented.

## Sixty-sixth thin-area expansion: field access and callbacks

Based on [f827d1e](https://github.com/kurochan001/kirimasim-uvm-tests/commit/f827d1e9922e5b1cb4d58318a257370b617c8057); 2026-11-05 JST. 36 M3 inputs add 31 runtime matches at seeds 1/73 and 5 retained seed-1
differences without seed 73. They cover field/callback construction, constrained
public value, configured randomization modes, pending state, actual read/write
hooks, callback enable/delete, selected backdoor slices and mirror check gates.
The 2 explicit second-map controls and standalone read-only poke also have
direct duties; no new input is control-only.

Containing-register write/read traces expect RCFDBcrdf but observe FDRCBcrdf:
field pre hooks precede register pre hooks. Separate post observations match
crdf, while the complete inputs retain the order differences. Field pre-read
and pre-write map changes still use provider A; explicit initial map B controls
match. Independent original route buffers distinguish providers without
claiming physical map-alias coherence or RTL protocol evidence.

Original backdoor storage uses physical neighbor nibbles B/D distinct from
model A/3. Poke deposits B39D from B75D, peek preserves storage, and selected
failure/extension checks match. A read-only write preserves the selected 75
slice but produces A753. The whole-word expectation retains a qualified
best-effort interpretation; it is not an unconditional neighbor guarantee or
an independent defect count. The following poke explicitly resets physical
storage to B75D first and matches; a standalone read-only poke also matches.

The intended reset and slice telemetry initially missed insertion into the
history fixture. The corrected final source is remeasured. A superseded
initial seed-73 log used matching physical/model neighbors and remains
archived under its old input fingerprint; it is excluded from final evidence.
Final expected order and map outcomes remain standard-derived and unchanged.

Field-access auditing adds 69 bilingual AI duties and 5 individually read
assessments: 4 structural headings and 1 contextual type-forwarding clause.
Of 22 previously unassessed identifiers, 17 receive partial decompositions
and 5 explicit classifications. Chapter 18 is 329 partial/48 assessed/79
unassessed with 717 drafts and 405 primary tests. Field 18.5 has zero unassessed
identifiers but retains partial contracts. Global state is 1893 partial/395
assessed/219 unassessed (272 structural/123 contextual). Original targets remain open.

All 3575 duties have direct tests; 1990 tests have direct links, 18 have only
controls and 64 have control links. The 3 new controls also have their own
direct duties and never pass another input's original premise. All 3506 prior
duties, 390 assessments, 1972 indexed inputs/ordinary records and 88 compiler
records remain unchanged. Scope/denominator approval, human review and complete
coverage are not established.

Totals are 2008 (1920 simulation/88 elaboration): M1 843 (768/75), M2 547
(542/5), M3 618 (610/8). Ordinary pass is 1722 (1637 runtime/85 rejections);
known is 286 (214 runtime/69 builds/3 illegal acceptances). All 1972 prior
ordinary records, 3506 duties, 390 assessments and 88 compiler records remain
unchanged. Library integrity, 110 tool tests, metadata/ledger/index, current
evidence and paired docs pass. Guest/HDL/command-line records are unchanged;
925 guest inputs remain unmeasured. Human approval and completion remain unproven.

The 925 guest-unmeasured inputs are 923 additions and 2 revised originals
(837 simulation/88 elaboration). The 88 compiler records, 11 HDL records and
18 command-line records are preserved. No new input is control-only; 3 new
direct controls raise control-linked tests to 64, with control-only still 18.
Goal iteration 38 reduces the initial 1463 unassessed identifiers to 219,
a decrease of 1244. The goal remains active; completion is unproven.

## Sixty-seventh thin-area expansion: protection and prediction callbacks

Based on [81da564](https://github.com/kurochan001/kirimasim-uvm-tests/commit/81da564f14ea16b4fac16870a817abcd236e27d0); 2026-11-05 JST. 48 M3 inputs match at runtime seeds 1/73. Predefined read-only/write-only
callback probes cover concrete base views, direct rejecting hooks, registration
on a register and both byte fields, removal with unrelated handles retained,
peer isolation, independent guard families and removal/re-add histories.
Register and lower/upper field rejection each use frontdoor/backdoor conditions.
The expected ERROR, UVM_NOT_OK, zero provider transfers and unchanged original
storage are checked without prescribing exact message IDs, text or report counts.
Permitted-direction and post-removal accesses also reach their original providers.

Read/write post-predict probes forward the exact field, previous/latest data,
kind, door and map; replacement updates selected desired/mirrored state while
the peer and original storage remain unchanged. Explicit and omitted direct
prediction use the supplied value without read/write callback delivery.
Disabling or deleting the selected callback stops its later prediction effect.
These are original frontdoor/backdoor providers, not physical HDL or a claim
that callback guards replace field access policies.

14 initial fixtures incorrectly passed a packed concatenation as the display
format. Literal format arguments correct that observation defect, preserving
all expected files. Corrected probes and all final tagged inputs are remeasured.
All 2008 prior input/evidence records and the 286 known differences remain unchanged.

Protection-callback auditing adds 70 bilingual AI duties and 2 individually
read structural Methods headings. Of 12 previously unassessed identifiers,
10 receive partial decompositions and 2 explicit classifications. Chapter 18
is 339 partial/50 assessed/67 unassessed with 785 drafts and 453 primary tests.
Callback 18.11 has zero unassessed identifiers but retains partial contracts.
Global state is 1903 partial/397 assessed/207 unassessed (274 structural/123
contextual). All original milestone targets remain open.

All 3645 duties have direct tests; 2038 tests have direct links, 18 have only
controls and 64 have control links. Every new input has a direct duty, with
no new control-only input. All 3575 prior duties, 395 assessments, 2008 indexed
inputs/ordinary records and 88 compiler records remain unchanged. No human
review, approved scope/denominator or completed coverage is asserted.

Totals are 2056 (1968 simulation/88 elaboration): M1 843 (768/75), M2 547
(542/5), M3 666 (658/8). Ordinary pass is 1770 (1685 runtime/85 rejections);
known remains 286 (214 runtime/69 builds/3 illegal acceptances). All 2008 prior
ordinary records, 3575 duties, 395 assessments and 88 compiler records remain
unchanged. Library integrity, 110 tool tests, metadata/ledger/index, current
evidence and paired docs pass. Guest/HDL/command-line records are unchanged;
973 guest inputs remain unmeasured. Human approval and completion remain unproven.

The 973 guest-unmeasured inputs are 971 additions and 2 revised originals
(885 simulation/88 elaboration). All 88 compiler, 11 HDL and 18 command-line
records remain unchanged. No new input is control-only and no new known
simulator/library difference is claimed. Goal iteration 39 reduces the initial
1463 unassessed identifiers to 207, a decrease of 1256. The goal remains active.

The previous unsharded [Check run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/41976785278)
exceeded the configured 150-minute job limit. The current workflow partitions
the same 1770 tagged checks into 8 disjoint shards (222/222/221/221/221/221/221/221),
with at most 4 concurrent shard jobs. The exact union and absence of duplicates are
verified locally. The 17 command-line checks run once, on shard 0 before
ordinary checks. Seeds 1/73, the 85 compiler rejections, pinned dependencies
and runner fingerprints are unchanged. The existing verilator gate requires
all shards to succeed. Sharding is orchestration; local
validation does not establish a successful hosted workflow result.

A subsequent documentation review adds the bilingual [reading guide](reading-guide.md)
and short explanation/link sentences at 34 reading points across the existing
guides. The README summarizes current scope, while readers can follow the
first run, result labels, evidence identity and requirement-count distinctions
where those questions arise. The prior historical records are preserved.

## Sixty-eighth thin-area expansion: recording and scalar I/O macros

Based on [e8a6d8e](https://github.com/kurochan001/kirimasim-uvm-tests/commit/e8a6d8e1b5a955baed158d3e2bbaaab861a713ef), this increment adds 44 M1 simulations and 41 original bilingual
AI duties. Scalar directions use independent public packer APIs and a seven-bit
trailer; selected widths, values and hook observations do not fix serialized
layout. Live transaction handles support original recorder observers. Six
three-argument typed-attribute inputs retain build differences; six explicit
fourth-argument controls match and remain control-only. EnumN and direct small
record_field controls also have distinct direct duties. The printed one-argument
enum signature and default-attribute handle interpretation remain qualified.

33 new inputs match seeds 1/73; four differ at seed 1 and seven cannot build.
The original expected files are preserved. Metadata support citations and an
omitted-radix observation were corrected from IEEE, then current and final
inputs were remeasured. The pinned Apache-2.0 recorder-macro header was used
only for diagnosis after independent expectations were written.

The suite becomes 2100 (2012 simulation/88 elaboration): M1 887 (812/75),
M2 547 (542/5), M3 666 (658/8). Ordinary pass is 1803 (1718 runtime/85 compiler
rejections), with 297 known (218 runtime/76 builds/3 illegal acceptances).
All 2056 prior ordinary inputs/records, 3645 duties, 397 assessments and 88
compiler records remain unchanged. Guest/backend records are unchanged;
1017 guest inputs are unmeasured. Twenty-one identifiers receive partial
decompositions without new classifications: global 1924/397/186; annex B
102/4/38. Scope, denominator, human review and original targets remain open.

Reader guidance in all eleven language pairs is preserved and expanded with
short contextual explanations and links. Library/tool/metadata/ledger checks,
current evidence, source preservation and exact eight-shard selection are
validated locally; this does not establish a successful hosted Check result.

## Sixty-ninth thin-area expansion: traversal declarations and defaults

Based on [19c4d55](https://github.com/kurochan001/kirimasim-uvm-tests/commit/19c4d5513ad8137d0dc1f122c0bb0568adfaf743), this increment adds 33 M1 inputs (29 simulation/4 elaboration)
and 33 independent bilingual AI duties. Exact declared type/default bindings,
base/object identity, actual base constructor argument forms, inherited empty
hooks and reference-queue dispatch are observed. Builtin adapters supply the
selected tree traversal; original interface bodies do not certify a base algorithm.

26 inputs match both runtime seeds; two virtual constructions are rejected.
Three STRUCTURE-only dependent-default inputs cannot build while explicit-type
controls match. The inspected pinned declarations match the standard's dependency;
no cause is assigned. Two pure-method omission inputs are accepted without
runtime. Original expectations and diagnostics remain; final tags and order
citations are remeasured without changing bodies or helpers.

Four grouping headings and three overviews are individually assessed; fourteen
identifiers receive partial decompositions. Global state is 1938/404/165
(278 structural/126 contextual); annex F is 90/23/24 with 207 duties and 122
primary tests. F.5 has zero unassessed identifiers but remains partial.
The suite is 2133 (2041 simulation/92 elaboration): M1 920 (841/79), M2 547
(542/5), M3 666 (658/8). Ordinary pass is 1831 (1744 runtime/87 rejections),
known 302 (218 runtime/79 builds/5 illegal acceptances). All 2100 prior ordinary
records, 3686 duties, 397 assessments and 88 prior compiler records are preserved.
Guest/backend records are unchanged; 1050 guest inputs are unmeasured.

The collection macros remain open: their short packing contracts do not license
inventing a raw stream layout. No standard text/algorithm, commercial result or
simulator implementation source supplies an oracle. Paired docs and reader
guidance are preserved; local evidence, library/tool/metadata/ledger checks and
the exact eight-shard selection are verified. Hosted CI success, human review,
scope/denominator approval and goal completion remain unproven.

## Seventieth thin-area expansion: virtual-register and field queries

Based on [13e6cce](https://github.com/kurochan001/kirimasim-uvm-tests/commit/13e6cce15f930f443629dcb8e7e023c417f62952); measurements dated 2026-11-05 and 2026-11-06 JST. The 43 new M3 inputs are model-only simulations. Thirty-nine match both
seeds 1/73. Two differ at runtime seed 1 without seed 73, and two qualified
overview-base inputs cannot build and have no runtime result.

The overview names uvm_reg/uvm_reg_field as virtual abstraction bases, while
the actual class declarations name uvm_object. Literal static-base inputs
retain this conflict; object-base controls match separately. The build results
do not resolve the wording or establish unconditional implementation defects.

The eight-bit constructor profile reports one byte instead of the retained
two-byte whole-memory-location expectation; the sixty-four-bit profile matches.
Name and width duties have separate expected rows. This observes the public
constructor/getter chain without assigning the difference to the constructor.
An unrelated rights map returns RW but produces no required ERROR. The fallback
and diagnostic are split duties; a matching row does not pass the whole input.

Region queries observe unimplemented/released null and identity with the sole
reserved descriptor. Explicit relocation, element count, complete-memory-location
count, spacing, word offsets, map membership and policies are checked separately.
Byte-addressed and two-byte-word maps produce external addresses in their own
units. Shared queries use explicit maps where required; default-map selection
is a separate condition. Invalid address queries require WARNING without fixing
the returned value. Map enumeration asserts membership without queue-order or
nonempty-queue append/clear assumptions.

Field configuration splits parent, width and LSB observations, including a
memory-location crossing. Getter and RO/WO/RW policy inputs remain distinct.
No actual HDL or memory storage transfer is performed or certified. Four controls
also have direct duties, without substituting for an original qualified premise.

The virtual-query audit adds 45 bilingual AI duties, partially decomposing
21 formerly unassessed identifiers. One individually read Introspection heading
is structural. Global state is 1959 partial/405 assessed/143 unassessed
(279 structural/126 contextual). Chapter 18 is 360 partial/51 assessed/45
unassessed, with 830 duties and 496 primary simulation tests. These partial
query contracts do not complete the register-layer milestone or its conditions.

All 3764 duties have direct tests; 2152 tests have direct links, 24 have only
controls and 83 have control links. Every new input has a direct duty; four also
provide controls. All 3719 prior duties, 404 assessments, 2133 indexed inputs/
ordinary records and 92 compiler records remain unchanged. No human review,
approved scope/denominator or completed coverage is asserted.

Totals are 2176 (2084 simulation/92 elaboration): M1 920 (841/79), M2 547
(542/5), M3 709 (701/8). Ordinary pass is 1870 (1783 runtime/87 rejections);
known is 306 (220 runtime/81 builds/5 illegal acceptances). All 2133 prior
ordinary records, 3719 duties, 404 assessments and 92 compiler records remain
unchanged. Guest/HDL/command-line records are unchanged; 1093 guest inputs
remain unmeasured. Human approval and completion remain unproven.

Initial expectations and original sources were frozen before measurement.
Only matching inputs receive the fixed-release tag and are remeasured at both
seeds; unchanged known inputs retain their exact compatible initial records.
Input/runner/library/configuration identities are checked before assembly.
The compile-evidence set and all prior ordinary/guest/backend records remain
unchanged. Local files use `out/thin-seventieth-`; no guest rerun is claimed.
Tool, metadata, ledger/index, source/evidence, paired documentation and exact
CI selection checks accompany the increment. The goal remains active.

## Seventy-first thin-area expansion: global lookups and mapping accuracy

Based on [ba5e87e](https://github.com/kurochan001/kirimasim-uvm-tests/commit/ba5e87e2a22b9280f991ee69042e02e9ef231afc); assembled 2026-11-06 JST. The increment measures 32 new simulations (28 dedicated global-pool and four
virtual-field constructor cases) plus one corrected existing input. Thirty new
cases and the corrected case match both seeds. Two printed pool-return inputs
cannot build and have no runtime result.

The dedicated get_global signatures name a pool return type, while their prose
and the generic get_global describe an item. Pool-typed receivers retain the
printed signature; item-typed operational inputs retain the prose interpretation.
The latter match, without passing the former or resolving the wording conflict.
The original PDF pages 104–105 confirm both printed pool types.
The printed-type markers witness static admission only, not a returned value.

Global keys are explicitly populated before static lookup. Tests observe exact
handle selection, repeated/distinct keys, local/global isolation, shared live
state, explicit replacement, deletion/recreation, aliases, item renaming and
literal empty/wildcard-looking keys. Actual event waiting and two barrier
arrivals use the returned handle, a stored reference and positive-time gates.
Waiter counts precede release; completion times follow it without imposing a
same-time process order. Absent-key static semantics and general concurrency
remain open; explicit instance-get recreation does not decide them.

Factory-created field subtypes capture the actual omitted/explicit super.new
name immediately after the base call. Separate builtin-factory inputs observe
fresh distinct instances under same/different explicit names. The corrected
legacy configuration fixture changes only description/primary citation to
18.10.2.2; its body and expected output remain unchanged and are remeasured.
Its stable duty now covers the parent column. Existing width/LSB duties add
the original five-bit-at-seven profile and share its combined expected row;
one row is not three independent tests. No field transfer or HDL behavior is
inferred from these constructor/configuration observations.

Thirty-two bilingual AI duties partially decompose the two formerly
unassessed dedicated get_global identifiers and extend selected constructor
conditions. Three prior duties are reassessed: the configuration duty moves
from constructor to configure and is narrowed to parent, while width/LSB
receive separate links to the same legacy observation. No new classification
is added. Global state is 1961 partial/405 assessed/141 unassessed, with
279 structural/126 contextual assessments.

Chapter 10 is 87 partial/29 assessed/0 unassessed, with 160 duties and 114
primary simulation tests. Zero unassessed identifiers does not complete its
contracts, return-type conflict or original M1 target. Chapter 18 remains
360/51/45, with 834 duties and 500 primary simulation tests.

All 3796 duties have direct tests; 2184 tests have direct links, 24 have only
controls and 85 have control links. Each new input has a direct duty; two also
provide controls. Of the 3764 prior duties, 3761 remain unchanged and three
are explicitly revised. All 2175 other ordinary inputs/records, all 405
assessments and all 92 compiler records remain unchanged. Scope, denominator,
human review and the original milestone targets remain unapproved/incomplete.

Totals are 2208 (2116 simulation/92 elaboration): M1 948 (869/79), M2 547
(542/5), M3 713 (705/8). Ordinary pass is 1900 (1813 runtime/87 rejections),
with 308 known (220 runtime/83 builds/5 illegal acceptances). Thirty-two inputs
are added and one existing input is remeasured; all 2175 others are unchanged.
Guest filtering excludes one newly stale record, not a new execution. HDL and
command-line evidence and all 92 compiler records remain byte-identical.

The 32 new inputs and one revised input are initially measured. Thirty newly
tagged matches are remeasured; the revised case already has its current tagged
source and retains its matching two-seed record. The two unchanged qualified
build inputs retain their exact initial evidence. All helper/expected/body
bytes stay frozen through measurement. Recursive input/runner/library/config
and batch identities are checked before assembly. Local artifacts use
`out/thin-seventy-first-`; no guest rerun or approval is claimed.

## Seventy-second thin-area expansion: recorder-link lifetime

Based on [6608860](https://github.com/kurochan001/kirimasim-uvm-tests/commit/660886076f74d42dc7c7bfa2fad969c51af7d472).

Fourteen new recorder-link fixtures measure actual recorders rather than stream
endpoints. Eight open/closed lifetime inputs match seeds 1 and 73. Six freed-endpoint
inputs retain a missing required-error difference at seed 1 without seed 73;
WARNING output does not satisfy the ERROR/FATAL observation. No new build failure
or illegal compiler acceptance is added.

The original helper supplies database, stream and recorder callbacks without an
external recording database. Related, parent/child and cause/effect links cover
same/cross-stream endpoints, either or both recorders closed, stream-induced
close and a separately freed peer. Negative windows use direct free after open
or close, both endpoints freed, open-recorder flush, or owning-stream free.
Public open/closed/handle observations establish the selected state before the
actual establish_link call. The original catcher finishes on ERROR/FATAL inside
that call, without assuming recovery, diagnostic text/count or post-error
backend state. The six fixtures are observations, not six proven independent bugs.

Fourteen bilingual AI duties partially decompose 16.4.4; no classification is
added. All 3796 earlier duties, all 405 assessments and the proposed scope remain
unchanged. Global state is 1962 partial/405 assessed/140 unassessed, including
279 structural/126 contextual assessments. Chapter 16 is 175/31/2, with 277
duties and 166 primary tests (157 simulation/9 elaboration). The chapter
introduction and table-format overview remain unassessed, and all partial
contracts and original milestone targets remain open.

All 3810 duties have direct tests; 2198 tests have direct links, 24 have only
controls and 90 have control links. Five new positive inputs also provide controls
for the six freed-endpoint duties; their matches cannot replace the original
premises. All 2208 prior ordinary inputs/records and all 92 compiler records
remain unchanged. Scope, denominator and human review remain unapproved/incomplete.

The first include-path setup error is archived separately; corrected inputs keep
the original standard-derived expected observations. Eight reproduced sources are
tagged and remeasured after the tag changes their input identity. Six spec-only
sources retain seed-1 differences without seed 73. Tool tests (110), metadata,
ledger/index, library, paired docs and CI selector checks pass. Ordinary totals
are 1908 pass/314 known across 2222 fixtures; guests retain 1082 compatible inputs
and 1140 unmeasured. This is the goal's forty-fourth iteration, reducing unassessed
by one to 140, without completing any original milestone.

## Seventy-third thin-area expansion: canonical bus operations

Based on [92a85d8](https://github.com/kurochan001/kirimasim-uvm-tests/commit/92a85d88963935846643688e76edc20cc5f7da6f).

Twenty-four new canonical bus-operation fixtures independently measure reads
and writes of a full register or first memory location. Profiles use 64 bits on
a 64-bit bus, 64 bits on a 32-bit bus, or 48 bits on a 32-bit bus, under both
endian settings. Twelve little-endian inputs match seeds 1 and 73; twelve
big-endian inputs retain value differences at seed 1 without seed 73. No new
build difference or compiler-rejection case is added.

An original numeric-word adapter records the canonical descriptor on entry to
reg2bus, before encoding a testbench item. Independent read storage is preseeded;
bus2reg counts in-place return conversions, not separate driver response packets.
Completed observer copies are sorted by address, without constraining temporal
bus order. Only declared data bits are checked. Single-word big-endian values
reverse bytes in the selected observations; split big-endian profiles have zero
selected write portions or returned values. Correct counts/widths do not pass a
complete input with differing data. These are twelve fixture differences, not
twelve proven independent bugs or a confirmed simulator/library attribution.

Five new bilingual AI duties partially decompose 19.1.2. One existing duty,
UVM-MEMORY-PARTIAL-BEAT-WIDTH, keeps its ID, statement, old links and qualifications
while adding the new register/memory conditions and width observations. Its
sub-byte 20-bit interpretation remains open. Of 3810 earlier duties, 3809 remain
unchanged and one is reassessed. No classification is added. Global state is
1963 partial/405 assessed/139 unassessed (279 structural/126 contextual).
Chapter 19 is 82/24/5, with 188 duties and 132 primary fixtures (127 simulation,
5 elaboration). Its pending-transaction, parent-sequence and HDL force/release
contracts, all partial obligations and original targets remain open.

All 3815 duties have direct links to 2222 tests; 24 other tests have only controls,
and 98 have control links. Eight single-cycle inputs also control the split-count
premise: four match both seeds and four remain known; each has its own direct
duty. No control replaces the split inputs. All 2222 prior ordinary inputs/records,
92 compiler records, compatible guests and both backend snapshots remain
unchanged. Builtin TLM payload byte conversion, external RTL, four-state data,
byte enables, arbitrary memory strides and protocol/timing remain separate.
Scope, denominator and human review remain unapproved/incomplete.

Twenty-four independent IEEE-derived inputs are frozen before execution.
The twelve matched sources are retagged and remeasured. Supporting citations
are then corrected for all 24 inputs; unchanged bodies/helpers/oracles are
verified and every final source is freshly remeasured. Earlier records retain
original identities in the archive, and only post-correction records count as
current evidence. Twelve known cases have seed 1 without seed 73. Ordinary totals
are 1920 pass/326 known across 2246 fixtures. Guests retain 1082 compatible
records, with 1164 inputs unmeasured; no guest or backend rerun is claimed.
Tool tests (110), metadata, ledger/index, library, paired docs and CI selector
checks pass. The goal's forty-fifth iteration reduces unassessed by one to
139; all original milestone targets remain open.

## Seventy-fourth thin-area expansion: policy substitution and typed streams

Ten new policy-plugin fixtures match seeds 1 and 73 on final current inputs.
One unchanged original object class alternates printer/comparer and copier/recorder
operations. Explicit subtypes alternate A/B/A; each record uses a freshly opened
recorder, without assuming that a reused recorder forgets its processing history.
Custom printer text, comparison masks, selected-policy identity, idle peer
observers, exact copier arguments and current field values are observed.

Four pack and four unpack inputs separately exercise bit, byte, int and longint
object entry points. Original observer ticks check matching state retrieval after
field packing and matching state assignment before field unpacking. Pack return
counts match the selected policy's get_packed_size before unpack consumes state.
Streams stay opaque and pair with the same compatible policy instance/type;
roundtrips guard current data, not independent encoding or decoder correctness.

Five new bilingual AI duties separate explicit pack/unpack policy selection,
typed state handoff and pack return count. Four existing duties retain their IDs,
statements and old links while adding qualified conditions and new observations;
3811 earlier duties are unchanged. Individually read introduction 16 is contextual,
linked to operational, base-type and configuration duties. It adds no duplicate
parent duty or title-only exclusion. Global state is 1963 partial/406 assessed/138
unassessed (279 structural/127 contextual). Chapter 16 is 175/32/1, with 277 duties
and 176 primary fixtures (167 simulation/9 elaboration); 16.2.10 remains unassessed.
All partial conditions and original M1–M4 targets remain open.

All 3820 duties have direct links to 2232 tests; 24 others remain control-only,
and the 98 control-linked tests retain their roles. All 2246 prior ordinary
inputs/records, 92 compiler records, compatible guests and both backend snapshots
remain unchanged. No existing known difference is passed by these new matches.
Scope, denominator and human review remain unapproved/incomplete.

Initial ten inputs and the ten later order-observer spec-only inputs each match
both seeds under their own input identities. Tags follow the latter reproduction,
and all ten final inputs are freshly measured. Prior logs retain original hashes
and are not relabeled as current evidence. Ordinary totals are 1930 pass/326 known.
Guests retain 1082 compatible records with 1174 unmeasured inputs; no new run/filter
occurs. Goal iteration 46 reduces unassessed by one to 138; all original milestone
targets remain open.

## Seventy-fifth thin-area expansion: printer attributes and emission controls

Ten new printer visibility inputs retain six matches at seeds 1/73 and four
default-peer differences at seed 1 without seed 73. Actual table/tree/line
emitters each exercise eight name/type/size masks, before object sprint or after
collection under the opposite mask. Distinct caller-supplied textual attributes
isolate visibility from numeric size conversion, row grammar, headings, column
order/widths, borders and punctuation. Current values, stale-value absence and
an independent peer are observed.

All selected main visibility/value checks match. Fresh tree/line peers return
type-name and size controls as zero rather than the required one. The two table
default-peer inputs and four separately named, explicitly enabled tree/line peer
controls match both seeds. Controls do not pass the omitted-default inputs; four
fixture differences do not establish four independent defects or assign a cause.

Two new AI duties decompose actual type-name/size emission. The name-emission
and three configuration-getter duties keep stable IDs, statements and old links,
with new conditions and separately identified controls; 3816 other duties remain
unchanged. All 406 classifications and the proposed scope remain unchanged.
16.2.10 stays unassessed: the tabular-format overview does not specify the exact
row/column grammar, and these visibility checks do not close that interpretation.
Global state remains 1963 partial/406 assessed/138 unassessed. Chapter 16 remains
175/32/1, with 279 duties and 186 primary fixtures (177 simulation/9 elaboration).
All partial conditions and original M1–M4 targets remain open.

All 3822 duties have direct links to 2242 tests; 24 others are control-only and
102 have control links. All 2256 prior ordinary inputs/records, 92 compiler
records, compatible guests and both backend snapshots remain unchanged.
Scope, denominator and human review remain unapproved/incomplete.

Initial six records retain their pre-getter-diagnostic input identities. Added
getter expectations also come from the standard's one, not the observed zero.
Four independent explicit-peer controls are added; current-input reproduction
precedes six oracle tags and measurement of all ten final inputs. Ordinary totals
are 1936 pass/330 known. Guests retain 1082 compatible records with 1184 unmeasured
inputs. Goal iteration 47 strengthens partial conditions without reducing 138
unassessed identifiers; all original M1–M4 targets remain open.

## Seventy-sixth thin-area expansion: adapter parent-sequence contexts

Eight new adapter parent-context fixtures match seeds 1 and 73 on final inputs.
Independent register/memory reads and writes use an original one-byte protocol
and a driver requiring a selected sequence base. Prototypes alternate A/B/A with
current tags 17/34/51. Paired inputs concurrently exercise two separate adapter,
map, sequencer and driver routes; the peer retains base B/tag 119. Real pull-driver
handshakes expose the required parent base, current tag, successful status and
selected data. Reads use independently seeded storage; rows are emitted after
joining both operations without imposing a completion order.

An original public clone override invokes a fixture-defined do_clone bridge.
The clause does not supply a do_clone prototype; no standard signature, clone
count/identity, generated name, arbitrary base-state copy or external RTL is
inferred. Explicit caller-parent combinations remain open under the separate
register/memory child rules; these inputs omit the caller parent rather than
assuming the adapter rule overrides it. Predictor check_phase remains separate review work; no diagnostic severity is
assumed from its printed void check.

One new bilingual AI duty partially decomposes 19.2.1.2.4. All 3822 earlier
duties, 406 classifications and the proposed scope remain unchanged. Global
state is 1964 partial/406 assessed/137 unassessed. Chapter 19 is 83/24/4 with
189 duties and 140 primary fixtures (135 simulation/5 elaboration). Its remaining
unassessed identifiers are predictor check_phase and three HDL force/release
entries. All partial obligations and original M1–M4 targets remain open.

All 3823 duties link directly to 2250 tests; 24 others remain control-only and
102 have control links. All 2266 prior ordinary inputs/records, 92 compiler
records, compatible guests and both backend snapshots remain unchanged.
Scope, denominator and human review remain unapproved/incomplete.

Independent expectations are frozen first. All eight spec-only inputs match both
seeds before tagging, followed by fresh measurement of the eight final inputs.
Prior records retain original input hashes; ordinary totals are 1944 pass/330
known. Guests retain 1082 compatible records with 1192 unmeasured inputs and no
new execution/filter. Goal iteration 48 reduces unassessed by one to 137; explicit
caller-parent combinations and all original M1–M4 targets remain open.

## Seventy-seventh thin-area expansion: real HDL force and release

Nine new HDL force/release fixtures match seeds 1 and 73 under the separate VPI
condition. Public forceable 8/40-bit reg and wire signals receive forced values,
opposing procedural or driver updates, plain release and immediate release/read.
Reg values persist until a new procedural assignment; driven wires immediately
return their resolved driver value. Independent unforced peers and missing or
uninstrumented paths distinguish valid calls and declared backend failures.
The original backend uses standard VPI force/release flags and the documented
public capability marker, with no path/value mock or simulator source copy.

Changing the declared backend changes eleven older input fingerprints even
though their sources and expectations are unchanged. All eleven mappings are
reviewed and all twenty ordinary/HDL inputs are freshly measured. Separate HDL
totals are nineteen both-seed matches and the retained E.7 warning/no-transfer
difference at seed 1, without a seed 73 result. All twenty ordinary inputs fail
to link DPI and keep their spec-only build-known status; no backend match
becomes an ordinary-runner pass.

Seven new bilingual AI duties partially decompose 19.6.2.3/.5/.6. Two zero-time
force_time duty limitations retain historical wording and add current backend/
runner identity refresh; their source/oracle and deposit-only premise are
unchanged. The other 3821 earlier duties, all 406 classifications and proposed
scope are unchanged. Global state is 1967 partial/406 assessed/134 unassessed.
Chapter 19 is 86/24/1 with 196 duties and 149 primary fixtures (144 simulation/
5 elaboration); predictor check_phase remains unassessed. Positive-duration
force_time, broader HDL types and all partial obligations remain open.

All 3830 duties link directly to 2259 tests; 24 others remain control-only and
103 have control links. Unaffected 2263 ordinary records, all 92 compiler
records, 18 command-line records and 1082 compatible guest records are retained.
There is no new guest run/filter. Scope, denominator, human review and the
original M1–M4 targets remain unapproved/incomplete.

Expectations for all nine new inputs are frozen before measurement; after
engineering probes, twenty final ordinary and twenty HDL inputs are measured.
Ordinary is 1944 pass/339 known; separate HDL is 19 pass/1 fail. Historical backend/
runner evidence retains its original identity. Goal iteration 49 reduces
unassessed by three to 134, while positive-duration force_time, partial duties,
human review, denominator approval and original M1–M4 targets remain open.
The prior bilingual explanation/link additions are preserved while updating
the current measured scope.

## Seventy-eighth thin-area expansion: positive-duration HDL force

Eight new positive-duration force_time fixtures match seeds 1/73 under the
separate unchanged VPI HDL condition. Actual public forceable 8/40-bit regs and
continuously driven wires use sequential durations 5 and 13 on the same or
distinct targets. Independent observers sample inside each interval at offsets
1, 3 and duration-1, including opposing assignment/driver changes. At duration+1,
regs retain force data and driven wires resolve to their driver value; later
normal updates become visible. Dormant targets and an unforced peer remain
independent. Both scopes use the shared compilation-default time unit.

The task's printed return-value inconsistency does not create a result assertion.
No exact-expiry process order, task-return timing, internal backend call count,
cross-unit/rounding, overlapping static-task arguments, cancellation or general
failure-cleanup behavior is inferred. These remain partial conditions.

Two new bilingual AI duties extend the already partial 19.6.2.4. All 3830 earlier
duties, 406 classifications, scope and existing input identities are unchanged.
Global state remains 1967 partial/406 assessed/134 unassessed; this increment
strengthens a partial contract without reducing the unassessed counter.
Chapter 19 is 86/24/1 with 198 duties and 157 primary fixtures (152 simulation/
5 elaboration); predictor check_phase remains unassessed.

All eight ordinary inputs remain spec-only DPI-link build knowns. All 2283
prior ordinary records and twenty prior HDL records are retained; separate HDL
is twenty-seven both-seed matches and one retained E.7 seed-1 difference.
All 3832 duties link directly to 2267 tests, with 24 control-only and 103
control-linked. Compiler, command-line and 1082 compatible guest records are
unchanged; there is no new guest run/filter. Scope, denominator, human review,
all partial duties and original M1–M4 targets remain unapproved/incomplete.

Independent oracles are frozen before measuring eight final ordinary and eight
HDL inputs. Ordinary is 1944 pass/347 known; separate HDL is 27 pass/1 fail. Earlier
2283 ordinary and twenty HDL records retain their identities. Goal iteration 50
strengthens an already partial clause, leaving 134 unassessed, classifications
and scope unchanged. Original M1–M4 targets and all partial conditions remain
open; bilingual reader explanations and links are preserved.

## Seventy-ninth thin-area expansion: register HDL paths and actual storage

Twenty-two new register HDL path inputs separate eight standard concat views,
eight explicit nonstandard public-member view controls and six physical VPI
transfers. Standard views retain eight get_slices build differences. Corrected
member controls have seven both-seed matches and one seed-1 mixed-ancestor-default
difference, with no seed 73 result. Only the seven controls receive reproduction
tags, followed by fresh measurement; none passes the standard getter contract.

All six physical inputs match both seeds under the unchanged separate backend.
Public backdoor_read calls, peek and poke observe actual 16/40-bit whole-variable
-1/-1 paths and legal two-variable high/low references. Fresh data, independent
storage and read counters distinguish actual HDL access; peek alone does not
prove entry into the exact backdoor_read task or its public declaration.
All six ordinary inputs remain unlinked-DPI build knowns.

Four API identifiers gain fourteen bilingual AI duties. The individually read
18.4.6 organizing heading is structural; all 3832 earlier duties, 406 assessments
and proposed scope are unchanged. Global state is 1971 partial/407 assessed/
129 unassessed. Chapter 18 is 364/52/40 with 848 duties and 522 primary simulations.
All 3846 duties link directly to 2281 tests; 32 others are control-only and 113
have control links. All partial obligations and original M1–M4 targets remain open.

Initial fixture argument directions and an unlisted set_path call were corrected;
their old blobs/logs are archived without reuse. The collector includes helper
directory siblings, so all twenty-two corrected inputs have current measurements;
seven tagged controls are then remeasured. All 2291 older ordinary records,
28 older HDL records, 92 compiler records, 18 command-line records and 1082
compatible guest records are unchanged. No new guest run/filter is claimed.
Scope, denominator and human review remain unapproved/incomplete.

Independent expectations are fixed before measurement. Fixture direction/API
mistakes and include-directory fingerprint effects are corrected/audited before
selecting current evidence. All 48 initial blobs/logs retain old identities.
Eighteen corrected ordinary inputs plus four further physical ordinary inputs
are measured, then seven tagged controls and six separate HDL inputs.
Ordinary is 1951 pass/362 known; separate HDL is 33 pass/1 fail. Goal iteration 51
reduces unassessed by five to 129, while 1971 partial identifiers, original M1–M4
targets, human review and scope/denominator approval remain incomplete.

## Eightieth thin-area expansion: register coverage construction and sampling

Twelve new register-coverage fixtures comprise ten simulations and two illegal
external accesses. Nine simulations match seeds 1/73; both protected builder/add
calls reject with the declared diagnostic and execute no runtime seed. The
constructor-added measurement case differs at seed 1 without a seed 73 result:
availability, enabled unions and absent-model gates match, but the previous-mask
return flags are zero instead of one. Its standard-derived expectation remains.

Fourteen new bilingual AI duties cover full-name/simple-pattern inclusion,
block/register/memory selection, requested construction masks, constructor-only
additions, protected/virtual declarations and field-value sampling dispatch.
Two existing partial duties gain new conditions and direct links while keeping
their original statements and links. The individually read 18.4.7 grouping
heading alone is structural; all 407 earlier classifications and scope remain.
Global state is 1975 partial/408 assessed/124 unassessed. Chapter 18 is 368/53/35
with 862 duties and 534 primary fixtures (532 simulation/2 elaboration).

Sampling overrides are original observers; the inherited block method supplies
actual recursive routing. Model availability and enabled masks do not establish
covergroup/bin measurement. The short register-builder contract is read with
its include API and explicit block analogue, with AI interpretation retained.
Resource storage namespace, overlapping priorities, full regex support and
further constructor/hierarchy conditions remain open.

Passing inputs are tagged only after pretag proof and freshly measured under
their final identities. All 2313 earlier ordinary records, 34 HDL records,
18 command-line records and 1082 compatible guest records retain their exact
content. No new guest execution/filter or HDL/backend change is claimed. The
1243 unmeasured guest inputs are 1240 additions and three revised originals
(1149 simulation/94 elaboration). All partial obligations, original M1–M4
targets, human review and scope/denominator approval remain open.

The ledger has 3860 duties, 2293 directly linked tests, 32 control-only and115 control-linked tests. Ordinary evidence is1962pass(1873runtime/89compiler) and363known(244runtime/114build/5illegal acceptance).

Goal iteration52 reduces unassessed from129 to124, a decrease of1339 from1463 at activation. Full completion remains unproven and the goal stays active.

## Eighty-first thin-area expansion: reporting macros and INFO boundaries

Eighteen new M1 runtime fixtures exercise the four basic reporting macros and
their four explicit-context forms. Sixteen match seeds 1/73. Two qualified
literal INFO boundaries differ at seed 1 without seed 73: equal verbosity
reaches the execution hook and evaluates MSG, while the strict lower-than
reading expects suppression. Separate below-threshold calls match; they do not
resolve the difference between the macro wording and the API's inclusive bound.

Actual report-server hooks capture severity, verbosity, ID, body, origin and
automatic file/line fields without comparing default text or executing default
DISPLAY/COUNT/EXIT actions. INFO verbosity/action suppression is observed before
MSG evaluation. Unbraced if/else forms compile and selected calls retain the
positive caller time. No default fatal termination or report-count claim is made.
Explicit report-object RO arguments leave the optional/report-message wording open.

The initial visible-MSG predicate unnecessarily required one evaluation. It was
corrected to require a positive count, while filtered INFO still requires zero.
All eighteen initial inputs and their blobs/logs are retained under their old identities and
excluded from current evidence. All eighteen corrected inputs are freshly
measured; sixteen proof-based tags then receive fresh final-input measurements.
Expected files and the original helper remain unchanged through both steps.

Sixteen new bilingual AI duties partially decompose normative B.1 and its eight
macro clauses. Only the individually read B.1.1 grouping heading is structural;
all 3860 earlier duties, 408 assessments and proposed scope are unchanged.
Global state is 1984 partial/409 assessed/114 unassessed. Annex B is 111/5/28
with 220 duties and 157 primary fixtures (156 simulation/1 elaboration).
All 3876 duties link directly to 2311 tests; 32 others are control-only and
119 have control links. All partial obligations and original M1–M4 targets remain open.

All 2325 earlier ordinary records, 34 HDL records, 18 command-line records,
94 compiler records and 1082 compatible guest records retain their exact content.
No new guest execution/filter or backend/runner change is claimed. The 1261
unmeasured guest inputs are 1258 additions and three revised originals
(1167 simulation/94 elaboration). Human review and scope/denominator approval remain open.

Totals are 2343 (2249 simulation/94 elaboration): M1 1000 (921/79), M2 547
(542/5), M3 796 (786/10). Ordinary evidence is 1978 pass (1889 runtime/89 compiler)
and 365 known (246 runtime/114 build/5 illegal acceptance). Goal iteration 53
reduces unassessed from 124 to 114, a decrease of 1349 from the activation count
1463. Full completion remains unproven and the goal stays active.

## Eighty-second thin-area expansion: callback registration and dispatch macros

Sixteen new M2 fixtures exercise callback registration and dispatch macros:
fourteen runtime cases and two illegal METHOD signatures. Thirteen runtime cases
match seeds 1/73, and both compiler cases reject with their required hook82
diagnostics without runtime. The fresh unregistered-instance empty-delete input
terminates with a null-reference diagnostic and exit 1 at seed 1 before its
post-call UT observation; no seed 73 result exists. This does not establish
warning absence or a simulator/library root cause.

The other three unregistered-call windows observe WARNING presence without fixed
text, ID or count. Parameterized callback typedefs, implicit caller identity,
reference-argument order, explicit enable state, typed virtual dispatch, derived
typewide membership, completed-call reconfiguration and empty-caller isolation
gain observations. The affine values 33/37 and AB/BA traces belong to original
fixture code. No private registration bit, factory-utility prerequisite,
active-iteration mutation or unspecified cross-queue ordering is assumed.

Eleven new bilingual AI duties partially decompose B.4.1 and B.4.3. Two earlier
partial duties gain conditions and direct links; original statements and links
remain, while the insertion-profile expectation and limitations are extended.
All 409 assessments and proposed scope are unchanged. B.4's overview stays
unassessed because its callback-base wording differs from 10.7.2.2.2.
Global state is 1986 partial/409 assessed/112 unassessed. Annex B is 113/5/26,
with 231 duties and 173 primary fixtures (170 simulation/3 elaboration).
All 3887 duties link directly to 2327 tests; 32 others are control-only and
121 have control links. All partial obligations and original M1–M4 targets remain open.

All 2343 earlier ordinary records, 34 HDL records, 18 command-line records,
94 earlier compiler records and 1082 compatible guest records retain their exact
content. No new guest execution/filter or backend/runner change is claimed.
The 1277 unmeasured guest inputs are 1274 additions and three revised originals
(1181 simulation/96 elaboration). Human review and scope/denominator approval remain open.

Totals are 2359 (2263 simulation/96 elaboration): M1 1000 (921/79), M2 563
(556/7), M3 796 (786/10). Ordinary evidence is 1993 pass (1902 runtime/91 compiler)
and 366 known (247 runtime/114 build/5 illegal acceptance). Goal iteration 54
reduces unassessed from 114 to 112, a decrease of 1351 from the activation count
1463. Full completion remains unproven and the goal stays active.

## Eighty-third thin-area expansion: size defines and version identification

Twelve new M1 size/version fixtures add eleven runtime inputs and one illegal
parameter assignment. Nine runtime cases match seeds 1/73, and the assignment
rejects with the selected source/parameter diagnostic without runtime. Two legal
simulation builds remain known without runtime: the reserved+129 flag extension
reports unsupported enum methods over 64 bits, and UVM_PACKER_MIN_BITS is undefined.

The default flag extent, exact unsigned bit-vector ref compatibility, reserved
flag union and reserved+17 extension match. The reserved count and lower-bit
layout stay implementation dependent. Separate unmodified packers retain 32768
bits through nonuniform 8/64-bit fields, without prescribing opaque encoding,
allocation or maximum capacity; those matches do not pass macro presence.
The standard 2020 version macro, nonempty constant implementation string and
POST_2017 presence match without fixing vendor text or inventing predecessor macros.

Twelve new bilingual AI duties partially decompose seven leaf identifiers.
Only individually read bodyless B.6 and B.7 grouping headings are structural.
All 3887 earlier duties, 409 earlier assessments and proposed scope are unchanged.
Global state is 1993 partial/411 assessed/103 unassessed. Annex B is 118/7/19,
with 239 duties and 183 primary fixtures (179 simulation/4 elaboration); annex F
is 92/23/22, with 211 duties and 124 primary fixtures (91 simulation/33 elaboration).
All 3899 duties link directly to 2339 tests; 32 others are control-only and
122 have control links. All partial obligations and original M1–M4 targets remain open.

The initial 104-column comments are wrapped after terminal measurement, and
23 initial source/expected blobs are archived. Ten measured matches receive
reproduction tags; all twelve changed final inputs are freshly measured.
Bodies and eleven expected files are unchanged. All 2359 earlier ordinary,
96 earlier compiler, 34 HDL, 18 command-line and 1082 compatible guest records
retain their exact content. No new guest execution/filter, implementation-source
reading or backend/runner change is claimed. The 1289 unmeasured guest inputs
are 1286 additions and three revised originals (1192 simulation/97 elaboration).
Human review and scope/denominator approval remain open.

Totals are 2371 (2274 simulation/97 elaboration): M1 1012 (932/80), M2 563
(556/7), M3 796 (786/10). Ordinary evidence is 2003 pass (1911 runtime/92 compiler)
and 368 known (247 runtime/116 build/5 illegal acceptance). Goal iteration 55
reduces unassessed from 112 to 103, a decrease of 1360 from activation count1463.
Full completion remains unproven and the goal stays active.

## Eighty-fourth thin-area expansion: report enums and sequence state

Thirteen new runtime fixtures add eight M1 reporting/enum cases and five M2
sequence-state cases in uF. Eleven match seeds 1/73. Two qualified
inputs retain seed-1 differences with exit 0 and no seed 73: UVM_NONE is filtered
by a negative ID limit under the literal no-verbosity-disable reading, and kill
does not invoke the required post_body/post_start callbacks. Their API-bound
query and stopped-state rows match without passing the whole differing input.
Neither observation establishes a root cause, erratum or independent bug count.

Actual public APIs preserve typed severity fields, ignore the selected verbosity
bound for non-INFO generic reports, and deliver standard INFO levels inclusively
at equality. ID/severity-ID limits and independent reporters retain their selected
conditions. A separate default-server input continues after two COUNT-only errors
below a positive 100 quit limit. Other execution observers replace default
DISPLAY/COUNT/EXIT behavior and do not establish default fatal termination.

The severity-name inverse and nine one-hot sequence states gain observations;
all 512 selected state masks retain their members without fixing bit positions.
Normal and optional-hook-disabled starts expose actual live hook states, CREATED
and FINISHED, with matching-mask waits that preserve caller time. A killed sequence remains
STOPPED while its peer finishes, and the same handle completes a later start.
Transient ENDED sampling and arbitrary cancellation timing remain open; the
state-only match does not pass the separate literal kill post-callback duty.

Twelve new bilingual AI duties partially decompose F.2.2.1, F.2.2.4, F.2.4.2 and
F.3.4. Two earlier kill post-callback duties gain direct/control links only;
all 3897 other earlier duties, 411 assessments and proposed scope are unchanged.
Global state is 1997 partial/411 assessed/99 unassessed. Annex F is 96/23/18,
with 223 duties and 137 primary fixtures (104 simulation/33 elaboration).
All 3911 duties link directly to 2352 tests; 32 others are control-only and
123 have control links. All partial obligations and original M1–M4 targets remain open.

Formatting finishes before native measurement, and 28 measured pretag blobs are
archived. Eleven proof-based header tags receive fresh final measurements.
The negative-ID observer is refined to count a positive witness of the exact
fixture message only during the selected API call, with an explicit zero-ID-limit
control exercising that same observer. The final revised input is freshly
measured, and earlier observer records are archived/excluded under their old
identities. Its original two expected rows remain and one standard-derived
positive-control row is appended. Twelve bodies, twelve expected files and both
helpers stay unchanged; the literal kill input retains its real pretag identity.
All 2371 earlier ordinary records, 97 compiler records, 34 HDL records, 18
command-line records and 1082 compatible guest records retain their exact content.
No new guest execution/filter, implementation-source reading or backend/runner
change is claimed. The 1302 unmeasured guest inputs are 1299 additions and three
revised originals (1205 simulation/97 elaboration). Human review and
scope/denominator approval remain open.

Totals are 2384 (2287 simulation/97 elaboration): M1 1020 (940/80), M2 568
(561/7), M3 796 (786/10). Ordinary evidence is 2014 pass (1922 runtime/92 compiler)
and 370 known (249 runtime/116 build/5 illegal acceptance). Goal iteration 56
reduces unassessed from 103 to 99, a decrease of 1364 from activation count1463.
Full completion remains unproven and the goal stays active.

## Eighty-fifth thin-area expansion: virtual-register backdoor observations

Sixteen new M3 runtime fixtures check virtual-register and virtual-field poke/peek.
Twelve original user-backdoor fixtures match seeds 1/73. Four actual public
16-bit HDL-array fixtures also match both seeds under the separate VPI condition;
their ordinary executions retain spec-only unlinked-DPI build differences.
See [the virtual-register FAQ](faq.md#virtual-register-backdoor-observations)
for the distinction between modeled storage and actual HDL access.

Two selected array indices, independent memory contents and full raw-word
snapshots check indexed values, field slices, preserved bits, peer elements and
stride padding. Omitted debug arguments, positive line numbers and negative line
numbers satisfy the same independent predicates. Singleword profiles use 8/16-bit
memory/registers and 4/9-bit fields. A 32-bit whole-register profile uses equal
16-bit halves; a 16-bit field spanning two words at LSB 8 accepts either order of its
independently derived result pair. These are necessary order-independent checks,
not a unique multiword layout contract. Internal access counts/order, unused upper
output bits, failure results, concurrency, callbacks and reset-semaphore recovery
remain open.

Twelve bilingual AI duties partially decompose 18.9.1.3.3/.4 and 18.10.4.3/.4.
The individually read bodyless headings 18.9.1.3 and 18.10.4 gain structural
assessments. All 3911 earlier requirements and 411 earlier assessments retain
their exact objects; proposed scope is unchanged. Global state is 2001 partial,
413 assessed and 93 unassessed. Chapter 18 is 372/55/29 with 874 duties and
550 primary tests (548 simulation/2 elaboration). All 3923 duties link directly
to 2368 tests; thirty-two other tests remain control-only, and 123 have control links.

The initial missing-include setup is corrected and archived before any native
runtime, and an internal access-membership restriction is removed during oracle
review without using measured runtime output. Final expectations are frozen
before execution. Twelve reproduced ordinary headers gain tags and are freshly
measured. A later oracle review narrows the original user storage to the declared
memory word width through one helper and twelve constructor arguments. All sixteen
ordinary and four HDL inputs are freshly measured under their current hashes;
unmasked records stay archived and excluded. Four physical source blank-line trims
after staged whitespace review are freshly measured under both ordinary and HDL
conditions, with prior records retained under their old hashes. Expected files stay unchanged. All
2384 earlier ordinary records, 97 compiler records, 34 earlier HDL records,
18 command-line records and 1082 compatible guest records retain their content.
No guest rerun/filter, implementation-source reading or runner/backend change
is claimed. Guest unmeasured inputs increase to 1318: 1315 additions and three
revised originals (1221 simulation/97 elaboration). Partial obligations, original
milestone targets, human review and scope/denominator approval remain open.

Totals are 2400 (2303 simulation/97 elaboration): M1 1020 (940/80), M2 568
(561/7), M3 812 (802/10). Ordinary evidence is 2026 pass (1934 runtime/92 compiler)
and 374 known (249 runtime/120 build/5 illegal acceptance). Separate HDL is
37 pass/1 fail in 38 inputs. Goal iteration 57 reduces unassessed from 99 to 93,
a decrease of 1370 from activation count1463. Full completion remains unproven;
the goal stays active.

## Eighty-sixth thin-area expansion: virtual-register callback contracts

Twenty new M3 inputs add seventeen callback scenarios, two legal declaration
inputs and one illegal virtual construction. Sixteen runtime inputs match seeds
1/73 and one compiler rejection matches without runtime. Two qualified field
pre-read order inputs differ at seed 1 with exit 0 and no seed 73; the printed
concrete register-callback facade is rejected as abstract without runtime.
[The callback FAQ](faq.md#virtual-register-callback-contracts) explains the distinct
method, facade and construction conditions.

Original map-specific frontdoors and a user backdoor establish three healthy
routes before edits. Actual hooks change pre-write data/path, pre-read map/path,
post-read data/status and post-write status. Parent-register and standalone-field
calls retain separate contexts. First/last observations filter the selected
read/write kind, without fixing internal transfer/callback counts. The register
pre-read grouping matches; field-method/facade-after-register readings retain
their differences while all presence, value/status and post-order rows match.
These qualified interpretations do not certify an erratum, root cause or defect count.

The initial standalone partial-write fixture used inconsistent frontdoor/backdoor
contents. Its no-edit control produced the same outside-bit difference, so that
input is not evidence of a post-status defect. The corrected new input explicitly
aliases its active frontdoor/backdoor storage, preserves all six original expected
rows, and adds a no-edit control and memory-post-before-field-post check. Both
seeds match. Initial and diagnostic input/log versions are archived and excluded,
without relabeling their fingerprints. Seventeen proof-based tags have fresh
final measurements; the helper, nineteen other bodies and eighteen other
expectation files remain unchanged.

After the standard-derived construction expectation was frozen, the pinned
Apache declaration in src/reg/uvm_vreg.svh was inspected: it declares the register
callback facade virtual, consistent with the build refusal. The printed IEEE
class expectation remains unchanged. A legal subtype is a separate control;
it does not pass the rejected direct-construction input. No simulator
implementation source or commercial result is used.

Twenty-four bilingual AI duties partially decompose eleven callback/declaration
leaves. Four individually read bodyless headings and two descriptive facade
introductions receive structural/contextual assessments. All 3923 earlier duties,
413 earlier assessments and proposed scope retain their objects. Global state is
2012 partial/419 assessed/76 unassessed. Chapter 18 is 383/61/12, with 898 duties
and 570 primary tests (567 simulation/3 elaboration). All 3947 duties link directly
to 2388 tests; thirty-two others are control-only and 124 have control links.

All 2400 prior ordinary and 97 compiler records, 38 HDL, 18 command-line and
1082 compatible guest records retain their content. No guest rerun/filter or
runner/backend/tool/workflow change is claimed. Guest unmeasured inputs are
1338: 1335 additions and three revised originals (1240 simulation/98 elaboration).
All partial applicability, failure-origin/competing/disabled callbacks, blocking,
concurrency, reset recovery, qualified interpretations, original milestone targets,
human review and scope/denominator approval remain open.

Totals are 2420 (2322 simulation/98 elaboration): M1 1020 (940/80), M2 568
(561/7), M3 832 (821/11). Ordinary evidence is 2043 pass (1950 runtime/93 compiler)
and 377 known (251 runtime/121 build/5 illegal acceptance). Goal iteration 58
reduces unassessed from 93 to 76, a decrease of 1387 from activation count1463.
Completion of partial duties and original targets remains unproven; the goal stays active.

## Eighty-seventh thin-area expansion: killed-access recovery and frontdoor queries

Sixteen new M3 runtime inputs add eight killed-access recovery variants and eight
register-frontdoor queries. Twelve match seeds 1/73; four qualified null-setter
inputs stop at seed1 with exit1 and have no seed73. [The access FAQ](faq.md#killed-access-recovery-and-frontdoor-selection)
explains why a semaphore reset differs from a data reset and when a map is explicit.

Each recovery input first proves both array indices and an independent peer work.
A real virtual-register read or write then blocks in an original user backdoor
before storage completion. Its calling process is killed after confirmed entry.
The peer still operates on the same memory/provider; reset() or reset("HARD")
precedes a fresh access to the other index and a read of the victim index.
All thirty-two raw words are checked. The four victim/recovery operation pairs,
two reset argument forms and two indices provide bounded recovery evidence.
There is no assertion that an unreset killed access must remain locked, nor a
standard timing deadline, queued-waiter ordering or automatic-cleanup claim.

Frontdoor inputs use omitted/explicit single-map getters and explicit selections
in a two-map register. Null/current handles, original provider read values,
replacement, debug-argument invariance, a peer register, the other map and
restoration are checked by four non-null variants. Four unchanged exploratory
inputs additionally try null-as-clear: their first five rows match before a null
dereference stops execution. The setter does not explicitly define clearing, so
these inputs are control-only pending interpretation review, without an
unconditional IEEE-defect claim. Their expected output remains unchanged; the
non-null matches do not pass those whole inputs. Multiply mapped registers
always supply a map. No physical bus or HDL is claimed.

Five bilingual AI duties partially decompose reset and frontdoor getter/setter
contracts. The individually read bodyless Front door heading receives one
structural assessment. All 3947 earlier duties, 419 earlier assessments and scope
objects remain intact. Global state is 2014 partial/420 assessed/73 unassessed;
chapter 18 is 385/62/9, with 903 duties and 586 primary tests (583 simulation/3
elaboration). All 3952 duties directly link 2400 tests; thirty-six others are
control-only and 128 have control links.

All 2420 prior ordinary records, 98 compiler records, 38 HDL, 18 command-line and
1082 compatible guest records retain their content. New proof-based tags are
freshly remeasured without body/helper/expectation changes. Guest unmeasured
inputs are 1354: 1351 additions and three revised originals (1256 simulation/98
elaboration). No guest rerun/filter, runner/backend/tool/workflow change,
implementation-derived oracle or commercial result is used. Remaining partial
applicability, surviving waiters, frontdoor cancellation, predictor check_phase,
qualified callback readings, original targets, human review and scope/denominator
approval remain open.

Totals are 2436 (2338 simulation/98 elaboration): M1 1020 (940/80), M2 568
(561/7), M3 848 (837/11). Ordinary evidence is 2055 pass (1962 runtime/93 compiler)
and 381 known (255 runtime/121 build/5 illegal acceptance). Goal iteration59
reduces unassessed from76 to73, a decrease of1390 from activation count1463.
Partial duties and original targets remain unproven; the goal stays active.

## Eighty-eighth thin-area expansion: root completion guards and predictor checks

Twenty new inputs add twelve M1 cases (eleven simulation/one elaboration) and
eight M3 simulations. Ten runtime inputs match seeds 1/73 and one non-public
constructor rejection matches without runtime. Five original inputs retain seed 1
exit 0 observations without seed 73; four bare-packet inputs retain build refusals
without runtime. [The root/predictor FAQ](faq.md#root-completion-guards-and-predictor-checks) separates these conditions.

Getter histories and caller-owned finish match. Separate positive-time controls
show default/reenabled completion before later activity, build-error fatal before
start-of-simulation without requiring a child callback first, and root-extension
fatal before later activity. The unchanged stricter inputs keep same-time return
and early-guard ordering observations. The late-child error input directly retains
its qualified bottom-up check-placement expectation and reaches start-of-simulation
without the expected fatal. No unconditional root cause or defect count follows.

Four explicitly registered packet controls use independent incomplete/completed
models and the actual bottom-up check phase for one/two registers and little/big
endian. Completed mirrors/publications match; pending transfers produce some report.
Severity, ID, text and count are not fixed; CAUGHT observes production, not default
fatal/abort behavior. After the original expectations and build refusals, one
pinned Apache type-name function was inspected; its BUSTYPE factory creation is
consistent with the unregistered-type diagnostic. Registration is an independent
control premise, not a new IEEE prerequisite. All twelve original bodies and
expectations remain unchanged; no control match passes an original whole input.

Eight bilingual AI duties partially decompose five root/predictor leaves. No new
classification or scope approval is added. All 3952 earlier duties and 420 earlier
assessments retain their objects. Global state is 2019 partial/420 assessed/68
unassessed. Annex F is 100/23/14 with 230 duties and 149 primary tests (115 simulation/
34 elaboration); chapter 19 is 87/24/0 with 199 duties and 165 primary tests (160/5).
All 3960 duties directly link 2412 tests; forty-four others are control-only and 136
have control links. Zero unassessed in chapter 19 does not complete its 87 partial contracts.

All 2436 prior ordinary and 98 compiler records, 38 HDL, 18 command-line and 1082
compatible guest records retain their content. Eleven proof-based tags are freshly
remeasured without body/helper/expectation changes. Guest unmeasured inputs are 1374:
1371 additions and three revised originals (1275 simulation/99 elaboration).
There is no guest rerun/filter, runner/backend/tool/workflow change, implementation-
derived oracle, simulator-source reading, commercial result or human review.
Qualified shutdown/guard/declaration/report interpretations, all partial applicability,
original targets and scope/denominator approval remain open.

Totals are 2456 (2357 simulation/99 elaboration): M1 1032 (951/81), M2 568
(561/7), M3 856 (845/11). Ordinary evidence is 2066 pass (1972 runtime/94 compiler)
and 390 known (260 runtime/125 build/5 illegal acceptance). Goal iteration 60
reduces unassessed from 73 to 68,a decrease of 1395 from activation count 1463.
Partial duties and original targets remain unproven;the goal stays active.

## Eighty-ninth thin-area expansion: enum effects and MAM preferences

Fourteen new runtime inputs add two M1 callback-order cases and twelve M3
manager/configuration cases. Nine match seeds 1/73. Five retain seed-1 exit-0
preference differences without seed 73: GREEDY with high released history,
THRIFTY with low/high history, and NEARBY with one/two live regions.
Bounds, width, disjointness, held endpoints/membership and cleanup observations
match in those differing inputs; another condition's pass does not pass them.
[The enum/allocation FAQ](faq.md#enum-effects-and-allocation-preferences) explains the distinct premises.

Actual enabled callback dispatch observes five alternating typed append/prepend
insertions from either first mode and an independent empty peer. The unchanged
typed/default agent tests already cite F.2.1.7 and retain compatible measured
records; adding their new requirement link is neither new execution nor a new
primary-focus count. No numeric enum encoding or full agent behavior is inferred.

Manager configuration cycles observe typed modes/locality, previous/current
handles, an independent peer and an existing region. Separate random-field
inputs initialize the selected field to its opposite value, then constrain
object randomization to change it. Readback alone does not prove randomness or
allocation preference. The historical fresh/reuse reading is qualified; each
trial is one observed request, not a statistical guarantee. NEARBY permits either
side/any eligible neighbor; BROAD checks selected explicit nonadjacent policies,
not unconstrained sampling distribution.

Before final selection, only the MAM helper gained pre-request held-endpoint
snapshots. All twelve initial source-file bodies and expected files, plus two
later random-field bodies/expectations, remain unchanged apart from measured
tags. Earlier MAM input/log versions are archived and excluded; every changed
input is freshly measured without relabeling fingerprints. Thirteen bilingual
AI duties partially decompose six enum/configuration leaves, with no new
classification. All 3960 earlier duties, 420 assessments and proposed scope
retain their objects. Global state is 2025 partial/420 assessed/62 unassessed.
Annex F is 102/23/12 with 233 duties and 151 primary tests (117 simulation/34
elaboration); chapter 18 is 389/62/5 with 913 duties and 598 primary tests (595/3).
All 3973 duties directly link 2426 tests; forty-four others are control-only and
136 have control links.

All 2456 prior ordinary, 99 compiler, 38 HDL, 18 command-line and 1082 compatible
guest records retain their content. Nine proof-based tags have fresh final
measurements. Guest unmeasured inputs are 1388: 1385 additions and three revised
originals (1289 simulation/99 elaboration). There is no guest rerun/filter,
runner/backend/tool/workflow change, implementation-derived oracle, commercial
result, human review or scope/denominator approval. All partial applicability,
qualified histories/locality readings and original milestone targets remain open.

Totals are 2470 (2371 simulation/99 elaboration): M1 1034 (953/81), M2 568
(561/7), M3 868 (857/11). Ordinary evidence is 2075 pass (1981 runtime/94 compiler)
and 395 known (265 runtime/125 build/5 illegal acceptance). Goal iteration 61
reduces unassessed from 68 to 62, a decrease of 1401 from activation count 1463.
Partial duties and original targets remain unproven; the goal stays active.

## Ninetieth thin-area expansion: manager policies and printed backdoor tasks

Sixteen new M3 runtime inputs inspect eight policy histories, two manager
descriptions, two live-region descriptor histories and four printed register
backdoor-task dispatch conditions. Fourteen match seeds 1/73. The two
contradiction/repair cases retain seed-1 exit-0 differences without seed 73:
the failed-request post-hook predicate differs, while null, context, retained
regions and the later repaired allocation match. Another condition's match
does not pass these complete inputs; [the manager-context FAQ](faq.md#manager-policy-context-and-printed-backdoor-tasks) explains their scope.

Policy pre/post observers count occurrence rather than exact retries and check
rounded length, configured bounds and unordered previously allocated handles.
Repeated/replaced defaults, explicit policies against an incompatible default,
return to the current default and contradiction/repair use two location widths.
Exact held endpoints and an independent peer remain separate controls.

The description cases check a string return and selected nonempty/different
occupied-state snapshots without fixing layout or address grammar. This is a
qualified partial reading, not complete human-readability evidence. Live region
descriptors are compared while allocated; no direct-construction prohibition
or object-identity promise after release is inferred. Original backdoor bodies
check printed base-task declarations and dispatch, not default UVM algorithms,
DPI, register-access routing or arbitrary monitoring behavior.

Before current measurement, the policy helper's reserved local identifier was
renamed and the superclass randomization-hook calls required by SystemVerilog
18.6.2 were added. Earlier syntax/observer versions are archived and excluded.
All eight affected inputs are freshly measured; the sixteen source bodies and
expected files remain unchanged except fourteen proven tags. A separate ignored
diagnostic with the required base calls observes post-hook advancement after a
false randomize result in an original plain class, a policy and MAM requests
at both seeds. Its empty-UT harness is not a behavioral pass, nor does it add
seed-73 evidence to the two original known cases. No implementation source
defines the expectation or assigns a default-MAM defect.

Fifteen bilingual AI duties partially decompose four previously unassessed
leaves; no new classification is added. All 3973 previous duties and 420
assessments retain their objects. The current state is 2029 partial/420
assessed/58 unassessed. Chapter 18 is 393/62/1 with 928 duties and 614 primary
tests (611 simulation/3 elaboration); annex F remains 102/23/12. All 3988 duties
directly link 2442 tests; forty-four others are control-only and 136 have
control links. Original milestone targets and all partial applicability remain open.

All 2470 prior ordinary, 99 compiler, 38 HDL, 18 command-line and 1082
compatible guest records retain their content. Guests have 1404 unmeasured
inputs: 1401 additions and three revised originals (1305 simulation/99
elaboration). No guest rerun/filter, runner/backend/tool/workflow change,
commercial result, human review or scope/denominator approval is added.

## Ninety-first thin-area expansion: typed roles and topology policies

Thirteen new runtime inputs add eleven M1 cases and two M2 port/analysis
cases under the existing functional grouping. Ten match seeds 1/73. Three
retain seed-1 exit-0 differences without seed 73: two shared-domain repeated-IMP
lookups under a qualified strict schedule-local reading, and one literal EQ/NE
comparison at a stable UNINITIALIZED IMP. Other type/traversal and relational
observations match. [The typed-role FAQ](faq.md#named-roles-wait-operators-and-topology-policies) explains the different premises.

Separate phase inputs capture nodes before attaching both schedules to the
domain, then check distinct contexts and actual topdown/bottomup traversal.
They do not pass the original post-attachment lookup cases. A public-identity
diagnostic observes its two queries returning the first schedule's node;
duplicate-IMP scope selection remains a review question. The UNINITIALIZED wait
case retains literal equality/inequality expectations; state-mask semantics
and applicability to unexecuted implementations remain qualified, with no
confirmed defect attribution or complete live-phase claim.

Typed constructor roles are checked alongside actual analysis forwarding to
opposite child providers. Typed objection events distinguish raise, partial
drop and all-dropped completion after original callback work, with zero drain
and an untouched peer. Explicit, omitted and null topology printer calls check
selected policy identity and visits over five original components. No enum
numeric encoding, sibling order, exact print text or callback multiplicity is
fixed. Only the original topology emitter gains a newline to keep UT lines
separate from reporter text; earlier framing records are excluded and all
three dependent inputs are freshly measured without changing expected rows.

All thirteen source bodies and expectations remain unchanged except ten
proven tags. Twenty-one bilingual AI duties add twenty annex-F entries and
one qualified chapter-9 lookup entry. Five previously unassessed F leaves gain
partial decomposition; no classification is added. One unchanged constructor
source already cites F.2.5.1 and gains a direct designator link without new
execution or primary focus. Original and prescoped phase inputs have explicit
direct/control roles; another condition's pass never passes an original.

All 3988 previous duties, 420 assessments and 2486 ordinary records retain
their content. Current totals are 4009 AI duties, 2455 directly linked tests,
forty-four control-only tests and 140 tests with control links. Inventory is
2034 partial/420 assessed/53 unassessed. Annex F is 107/23/7 with 253 duties and
164 primary tests (130 simulation/34 elaboration). Chapter 9 adds one duty
without another primary input; all partial applicability and original targets
remain open.

The 99 compiler, 38 HDL, 18 command-line and 1082 compatible guest records are
retained unchanged. Guests have 1417 unmeasured inputs: 1414 additions and
three revised originals (1318 simulation/99 elaboration). There is no guest
rerun/filter, scope/catalog, runner/backend/tool/workflow change, commercial
result, implementation-derived oracle, human review or scope/denominator approval.

## Ninety-second thin-area expansion: sequence-library modes and heartbeat windows

Twenty-eight new runtime inputs add sixteen M2 sequence-library cases and
twelve M1 heartbeat cases. Sixteen match seeds 1/73. Eight standard mode-API
inputs stop at the missing setter/getter before runtime. Four keep exit-0
seed-1 differences without seed 73: two ONE_ACTIVE inputs with activity from
an untracked outsider, and two explicitly selected NO_HB_MODE inputs under
the qualified literal-disabled reading. [The mode/window FAQ](faq.md#sequence-library-modes-and-heartbeat-windows)
explains these distinct conditions.

The four standard library modes retain their printed setter/getter calls and
actual execution predicates. Two default RAND inputs constrain opposite valid
indices and execute opposite child types. Six separate legacy-field controls
observe two-type cyclic selection, real item-driver handshakes without child
execution, or an original USER selection hook. The controls never pass the
standard API inputs. There is no fixed numeric enum encoding, arbitrary
random trace, unspecified registration order, count-accessor substitution or
complete sequence-library claim.

Heartbeat ALL windows have both tracked actors; ANY windows alternate one or
both. Original ONE windows have exactly one tracked actor, repeated balanced
raises/drops and an active untracked outsider. Separate controls remove only
the outsider activity and match, while the originals keep their first-window
report differences. Public report witnesses identify those reports without
fixing severity, text or multiplicity as the oracle. An original catcher requests termination
on a nonINFO report and assumes no continuation or recovery.

The two NO_HB_MODE inputs first complete a healthy ALL or ONE window, then
pass that explicit value and expect quiet empty windows. The selected value
does not read back as disabled and a later window reports. F.2.11 calls this
value disabled while 10.6.2.2 uses it as the query default; configuration through
that API remains a qualified interpretation question, not a confirmed defect
attribution. Two separate stop controls use the printed stop method and match;
they do not pass the literal mode inputs or rewrite older query tests.

Before the final proof, the original library fixture was strengthened so the
two RAND variants exercise different child types, and the original heartbeat
catcher gained nonUT public report diagnostics. Expectations remain unchanged.
All dependent inputs were freshly measured; earlier input records are archived
and excluded from current evidence. A further independence review gave the
second ALL case a separate helper with reversed watch-list/participation order
and counts A1/B3 instead of A2/B1; its unchanged expected rows were freshly
proved at both seeds before tagging and freshly measured again after tagging.
Sixteen current proven tags have compatible final measurements; no input
fingerprint is relabeled.

Ten bilingual AI duties add eight annex-F entries, a mode-API execution entry
and an explicit-stop entry. F.2.4.3 and F.2.11 gain partial decomposition, with
no classification. All 4009 prior duties, 420 assessments and 2499 ordinary
records retain content. Totals are 4019 duties, 2475 directly linked tests,
fifty-two control-only tests and 150 control-linked tests. Inventory is
2036 partial/420 assessed/51 unassessed. Annex F is 109/23/5 with 261 duties and
192 primary tests (158 simulation/34 elaboration). All partial applicability
and original milestone targets remain open.

The 99 compiler, 38 HDL, 18 command-line and 1082 compatible guest records are
retained unchanged. Guests have 1445 unmeasured inputs: 1442 additions and
three revised originals (1346 simulation/99 elaboration). There is no guest
rerun/filter, scope/catalog, runner/backend/tool/workflow change, commercial
result, implementation-derived oracle, human review or scope/denominator approval.

## Ninety-third thin-area expansion: radix meanings and table rows

Fourteen new M1 runtime inputs inspect numeric radix flags, packed/native
strings, three typed real notations, time and enumeration fields, recording
metadata/data and short table rows. Ten match seeds 1/73. Four retain exit-0
seed-1 differences without seed 73: two real-notation cases and two qualified
literal-%u controls. [The radix/observer FAQ](faq.md#radix-meanings-and-observer-limits)
explains which conclusions belong to each input.

Numeric BIN/OCT/HEX/DEC and the textual unsigned-decimal reading preserve
32/65-bit unsigned values. Explicit and omitted NORADIX use the selected
HEX/BIN default. The unsigned-decimal prose conflicts with the printed %u,
which SystemVerilog defines as raw two-value output; separate literal controls
retain that alternative without passing or rewriting the textual inputs.
Packed ASCII/native strings and enum names match. Time matches a public
print_time control in the same UVM package context and an explicit global
format suffix; absolute units, cross-scope conversion and rounding remain open.

Typed real flags retain their independent general/decimal/exponential
expectations. Numeric values match, but exponential notation is absent in
both cases and the selected large general value also lacks the expected
exponent. These are selected notation observations, not a complete precision,
rounding or confirmed-defect attribution. The recording cases deliver all
fourteen named selections, values, widths and per-operation counts to actual
original live-recorder hooks, with an idle peer. NORADIX may remain unspecified
or resolve to the configured default at the unspecified hook boundary; only
those two forms were allowed before measurement. UNFORMAT2/4 are checked at
that metadata/data boundary; binary DB layout, endianness and X/Z rendering
remain unverified, and no impossible NUL-containing string oracle is invented.

The original numeric observer used a legal variable scanf format that the
compiler rejected. Four constant-format branches retain the same predicates.
A separate tiny language diagnostic then printed decimal 18446744073709574711
but scanned 7fffffffffffffff with count 1, isolating a width-limited observer.
A separate original positional-arithmetic observer for the 65-bit case matches
both seeds. Earlier parser builds and the false wide observation are archived
and excluded from current UVM evidence. All fourteen source bodies and expected
rows remain unchanged; ten proven tags and one helper declaration change have
fresh compatible measurements. The language diagnostics add no canonical test,
original seed result or implementation-derived expectation.

Actual table printers keep the supplied name/type/size/value cells associated
in two/three short rows, with opposite insertion order and a disjoint peer.
The physical-row reading is qualified for these cells: no exact header, column
order, width, padding, punctuation or universal wrapping/multiline layout is fixed.
Sixteen new bilingual AI duties add fourteen radix selections, one scalar-flag
entry and one qualified table entry. Two existing recording duties gain new
links without duplicating their name/value/metadata forwarding obligations. F.2.1.5 and
16.2.10 gain partial decomposition, not classification or completion.

All 4019 prior statements, conditions, expectations and review records remain;
only two existing test-link lists are extended. The 420 assessments and 2527
ordinary records retain content.
Totals are 4035 duties, 2487 directly linked tests, fifty-four control-only tests
and 154 control-linked tests. Inventory is 2038 partial/420 assessed/49 unassessed.
Annex F is 110/23/4 with 275 duties and 204 primary tests (170 simulation/34
elaboration). Chapter 16 is 176/32/0 with 280 duties and 188 primary tests
(179 simulation/nine elaboration);zero unassessed does not complete it.
Primary identifiers are 1283. The actual old inventory already had 2071 cited
identifiers, so current prose is corrected from 2068 to 2071 without claiming
three new citations. All partial contracts and original milestone targets remain open.

The 99 compiler, 38 HDL, 18 command-line and 1082 compatible guest records remain
unchanged. Guests have 1459 unmeasured inputs: 1456 additions and three revised
originals (1360 simulation/99 elaboration). There is no guest rerun/filter,
scope/catalog, runner/backend/tool/workflow change, commercial result, human
review or scope/denominator approval.

## Ninety-fourth thin-area expansion: package access, root views and low-level macros

Ten new M1 runtime inputs inspect package access, implicit-root hierarchy and
base views, low-level custom-string registration and bare event field copying.
Eight final tagged inputs match seeds 1/73; two event inputs retain exit-0
seed-1 differences with no seed-73 record. [The package/root/macro FAQ](faq.md#package-access-root-views-and-low-level-macros)
explains the selected premises and interpretations.

Two lexical packages exercise qualified references without a UVM wildcard
import and imported references to selected classes, types, enum values and
global methods. This does not certify every exported symbol or turn macros
into package members. Two root histories construct a null-parent child before
or after the first get, add two branches and a leaf, retain component/object
base views and observe a later child. F.7.1 prints the combined identifier
uvm_root_extends; intended component inheritance is explicitly qualified by
the surrounding root description, not silently repaired or treated as a new
mandatory class. Other phase, reporting and root conditions remain partial.

Four registry inputs use only the low-level object/component macros and
custom lookup strings different from class names. Witness construction
precedes public factory lookup; reversed creation order, repeated aliases,
actual concrete types, names, parents and independent state are observed.
No full utils macro, explicit registration, type_id/get_type call or handwritten
creation method supplies the effect. Earliest static registration is not claimed.

Bare-event inputs arm original target waiters before actual macro copying
and new waiters afterward, separated by positive time. COPY aliases the selected
event; COPY|NOCOPY retains the independent target notification. The pre-copy
enabled waiter nevertheless wakes, contrary to the event-merging queue reading.
Other selected rows, including quiet before the selected trigger, match.
An independent original language-only probe without UVM also observes old=1,
fresh=1 instead of the prior expected old=0, fresh=1. It adds no canonical test,
guest measurement or original seed-73 result and supports no library-only cause.
The bare-event and copy-as-assignment readings remain explicit AI interpretations;
compare, packing, recording and arbitrary concurrent replacement remain open.

Initial null-ternary and event-setup compiler failures were helper/language
dependencies. Equivalent Boolean root observations and assignment-free event
setup have fresh records; initial failures are excluded from current UVM counts.
All original event predicates remain, with an added pre-trigger quiet check.

Six AI duties are appended without modifying the prior 4035 requirements.
F and F.1 receive individually grounded structural/contextual assessments;
1.4.5, F.7, F.7.1 and the three selected B macros gain partial duties.
There are 4041 duties, 2497 directly linked tests, fifty-four control-only tests
and 154 control-linked tests. Inventory is 2044 partial/422 assessed/41 unassessed.
Annex F is 112/25/0 with 277 duties and 208 primary tests (174 simulation/34
elaboration); zero unassessed does not complete it. Primary-focus identifiers
are 1288 and identifiers with any citation are 2076. All 2541 prior ordinary
records and index entries, 420 prior assessments, 99 compiler records, 38 HDL
records, 18 command-line records and 1082 guest inputs are retained.
Guests have 1469 unmeasured inputs: 1466 additions and three revised originals
(1370 simulation/99 elaboration). No human review, scope/denominator approval
or original milestone completion is recorded.

## Ninety-fifth thin-area expansion: collection macro values and opaque state

Thirty-two new M1 runtime inputs cover twelve collection packing/unpacking
macros with two/four unsigned elements. Eight static-array inputs retain
qualified one-way scalar-API observations; twenty-four inputs check compatible
macro pairs, including opaque typed state transfer for unpack-focused inputs.
All final inputs match seeds 1/73. [The collection-macro FAQ](faq.md#collection-macro-values-and-opaque-state)
explains what each profile can establish.

Explicit N sizes are positive constants 9/97 with 109-bit storage and a set
bit outside the selected width. Inferred widths are 13/97. Static arrays use
nonzero ascending/descending ranges; dynamic arrays and queues are nonempty
and pre-sized. Independently chosen source values are restored into sentinel
destinations; shape, unchanged source/marker fields, independent object/policy
peers and a separate seven-bit trailer are observed. Opaque get_packed_bits
state is passed unchanged to set_packed_bits on a fresh, identically typed
compatible policy, and consuming that policy leaves the original unconsumed.
The state length and contents are never interpreted as a wire format.

The initial proposed flat/no-header dynamic-array and queue oracle was too
strong: the collection clauses do not promise an element-only sequence of
primitive operations or a particular length framing. Separately, IEEE
16.5.3.1/.2 leaves exported state length/format unspecified and supplies the
matched typed transfer used by the corrected inputs.
The provisional batch was deliberately stopped after that verified test-premise
error. The sixteen affected proposed inputs were corrected before canonical
indexing, with fresh measurements; completed initial records and inputs are
archived and excluded from UVM difference counts. The pinned Apache UVM macros
were read after the mismatch only to diagnose their length prefix; no header
algorithm or implementation-derived expectation was copied into the tests.
Eight valid static scalar probes retain their independent observations and
also have fresh final records. This is an explicit oracle correction, not a
neutral relabeling of a legitimate known result or reuse of an old fingerprint.

Paired restoration does not independently prove both one-way implementations
or rule out mutually compensating defects. Static scalar probes retain their
qualified interoperability reading. Empty/differently-sized destinations,
automatic allocation, signed/XZ values, invalid N diagnosis, alternate policies,
all error/lifecycle/concurrency conditions and complete framing remain open.
No universal no-header or mandatory length-header representation is asserted.

Twelve AI duties are appended without changing the 4041 prior requirement
objects or 422 assessments. There are 4053 duties, 2529 directly linked tests,
fifty-four control-only tests and 154 control-linked tests. Inventory is 2056
partial/422 assessed/29 unassessed. Annex B is 133/7/4 with 255 duties and 221
primary tests (217 simulation/four elaboration); twelve newly partial clauses
are not complete. Primary-focus identifiers are 1300 and identifiers with any
citation are 2088. All 2551 prior ordinary/index records and the 99 compiler,
38 HDL, 18 command-line and 1082 guest records are retained. Guests have 1501
unmeasured inputs: 1498 additions and three revised originals (1402 simulation/
99 elaboration). Human review, scope/denominator approval and original M1–M4
targets remain open.

## Ninety-sixth thin-area expansion: TLM declaration scopes and nominal types

Four new M2 runtime inputs cover generated TLM implementation classes in two
lexical packages: blocking put with int data and nonblocking get with original
class handles. Each package uses the same _shared96 and plain96 suffixes;
owner-component construction and selected call order reverse between inputs. Bound ordinary ports use
default/indexed interface views and retain the selected imp and parent.
[The declaration-scope FAQ](faq.md#tlm-declaration-scopes-and-callback-overview)
explains the class names, observations and remaining interpretation questions.

All four inputs build and exit zero at seed 1, but a cross-package cast between
same-name parameterized generated classes succeeds unexpectedly. Cross-suffix
casts are rejected as expected, and all selected routing, argument/history,
readiness, successful handle/data, later-call and peer observations match.
Those matching rows do not pass a complete differing input or separately pass
the child declaration duties. No input has a seed-73 record or a fixed-release
oracle tag. The nominal-type expectation remains unchanged.

The original three expected rows are retained. A fresh observer adds separate
package/suffix cast results without short-circuiting either check; current
fingerprints have fresh build/runtime evidence. An independent original
no-UVM language probe observes same=1, package=1, name=0, plain_package=0,
plain_name=0, whereas package=0 was expected. The selected failure concerns
parameterized same-name classes across packages; different names and plain
classes match their controls. This supplies no separate canonical test, guest
measurement, original seed-73 result or library-only cause attribution.

One B.5 namespace duty is appended, and two existing child declaration duties
gain two reviewed links each without changing their definitions, conditions,
expectations, limitations or AI review. B.2 is individually assessed as a
structural family title. B.2.1 is contextual factory-infrastructure guidance
with a should-use recommendation, not a prohibition of equivalent manual
infrastructure. B.4 remains unassessed: its registry-base wording conflicts
with the explicit callback-object/CB base rules and is not silently classified.
The generic interface-imp macro name in B.5 denotes a family placeholder;
only the concrete child-generated names are used, without an invented separator.

There are 4054 AI duties, 2533 directly linked tests, fifty-four control-only
tests and 154 control-linked tests. Inventory is 2057 partial/424 assessed/
26 unassessed. Annex B is 134/9/1, with 256 duties and 225 primary tests
(221 simulation/four elaboration). Primary-focus identifiers are 1301 and
identifiers with any citation are 2089. All 4053 prior requirement definitions
and reviews remain, with 4051 whole objects unchanged and only two link-list
extensions; 422 prior assessments, 2583 index/ordinary records and the 99
compiler, 38 HDL, 18 command-line and 1082 guest records are retained.
The previous 418 known cases are unchanged; four new runtime differences
bring the total to 422. Guests have 1505 unmeasured inputs: 1502 additions
and three revised originals (1406 simulation/99 elaboration). All partial
contracts, original M1–M4 targets, human review and scope/denominator approval
remain open.

## Ninety-seventh thin-area expansion: API random stability

Six new M1 runtime inputs check the random-stability obligation in 1.4.6
for selected calls that execute no user code: string splitting, conversion to
an original enum, and inherited object-name queries without user overrides.
The original helper compares 24 future caller draws with a no-UVM-call replay
from the same saved state; object queries also compare 24 successful receiver
randomizations of two unconstrained fields. User construction and optional
warmup precede the snapshots. Cold 24-call and warmed 48-call histories use
different call orders. Actual API values and call counts are checked too;
failed enum conversion does not constrain the undocumented ref output.
The [random-state FAQ](faq.md#random-state-and-api-applicability) explains
the eligibility conditions and the relative oracle.

All six original proof inputs and six final tagged inputs build successfully
and match seeds 1/73 with exit 0. The final records have six build logs and
twelve runtime logs. No fixed numeric random sequence, opaque-state string
format or cross-simulator RNG identity is required. Finite matching histories
do not establish every state, every API or calls that execute user code.

Three AI partial duties are added for 1.4.6 without classifying any identifier
away. The new u01 directory follows that primary citation and counts toward
M1 by its subject; API-specific clauses remain supporting citations. Root 1
now has two partial identifiers, four duties, six primary tests and nine
unassessed identifiers. Its context scope is retained and does not remove
these operational requirements. There are 22 primary-focus roots/directories.

The ledger has 4057 AI duties, 2539 directly linked tests, 54 control-only
tests and 154 control-linked tests. The catalog has 2058 partial, 424 assessed
and 25 unassessed identifiers; 1302 have primary tests and 2090 have some
citation. All 4054 previous requirement objects, 424 assessments and 2587
index/ordinary records remain unchanged. Compiler 99, HDL 38, command-line 18
and guest 1082 records remain byte-identical and input-compatible. The earlier
422 known differences are preserved. Guests have 1511 unmeasured inputs:
1508 additions plus three revised originals, with 1412 simulation and 99
elaboration inputs. No simulator implementation source or commercial result
was used. All partial applicability, original milestone targets, human review
and scope/denominator approval remain open.

## Ninety-eighth thin-area expansion: Boolean returns and model context

Eight new M3 runtime inputs apply 1.4.2's Boolean return convention to
model predicates that describe their true condition: block lock state and
register, memory and implemented virtual-register map membership. Raw numeric
returns check literal 1 for the stated condition and 0 for its valid opposite.
Two lock histories include recursive lock, unlock, relock and an independent
peer tree with real maps/registers. Membership histories start absent, add
selected/peer mappings, add a second selected mapping and repeat after lock.
Construction/selection are reversed; virtual arrays use static and dynamic
implementation in separate memories. No null or unimplemented handle is
queried. [The return-value FAQ](faq.md#boolean-return-conventions-and-model-context)
explains the implied branch and the model-only scope.

All eight final tagged inputs match seeds 1/73 with exit 0, with eight current
build logs and sixteen runtime logs. Four initial auxiliary field-configure
citations were corrected to 18.5.3.2 before this fresh final measurement;
test bodies and expectations are unchanged. The initial runtime records and
their original 18 input files are archived with provisional metadata, rather
than silently relabeled as valid current input identities.
Header changes also alter input fingerprints, so [evidence assembly](results.md#evidence-assembly)
explains why a corrected header needs a compatible new record.

Four partial duties are added for 1.4.2. Their primary citation places these
inputs in u01, while their register-model subject counts toward M3. The older
u01 random-stability inputs remain M1. Root 1 now has three partial identifiers,
eight duties, fourteen primary tests and eight unassessed identifiers; its
context scope remains unchanged and does not exclude operational duties.

The individually read chapter 18 parent describes typical model composition
and receives a contextual assessment tied to existing containment/hierarchy
duties. It adds no new independent algorithm or fixed model shape. Chapter 18
is now 393 partial/63 assessed/0 unassessed; its partial duties and the whole
register-layer target remain open, as [Q377](faq.md#q377-does-classifying-the-chapter-18-overview-complete-the-register-layer)
explains. No child coverage is automatically rolled up to its parent.

The ledger has 4061 AI duties and 2547 directly linked tests, with 54 control-only
and 154 control-linked tests. The catalog has 2059 partial, 425 assessed and
23 unassessed identifiers; 1303 have primary tests and 2091 have any citation.
All 4057 previous requirement objects, 424 assessments and 2593 index/ordinary
records are preserved. Compiler 99, HDL 38, command-line 18 and guest 1082
records remain byte-identical and input-compatible. Existing 422 known cases
are unchanged. Guests have 1519 unmeasured inputs: 1516 additions and three
revised originals, with 1420 simulation and 99 elaboration inputs. No simulator
implementation source or commercial result was used. All remaining applicability,
original M1-M4 targets, human review and scope/denominator approval remain open.

## Ninety-ninth thin-area expansion: inherited APIs and documented overrides

Twelve new runtime profiles apply 1.4.3 to inherited APIs: four M1,
four M2 and four M3 inputs. Original bridge/leaf classes over transactions,
callbacks, sequence items, components, registers and memories override only
constructors. Object, bridge and leaf views observe supplied names, stable
and distinct lifetime IDs, explicit transaction IDs, callback enable state
and model shape. Two construction/selection histories change selected/peer
names through different static views. No exact immediate-parent layout,
numeric instance ID, ID ordering or concrete type-name string is required.
[The inheritance FAQ](faq.md#inherited-apis-and-documented-overrides) explains
the ancestor views and the explicitly documented component full-name override.

Ten final tagged profiles build and match seeds 1/73 with exit 0. Two unchanged
qualified component profiles build and exit 0 at seed 1, but changed-name and
full-name observations differ; initial observations and ID/parent checks match.
No seed-73 result is recorded for those two cases. Their expected inherited
setter semantics remain unchanged: 5.3.4.1 applies through 1.4.3, while 13.1
documents the separate full-name override but no alternate set_name contract.
The profile does not infer a library-only cause, child-dictionary reindexing
or a fixed implicit-root spelling. Matching ID/parent rows do not pass the
whole case. The current selection has twelve build and twenty-two runtime
logs; the two known records retain their exact original input identities,
and ten tagged headers were freshly measured under [the reuse rules](results.md#evidence-assembly).

Six partial duties are added for 1.4.3; all 4061 previous whole requirement
objects, 425 assessments and 2601 index/ordinary records are retained.
Root 1 now has four partial identifiers, fourteen duties, twenty-six primary
tests and seven unassessed identifiers, with its context scope unchanged.
The catalog has 2060 partial, 425 assessed and 22 unassessed identifiers;
1304 have primary tests and 2092 have any citation. All 4067 AI duties have
direct links to 2559 tests; 54 tests have only controls and 154 have control
links. No human review or scope/denominator approval is recorded.

The printed callback/registry bases alone do not prove a contradiction,
because 1.4.3 permits intermediate ancestors. B.4 remains unassessed: the
ordinary callback-object profiles do not settle that overview's literal
registry wording or justify classifying it away. [Q380](faq.md#q380-do-the-callback-and-registry-base-descriptions-prove-a-contradiction)
records the unresolved relationship.

The earlier 422 known records remain unchanged; the two new component profiles
bring the current total to 424. Compiler 99, HDL 38, command-line 18 and guest
1082 records remain byte-identical and input-compatible. Guests have 1531
unmeasured inputs: 1528 additions and three revised originals, with 1432
simulation and 99 elaboration inputs. No simulator implementation source or
commercial result was used. Every remaining partial applicability condition
and original M1-M4 target stays in the completion audit.

## Hundredth thin-area expansion: deprecation context and current APIs

The hundredth expansion adds fourteen M1 runtime inputs: eight current
transaction-parent profiles, four byte-separator split profiles and two ordinary
command-line singleton state profiles. Two live parent recordings, two children
and one repeated child exercise omitted/zero and selected nonzero parent
handles. Original database/stream/recorder hooks observe a typed relation and
recording before the begin hook and named event; endpoint pairs are unordered,
with no fixed lhs/rhs role, numeric handle, link name or exact link count.
The [parent-profile FAQ](faq.md#q383-how-are-transaction-parent-links-observed)
explains the observations and remaining conditions.

Split profiles use colon, space, 0x80 and 0xff through mixed, all-separator,
no-match and empty inputs with a reused caller queue. Singleton callers share
identity and explicitly changed report verbosity, while an independent peer
is unchanged; ordinary no-DPI success does not establish argument parsing or
replace the separate command-line backend evidence.

The fourteen final tagged inputs match seeds 1/73 with exit 0. Current evidence
retains fourteen build logs and twenty-eight runtime logs. Initial include-path
and reserved-helper-name errors were fixture preparation failures, corrected
without changing expectations; their original inputs/logs remain archived,
and are not product-known differences or current-input passes.

Seven partial duties are appended while all 4067 previous whole requirements,
425 assessments and 2613 index/ordinary records are retained. Nine individually
read normative annex H identifiers gain two structural and seven contextual
assessments. Each rationale distinguishes removed-standard constructs from
forbidden implementation extensions and links current operational duties where
appropriate; [the deprecation FAQ](faq.md#q382-does-normative-annex-h-require-rejecting-deprecated-apis)
explains why no legacy absence test or scope approval is inferred.
H remains deferred with 0 partial/9 assessed/0 unassessed identifiers and no
primary tests. Current API profiles stay under 5.4.2.4/F.3.3.2/G.1.2; no
deprecated-API macro or old API alias is introduced.

The ledger has 4074 AI duties and 2573 directly linked tests; 54 tests remain
control-only and 154 have control links. The catalog is 2060 partial/434 assessed/
13 unassessed, with 1306 primary-focus and 2093 referenced identifiers. The
candidate primary census is 1179 zero/771 below-target/532 at-least-target.
The earlier 424 known cases are unchanged. Compiler 99/HDL 38/command-line 18/
guest 1082 evidence is byte-identical and input-compatible; 1545 guest inputs
are unmeasured: 1542 additions and 3 revised originals (1446 simulation/99
elaboration). No simulator implementation source or commercial result was used.
All partial applicability and original M1-M4 targets, human review and
scope/denominator approval remain open.

## 101st thin-area expansion: name case and interpreting conventions

The 101st expansion adds twelve runtime profiles with primary clause 1.4:
four M1, two M2 and six M3 inputs under u01. Names differing only in ASCII
case exercise component queries and enumeration, typed pool key changes,
inactive sequence paths, block register/memory queries and register field
lookup. Component membership/iteration accepts any unspecified order, while
field enumeration keeps its explicit LSB-to-MSB order; [the ordering FAQ](faq.md#q387-does-144-allow-arbitrary-result-order)
explains that distinction.

Six final tagged component/pool/memory inputs match seeds 1/73 with exit 0.
Four register/field inputs retain pre-lock name misses at seed 1; their locked
rows match without passing the whole fixtures. Two refined sequence inputs
retain a qualified detached-root expectation: path and parent-null flags match,
while root-self and root-name flags differ. Earlier stages and identity flags
match. All six known inputs build and exit 0 at seed 1, without seed 73;
[the root interpretation](faq.md#q389-how-is-the-detached-sequence-root-expectation-qualified)
is not a case-folding or library-only defect attribution.

The original four sequence observation rows remain unchanged. Supporting root
definitions were cited and one independently fixed diagnostic row was added
before measuring the two refined identities; the original 29 input files and
initial logs are archived, not relabeled as refined evidence. Current selection
retains twelve build and eighteen runtime logs: six freshly measured tagged
inputs, four unchanged pretag model inputs and two refined sequence inputs.

Eight partial duties are appended while all 4074 previous whole requirements,
434 assessments and 2627 index/ordinary records are retained. Eleven individually
read front-matter identifiers receive one structural and ten contextual
assessments. Each rationale identifies its own scope, purpose, modal words,
meta-syntax, order permission, language reference, definitions or class-role
context; no heading-name rule or bulk semantic exclusion is used.
The [front-matter FAQ](faq.md#q386-what-remains-after-assessing-front-matter)
explains why this does not complete those API contracts.

The ledger has 4082 AI duties and 2585 directly linked tests; 54 tests remain
control-only and 154 have control links. The catalog is 2061 partial/445 assessed/
1 unassessed, with 1307 primary-focus and 2095 referenced identifiers. Candidate
primary census remains 1179 zero/771 below-target/532 at-least-target. Root 1
has 5 partial/6 assessed/0 unassessed identifiers, 20 duties and 38 primary tests;
roots 1-4 keep context scope and H remains deferred. B.4 is still unassessed.
The earlier 424 known inputs are unchanged; current known count is 430.
Compiler 99/HDL 38/command-line 18/guest 1082 evidence is byte-identical and
input-compatible; 1557 guest inputs remain unmeasured: 1554 additions and three
revised originals (1458 simulation/99 elaboration). No simulator implementation
source or commercial result was used. All partial applicability and original
M1-M4 targets, human review and scope/denominator approval remain open.

## 102nd thin-area expansion: named callbacks and the zero-unassessed checkpoint

The 102nd expansion adds ten M2 profiles with primary clause B.4. Eight
operational inputs combine named callback addition, explicit disable/enable,
deletion while disabled and re-addition through implicit or external-object
macros. Exact and glob names, two branch selections and opposite construction
orders retain per-target membership, placement, reference values and caller
arguments; [the callback FAQ](faq.md#q391-what-do-the-named-callback-lifecycle-profiles-check)
explains the selected conditions. All eight final tagged inputs match seeds
1/73 with exit 0.

Two constructor-free supporting controls test only a selected
registry-below-callback type interpretation. They fail at the typed conversion
assignment during simulation build, without runtime. The initial comments
overstated that relation as necessary: 1.4.3 also permits the opposite
intermediate chain. Comments were clarified and both current inputs rebuilt;
logic and expected lines remain unchanged. These are qualified controls,
not proof of mandatory ancestry, a typo, a contradiction or a library-only
defect; [the type-relation FAQ](faq.md#q392-do-the-type-relation-controls-settle-the-b4-base-wording)
records this boundary.

Three distinct partial duties are added and five existing mappings extended
without duplicating mode, deletion or implicit-argument duties. Fourteen
existing requirement objects were reviewed, including clarification of the
unresolved B.4 wording in limitations; their original links, statements,
conditions, expectations and review records remain. All 445 individual
assessments and 2639 prior index/ordinary records are retained. The new total
is 4085 AI duties, 2593 directly linked tests, 56 control-only tests and 156
control-linked tests. Human review and scope/denominator approval remain
unrecorded.

The catalog is 2062 partial/445 assessed/0 unassessed. B.4 becomes partial
through operational decomposition, with the ancestry issue still open; it is
not classified away. Zero unassessed is one queue checkpoint, while all
partial obligations, applicability conditions and original M1–M4 targets remain
open under [the completion explanation](faq.md#q390-does-zero-unassessed-identifiers-mean-zero-remaining-work).
All 430 earlier known inputs are retained, and ten new inputs remain unmeasured
for guests. Scope, catalog, runners, backends and workflow are unchanged.

## 103rd thin-area expansion: static iterator boundaries and post-exhaustion growth

The 103rd expansion audits six existing static callback-iterator fixtures and
adds eight M1 core-utility profiles under 10.7.2.4.1–.4. Local and null typewide
contexts check empty/all-disabled queues, an unrelated callback family,
derived enabled endpoints and explicit restart after exhaustion; [the boundary
FAQ](faq.md#q394-which-static-callback-boundaries-are-checked) explains the selected observations.
Four distinct absence/growth duties are added and four existing mappings
extended. All original 4085 requirement fields and links, 445 assessments and
2649 index/ordinary records remain. Scope, catalog, runners, backends and
workflow are unchanged.

Six final tagged endpoint/backward inputs match seeds 1/73 with exit 0. Two
forward inputs build and exit 0 at seed 1, but return nonnull after additions
to an exhausted cursor before its required reset. Both after_empty_add and
after_exhausted_add rows differ, while seventeen other rows match. The original
null-until-reset expectations remain; [the exhaustion FAQ](faq.md#q395-why-keep-null-after-an-exhausted-queue-grows)
states this literal reading of the documented contract. No seed-73 result,
unexpected handle identity or library-only cause is inferred, and matching
other rows do not pass either complete input.

The suite is 2657 tests (2558 simulation/99 elaboration): M1 1149 (1068/81),
M2 606 (599/7), M3 902 (891/11). Ordinary evidence is 2223 pass
(2129 runtime/94 compiler rejections) and 434 known (294 runtime/135 builds/
five illegal acceptances). All 432 prior known inputs remain. Guest records
retain 1082 compatible inputs; 1575 are unmeasured, comprising 1572 additions
and three revised originals (1476 simulation/99 elaboration). No new guest
measurement is claimed.

The ledger has 4089 AI duties and 2601 directly linked tests, with 56
control-only and 156 control-linked tests. All three review queues remain
empty, while 2062 identifiers remain partial and 445 assessed. Primary-focus
identifiers rise to 1311, with 2096 referenced; the candidate census is
1175 zero/771 below-target/536 at-least-target. These placement counts do not
complete the partial obligations, applicability conditions or original M1–M4
targets; [the coverage FAQ](faq.md#q397-do-the-new-primary-citations-complete-the-iterator-clauses)
explains the remaining audit. Human review and scope/denominator approval
remain unrecorded.

## 104th thin-area expansion: memory access restrictions and relocation units

The 104th expansion adds ten M3 profiles: six explicit memory-access cases
and four flat byte/word relocation layouts. Access cases distinguish intrinsic
RW/RO policy from RO/WO/RW interface restrictions, with sole/shared membership,
parent-default changes and an independent RW peer. Shared get_access always
names a map; [the access FAQ](faq.md#q398-why-can-memory-rights-and-effective-access-differ)
explains why get_rights is a different contract.

Four final tagged shared-restriction/ROM inputs match seeds 1/73. Two sole-map
inputs build and exit 0 at seed 1 but return RW instead of RO/WO in their three
selected access rows; three peer rows match. Four relocation inputs retain
nonzero-location off/alt_off differences in ten rows each, while address,
peer and unit fields match and five location-zero rows match. All six known
inputs have no seed-73 result, and matching fields do not pass a whole input.
The existing access and location-offset expectations remain unchanged;
[the result FAQ](faq.md#q401-do-passing-shared-or-rom-controls-clear-the-other-differences)
does not infer six defects or a library-only cause.

Relocation uses nonzero root bases, integral one/two-beat locations, a selected
map move, peer reuse of the vacated range, another move and restoration.
The other interface has different units and remains independently observed.
Twenty DIAG104 lookup-coordinate rows are investigative only: no expected
oracle or requirement link is created, and nonzero-root lookup semantics
remain open; [the diagnostic FAQ](faq.md#q400-do-the-lookup-diagnostics-establish-address-lookup-conformance)
explains that boundary. The declared get_addr_unit_bytes API supplies units;
the prose cross-reference does not add a mandatory get_add_unit_bytes alias.

Three distinct map-restriction/unit/isolation duties are added. The intrinsic
ROM mapping gains two links; the existing location-offset duty expands its
conditions/expectations/limitations while preserving all original text and
links. All other original requirement objects, all 445 assessments and all
2657 previous index/ordinary records remain. All 434 prior known inputs remain.
Scope, catalog, runners, backends and workflow are unchanged. The ledger now
has 4092 AI duties and 2611 directly linked tests, with 56 control-only and
156 control-linked tests. The three empty queues do not complete 2062 partial
identifiers, applicability conditions or original M1–M4 targets. Human review
and scope/denominator approval remain unrecorded.

## 105th thin-area expansion: nested transport input handles and live phases

The 105th expansion adds six M2 transport profiles: blocking, forward and
backward routes, each with shared or distinct transaction/delay objects.
An ordinary port, two exports and an imp resolve normally before each route
reenters the same port while its outer call remains active. Two successive
rounds distinguish original-object mutations, endpoint-local handle rebinding,
replacement-object changes and unselected peers; [the input-handle FAQ](faq.md#q402-does-a-delay-reference-mean-an-endpoint-can-replace-the-callers-handle)
explains the prototype-based interpretation.

All six final tagged inputs match seeds 1/73. Four nonblocking profiles read
custom phase class properties before their calls return, observing live ref
updates and independent outer/inner phases through the real forwarding path.
Nested UPDATED and outer COMPLETED are chosen endpoint results, not a
prescribed protocol algorithm. Blocking calls use explicit waits; nonblocking
calls return without advancing simulation time. [The phase FAQ](faq.md#q403-why-read-the-callers-phase-before-the-transport-call-returns)
explains why a final value alone would not establish a live reference.

The initial six builds stopped because the new headers incorrectly prefixed
the helper's files entry with @. Removing that prefix fixes fixture setup;
all original expected rows and the helper remain unchanged. Original inputs
and build logs are retained separately, and all six corrected inputs were
measured afresh, then measured again after their reproduction tags changed.
No initial build rejection is counted as a simulator/library defect.

Two distinct input-binding/live-phase duties are added. All 4092 previous
requirement objects, 445 assessments, 2667 old index/ordinary records and
440 known inputs remain unchanged. Scope, catalog, runners, backends and
workflow are unchanged. The ledger has 4094 AI duties and 2617 directly linked
tests, with 56 control-only and 156 control-linked tests. Guests retain the
same compatible 1082 records; 1591 current inputs are unmeasured. These
synchronous same-direction calls do not establish simultaneous-process safety,
cross-direction/socket behavior, lifetime ownership or full base-protocol
coverage, as explained in [the reentry FAQ](faq.md#q404-do-the-six-matching-profiles-complete-tlm-2-or-prove-concurrent-safety).
All 2062 partial identifiers, applicability conditions and original M1–M4
targets remain open despite the three empty queues. Human review and
scope/denominator approval remain unrecorded.

## 106th thin-area expansion: pending objection cancellation and net counts

The 106th expansion adds twelve M1 pending-objection profiles and reviews
one original citation. New cases cross drain/callback stage, a raise from the
same object or a descendant, and new counts equal to, greater than or fewer
than the pending drop. Two completed rounds use a gate/leaf/ancestor hierarchy,
a separate peer branch holding four and an independent objection holding seven.
The selected waits use the printed objection or registered callback tasks;
[the cancellation FAQ](faq.md#q405-what-is-added-beyond-re-raising-during-drain)
explains why cancellation during all_dropped is a separate condition.

All twelve final tagged new inputs match seeds 1/73, and the revised original
also matches both seeds with its unchanged body and two expected rows. Counts
remain held after the canceled gate is released, then final drops complete a
fresh cycle. For nonnegative compensation, the ancestor raise amount is R-D;
for negative compensation, public totals supply the oracle while eight DIAG106
hook rows per seed are investigative only, with no oracle or requirement link.
[The net-count FAQ](faq.md#q406-what-is-asserted-when-the-new-count-is-smaller-than-the-pending-drop)
separates these state obligations from unspecified compensation-hook details.

The blocking task shapes are objection all_dropped and registered all_dropped,
not a delayed component task. The separately retained 13.1.6.3 printed-function
input remains a known build difference; [the declaration FAQ](faq.md#q407-do-the-task-gates-resolve-the-components-printed-function-declaration)
keeps that conflict visible. No private process/counter, callback-tail kill,
exact delta order, concurrent raises, mode-zero completeness or complete
objection protocol is inferred.

One net-propagation duty is added and the stable cancellation duty expands its
applicability while retaining all original text and links. The other 4093 old
requirement objects and all 445 assessments remain unchanged. The original
reraise fixture's description/primary citation is corrected from the unused
get_drain_time clause to drop_objection. Its old input is archived; 2672 other
ordinary/index records remain unchanged and the revised input is freshly
measured. All 440 prior known inputs remain. Scope, catalog, runners, backends
and workflow are unchanged.

The ledger has 4095 AI duties and 2629 directly linked tests, with 56
control-only and 156 control-linked tests. Guests retain 1081 compatible
records after filtering the revised original, leaving 1604 current inputs
unmeasured. Ghost retains 206 pass/875 fail per seed and kirimasim retains
1072 unsupported/nine failures. These smaller guest totals are compatibility
filtering, not a new measurement or improvement; [the citation FAQ](faq.md#q408-does-the-citation-repair-improve-guest-results-or-prove-clause-coverage)
explains the input identity change. The primary census is 1173 zero, 771
below-target and 538 at least two; primary citations do not prove independent
or complete obligation coverage. All 2062 partial identifiers, applicability
conditions and original M1–M4 targets remain open despite three empty queues.
Human review and scope/denominator approval remain unrecorded.

## 107th thin-area expansion: direct physical-address translation

The 107th expansion adds sixteen M3 direct physical-address translation
profiles. They cross empty and independently populated maps with flat normal
byte/word addressing and both endian orders, byte-addressed little-endian
child4/root2 and child2/root4 hierarchies, and flat little/big FIFO maps.
Queries reuse a prefilled result array at changing lengths and repeat the
original query. Non-FIFO cases also query nonzero memory-entry indices;
[the direct-query FAQ](faq.md#q409-what-does-a-direct-map-query-add-beyond-register-address-queries)
explains the distinction from register and memory wrapper APIs.

All sixteen build and run but differ at seed1; none has a seed73 result or a
new fixed-release tag. Observed full-beat return widths are zero instead of the
required two or four. Nonzero entry origins and selected hierarchy width/list
observations also differ. Empty and populated variants keep the same oracle;
[the setup FAQ](faq.md#q410-do-the-populated-variants-make-registration-a-translation-precondition)
explains why population is not a new prerequisite or a claimed remedy.
Four hierarchy inputs stop with a null-dereference diagnostic at the first nonzero-entry query, so their later expected rows are unobserved. The twelve flat inputs exit normally. No simulator-versus-library cause is inferred from these observations.

Two six-byte entry0 probes assert the two-address list but leave the single
partial-transfer return value diagnostic-only. DIAG107 has one row in each
of those seed1 logs, with no oracle or requirement link; [the partial-width
FAQ](faq.md#q411-why-is-the-partial-transfer-return-value-diagnostic-only)
records the unresolved reading. No bus transfer, packing, RTL timing,
nonzero FIFO-entry stride, mixed-endian hierarchy, hierarchical word-unit
resolution or arbitrary sub-bus entry rounding is certified.

One memory-entry-index duty is added; the stable data-order/width and
narrowest-width duties retain their original text and links while expanding
applicability. The other 4093 old requirement objects, all 445 assessments,
all 2685 old ordinary/index records and all 440 old known inputs remain
unchanged. Initial builds stopped at a conditional null expression in the
observer; a typed expected-parent variable repairs that fixture without
changing expectations. Initial inputs/logs remain archived and excluded.
The sixteen repaired inputs are freshly measured, not reused from those logs.

There are 2701 tests, 4096 AI duty drafts and 2645 directly linked tests,
with 56 control-only and 156 control-linked tests. Ordinary results are
2245 pass (2151 runtime at both seeds, 94 compiler rejections) and 456 known
(316 runtime seed1, 135 simulation build failures, five illegal acceptances).
Guest records remain byte-identical at 1081 compatible inputs, with 1620
unmeasured (1616 additions and four revised originals). No guest rerun or
new filtering is claimed. Scope, catalog, runners, backends and CI selection
are unchanged. All 2062 partial identifiers, applicability conditions and
original M1–M4 targets remain open despite three empty queues; human review
and scope/denominator approval remain unrecorded.

## 108th thin-area expansion: base recording suppression and driver marks

The 108th expansion adds four M2 recording-disable profiles through the
actual sequencer base API, crossing pull/push traffic and omitted/explicit
driver transaction marks. Each case connects independent selected and peer
sequencers, each with one actual request. Disable is called twice before
worker start and before the gated pull driver's first request; [the effect
FAQ](faq.md#q413-what-do-the-recording-disable-profiles-add-beyond-a-flag-query)
explains why observed traffic and marks add evidence beyond a state query.

All four final tagged inputs match seeds1/73. Without driver marks, selected
begin/end timestamps retain their captured values and neither named event
callback runs. With explicit component begin/end calls, each event callback
runs once at the captured driver mark and transaction times match. Real
original request handles arrive, both producers remain blocked while driver
returns are gated, and both complete after release. Per-driver gates avoid
assuming a relative delivery time or sibling callback order.

Peer begin/end counts produce four DIAG108 rows per seed, eight current rows
in total, with no oracle or requirement link. Peer traffic is checked, but
those diagnostics do not certify default push recording semantics; [the peer
FAQ](faq.md#q414-why-are-peer-event-counts-diagnostic-only)
records the distinction. The separately known printed 15.3.2.23 query input
remains unchanged; no alternate query name is substituted.

Five stable duties expand applicability: sequencer-base disable, transaction
zero/default-time begin/end and their named event notifications. Their old
text and links remain, and all 4091 other old requirement objects and 445
assessments are identical. No per-profile obligation duplicates are added;
[the mapping FAQ](faq.md#q415-why-extend-five-existing-duties-instead-of-adding-four-requirements)
explains the unchanged 4096-draft count. All 2701 old ordinary/index records and
456 known inputs remain. Initial nongated inputs matched both seeds but are
archived and excluded after strengthening the observer; all four gated inputs
were remeasured before tagging. Two pull-header citations were corrected
before any native run, with expectations unchanged throughout.

The suite has 2705 tests, 2649 directly linked tests, 56 control-only and 156
control-linked tests. Ordinary results are 2249 pass (2155 runtime both seeds,
94 compiler rejections) and 456 known (316 runtime seed1, 135 builds,five illegal
acceptances). Guests retain 1081 byte-identical compatible records; 1624 inputs
are unmeasured (1620 additions, four revised originals), with no rerun or new
filter. Primary census is 1172 zero, 771 below-target, 539 at least two; the new
primary focus does not certify independent coverage. All 2062 partial
identifiers, applicability conditions and original targets remain open.
Human review and scope/denominator approval remain unrecorded.

## 109th thin-area expansion: automatically recorded request properties

The 109th expansion adds four M2 automatic-recording property profiles:
pull/push traffic with the selected sequencer in default or disabled mode,
and an independent peer kept in default mode. Component recording, explicit
transaction streams and the original global/component backend are enabled
before first requests. Stable selected/peer properties 41/97 pass through the
actual request's custom record hook and the recorder's integer-field hook;
[the property FAQ](faq.md#q416-what-do-the-property-profiles-add-beyond-transaction-marks)
explains the observable path.

All four final tagged inputs match seeds1/73. Each non-disabled request has
custom-hook and property-field evidence; disabling the selected instance
suppresses both while peer data still records. Driver gates retain original
request identity and completion semantics. Neither driver nor coordinator
records an item or explicitly begins/ends its transaction, so actual library
recording supplies the data observations. Only presence and declared values,
valid bits, size32 and UVM_DEC are checked. Default object-record recursion and
user-hook behavior remain in the inherited recorder implementation.

Exact hook/stream/open/close/free totals produce four DIAG109 rows per seed,
eight current rows in total, without an oracle or requirement link; [the
count FAQ](faq.md#q417-why-check-recording-presence-rather-than-exact-counts-or-times)
explains the boundary. Stable data avoids a mutation-snapshot assumption.
No stream naming, database format, handle encoding, event count/timestamp,
mid-item toggle, arbitrary pipeline or multi-request push claim is made.
This explicitly enabled storage condition does not resolve all defaults.

One automatic-property duty is added and the stable base-disable duty gains
two enabled-backend profiles while retaining its original text and links.
All 4095 other old requirement objects, 445 assessments, 2705 old ordinary/index
records and 456 known inputs are unchanged. Metadata comment widths and actual
supporting record-object/default-policy citations were completed before any
native run. Initial matching pretag/tagged batches are archived after moving
the setup-state observation before disable, avoiding an extra getter-state
preservation postcondition. Current inputs are freshly measured and all
expected files remain unchanged.
No implementation source or commercial result supplies an expectation.

There are 2709 tests and 4097 AI duties, all with direct links to 2653 tests;
56 remain control-only and 156 control-linked. Ordinary results are 2253 pass
(2159 runtime at both seeds, 94 compiler rejections) and 456 known (316 runtime
seed1, 135 builds, five illegal acceptances). Guests retain 1081 byte-identical
compatible records; 1628 inputs are unmeasured (1624 additions, four revised
originals), with no rerun or new filtering. Primary census stays 1172 zero,
771 below-target, 539 at least two. All 2062 partial identifiers, applicability
conditions and original milestone targets remain open; human review and
scope/denominator approval remain unrecorded.

## 110th thin-area expansion: event wait delta and scheduler regions

Reader guidance is also expanded across eleven English/Japanese guide pairs, with short explanations beside ambiguous counts and commands, linked code-notation terms and preserved historical checkpoints; [the reading guide](reading-guide.md) provides the entry points.

The 110th expansion adds six M1 event-wait profiles: wait_on/wait_off with
the delta argument omitted, explicitly zero or explicitly one. They call the
actual event methods in two reuse rounds, with an already blocked default
waiter, a later controlled release of an unsatisfied wait and an independent
peer event. [The delta FAQ](faq.md#q419-what-do-the-event-delta-profiles-add)
explains the three argument forms.

An original no-wait task checks the SystemVerilog deferred-child premise.
A fresh fork/join_none child cannot start until its parent blocks or ends:
it must remain pending across an already-satisfied omitted/zero call and run
across an explicit-one call. Both time and realtime must remain unchanged.
A separate module process queues a real NBA update in Active before the
tested call; that update must still be pending at return and visible after
a positive-time drain. These are observations of yielding and pre-NBA return,
not a count of every consecutive #0 control; [the scheduler-witness FAQ](faq.md#q420-why-use-both-a-deferred-child-and-a-pending-nba)
explains the limits. The fixture inserts no #0 workaround.

All six final tagged inputs match seeds 1/73. Each initially unsatisfied wait
remains blocked until its controlled trigger/reset and returns at that
transition's time, while the peer remains waiting until its own reset.
Existing ready-waiter completion order is investigative for every argument:
four DIAG110 rows per case per seed, 48 current rows in total, have no oracle
or requirement link. The delta sentence's scope after an initially
unsatisfied wait still needs review; no stronger waiter-completion ordering
is inferred from the printed opportunity to resume.

The earlier six pretag and six tagged inputs also matched, but lacked the
NBA-region witness. They are archived under
`out/thin-one-hundred-tenth-before-region-witness/` and are not current evidence.
The region review strengthened the independently derived expectation and
removed the earlier ready-waiter completion assertion before new measurement.
The current pretag and final batches each match all six cases at both seeds;
only the oracle tag changes between those current batches.

Two new already-satisfied delta-yield duties and two prefix-preserved
persistence/reset extensions produce 4099 AI duties. The other 4095 old
requirements and all 445 assessments are unchanged. All 2709 old ordinary
and index records, all 456 known inputs and both backend subsets are retained.
There are 2259 ordinary matches: 2165 runtime inputs at both seeds and 94
expected compiler rejections. No guest run or filter is added: 1081 compatible
records remain byte-identical and 1634 inputs are unmeasured, comprising
1630 additions and four revised originals (1535 simulation, 99 elaboration).

Chapter 10 still has 87 partial/29 assessed/0 unassessed identifiers, with
169 duties and 140 primary-focus tests. Across the catalog, 1315 identifiers
have primary tests; candidates are 1171 zero/770 below target/541 at least two.
The suite has 2062 partial/445 assessed/0 unassessed identifiers and 2659
directly linked tests, with 56 control-only tests. Scope, denominator and
human review remain unapproved/unrecorded. Exact consecutive-delta counts,+post-blocking delta applicability, event callbacks, waiter-count/reset and
kill/cancel combinations, full event contracts and original milestone targets
remain open; [the completion FAQ](faq.md#q421-do-the-six-matching-event-profiles-complete-the-clauses)
distinguishes this progress from completion.

## 111th thin-area expansion: cancellation across wait styles and reuse

The 111th expansion adds four M1 cancellation/count profiles, one for each of
wait_trigger, wait_ptrigger, wait_on and wait_off. Three callers are held on
one event; two selected process handles are killed and canceled in turn,
leaving one real survivor. [The cancellation FAQ](faq.md#q422-what-do-the-four-cancellation-profiles-add)
connects that setup to the count oracle.

Counts must progress 3 to 2 to 1 after the explicit kill/cancel pairs and to
0 after the survivor's controlled trigger/reset. No count is sampled between
kill and cancel. The terminated callers must not return, and a peer event
retains its own single waiter until independently released. The same subject
is reused for two rounds. Positive-time barriers establish blocking and
avoid relying on persistent-trigger behavior in the earlier trigger's slice;
[the reuse FAQ](faq.md#q423-why-check-onoff-waits-and-reuse-the-same-event)
explains these premises.

All four final tagged inputs match seeds 1/73. Two stable cancellation and
actual-waiter-count duties receive direct links and prefix-preserved
conditions/limitations; there is no new duty merely for a profile. The other
4097 old requirement objects, all 445 assessments and all 2715 old ordinary/
index records are unchanged. Existing mixed-reset and wakeup-reset cases
remain known under their own conditions; these profiles do not reset a
selected event while its remaining callers are blocked, except the reset
that deliberately releases off-state waiters.

The suite now has 2719 tests (2620 simulation/99 elaboration), 4099 AI duties
and 2663 directly linked tests, with 56 control-only tests. Ordinary matches
are 2263: 2169 runtime inputs at both seeds and 94 compiler rejections.
All 456 known inputs and both backend subsets remain. No guest run/filter
is added: 1081 compatible records remain byte-identical, with 1638 unmeasured
inputs (1634 additions and four revised originals; 1539 simulation/99 elaboration).

Chapter 10 retains 87 partial/29 assessed/0 unassessed identifiers and 169
duties; primary-focus tests rise to 144. Candidate census is 1171 zero/768
below target/543 at least two, with 1315 primary-focused identifiers overall.
All 2062 partial identifiers, actual remaining applicability, original
milestone targets, human review and scope/denominator approval remain open.
Zero-count/redundant/live cancellation, suspension/resumption, otherwise
activated callers, callback cancellation and concurrent reset are not
certified; [the completion FAQ](faq.md#q424-do-the-cancellation-matches-complete-the-event-contracts)
explains why three empty queues do not complete the goal.

## 112th thin-area expansion: independent unpack and qualified setter observations

The 112th expansion adds four M2 payload-unpack profiles: plain/observed
targets crossed with empty/nonempty data. An original public packer writer
supplies the listed fields using their declared widths, independently of
payload do_pack output or raw endian representation. Two rounds reuse the
target with different incoming addresses/bytes and a retained extension;
[the unpack FAQ](faq.md#q425-what-do-the-independent-unpack-streams-check)
explains the input and active-prefix boundary.

The two plain final tagged inputs match seeds 1/73. Both observed inputs
retain known differences at seed 1 with normal exit 0 and no seed 73 result.
All ten other checked rows match: sentinel setup, direct reverse-order setter
calibration, restored scalars/active bytes and extension identity/value/hook
preservation. Neither round captures a first setter visit during actual
inherited do_unpack, so the two required trace rows differ. A matching value
row does not pass a whole observed case; [the qualified-reading FAQ](faq.md#q426-why-is-setter-order-qualified-when-field-values-match)
records the interpretation without assigning a simulator/library cause.

The order oracle reads the named setters in 12.3.4.2.5 with the virtual-accessor
declaration in 12.3.4.2.15 and SystemVerilog 8.20 as actual visits in the listed
order, including empty-array setters. That reading still needs review.
Only each setter's first visit and presence are checked; four current DIAG112
rows contain exact invocation counts without an oracle or requirement link.
The observer forwards each public setter to super and never overrides
do_unpack. Direct-call calibration runs before the observation is cleared.

Two duties decompose incoming field values and qualified first-setter order;
one stable extension-preservation duty is extended. The total is 4101 AI
duties, with 4098 other old objects and all 445 assessments unchanged. Plain
profiles are direct for field values and controls for setter order, so roles
overlap:2667 tests have direct links,158 have controls and 56 are control-only.
All 2719 old ordinary/index records and 456 old known inputs remain unchanged.

The suite has 2723 tests (2624 simulation/99 elaboration). Ordinary results
are 2265 matches:2171 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 458:318 runtime seed 1 differences,135 simulation builds and
five accepted illegal designs without runtime. The two backend subsets are
unchanged. No guest run/filter is added:1081 compatible records remain
byte-identical and 1642 inputs are unmeasured (1638 additions/four revised
originals;1543 simulation/99 elaboration).

Chapter 12 retains 169 partial/45 assessed/0 unassessed identifiers, with 328
duties and 204 primary tests. Primary-focused identifiers rise to 1316;
candidates are 1170 zero/768 below target/544 at least two. All 2062 partial
identifiers, actual remaining conditions, original milestone targets,
human review and scope/denominator approval remain open; [the completion FAQ](faq.md#q427-do-the-unpack-profiles-complete-the-payload-clause)
explains why neither mapping nor matching controls completes the goal.

## CI split: changed-input Check and full Regression

A handoff audit on 2026-11-07 found that, of 166 Check runs on `main`, only the
two on 2026-10-31 succeeded and 163 were cancelled. The single workflow ran the
whole tagged selection on every push with `cancel-in-progress`, while pushes
came every 30 to 40 minutes. The one 8-shard [run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42121591333)
that no push superseded reached the 150-minute limit on all eight shards, so
the earlier split had not made the selection fit.

Check now runs the tool, metadata, library and ledger checks and, through
`tools/ci_select.py`, the tagged checks whose recorded inputs changed plus one
canary; it falls back to the canary with a warning when the base is unknown, a
file affecting every result changed or more than 30 checks are affected.
[Regression](../.github/workflows/regression.yml) runs all 2265 tagged checks in
20 disjoint shards (at most 4 concurrent, 360 minutes each) and the 17
command-line checks, manually and weekly, without cancelling a run in progress.
A shared setup action builds or restores Verilator 5.052 and fetches UVM.

Eight new tool unit tests (118 in total) check the changed-input mapping,
fallbacks and exact shard union. Tests, expectations, the ledger, runner
fingerprints and stored evidence are unchanged. The shard count is estimated
from local build times; this entry does not claim a successful hosted Regression.

## 113th thin-area expansion: stale memory-manager descriptors

The 113th expansion adds four M3 memory-manager profiles: a release of all
regions or a region-facade release, crossed with the first or last descriptor in
allocation-call order. Each of two rounds reserves three four-location regions
in a fresh 32-location manager, checks membership without an iterator-order
oracle, reuses the freed range and then releases the saved descriptor again
through the manager; [the stale-descriptor FAQ](faq.md#q428-what-do-the-stale-descriptor-profiles-check)
explains the boundary.

All four inputs match seeds 1/73 before and after tagging; only the `:oracle:`
line changed between the two measurements. 18.12.5.3 requires an error when the
specified region is no longer allocated, and 18.12.7 describes each region
instance as an allocated region. Only the presence of an error is checked; the
DIAG113 report counts are diagnostic. After the invalid call no state of that
manager is inspected; an independently constructed manager supplies the later
reservation checks.

No stale call is made while the same range is reserved again. Whether that
later reservation returns a new descriptor instance is not specified, so such
a call would depend on an unspecified identity. The existing second-release and
foreign-region tests are unchanged.

One new duty covers the stale descriptor after both release paths, and the
region-release duty gains the two region-facade profiles as direct links. The
total is 4102 AI duties, with 4100 other old objects and all 445 assessments
unchanged; 2671 tests have direct links, 158 have controls and 56 are
control-only. All 2723 old ordinary/index records and 458 old known inputs
remain unchanged.

The suite has 2727 tests (2628 simulation/99 elaboration). Ordinary results
are 2269 matches: 2175 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 458: 318 runtime seed 1 differences, 135 simulation builds and
five accepted illegal designs without runtime. The two backend subsets are
unchanged. No guest run/filter is added: 1081 compatible records remain
byte-identical and 1646 inputs are unmeasured (1642 additions/four revised
originals; 1547 simulation/99 elaboration).

Chapter 18 retains 393 partial/63 assessed/0 unassessed identifiers, with 934
duties and 644 primary tests. Primary-focused identifiers remain 1316;
candidates are 1170 zero/768 below target/544 at least two. All 2062 partial
identifiers, actual remaining conditions, original milestone targets,
human review and scope/denominator approval remain open; [the completion FAQ](faq.md#q429-do-the-stale-descriptor-profiles-complete-the-release-contract)
explains why the error matches do not complete the goal.

## Constraint solver in hosted CI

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

## 114th thin-area expansion: stale descriptor sources

The 114th expansion adds four M3 memory-manager profiles that obtain the
stale descriptor from other sources: a request_region descriptor released
through the manager or through its region facade, and the region of a dynamic
virtual-register array implemented with implement or allocate and released with
the virtual-register release method. Each profile keeps an independent peer
reservation, checks membership without an iterator-order oracle, reuses the
freed range and then releases the saved descriptor again through the manager;
[the source FAQ](faq.md#q430-what-do-the-stale-descriptor-source-profiles-add)
explains the boundary.

18.12.5.3 requires an error when the specified region is no longer allocated.
For a virtual-register region, 18.9.1.1.4 and 18.9.1.1.5 direct release through
the virtual-register method instead of the manager; the stale call is made only
after that release has left the array unimplemented, which is a stated
interpretation. Only the presence of an error is checked; the DIAG114 report
counts are diagnostic. After the invalid call no state of that manager, array
or memory is inspected; an independently constructed manager supplies the
later reservation checks.

The first freeze also asserted the region-owner query in the virtual-register
setup row. Both virtual-register inputs differed only there at both seeds,
reproducing the existing [owner known difference](known-differences.md#spec-only-tests);
the request inputs matched. Because that query is outside this duty and is
already asserted by the existing owner test, it became a DIAG114 row while the
getter's descriptor identity stays asserted. Expected files are unchanged. The
first-freeze inputs and batches are archived under
`out/thin-one-hundred-fourteenth-before-owner-split/` and are not current
evidence. The revised inputs match seeds 1/73 before and after tagging; only
the `:oracle:` line changed between those two measurements.

Two new error duties cover the requested and virtual-register sources, a third
covers the virtual-register release leaving a peer allocated, and the
region-release duty gains the requested region-facade profile. The total is
4105 AI duties, with 4101 other old objects and all 445 assessments unchanged;
2675 tests have direct links, 158 have controls and 56 are control-only. All
2727 old ordinary/index records and 458 old known inputs remain unchanged.

The suite has 2731 tests (2632 simulation/99 elaboration). Ordinary results
are 2273 matches: 2179 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 458: 318 runtime seed 1 differences, 135 simulation builds and
five accepted illegal designs without runtime. The two backend subsets are
unchanged. No guest run/filter is added: 1081 compatible records remain
byte-identical and 1650 inputs are unmeasured (1646 additions/four revised
originals; 1551 simulation/99 elaboration).

Chapter 18 retains 393 partial/63 assessed/0 unassessed identifiers, with 937
duties and 648 primary tests. Primary-focused identifiers remain 1316;
candidates are 1170 zero/768 below target/544 at least two. All 2062 partial
identifiers, actual remaining conditions, original milestone targets,
human review and scope/denominator approval remain open; [the completion FAQ](faq.md#q431-do-the-source-profiles-complete-the-stale-descriptor-contract)
explains why the error matches do not complete the goal.

## 115th thin-area expansion: reconfigured memory-manager bounds

The 115th expansion adds four M3 memory-manager profiles for reconfigured
address-space bounds: widening 8..23 to 4..27 or narrowing 4..27 to 8..23,
crossed with explicit reservations or fixed-start policy requests. A region at
12..15 is held throughout. Before the change, locations 4..7 and 24..27 are
probed as controls and released. After it, four locations at each new edge must
be allocatable with exact geometry, the four locations just outside each new
bound must be rejected, and only the held and edge regions remain;
[the reconfiguration FAQ](faq.md#q432-what-do-the-reconfigured-bounds-profiles-check)
explains the boundary.

18.12.4.2 states that reconfiguration modifies the minimum and maximum
addresses of the managed space, while existing tests checked only the returned
configuration, retained regions and mode/locality changes. The request profiles
also record, in pre_randomize of an original policy subclass, that min_offset,
max_offset and len present the new bounds and a four-location length
(18.12.8.2.1, 18.12.8.2.3 and 18.12.8.2.4). Fixed-start policies make the
requests deterministic.

The first freeze did not build: a policy handle used the reserved word
`before`. Only the two handle names changed; expected files, printed rows and
comments are unchanged. The unbuilt inputs and their build record are archived
under `out/thin-one-hundred-fifteenth-before-identifier-fix/` and are not
evidence. The re-frozen inputs match seeds 1/73 before and after tagging; only
the `:oracle:` line changed between those two measurements.

The 112th named-setter question received an AI re-review. The 12.3.4.2.6 note
recommends accessors outside randomization for compatibility with derivations,
which supports the virtual-visit reading, but the note is informative and
12.3.4.2.4 lists getters in the same form. The reading stays qualified, the two
observed profiles stay known, and the duty's limitations record the review.

Four new duties cover reservations, requests and the two policy bounds after
reconfiguration, and the setter-order duty gains the review note. The total is
4109 AI duties, with 4104 other old objects and all 445 assessments unchanged;
2679 tests have direct links, 158 have controls and 56 are control-only. All
2731 old ordinary/index records and 458 old known inputs remain unchanged.

The suite has 2735 tests (2636 simulation/99 elaboration). Ordinary results
are 2277 matches: 2183 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 458: 318 runtime seed 1 differences, 135 simulation builds and
five accepted illegal designs without runtime. The two backend subsets are
unchanged. No guest run/filter is added: 1081 compatible records remain
byte-identical and 1654 inputs are unmeasured (1650 additions/four revised
originals; 1555 simulation/99 elaboration).

Chapter 18 retains 393 partial/63 assessed/0 unassessed identifiers, with 941
duties and 652 primary tests. Primary-focused identifiers remain 1316;
candidates are 1170 zero/768 below target/544 at least two. All 2062 partial
identifiers, actual remaining conditions, original milestone targets,
human review and scope/denominator approval remain open; [the completion FAQ](faq.md#q433-do-the-reconfigured-bounds-profiles-complete-reconfiguration)
explains why matching bounds do not complete the goal.

## First complete hosted Regression

After the fix, [run 42372122368](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42372122368) on db06513 matched all 2273 tagged checks in its 20 shards
at seeds 1/73 and passed the seventeen command-line checks. Each shard took 113
to 199 minutes, within the 360-minute limit. This first complete hosted
Regression result covers that commit; later commits need their own Check or
Regression.

## 116th expansion: RTL integration (external review item 1)

The 116th expansion starts the external review's first item, RTL integration.
Five profiles share an original register-file design, a bus interface with
driver and monitor clocking blocks, and an original UVM environment: a driver
and monitor that obtain the virtual interface from the configuration
database, a register model with an original adapter and optional explicit
predictor, and an analysis-FIFO scoreboard; [the RTL FAQ](faq.md#q434-what-do-the-rtl-integration-profiles-check) explains
each profile.

The profiles check configuration-database delivery of the virtual interface
(C.4.2.2.2), finish_item completion and clocked request timing (14.2.6.3 and
15.2.1.2.1), frontdoor writes and reads through the adapter with
auto-prediction (19.2.1.2.5, 19.2.1.2.6 and 18.2.5.2), explicit prediction and
its register-item port (19.3.2.1 and 19.3.2.2), and analysis-FIFO buffering
(12.2.8.3). Expectations combine the design rules written in the helper with
the cited UVM clauses and the 1800-2023 clocking-block timing. Zero-skew
drives take effect in the Re-NBA region of their clocking event and one-step
inputs sample the value before the edge, so a request is observed on the next
clock and registered read data one clock later. No runner change was needed.

The first freeze did not build: a scoreboard counter used the reserved word
`matches`. Only that identifier changed; expected files, printed rows and
comments are unchanged, and the unbuilt inputs are archived under
`out/thin-one-hundred-sixteenth-before-identifier-fix/`. The re-frozen inputs
match seeds 1/73 before and after tagging; only the `:oracle:` line changed
between those two measurements, and no UVM error or fatal report occurred.

Nine new duties cover these conditions. The total is 4118 AI duties, with all
4109 old objects and 445 assessments unchanged; 2684 tests have direct links,
158 have controls and 56 are control-only. The scoreboard rows of the first
four profiles are fixture sanity checks without links. All 2735 old
ordinary/index records and 458 old known inputs remain unchanged. Milestones
gain one M1 (configuration), two M2 (sequence and TLM) and two M3 (register)
inputs.

The suite has 2740 tests (2641 simulation/99 elaboration). Ordinary results
are 2282 matches: 2188 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 458: 318 runtime seed 1 differences, 135 simulation builds and
five accepted illegal designs without runtime. The two backend subsets are
unchanged. No guest run/filter is added: 1081 compatible records remain
byte-identical and 1659 inputs are unmeasured (1655 additions/four revised
originals; 1560 simulation/99 elaboration).

Primary-focused identifiers rise to 1317; candidates are 1169 zero/769 below
target/544 at least two. All 2062 partial identifiers, actual remaining
conditions, original milestone targets, human review and scope/denominator
approval remain open; [the completion FAQ](faq.md#q435-do-the-rtl-profiles-show-that-a-simulator-runs-real-testbenches)
explains what the matches do and do not show.

## 117th expansion: four-state paths (external review item 2)

The 117th expansion implements the external review's second item, four-state
paths. Seven spec-only fixtures declare `:fourstate: yes` and check paths where
the standard defines the result for X and Z bits: configuration lookups,
typed resources, TLM FIFOs, missing pool and queue entries, field recording
and field-macro copy and clone; [the four-state FAQ](faq.md#q436-what-do-the-four-state-profiles-check) explains each.
Values are compared with case equality, and pool and queue entries follow the
missing-entry values of 1800-2023 Table 7-1 that 11.2.2.4, 11.3.2.4, 11.3.2.8 and
11.3.2.9 cite. [The four-state section](testing.md#four-state-paths) also lists
the paths the standard leaves unspecified, such as comparison, printing and
packing of X and Z bits, which receive no fixture.

The ordinary Verilator runner selects only two-state fixtures, so these
inputs have no Verilator record; a two-state build of them is kept only as a
diagnostic, in which Verilator rejected most tristate constructs. The
combined Verilator evidence retains all 2740 two-state records unchanged. The
field-macro recording check accepts a scoped name ending in the field name,
because the name form is not specified, and does not assert sizes.

Nine new duties cover these conditions. The total is 4127 AI duties, with all
4118 old objects and 445 assessments unchanged; 2691 tests have direct links,
158 have controls and 56 are control-only. All 2740 old ordinary/index records
and 458 old known inputs remain unchanged. Milestones gain six M1 inputs and
one M2 input.

The suite has 2747 tests (2648 simulation/99 elaboration). Ordinary results
are 2282 matches: 2188 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 458: 318 runtime seed 1 differences, 135 simulation builds and
five accepted illegal designs without runtime. Spec-only cases total 465 with
the seven four-state inputs. The two backend subsets are unchanged. No guest
run/filter is added: 1081 compatible records remain byte-identical and 1666
inputs are unmeasured (1662 additions/four revised originals; 1567
simulation/99 elaboration).

Primary-focused identifiers rise to 1318; candidates are 1168 zero/767 below
target/547 at least two. All 2062 partial identifiers, actual remaining
conditions, original milestone targets, human review and scope/denominator
approval remain open; [the measurement FAQ](faq.md#q437-why-are-the-four-state-profiles-unmeasured)
explains why these profiles have no result yet.

## 118th expansion: randomization properties (external review item 3)

The 118th expansion implements the external review's third item,
randomization. Five uB profiles judge macro-driven randomization by
properties rather than values: a class constraint disabled with
constraint_mode after uvm_create; inline constraints and single
randomization over twenty-four uvm_do items with the start, randomize and
finish order; randc cycling over repeated uvm_rand_send of one item; a child
sequence field kept by rand_mode while the other is constrained before
pre_start; and inline-constraint name resolution with local::.
[The randomization FAQ](faq.md#q438-what-do-the-randomization-property-profiles-check) explains each.

The fact check found existing coverage of sequence-library selection, single
inline constraints and macro hook order, so these profiles target the gaps;
`uvm_do_with` is not part of 1800.2-2020, whose B.3.1.4 takes a CONSTRAINTS
argument. Two readings are stated in the duties: an empty inline constraint
does not change a randc variable's constraints, and the macro's CONSTRAINTS
are evaluated as an inline constraint at the macro call. All five inputs
match seeds 1/73 before and after tagging from the first freeze, with no
randomization warning.

Six new duties cover these conditions. The total is 4133 AI duties, with all
4127 old objects and 445 assessments unchanged; 2696 tests have direct links,
158 have controls and 56 are control-only. All 2740 old ordinary records,
2747 old index entries, 458 old known inputs and the seven four-state inputs
remain unchanged. The five inputs count as M2.

The suite has 2752 tests (2653 simulation/99 elaboration). Ordinary results
are 2287 matches: 2193 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 458: 318 runtime seed 1 differences, 135 simulation builds
and five accepted illegal designs without runtime; spec-only cases total 465
with the seven four-state inputs. The two backend subsets are unchanged. No
guest run/filter is added: 1081 compatible records remain byte-identical and
1671 inputs are unmeasured (1667 additions/four revised originals; 1572
simulation/99 elaboration).

Primary-focused identifiers remain 1318; candidates are 1168 zero/766 below
target/548 at least two. All 2062 partial identifiers, actual remaining
conditions, original milestone targets, human review and scope/denominator
approval remain open; [the scope FAQ](faq.md#q439-do-the-randomization-profiles-cover-randomization-completely) explains what remains.

## 119th expansion: DPI configurations (external review item 4)

The 119th expansion implements the external review's fourth item, DPI
configurations. Ordinary fixtures build with UVM_NO_DPI, where uvm_is_match
falls back to SystemVerilog glob matching and regular expressions cannot be
evaluated. A new runner, `tools/run_verilator_regex.py`, rebuilds the 26
two-state fixtures listed in `coverage/regex_dpi_variants.txt` with the pinned
regex DPI and the original command-line VPI bridge, HDL DPI disabled; each
passes a simplified-notation pattern to a matcher, and all 26 match seeds 1/73
in this condition. A first configuration without command-line DPI could not
deliver +UVM_TESTNAME to the five RTL profiles, so the runner enables the
bridge. The fixtures, expected files and stored records are unchanged, and
Regression gains a job for the variants; [the DPI FAQ](faq.md#q440-what-do-the-regex-dpi-variants-and-profiles-check) explains the
condition.

Five new fixtures select the existing command-line condition and check what
1800.2 defines only with regular-expression support: POSIX expressions between
slashes, the simplified plus, star and question mark, literal dots, carets and
dollar signs (F.3.3.1), regular-expression and plus scopes in the
configuration and resource databases, regular-expression and plus component
lookup, and get_arg_matches. Three match both seeds after tagging. Two remain
known, each in one row, with the pinned library identified as the cause after
the oracle was frozen: the glob conversion keeps a leading caret and trailing
dollar sign as anchors, and the default configuration lookup finds field names
exactly; [the known-difference FAQ](faq.md#q441-why-are-two-regular-expression-profiles-known) explains them. The ordinary runner
records the five as unlinked builds.

Eight new duties cover these conditions. The total is 4141 AI duties, with all
4133 old objects and 445 assessments unchanged; 2701 tests have direct links,
158 have controls and 56 are control-only. All 2745 old ordinary records and
458 old known inputs remain unchanged. The five inputs count as M1.

The suite has 2757 tests (2658 simulation/99 elaboration). Ordinary results
are 2287 matches: 2193 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 463: 318 runtime seed 1 differences, 140 simulation builds
and five accepted illegal designs without runtime; spec-only cases total 470
with the seven four-state inputs. The command-line condition has 23 fixtures
(20 pass, 3 known) and the regex-DPI variant condition 26 (all pass); neither
is added to the ordinary totals. No guest run/filter is added: 1081 compatible
records remain byte-identical and 1676 inputs are unmeasured (1672
additions/four revised originals; 1577 simulation/99 elaboration).

Primary-focused identifiers rise to 1319; candidates are 1167 zero/767 below
target/548 at least two. All 2062 partial identifiers, actual remaining
conditions, original milestone targets, human review and scope/denominator
approval remain open; [the progress guide](reading-guide.md#read-coverage-and-progress)
explains why matching conditions do not supply completion.

## 120th expansion: user packages (external review item 5)

The 120th expansion implements the external review's fifth item, user
packages. Four original packages in `tests/u08/helpers120_pkg/` hold an agent (item, driver,
sequencer type and agent), a sequence, an environment and extension classes.
Each test lists them in `:files:` in that order, because 1800-2023 26.3
requires a package to be compiled before the scopes that import it; the agent
and sequence packages never import the extension package. Five profiles check
that utility-macro types in other packages are registered by static
initialization before run_test, so the factory finds and creates types that no
code names; that run_test creates a test class declared in a package; that
type_id::create in the environment, agent and sequence packages builds the
hierarchy and item flow; that type and instance overrides set through type_id,
and a by-name type override with creation by name, reach creation in packages
that do not import the override classes; and that a default-sequence wrapper
from another package honors an instance override for the sequencer's path.
All five match seeds 1/73 before and after tagging from the first freeze;
[the package FAQ](faq.md#q442-what-do-the-user-package-profiles-check) describes them and [the override FAQ](faq.md#q443-why-do-the-by-name-overrides-use-creation-by-name) explains
why by-name overrides are checked only with creation by name.

Nine new duties cover these conditions. The total is 4150 AI duties, with all
4141 old objects and 445 assessments unchanged; 2706 tests have direct links,
158 have controls and 56 are control-only. All 2750 old ordinary records and
463 old known inputs remain unchanged. Four inputs count as M1 and one as M2.
The requirement table also corrects rows 15 and 18, which had each missed one
duty of the 116th expansion.

The suite has 2762 tests (2663 simulation/99 elaboration). Ordinary results
are 2292 matches: 2198 runtime inputs at both seeds and 94 compiler rejections.
Known inputs total 463: 318 runtime seed 1 differences, 140 simulation builds
and five accepted illegal designs without runtime; spec-only cases total 470
with the seven four-state inputs. The command-line condition keeps 23 fixtures
(20 pass, 3 known) and the regex-DPI variant condition 26 (all pass); neither
is added to the ordinary totals. No guest run/filter is added: 1081
compatible records remain byte-identical and 1681 inputs are unmeasured (1677
additions/four revised originals; 1582 simulation/99 elaboration).

Primary-focused identifiers remain 1319; candidates are 1167 zero/764 below
target/551 at least two. All 2062 partial identifiers, actual remaining
conditions, original milestone targets, human review and scope/denominator
approval remain open; [the progress guide](reading-guide.md#read-coverage-and-progress)
explains why matching conditions do not supply completion.

## 121st expansion: causes of the known differences (external review item 6, first batch)

The 121st expansion implements the first batch of the external review's sixth
item, after the user approved the proposal and chose to record no library
output values. [The cause record](../coverage/known_causes.json) gives each of
the 463 known inputs one entry: its kind, the DPI condition it needs, one cause
(library, interpretation, simulator, condition or unassigned), the evidence and
a bilingual note, all with review `ai`. [The cause tool](../tools/known_causes.py)
checks the record against the tests, their input fingerprints and the pinned
library, summarizes the kirimasim targets and lists the human-review
candidates; Check runs its check and rebuilds its three simulator reproducers,
and sixteen new unit tests cover it.

The 140 builds and five accepted illegal designs were classified from the
pinned library source, read only after the expectations were frozen, the cited
clauses and the existing explanations: 66 library causes, 10 interpretations,
8 simulator causes and 57 DPI-condition causes. Four DPI-condition inputs still
differ under their runner and stay unassigned with the 318 runtime differences.
The three traversal builds first looked like a library cause; the library
follows F.5.4.1 to F.5.6.1 and the explicit-visitor controls match, so they are
simulator causes, and their reproducer shows a different symptom of the same
dependent type-parameter default. [Q444](faq.md#q444-what-does-the-cause-record-of-the-known-differences-contain)
and [Q445](faq.md#q445-why-does-the-record-give-no-output-values-of-the-pinned-library)
describe the record.

No test, expectation, record or duty changes. The suite keeps 2762 tests, 4150
AI duties, 2292 ordinary matches and 463 known inputs. For kirimasim, 2364
inputs are measurable against the standard, 76 are kept from their
expectation by the pinned library and 322 are not yet classified. The detailed
handoff's build breakdown is corrected from 56 to 61 unlinked DPI builds.

## 122nd expansion: runtime causes, second batch (external review item 6)

The 122nd expansion is the second batch of the sixth item. A seed-1 diagnostic
run of the runtime known inputs, built as the ordinary runner builds them,
saved the whole output and UT-line differences of every input of this batch
locally, so every differing row was checked against the pinned library source and the cited
clauses, not only the first. The batch classifies 54 runtime differences: all
of those in u01, u06 to u11, u13, uD and uG, and three each in uC and uE.

Thirty-nine are library causes, nine are interpretations and six are
simulator causes. Three new reproducers without UVM, which check their own
results, show that Verilator's kill() leaves forked children running (four
phase-termination inputs) and that two class-member event patterns lose a
wakeup (one input each). The two default-mode apply_config_settings inputs
carry DEVIATIONS.md issue 3. Three ordinary fixtures need command-line or
regex DPI without selecting a DPI condition and count as library causes in
the UVM_NO_DPI configuration; [Q446](faq.md#q446-what-did-the-second-cause-batch-find)
summarizes the findings.

No test, expectation, record or duty changes. Causes are 105 library, 19
interpretation, 14 simulator, 57 condition and 268 unassigned; for kirimasim,
2370 inputs are measurable against the standard and 124 are kept from their
expectation by the pinned library.

## 123rd expansion: runtime causes, last batch (external review item 6)

The 123rd expansion is the third and last batch of the sixth item. It
classifies the other 264 runtime differences, in u05, u12, u14 to u16, u18,
u19, uB, uC, uE and uF, by checking every differing row of the saved seed-1
outputs against the pinned library source and the cited clauses. The four
inputs that still differ under their DPI condition were run through their
own runners and their whole outputs saved; all four have library causes.

The batch adds 214 library, 41 interpretation and 13 simulator causes. Six
new reproducers without UVM, which check their own results, show that
Verilator lets $cast pass between same-name parameterized classes of two
packages (four TLM package inputs), releases a process waiting on an event
that is then assigned (two inputs), resumes the caller after $finish (three
uvm_root inputs), loses two queue-size constraints in randomization (one FIFO
register input each) and calls post_randomize after a failed randomize (two
memory-manager inputs). The get_local_map input with a null map carries
DEVIATIONS.md issue 2; [Q447](faq.md#q447-what-did-the-last-cause-batch-find)
summarizes the findings.

No test, expectation, stored record or duty changes. The cause record is
complete: 319 library, 60 interpretation, 27 simulator and 57 condition, with
no entry unassigned; for kirimasim, 2383 inputs are measurable against the
standard and 379 are kept from their expectation by the pinned library.

## 124th expansion: kirimasim bring-up stages (external review item 7)

The 124th expansion implements the seventh item as the user approved it. A
separate tracked record, `coverage/kirimasim_stages.json`, gives every test a
bring-up stage from 0 (uvm_pkg only) to 6 (register layer): the highest stage
whose markers match the test and the files it collects, with comments and
strings removed, or stage 1; an override with a bilingual reason places the
stage-0 input. No test header changes, so no input fingerprint changes.
`tools/kirimasim_stages.py` checks the record in Check, rewrites it after a
change (`update`), prints a short set for the kirimasim runner (`short`) and
counts a runner JSON by stage (`summary --results`); 16 unit tests cover it.

The stages hold 1, 1030, 95, 111, 326, 250 and 950 tests, and each keeps a
short set of tagged simulation tests: one at stage 0 and five at each other
stage. Counted by stage, the 1081 current kirimasim records stop at the same
unsupported `uvm_object_wrapper` construct in every stage. One new input,
[`test_uvm_pkg_import_only_reaches_package_items`](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv), imports
uvm_pkg and names UVM_LOW through the import and through the package name,
derived from 1.4.5 and F.2.2.4; it matches seeds 1/73 before and after
tagging, and one duty covers it.

[The stage guide](kirimasim-stages.md) maps the SystemVerilog features of each
stage to places in the pinned library and to kirimasim-tests at `829671c2`. No
simulation test of kirimasim-tests calls a method through a handle whose type
is a type parameter, which the TLM imps of stage 5 need; [Q448](faq.md#q448-what-are-the-kirimasim-bring-up-stages) and
[Q449](faq.md#q449-why-does-stage-0-hold-only-one-test) summarize the stages. The suite has 2763 tests, 4151 duties and
2293 ordinary matches; 463 known differences and the guest records are unchanged.

## 125th expansion: readability (external review item 8)

The 125th expansion implements the eighth item as the user approved it:
directory by directory, each test gains comments on what it checks and how
its expectation follows from its clauses, written from the duties of the
ledger, the numbered variant families gain notes on what each variant
changes, and the helpers get one statement on each line. No behavior changes.

The tooling comes first. `tools/code_identity.py` checks that an edit keeps
the tokens, metadata fields, compiler directives, metacomments and
`` `__LINE__ `` distances of every edited source, then moves the fingerprints
of the ledger index and the cause record, and carries guest records that
cannot be measured again (option G1). A manual Regression can be narrowed to
directories through a plan job; the weekly run still takes everything in 20
shards. Twelve unit tests cover the tooling; [Q450](faq.md#q450-why-can-a-record-survive-a-comment-only-edit)
explains the carried records.

Readability progress: 22 of 22 directories are finished: u17 (11 inputs), u11 (20 inputs), uG (23 inputs), uD (28 inputs), u07 (35 inputs), u01 (38 inputs), u13 (58 inputs), u09 (63 inputs), u06 (68 inputs), u08 (69 inputs), uC (72 inputs), uE (88 inputs), u05 (100 inputs), u15 (125 inputs), u10 (144 inputs), u14 (147 inputs), u19 (170 inputs), u16 (188 inputs), u12 (205 inputs), uF (214 inputs), uB (241 inputs), u18 (652 inputs). Each finished directory's inputs, and every input elsewhere that collects one of its files, were measured again at seeds 1/73 with every status unchanged; their fingerprints moved forward with `tools/code_identity.py` and their guest records were carried forward. Narrowed Regression: u17 [run 42619611363](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42619611363) matched its 6 tagged checks; u11 [run 42663897873](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42663897873) succeeded; uG [run 42677380895](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42677380895) succeeded; uD [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u07 [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u01 [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u13 [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u09 [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u06 [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u08 [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); uC [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); uE [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u05 [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u15 [run 42686227804](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42686227804) succeeded (one run for eleven directories); u10 [run 43024352324](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43024352324) succeeded; u14 [run 43055148276](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43055148276) succeeded; u19 [run 43076690673](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43076690673) succeeded; u16 [run 43099407618](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43099407618) succeeded; u12 [run 43119845864](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43119845864) succeeded (one run for four directories); uF [run 43119845864](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43119845864) succeeded (one run for four directories); uB [run 43119845864](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43119845864) succeeded (one run for four directories); u18 [run 43119845864](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43119845864) succeeded (one run for four directories). No directory remains.

The item closes with all 22 directories published. Counted the same way at 8e631f6, before the edits, and now: tests whose body holds under 5% of comment by characters fell from 947 to 0, tests with a "What it checks:" comment rose from 1 to all 2763, and helper lines with three or more statements outside parentheses fell from 274 to 3. The three remaining lines are in `tests/uB/helpers81/report_macros81.svh`, which uses `` `__LINE__ `` and therefore keeps its line layout. The review counted 1,558 tests and 303 lines with its own method. All 2854 edited files pass `tools/code_identity.py check` against 8e631f6. A review of the tooling during the item made that check stricter (metacomments in their place, macro arguments, `` `__LINE__ `` distances); in u18 it then rejected three comments whose wrapped line began with the word coverage, and they were wrapped again. Two service incidents delayed publication without changing a result: a GitHub Actions outage stopped two Regression runs for uG ([run 42668720148](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42668720148), [run 42673134200](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/42673134200)) before the third succeeded, and hosted runners could not resolve the Ubuntu package hosts, which failed the Check of u14 ([run 43038242390](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/43038242390)). The [setup action](../.github/actions/setup-verilator/action.yml) now tries apt three times, switches to the main Ubuntu archive, and then falls back to the Z3 4.8.12 release from GitHub, checked by SHA-256.

## 126th expansion: corrections from a slang elaboration (second external review, part A)

On 2026-11-12 the user supplied a second review, made at a3956ce, which elaborated every test with slang, the front end that kirimasim uses unmodified. Each point was checked against the repository, the pinned library and the standards before any change, with slang 12.1 installed locally (`pyslang`, MIT license) to reproduce the review's counts. The 126th expansion makes the corrections that do not change the form of a test; the points that change the runner or the metadata are left for a proposal.

| Correction | Tests | Basis |
| --- | --- | --- |
| Arguments of virtual-method overrides take the name of the prototype | 71 legal and 2 illegal tests | 1800-2023 8.20 requires identical argument names; the names are those of the 1800.2-2020 prototypes, which the pinned library also uses. 13.8 gives no prototype for `uvm_push_driver::put`, so 9 tests take the library's `item`. |
| The source of an objection is an object of a concrete subclass | 2 tests of u10 | 1800.2-2020 5.3.1 declares `uvm_object` as a virtual class, which 1800-2023 8.21 does not allow to be constructed. |
| The link accessors are public | 1 test of u07 | 1800.2-2020 7.3.1.4 declares `do_get_lhs`, `do_set_lhs`, `do_get_rhs` and `do_set_rhs` without `protected`. |
| The test includes `uvm_macros.svh` before it uses a library macro | 5 tests of u17, u19 and uF | 1800-2023 22.5.1 limits a macro to its compilation unit, and 3.12.1 lets a tool compile each file as its own unit. |
| The rejection pattern names no simulator's wording | 2 tests of uC and u19 | The uC pattern required the literal `%Error`, and the u19 pattern the word const; they now use the form of the other rejection tests and accept read-only as well. The ledger's copies changed with them. |

Two classes named `bus_item` in u19 became `original_bus_item`, because the prototype's argument has that name. Ten lines that passed 100 columns were broken. The 81 inputs that collect a changed file were measured again with Verilator 5.052 at seeds 1/73: 72 match and 9 remain known differences, each with the same status and reason as before. Their fingerprints moved in the ledger index and in 9 cause entries; no guest, HDL, command-line or regex-DPI record covers them.

After the corrections slang reports errors other than the time unit in 14 tests that match Verilator, and none of them is changed:

- 8 tests of uB pass an array declared `[3:4]` to `` `uvm_pack_sarray `` or `` `uvm_unpack_sarray ``, whose pinned text takes `$bits` of element 0. An out-of-range index is not an error in 1800-2023 7.4.6; slang raises its warning to an error by default.
- 3 tests of u14 call `randomize(select_randc)` with a `randc` property inherited from `uvm_sequence_library`. 1800-2023 18.11 only requires the arguments to be random variables of the object.
- 2 tests of u16 concatenate a string with a byte, which 1800-2023 11.4.12.2 converts to a string.
- `u19/test_hdl_max_width_parameter_matches_the_default_macro_value` uses `` `UVM_HDL_MAX_WIDTH ``, which the pinned library defines only inside the package, so the test needs all files in one compilation unit.

Two points of the review needed no change. The three tests that expect `kill` to run `post_body` and `post_start` follow 1800.2-2020 14.2.5.11, which says that both are executed. The other slang errors, in 119 tests without a Verilator oracle, are the recorded differences of the pinned library.

Left for a proposal, because they change the runner, the metadata or a record's form: the time unit that only the tests declare (1800-2023 §3.14.2.3 requires other elements in the same design to have a specified unit and precision too. The count then was 174 tests, 123 with a Verilator oracle), the detection of an undeclared UVM_ERROR or UVM_FATAL, the four-state queue test that the pinned library cannot satisfy (which makes the measurable kirimasim inputs 2383, not 2384), and the label for interpretations that follow a misprint.

## 127th expansion: schema 2 of the cause record (second external review, part B)

On 2026-11-20 the user approved the proposal for the four remaining points of the second review. The 127th expansion implements the two that change only the form of the cause record. No runner and no expectation changes.

| Change | What | Basis |
| --- | --- | --- |
| An interpretation entry names the basis of its readings | The 60 entries have a `basis`: 10 `printed`, 1 `printed-by-library` and 49 `ambiguity`. | Both readings of all 60 entries were read. `printed` is limited to a printed declaration, name or format specifier; a disagreement between an overview or a description and a declaration counts as `ambiguity`. None of the 319 entries with a library cause follows the printed text of the standard. |
| A four-state test may have an entry of the kind `static` | The queue test has one. | 1800.2-2020 11.3.2.8 and 11.3.2.9 require a warning for a pop from an empty queue, and the pinned `pop_front` and `pop_back` only return the result of the built-in pop. |
| The four-state recording test of u16 is corrected | The empty override of the recorder's `do_record_object` is removed. | 16.4.7.7 declares the hook virtual and has its default implementation pass UVM_RECORD to `do_execute_op`. Under the empty override the field macros record nothing even in a conforming implementation, so the second line could not be reached. The declaration was checked in the PDF of the standard; a comment in the pinned library says that the standard calls for a pure virtual method, which does not match the text of 1800.2-2020. With the override removed, the pinned macros call `record_field_int` and `record_field` of the open recorder with the field names, as the source shows. The expectation and the duties are unchanged. |

The seven four-state tests were diagnosed by reading the pinned library source; no run confirms it. The queue test is kept from its expectation by the library, the recording test had the fixture error above, and no place where the library stands in the way was found in the other five. A two-state build of the recording test was made as a diagnosis, and Verilator 5.052 rejects its tristate constructs as before. Its input fingerprint moved in the ledger index.

kirimasim targets are now 2383 measurable and 380 kept from the expectation by the pinned library, and 407 entries are candidates for human review. There are 173 tool unit tests.

The two remaining points are the time unit and the detection of an undeclared UVM_ERROR or UVM_FATAL. The approved proposal passes `--timescale 1ns/1ps` to every test, keeps the report declarations, presence only, in a separate tracked file, and puts the detection into the same runner change. It starts by collecting the output of every test without changing a verdict.

## 128th expansion: time unit and report declarations (second external review, part C)

On 2026-11-20 the user approved implementing the two remaining points of the second review as the proposal of the 127th expansion described. The 128th expansion passes `--timescale 1ns/1ps` to every Verilator model and checks the default report server's `UVM_ERROR ` and `UVM_FATAL ` lines against a per-test declaration.

First, the diagnosis built all 2657 two-state simulation tests with `--timescale 1ns/1ps` and saved the complete output of seeds 1 and 73 without changing a verdict. None of the 2199 tagged tests changed state, and none printed an undeclared report. Forty-nine tests printed a report, and 31 received a declaration based on their clauses: 26 error-only, 3 fatal-only and 2 both. `u12/test_tlm2_nonblocking_initiator_connect_accepts_all_three_declared_provider_families` had a fixture error: six sockets under one parent collided on the internal child name `bw_imp`. Each socket now has its own parent, and seeds 1/73 match. The two `u01` tests keep spec-only known-difference expectations: the pinned `uvm_component::set_name` refuses a rename that 5.3.4.1 permits, so the error is the library's and is not declared.

The four Verilator runners add `--timescale 1ns/1ps` to their builds, and five runners (ordinary, HDL, command-line, regex and kirimasim) check the default server's lines. [The declarations](../coverage/uvm_reports.json) hold only the severity presence and the cited clauses; `tools/uvm_reports.py check` requires each clause to be in the test's `:lrm:`, the values to be booleans, and the keys to be sorted and unique. The declarations file is not an input fingerprint; the result JSON records its SHA-256 in `configuration`. Check runs the new check, and the unit tests grow from 173 to 189. Both languages update testing, FAQ Q451/Q452, the glossary, known differences, results, README and the handoff.

Verification covers the tagged runtime records (2199) with matching `UT:` lines and exit/stderr conditions (no change), the tagged compile rejections (94/94), the corrected `u12` test at seeds 1/73, and smoke tests of the three derived runners. The full derived lists are left to the next Regression. The 2293 tagged passes and 463 known differences are unchanged, and the seven four-state tests have no Verilator record. The 1081 kirimasim records are not evidence for the current runner because its fingerprint changed; the 1081 Ghost records remain valid because `run_ghost.py`, `suite_results.py` and `uvm_common.py` did not change.

The detection is limited to the default report server's line shape: a replaced report server or a catcher that suppresses the line is not seen.

## 129th expansion: the kirimasim runner and the exit code (third external review, item 1)

On 2026-11-20 the user supplied a third review, made at 0da235a. Its counts were measured again before any change, with the same slang 12.1 (`pyslang`): 248 of the 2664 simulation tests have an error with the default options, 173 of them the time-unit error (122 with a Verilator oracle); with `--timescale=1ns/1ps` 90 remain, 14 with a Verilator oracle and 76 without, the same 14 that the 126th expansion lists; 98 of the 99 illegal designs give an error line that matches their pattern, and slang accepts the one whose recorded cause is the library. None of the 14 macros and 13 methods that the review found unused occurs in the code of any test. The review counted 174 time-unit errors because it included one illegal design.

The review asked for its runner changes to be made together with the 128th expansion, which was published before the review reached this session. The user therefore chose to change only what does not move the Verilator fingerprint or the files shared with the Ghost runner:

| Change | Basis |
| --- | --- |
| `tools/run_kirimasim.py` passes `--timescale=1ns/1ps` | kirimasim uses slang unmodified, which follows 1800-2023 3.14.2.3 and rejects a test that declares a time unit beside the library's package, which declares none. The option is the one in kirimasim's command-line specification, and the value is the one that the Verilator runners pass. |
| The kirimasim runner requires exit code 0 when a test has no `:expected_exit:` | `tools/run_verilator.py` already did; the kirimasim runner ignored the exit code. |
| The kirimasim runner reports a test with `:uvm_dpi: yes` as unsupported without running it | It passes no DPI back end, so a run of those 61 tests would not show what kirimasim itself supports. |
| Every simulation test states `:expected_exit:` | One test, `u09/test_common_phases_run_in_order`, had none; it now states 0, and the lint requires the field. The test matches with Verilator 5.052 at seeds 1/73 after the change. |

The docstrings of `tools/run_verilator.py`, `tools/suite_results.py` and `tools/uvm_common.py` still point to README sections that moved to [the testing guide](testing.md#test-format) ("Test format", "Metadata", "What is observed"), and `suite_results.py` mentions a nightly report that this repository does not have. Correcting them would move the Verilator fingerprint again and end the Ghost records, so they wait for the next change that moves those fingerprints. The kirimasim records were already not evidence for the current runner. The tool has 193 unit tests.

The user also decided the rest of the review: a slang elaboration check in Check and a census of the standard's API with tests for the unused declarations, both as the review proposes; testbench-shaped integration tests here for the candidates tied to UVM clauses (two agents with a virtual sequence, parameterized agents, phases with reset, two clocks, the Annex E sequences on an RTL register file), with covergroups, concurrent assertions and modports left out of scope; a list for human review, a comparison of whole Verilator outputs as evidence apart from conformance, and a note on the seven four-state tests. The reinforcement of thin M1 to M4 areas pauses until the first three items are done.

Correction (141st expansion): the local Verilator runs of this expansion used release 5.054, not 5.052, although the text says 5.052. The tagged tests were confirmed with 5.052 by Check on the hosted runner; see the 141st expansion.

## 130th expansion: slang elaboration in Check (third external review, item 2)

The user approved the review's proposal. [`tools/slang_elaborate.py`](../tools/slang_elaborate.py) elaborates every test with pyslang 12.1.0, pinned by hash in `tools/slang-requirements.txt`, and compares the result with [`coverage/slang_frontend.json`](../coverage/slang_frontend.json); a new `slang` job of Check runs it. The record holds 91 entries: 76 library, 10 warning-as-error, 3 suspected-limit, 1 single-unit and 1 accepted-illegal, the counts of the 129th expansion. `u09/test_phase_get_schedule_printed_string_return_is_accepted_by_a_typed_string_receiver` is marked as a test that Verilator builds and slang rejects. `tools/run_kirimasim.py` reads the record and passes `--single-unit` to the one test that needs it. All 2763 tests pass the check locally, and the tool has 201 unit tests. No test, expectation or Verilator fingerprint changed. Not confirmed: the three randomize tests with the slang commit that kirimasim pins, for lack of an authorized kirimasim executable. [The testing guide](testing.md#slang-elaboration) describes the check.

## 131st expansion: API census (third external review, item 3, the tool)

[`tools/api_census.py`](../tools/api_census.py) reads the 1764 clause marks of the pinned library and counts the tests that use each marked declaration, resolving calls and overrides with slang; [`coverage/api_census.json`](../coverage/api_census.json) lists the declarations that no test uses, and the `slang` job of Check compares it with the tests. Measured at this commit: 184 of 185 classes, 1180 of 1225 functions, 170 of 185 tasks, 119 of 139 macros and all 22 typedefs are used (a declaration marked more than once is one row, 1734 rows in all). 28 declarations are unused: the 14 macros of B.2.1.2 and B.2.1.3 and the 13 methods that the review names (12 of uvm_report_handler and `uvm_factory::set_inst_override_by_name`), and `UVM_PACKER_MAX_BYTES`. 31 are named only, among them `uvm_reg_map::configure`, which no test calls on a map. The review counted 32 functions and 15 tasks as named only with its own resolution; the difference was not traced. The marks are the library's claim and have not yet been compared with the standard; the tests for the gaps follow in the next expansion. The tool has 204 unit tests. [The requirements guide](requirements.md#api-census) describes the census.

## 132nd expansion: tests for the unused declarations (third external review, item 3)

The 131st expansion listed 28 marked declarations whose name occurs in no test. Each was first confirmed in the standard: 6.4.3.1, 6.4.3.3, 6.4.4.2, 6.4.5.1, 6.4.5.2 and 6.4.6 declare the twelve methods of uvm_report_handler, 8.3.1.4.1 declares `set_inst_override_by_name`, and B.2.1.2 and B.2.1.3 name the fourteen macros. Ten tests then use them, with expectations written from those clauses before any run:

| Tests | Subject | Clauses |
| --- | --- | --- |
| 4 in u06 | Verbosity, action, file and severity-override settings made directly on the handler that `get_report_handler` returns, and their precedence | 6.4.3.1, 6.4.3.3, 6.4.4.2, 6.4.5.1, 6.4.5.2, 6.4.6 |
| 1 in u08 | `uvm_factory::set_inst_override_by_name` with an exact path, a wildcard path and an arbitrary original string | 8.3.1.4.1 |
| 2 in uB | `uvm_object_param_utils`, the abstract forms and their begin forms: one proxy for each specialization, overrides, and field operations | B.2.1.2, 8.2.5 |
| 2 in uB | `uvm_component_utils_begin` and `_end`, `uvm_component_param_utils`, the abstract forms and their begin forms | B.2.1.3, 8.2.5 |
| 1 in u18 | `configure` called on a map that the test constructs | 18.2.3.2 |

The tests add eight parameterized classes that extend uvm_object or uvm_component directly, which the review found missing. Twenty duties were added to the ledger (4171 in all), each with these tests as its direct tests; B.2.1.2, B.2.1.3 and the 6.4 clauses now have primary tests. The type name and the name-based lookup of a parameterized class are not observed, because B.2.1.2 says only that no type name is supplied at registration.

All ten tests match with Verilator 5.052 at seeds 1/73, before and after tagging, and elaborate with slang without an error. Two were corrected before tagging, and the earlier measurements are kept in `out/`. The map test first read `get_n_bytes()` with its default, the effective width toward the system level; the pinned map returns 0 for it until the block is locked, which is apart from `configure` and close to the recorded library difference of `u18/test_map_address_units_distinguish_bytes_and_the_printed_default_effective_word_width`, so the test now reads the map's own width with `UVM_NO_HIER`; the expected numbers did not change. The abstract object test named a class `tagged`, a SystemVerilog keyword, which Verilator rejected; the class is now `labeled`, and the label of one expected line changed with it.

The suite has 2773 tests (2674 simulation, 99 elaboration) and 2303 tagged checks. The census now lists 1 unused declaration, `UVM_PACKER_MAX_BYTES`, and 29 named only; `uvm_reg_map::configure` and `uvm_report_handler::get_action` left the second list. The new tests count as M1 (nine) and M3 (the map test). No guest measurement was made, so 1692 inputs are unmeasured by the guests.

Correction (141st expansion): the local Verilator runs of this expansion used release 5.054, not 5.052, although the text says 5.052. The tagged tests were confirmed with 5.052 by Check on the hosted runner; see the 141st expansion.

## 133rd expansion: small document corrections (third external review, item 6)

The count of tool unit tests in [the detailed handoff](handoff.md) and in [the results](results.md), which still said 140 and 173, is the current 204. The comment of `.gitignore` no longer names a results branch, which does not exist; results are not published automatically. The docstrings of `tools/lint_metadata.py` and `tools/code_identity.py` point to the sections of [the testing guide](testing.md#test-format) instead of README sections that moved there; the same stale references in the three files of the runner fingerprint stay, as the 129th expansion records. The readability paragraph of the handoffs and the results, which repeated one run link eleven times and another four times, is a table of nine rows; the history keeps the original paragraph. No test, record or tool behavior changes.

## 134th expansion: a testbench-shaped test with two kinds of agent (third external review, item 4)

The user chose to keep, in this repository, the testbench-shaped candidates that are tied to UVM clauses, and to leave covergroups, concurrent assertions and modports out of scope. The first test, [`u13/test_rtl_active_and_passive_agents_share_a_bus_under_a_virtual_sequence_134`](../tests/u13/test_rtl_active_and_passive_agents_share_a_bus_under_a_virtual_sequence_134.sv), reuses the register-file design and the driver, monitor and sequence of the 116th expansion with two instances of the design. Two active agents drive them, a passive agent watches the first bus, a virtual sequence on a virtual sequencer starts one child on each bus sequencer through `p_sequencer`, and a scoreboard with two imps declared by `` `uvm_analysis_imp_decl `` pairs the two monitors of the first bus. The expectation follows from 13.4.2.2, 14.2.3.1, B.3.3, B.5.22 and the rules of the design, and was written before the first run; the test matches with Verilator 5.052 at seeds 1/73 before and after tagging and elaborates with slang. Three duties link to it. The standard does not say how an agent learns whether it is active, so the agent of the test overrides `get_is_active` from its own setting.

The suite has 2774 tests (2675 simulation) and 4174 duties; the test counts as M1 and, because it collects the register model of the shared environment, as stage 6.

A second test, which runs `uvm_reg_hw_reset_seq` on the same design, is not published yet. Its expectation, written from E.1 before any run, has the sequence read all four registers; the pinned sequence does not read COUNT, whose only field is volatile and therefore not compared, so the first measurement differed. E.1 says that the sequence reads all of the registers in the block, which makes this a new difference of the pinned library. The test and its measurement are kept in `out/thin-one-hundred-thirty-fourth/draft-hw-reset/`; publishing it as a spec-only test changes the counts of the known differences, which waits for the user's word. The other candidates (parameterized agents, phases with reset, two clocks) are not started.

The census of the 131st expansion did not finish in Check: on the hosted runner its step was still running when the job reached its 45-minute limit, so the Check of the 132nd expansion ended without a census result, although its tools, Verilator and slang elaboration steps succeeded. The census elaborated many tests in each worker process and walked the whole library for every test. It now runs slang in a process of its own for each test, as the elaboration check does, and walks only the test's own packages, compilation-unit declarations and top instances. The record is unchanged over all tests, a local run takes about a minute and a half, and the job's limit is 75 minutes.

The same change adds two notes that the user approved: the README says that no simulator has run the seven four-state tests and that they stay unmeasured until a four-state simulator can run UVM, and [the stage guide](kirimasim-stages.md#current-kirimasim-records-by-stage) says that the kirimasim records come from an earlier runner and an earlier kirimasim and that no authorized executable was available to measure the short sets again. A list of 30 entries for human review, drawn by cause and chapter from the 407 candidates, is in the ignored `out/thin-one-hundred-thirty-fourth/human-review-sample.ja.md`; it changes no review status.

Correction (141st expansion): the local Verilator runs of this expansion used release 5.054, not 5.052, although the text says 5.052. The tagged tests were confirmed with 5.052 by Check on the hosted runner; see the 141st expansion.

## 135th expansion: the reset sequence on RTL, a new library difference (third external review, item 4)

The user asked to go on, and the second testbench-shaped test of the 134th expansion is published as it was written. [`uE/test_rtl_hw_reset_sequence_reads_the_register_file_through_the_adapter_134`](../tests/uE/test_rtl_hw_reset_sequence_reads_the_register_file_through_the_adapter_134.sv) runs `uvm_reg_hw_reset_seq` on the register model of the 116th environment, connected through its adapter, sequencer and driver to the RTL register file just after reset, and counts the bus transactions that the monitor sees. E.1 has the sequence read all of the registers in the block, so the expectation, written before any run, is one read of each of the four addresses and, after ID is excluded with `NO_REG_HW_RESET_TEST`, three more.

The test is spec-only. The pinned sequence reads a register only when at least one of its fields is compared; COUNT has one volatile field, which is not compared, so the monitor sees three reads and then two. The pinned source was read after the first measurement, to find the cause; the expectation was not changed. [The cause record](../coverage/known_causes.json) has the entry (library, runtime, E.1), and [the list of known differences](known-differences.md) links the test. The test differs at seed 1 with the same reason before and after its registration, and it elaborates with slang.

The suite has 2775 tests (2676 simulation), 4176 duties, 2304 tagged checks, 464 known differences (319 at run time, 320 with a library cause) and 471 spec-only tests; kirimasim targets are 2394 measurable and 381 kept from the expectation by the pinned library, and 408 entries wait for human review. The M3 totals of the README and the detailed handoff, which the 132nd expansion had left at 942, are 944 (933 simulation).

Correction (141st expansion): the local Verilator runs of this expansion used release 5.054, not 5.052, although the text says 5.052. The tagged tests were confirmed with 5.052 by Check on the hosted runner; see the 141st expansion.

## 136th expansion: parameterized agents and two clocks (third external review, item 4)

Two more testbench-shaped tests, both with expectations written before any run and both matching with Verilator 5.052 at seeds 1/73 before and after tagging:

| Test | What it combines | Clauses |
| --- | --- | --- |
| [`uC/test_rtl_parameterized_agents_get_their_own_virtual_interface_136`](../tests/uC/test_rtl_parameterized_agents_get_their_own_virtual_interface_136.sv) | Items, sequences, drivers, monitors, agents and subscribers parameterized by a width, registered with the param_utils macros; a virtual interface of a parameterized interface passed through `uvm_config_db` under its own type; two RTL registers of 8 and 12 bits | C.4.2.2.2, C.4.2.2.1, B.2.1.2, B.2.1.3 |
| [`u12/test_rtl_two_clock_buses_are_paired_through_analysis_fifos_by_position_136`](../tests/u12/test_rtl_two_clock_buses_are_paired_through_analysis_fifos_by_position_136.sv) | Two instances of the register file of the 116th expansion on clocks of period 10 and 14; an analysis FIFO for each bus; a scoreboard that gets one transaction from each FIFO before it compares a pair | 12.2.8.3, 12.2.8.2.3, 12.2.8.2.4 |

The first test has its own design, `tests/uC/helpers136_rtl/px_rtl136.sv`: an interface and a one-register module, both with a width parameter. Before the test was written, a reproducer without UVM showed that Verilator 5.052 and slang accept a virtual interface of a parameterized interface with a clocking block. Three duties link to the two tests. Both elaborate with slang.

The suite has 2777 tests (2678 simulation), 4179 duties and 2306 tagged checks; the tests count as M1 and M2. Of the candidates the user kept, the phase test with reset, a phase jump and a drain time counted in clocks is not started.

Correction (141st expansion): the local Verilator runs of this expansion used release 5.054, not 5.052, although the text says 5.052. The tagged tests were confirmed with 5.052 by Check on the hosted runner; see the 141st expansion.

## 137th expansion: run-time phases with reset, a jump and a drain time (third external review, item 4)

[`u09/test_rtl_reset_jump_reruns_the_runtime_phases_and_drain_time_counts_clocks_137`](../tests/u09/test_rtl_reset_jump_reruns_the_runtime_phases_and_drain_time_counts_clocks_137.sv) is the last of the testbench-shaped candidates that the user kept. On the register file of the 116th expansion, the reset phase holds the RTL reset for two clocks, the configure and main phases each write one register, and the first main phase jumps back to the reset node after it has dropped its objection; the shutdown phase reads the registers and sets a drain time of three clock periods on its objection. The expectation, written before any run from 9.3.1.9.1, 9.8.2.2, 10.5.1.3.7 and the rules of the design: reset, configure and main run twice and shutdown once; the registers hold the values of the second pass and the design has counted two writes, not four; the phase ends three clocks after the drop. The test matches with Verilator 5.052 at seeds 1/73 before and after tagging and elaborates with slang. Three duties link to it. No sequence is in progress when the jump is requested, so the test says nothing about a jump during a sequence.

The suite has 2778 tests (2679 simulation), 4182 duties and 2307 tagged checks. Item 4 now has five tests: four match and one, the reset sequence, is a known library difference. (This sentence first said six and five; the count was corrected in the 138th expansion.)

Correction (141st expansion): the local Verilator runs of this expansion used release 5.054, not 5.052, although the text says 5.052. The tagged tests were confirmed with 5.052 by Check on the hosted runner; see the 141st expansion.

## 138th expansion: a review of every document

The user asked for every document to be read again and corrected. No test, record or tool changed. What was stale or wrong, and is now corrected in both languages:

- The README said that a Verilator snapshot of 2026-11-09 covers all 2756 two-state cases. The 2771 two-state cases have results from several measurements, and the README says so.
- The README counted five RTL integration tests; there are ten, and [Q455](faq.md#q455-what-do-the-testbench-shaped-tests-of-the-third-review-check) describes the five that are shaped like a testbench. The 137th expansion and the handoffs had said six; the count was wrong and is five, four matching and one a known difference.
- The descriptions of Check in the README, the results, the testing guide and both handoffs did not name the report declarations, the slang elaboration and the API census; the lists of commands for a restart did not run them.
- The results said that the 2026-11-20 diagnosis found no change among 2213 tagged runtime tests. That number is today's; the diagnosis covered the 2199 tests tagged then, and the fifteen tests added since were measured when they were published. An earlier replacement of counts had also changed three historical FAQ sentences from 463 to 464 known inputs; they are 463 again.
- The Regression shards are seven of 116 and thirteen of 115 checks, not seven of 115 and thirteen of 114. Two finished Regression runs, on a3956ce and 73a73ad, were not recorded, and the dispatch on e37fb89 had not finished at this review.
- The unit-test count of the testing guide (171), the count of `UVM_NO_DPI` tests (2702, now 2717), the spec-only total of one sentence of the known differences (470, now 471) and the runtime differences of one Japanese sentence (318, now 319) were stale.
- The Claude Code handoff still began with 2026-11-07, listed the finished third-review items as next candidates and named no local file after the 125th expansion; the detailed handoff was dated 2026-11-09 at the 124th expansion.
- The kirimasim rows called the retained records current; they were made with an earlier runner.

Added where nothing existed: three FAQ entries (Q453 to Q455) on the slang elaboration, the API census and the testbench-shaped tests; glossary entries for the slang record and the API census; the attribution of `pyslang` (MIT) in the provenance guide; and the steps that a new test now needs in the testing guide.

Not changed: sentences that describe an earlier expansion keep the counts of their time, and the history keeps its text, except the corrected count of the 137th expansion, which is marked there.

## 139th expansion: kirimasim measured on every input

The user allowed the local kirimasim build to be used. kirimasim 0.1.3 (commit c3a9d9eb, release build) ran all 2778 inputs once with the current runner on 2026-11-21; the record is the ignored `out/thin-one-hundred-thirty-ninth/kirimasim-all.json`.

| Status | Inputs | What it is |
| --- | --- | --- |
| `pass` | 98 | Illegal designs rejected with a message that matches their pattern, 98 of the 99; the other is legal with the pinned library and reaches the unsupported type |
| `unsupported` | 2604 | 2543 report the type `uvm_object_wrapper` as not implemented yet; the runner does not run the 61 tests with `:uvm_dpi: yes` |
| `fail` | 76 | The tests that do not compile with the pinned library, exactly the library entries of the slang record |

No simulation test runs, and every bring-up stage stops at the same type, the stage-0 test included. All 31 short-set tests are `unsupported`.

The first run found a mistake in `tools/run_kirimasim.py`: it passed macros with `+define+`, in which a plus sign separates macros, so `UVM_FIELD_FLAG_SIZE=(UVM_FIELD_FLAG_RESERVED_BITS+17)` was cut at the sign and two tests failed for that reason. kirimasim's `-D` takes the value as written; the runner uses it now, and the run was repeated. The run also confirmed that `u19/test_hdl_max_width_parameter_matches_the_default_macro_value` needs `--single-unit`, which the runner passes for it. Whether the slang commit that kirimasim pins rejects the three `randomize(select_randc)` tests, as `pyslang` 12.1 does, could not be told: kirimasim reports the unsupported type and no error of the test's own code.

The earlier file of 1081 kirimasim records is superseded. The Ghost records are unchanged, and 1697 inputs remain unmeasured by Ghost. The tool has 205 unit tests.

## 140th expansion: a whole-output comparison apart from the verdicts

The user approved a comparison of whole outputs and chose a separate tool, so that the runner fingerprints and the Ghost records stay. [`tools/full_output.py`](../tools/full_output.py) has two commands. `capture` runs the tests through the runner of Verilator or kirimasim and keeps the standard output that the runner reads, by wrapping the call that starts a simulation; it does not edit a runner file and does not repeat a runner's command line. `compare` reads two saved sets and reports, for each test, identical outputs, a difference only outside the `UT: ` lines, or a difference in them. Outputs are normalized only for the directory of the repository, temporary directories and the lines that Verilator prints about the run itself.

Four tests captured twice at seed 1 and once at seed 73 gave identical outputs in each pair. No tracked file holds outputs or their digests, and Check does not run the tool: whether Verilator's whole output is the same on every platform has not been shown. No comparison with kirimasim exists, because it runs no simulation test yet. The tool has 210 unit tests; [the results guide](results.md#whole-output-comparison) describes its use.

Correction (141st expansion): the local Verilator runs of this expansion used release 5.054, not 5.052, although the text says 5.052. The tagged tests were confirmed with 5.052 by Check on the hosted runner; see the 141st expansion.

## 141st expansion: the local Verilator was 5.054, not 5.052

While preparing other work the release of the local Verilator was read: 5.054, installed by a package update on 2026-11-14. Every local Verilator run of the 129th to 140th expansions therefore used 5.054, although their text and commit messages say 5.052. The runner writes the release into each result file, and the files do say 5.054; the release was not looked at. The 126th expansion, of 2026-11-12, used 5.052.

What stands, and on what evidence:

| Subject | Evidence with Verilator 5.052 |
| --- | --- |
| The fourteen tests tagged since the 128th expansion | Check builds 5.052 from its tag and ran each of them at seeds 1/73 in the push that published it (the agent test was committed in 86e9130 and ran in the push whose head was 2b03180): [11 of 11](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44814217101) (ten tests of the 132nd and the canary), [2 of 2](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44821500547) (the agent test), [3 of 3](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44826313817) and [2 of 2](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44827450824). The tags have this basis; the statements that the tests matched 5.052 before tagging do not |
| The test that gained `:expected_exit:` | It is the canary of Check, which matched on [its commit](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44735232350) |
| The reset-sequence test, a known difference | None. Its difference was seen only with 5.054; Check and Regression do not run spec-only tests. Its cause, a branch of the pinned sequence, does not depend on the simulator, but the record under 5.052 is not confirmed |
| The first use of the whole-output tool | It used 5.054; the capture that had been started was stopped |

The slang check, the API census and the kirimasim measurement do not use Verilator. Whether the measurements of the 127th and 128th expansions, made in another session, used 5.052 is not known here; the Regression that was dispatched on e37fb89 runs every tagged check with 5.052 and will show it for the runner change.

An attempt to build 5.052 locally, as the setup action does, did not succeed on this macOS release in five tries: the lexer that the build generates does not agree with the installed lexer header. The local release stays 5.054 until the user decides how to get 5.052 here, for example in a Linux container. Until then, a local Verilator run is not evidence for a `verilator@5.052` tag, and the restart checklists say so.

## 142nd expansion: a review of the whole repository, first part (CI)

The user asked for a review of the whole repository and, while away, for confirmed problems to be corrected. Three independent readers reviewed the tools, the workflows with the tracked records, and the fifteen newest tests against the standard; each finding was checked before a change. This part corrects the workflows.

| Finding | Correction |
| --- | --- |
| Check compared a push with the previous push. A run that a newer push cancelled, or that failed, left its changed checks unselected for good, without a warning. Four of the last fifteen runs were cancelled; in each the Verilator job had finished, so no check was lost | For a push the base is the head of the last Check on `main` that succeeded |
| A change of the setup action, which decides the Verilator release, ran only the changed checks | The action is among the files that reduce Check to the canary with a warning |
| A change of a test with `:uvm_dpi: yes`, of a DPI-condition runner or of a back end ran nothing in Check and gave no warning | `tools/ci_select.py` names such files in a warning |
| Nothing required Verilator 5.052: the ordinary runner records the release without checking it, which is how the local runs of the 141st expansion went unnoticed | The setup action stops unless the release is 5.052. The runner itself is part of the fingerprint and is corrected at the next fingerprint change |
| No hosted run could measure a spec-only test, so its difference under 5.052 could only be seen locally | [Measure](../.github/workflows/measure.yml), a manual workflow, runs named tests with the pinned release and prints their statuses |
| The documents said that a newer Regression request waits, that the fifteen new tests were measured by Check on their own commits, and that every two-state case has a 5.052 result; none of the three is exact | The results and the README say what was run where; a further Regression request replaces the waiting one; no workflow runs the HDL runner, and the documents now say so |

The pinned actions, the gate of Regression, the integrity check of the Z3 fallback and the numbers of the README agreed with the files and the tools.

## 143rd expansion: the review, second part (the fifteen newest tests)

A reader without the earlier conversation compared the fifteen tests added since 2026-11-20 with the two standards, clause by clause, without running a simulator. Each finding was checked against the text before a change. No expected line was changed to follow an observation; one test gained a line that the cited clause determines.

| Test | Finding | Correction |
| --- | --- | --- |
| [uE reset sequence](../tests/uE/test_rtl_hw_reset_sequence_reads_the_register_file_through_the_adapter_134.sv) | E.1 b) says the sequence reads all of the registers, and describes that read as one that compares the value with the reset value. The register that the pinned sequence skips has one volatile field, whose mirrored value cannot be trusted (18.5.4.10), so it has nothing to compare. The text admits both readings | The cause moves from library to interpretation (basis `ambiguity`): 319 library, 61 interpretation, 50 by ambiguity. The comment states both readings, and the clause list names `add_reg` and `set_sequencer` (18.2.3.3, 18.2.3.6) instead of `add_submap` |
| [u06 file settings](../tests/u06/test_report_handler_direct_file_settings_follow_pair_id_severity_then_default.sv) | No query had a file for its id and one for its severity without a pair, so a handler that ranked severity before id printed the same line | A fifth setting for an id without a pair, and the line `UT: id before severity 1`, which 6.4.5.2 determines |
| [uC parameterized agents](../tests/uC/test_rtl_parameterized_agents_get_their_own_virtual_interface_136.sv) | The design's port named the interface type and was connected to another specialization of it. 1800-2023 23.3.3.4 requires the identical type for a named interface port, and the text does not say that a specialization counts | The port is a generic interface, which 23.3.3.4 lets connect to an instance of any type. The comment says that only the item proxies are compared, and what C.4.2.1 adds to C.4.2.2.2 |
| [u13 agents](../tests/u13/test_rtl_active_and_passive_agents_share_a_bus_under_a_virtual_sequence_134.sv) | The first line reads back the test's own override of `get_is_active`, and B.5.22 does not print the name of the write function | The comment and the ledger say so; the line stays as a record of the testbench's shape |
| [u09 reset jump](../tests/u09/test_rtl_reset_jump_reruns_the_runtime_phases_and_drain_time_counts_clocks_137.sv) | 1800-2023 9.3.2 was cited without a fork, 9.3.1.7.1 was missing, and 9.8.2.2 was said to give a rule that is the test's own code | The clause list and the comment are corrected; the comment says that the drain is measured in time units shared through the runners' time scale |
| [u12 two clocks](../tests/u12/test_rtl_two_clock_buses_are_paired_through_analysis_fifos_by_position_136.sv) | 12.2.8.2.3 (`used`) was cited and never called | Removed; the comment cites 12.2.2.2 and 12.2.8.2.4 |

Findings recorded without a change: the counts of [the severity-override test](../tests/u06/test_report_handler_direct_severity_overrides_prefer_the_id_specific_setting.sv) rest on 6.5.1.2.6, which says what the count is intended to return and not when the default server counts; [the instance override by name](../tests/u08/test_factory_inst_override_by_name_replaces_the_named_type_at_matching_paths.sv) follows the specific sentence of 8.3.1.4.1 where 8.3.1.5 speaks of registered names; and four lines print values that the test itself set or a compile-time constant (two uB tests, uC and the drain time of u09). The other tests had no finding.

With the local Verilator 5.054 the five changed tagged tests match at seeds 1/73 and the uE test still differs; this is a hint, not the evidence for the tag. Check of this push runs only the canary, because the diff from the last successful Check includes the setup action; the six tests are run with Verilator 5.052 by a dispatch of Measure, and the result is recorded in the next section.

## 144th expansion: the review, third part (the tools)

A third reader reviewed the tools written since the 126th expansion and confirmed each finding by running it. The runner of Verilator and the files that its fingerprint shares with Ghost are not touched.

| Tool | Finding | Correction |
| --- | --- | --- |
| `tools/slang_elaborate.py` | An error that slang prints without a place, such as a top-level module that does not exist, was not counted, so a design that was never elaborated gave "no problems". No test triggers it today | Such a line is an error |
| `tools/api_census.py` | A call in the body of a library macro was credited to the test that expands the macro, against the tool's own description. Every test that used `` `uvm_info `` was counted as calling the report functions | The place where the code is written decides. `uvm_sequence_base::create_item`, which the tests reach only through the sequence macros, moves to the unused list: 2 unused, 29 named only |
| `tools/api_census.py` | A slang process that crashed counted its test as using nothing, and the command still succeeded | The command stops with an error. A test whose sources slang cannot parse still counts by names only, with a message |
| `tools/api_census.py` | A class and a macro of one name (`uvm_component_registry`, `uvm_object_registry`) shared a counter | The kind is part of the key |
| `tools/run_kirimasim.py` | "Unsupported" was decided from any such message anywhere in the output, before the other checks, so a design with an earlier error of another kind, or one that had already run, could be reported as unsupported. An illegal design that ran and ended with exit code 2 could pass | Unsupported is the first error of a design that printed no observed line; an illegal design that ran fails |
| `tools/lint_metadata.py` | `:expected_exit:` only had to be present; a value that is not a number stopped a whole run later | The value is an exit code from 0 to 255 or `nonzero` |
| `tools/ci_select.py` | A change of `coverage/uvm_reports.json`, which changes verdicts, ran only the canary without a warning | It is among the files that ask for Regression |
| `tools/code_identity.py` | `#1ns` and `#1 ns`, and operators such as `:=`, `.*` and `=>` written with a space inside, gave the same tokens | Time literals and these operators are tokens |
| Unit tests | The tests of the kirimasim runner, of the slang check and of the census passed with the checked branches removed | Tests of those branches; 219 unit tests |

kirimasim 0.1.3 (commit 21ee5a43, the build present on 2026-11-21) ran all 2778 inputs again with the corrected runner: 98 pass, 2604 unsupported and 76 fail, and no test changed its status against the earlier measurement. The slang check of all 2778 tests has no problem after its change.

Recorded without a change: `tools/code_identity.py` does not see a shifted line of a report macro in a file without `` `__LINE__ ``, or a spacing change inside a macro argument that ends with an escaped backslash; both tools that pass arguments to slang join them with spaces, so a checkout path with a space would fail; 52 tests repeat a clause in `:lrm:`, and 195 descriptions are shared within a family of variants. `tools/full_output.py` had no finding.

## 145th expansion: the review, results from the hosted runs

The three corrections were pushed as b3df3d5, 100ed6e and 374a07f. Check of 374a07f succeeded in its three jobs; as the 143rd section expected, its Verilator job ran only the canary, with the warning that the setup action had changed.

| Run | Verilator | Result |
| --- | --- | --- |
| [Measure 44848496017](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44848496017) on 374a07f | 5.052, seeds 1/73 | The five tagged tests that the 143rd expansion changed match. The uE reset-sequence test differs at seed 1 as recorded: three reads, with none at the address of COUNT, where the test expects four. This is the first confirmation of that known difference under 5.052 |
| [Regression 44729525874](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44729525874) on e37fb89 | 5.052 | All 24 jobs succeeded on 2026-11-21. Every check tagged at that commit matched with the runner that passes the time scale, so the question that the 141st section left open, whether the tagged set matches under 5.052 with that runner, is answered for that commit |

The earlier Check of b3df3d5 was cancelled by the next push while its Verilator job was queued; with the new base rule the next successful Check compares with 06bfff4 and loses nothing. The setup action printed `Verilator 5.052 2026-09-05 rev v5.052` and passed its new requirement. The unit tests number 219.

## 146th expansion: the move to Verilator 5.054

Through the 145th expansion the pinned release was Verilator 5.052 while this host ran 5.054 locally. The 146th expansion, as the user approved, moved the pinned release from 5.052 to 5.054. This host cannot build 5.052 natively, so hosted runs remain the only evidence for 5.052-era tags. Every one of the 2771 two-state inputs was remeasured on local 5.054 at seeds 1/73, and that measurement decided the retag. The hosted Regression over the tagged set follows below as a post-publication run. The seven four-state tests were not measured.

### Tools and CI

The three runner files (`tools/run_verilator.py`, `tools/suite_results.py`, `tools/uvm_common.py`) and the setup action moved to 5.054 in one commit. The runner keeps the pinned release in the `RELEASE` constant and stops unless `verilator --version` reports 5.054; an investigation measurement with another release passes only when `--any-release` is given. Because the runner, its normalization, the library lock, the fetcher and the setup action changed, the Check for this push runs the canary only and a warning asks for Regression. The unit tests number 221.

### The retag

The local 5.054 measurement (seeds 1/73) decided the tags. Of the 2307 tagged tests, 2304 matched and their tags moved to `verilator@5.054`. Eight tests moved from spec-only to tagged:

- Phase-end kills of tasks including forked child processes: the two u09 fixtures (task phase and premature phase ending) and the two u13 fixtures (run phase and runtime phase). On 5.052 the child processes survived, which was a simulator-cause known difference
- The two FIFO register queue-capacity constraint fixtures (inline and subtype-declared). On 5.052 the inline capacity-3 case returned size 0 and the subtype-declared capacity-4 case reported success
- The one uB user-extension fixture that uses the name() method of an enum wider than 64 bits
- The one uC fixture that delegates resource-pool regex/scope lookups through a base handle. The pinned library declares `lookup_regex` and `lookup_scope` non-virtual (C.2.4.4.7/C.2.4.4.8 declare them virtual). 5.052 called the base method; 5.054 calls the derived `virtual` re-declaration. Read literally, IEEE 1800-2023 8.20 ("a virtual method overrides all methods in its base class") gives the 5.054 behavior, and the text admits both readings. The library-declaration difference and this reading are recorded in [the known differences](known-differences.md); the test is tagged

Three tests moved from tagged to spec-only:

- The one u08 fixture that names a builtin parameterized class's type_id through a registry specialization reached via a typedef alias. 5.054 stops building with the internal error "Expected module parameterization" (V3Param.cpp:2855); the reproducer `typedef-through-specialization-alias` was added
- The two u14 fixtures that observe the sequence-library randc field's cycles. The pinned `uvm_sequence_library::new` disables `valid_randc_selection` with `constraint_mode(0)`, removing the 14.4.4.8 index constraint; 5.054 honors the disabled constraint, so `select_randc` can pick an index outside the list. Why 5.052 matched the expectation stays unconfirmed (this host has no 5.052)

The `:uvm_cmdline_oracle:` tags followed the 5.054 command-line measurement: the same 20, with no additions or removals, and the three known command-line fixtures stay untagged. All 26 lines of the regex-DPI list `coverage/regex_dpi_variants.txt` received `verilator@5.054`. Tagged tests are now 2312 (2218 runtime, 94 compile rejection) and spec-only cases 466, including the seven four-state inputs.

### Re-assigning the cause record

[The cause record](../coverage/known_causes.json) now holds 459 known entries (460 counting the one four-state `static` entry): 320 library, 61 interpretation, 21 simulator, 57 condition and 0 unassigned. The eight now-matching entries were removed and the three above added. The u09 phase `get_schedule` entry changed kind from runtime to build because 5.054 rejects building the call that passes a class handle to a printed string argument. The reproducers fell from twelve to nine. The four removed reproducers (kill() of a process with forked children, the wide enum name() method, and the two queue-size constraint examples) lost their entries; the two standalone queue-size programs still observe the difference on 5.054. The uE reset-sequence entry keeps the historical sentence about Measure confirming it on 5.052 and gained a sentence re-confirming the same difference on 5.054. Remaining notes and explanations that say "Verilator 5.052" were updated to 5.054 as content re-observed in this measurement. `known_causes.py check` and `reproduce` (nine reproducers) pass on 5.054.

### Other follow-ups

- The comment of the u09 task-phase kill fixture cannot begin with `// Verilator ...`: the `code_identity.py` metacomment rule treats those lines as pinned comments and refuses changes. It was reworded, then remeasured on 5.054 at seeds 1/73 and matches
- The three DPI-condition subsets were remeasured on 5.054. The HDL subset keeps 37 of 38 matching at both seeds, with the one E.7 inaccessible-register-path sequence differing at seed 1 as the 5.052 record says. The command-line subset keeps 20 matches at both seeds and the same three known differences. All 26 regex-DPI variants match at both seeds. All 57 condition causes were confirmed to match under their runners
- The 44 Ghost records (22 directories at seeds 1/73) carried their fingerprints with `code_identity.py carry`, because the only edit was the simulator tags. Nothing failed to carry
- `code_identity.py refresh --retag` moved 2315 test_index fingerprints and 20 cause-record fingerprints, and `check --retag` passed against both the `364315d` and `1d544e2` bases
- The tool checks are all green: lint_metadata, requirements, the cause record, the bring-up stages, the report declarations, 221 unit tests, the slang elaboration check (pyslang 12.1.0, 91 entries), the API census, library consistency and the fetcher. The kirimasim targets are 2396 measurable inputs and 382 inputs the pinned library keeps from their expectation, and the review candidates number 403

### Hosted runs

Because the runner, its normalization, the library lock, the fetcher and the setup action changed, the Check for this publication ([run 44904779678](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44904779678)) ran the canary only, and all three jobs succeeded. The setup action rebuilt 5.054 on the hosted runner, reported `Verilator 5.054 2026-11-01 rev v5.054`, and rebuilt the nine reproducers. The canary u09 matched on 5.054. A manual Regression over the 2312 tagged checks ([run 44905474705](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/44905474705): 20 shards plus the separate 20 command-line and 26 regex-DPI jobs) ran on 2ae19a1b and succeeded in all 24 jobs on 2026-11-22. Every one of the 2312 checks in the shards, the 20 command-line checks and the 26 regex-DPI variants matched at seeds 1/73, with no test failures; the shards took 89 to 151 minutes and the run took about 11.5 hours.


## 2026-11-24 State changes and outstanding requests

Sixteen tests exercise cases in which earlier traffic can affect a later observation. The factory and configuration cases interleave parameter specializations, typed waiters, wildcard writes and exact writes. The sequence tests check a direct protected call to `create_item`, rejection from module scope, a handler switch with a full response queue, and arbitration changes between grants. The TLM analysis case flushes just one subscriber. A typed event carries X and Z in exchanged positions across two triggers.

Three fixtures drive RTL. One compares frontdoor updates with a hardware write counter. Another disables and re-enables field comparison after raw writes. A tagged slave accepts two register reads, returns the later request's error first, and serves a successful retry. Additional RAL cases move a read-only alias between write partners, relocate a register while its predictor is connected, and exercise write-once fields with independent byte enables. [Reordered bus test](../tests/u19/test_rtl_separate_responses_preserve_status_and_data_of_two_outstanding_register_reads.sv)

Verilator 5.054 matched 14 new simulations at seeds 1 and 73 and rejected the illegal external access. Ghost with the pinned library matched all 16 in both seed runs. Four experiments on separate local copies of UVM tested whether the regressions detect a lost sequencer association, clearing a queued reply during a handler switch, ignoring an arbitration-mode change, and sending a redundant register write. Each fault changed a required observation. [Measurements](results.md#current-snapshot)

Run the paired-response case from the repository root with the pinned Verilator and UVM installation available.

```sh
python3 tools/run_verilator.py --seeds 1 73 --build-jobs 2 -j 1 \
  tests/u19/test_rtl_separate_responses_preserve_status_and_data_of_two_outstanding_register_reads.sv
```

## 2026-11-25 Ghost library-mode retest

The retest used Ghost with the locked Accellera UVM 2020.3.1 library and the 2,794 fixtures at suite commit `858f16f9`. Each round used fixed copies of its executable and DPI library. Seven rounds completed and a partial eighth ended at the time limit. The runners recorded 58,065 fixture and seed attempts, including repeated seeds and compile checks.

The first full round matched 2,299 of 2,794 inputs at seed 1 and 2,300 at seed 73. The later snapshot ran six complete rounds with seeds 1 and 73 plus a different seed in each round (211 through 261 in steps of ten). Seed 1 matched 2,311 inputs in all six rounds. Seed 73 and the additional seeds each matched 2,310 or 2,311 inputs. Compared with the preceding full measurement at seed 1 on the same inputs, 34 fixtures recovered and one fixture changed from a match to a mismatch. [How to read the result counts](results.md#interpretation)

Four reported simulator issues reproduced at seeds 1 and 73. All four checks passed after the respective fixes. The original standalone reproducers were also checked with Verilator 5.054 and the pinned library.

- An integer property configured before sequence start should stay zero after both calls to `finish_item()`. [Reproducer](repro/2026-11-25/sequence_integer.sv)
- String, real, array and struct properties configured before sequence start should retain the same values through both calls. [Reproducer](repro/2026-11-25/sequence_data.sv)
- A class property explicitly set to null should stay null after both calls. Two non-null control properties retain their handle identity. [Reproducer](repro/2026-11-25/sequence_null_handle.sv)
- The RTL phase traversal fixture should finish normally with the expected phase counts, data and drain time. The earlier snapshot stopped during traversal. A variant without the phase jump also reproduced the problem. [Integration fixture](../tests/u09/test_rtl_reset_jump_reruns_the_runtime_phases_and_drain_time_counts_clocks_137.sv)

Among the fixtures that previously matched at seed 1, the silent barrier reset mismatch persisted across the later rounds. With the pinned library, `reset(0)` assigns a fresh event to the internal event variable. A trigger on the fresh event releases the three newly registered waiters. The two processes waiting on the old event remain blocked, as specified for event reassignment in IEEE 1800-2023 §15.5.5.1. [Later review of the five-process expectation](#2026-11-28-silent-barrier-reset)

The object-configuration fixture varied between repeats at seed 73. The memory-allocation fixture matched at seed 231 and differed at the other measured seeds in the later rounds. [Object configuration](../tests/u05/test_object_set_local_virtual_extension_selects_named_resource_properties.sv) · [Later allocation diagnosis](#2026-11-28-greedy-allocation-history)

## 2026-11-28 TLM2 terminator fixture correction

The two nonblocking initiators in the [same-kind terminator fixture](../tests/u12/test_tlm2_same_kind_terminator_socket_connections_leave_no_provider_bindings.sv) now have separate parents. Each initiator creates a child named `bw_imp`. The shared parent previously caused a duplicate-child error during construction, and Ghost stopped before the first connection check.

With the pinned UVM library, Verilator 5.054 and Ghost both reached the connection checks on seeds 1 and 73. The two initiator connections retained a direct provider entry and the two target connections left the list empty. The expected observations remain those of the documented no-binding interpretation. The same kirimasim 0.2.1 build reported the same unsupported construct on the revised input. [Known difference](known-differences.md#spec-only-tests)

## 2026-11-28 Silent barrier reset

The [revised barrier fixture](../tests/u10/test_barrier_silent_reset_rearms_count_and_releases_a_fresh_group.sv) establishes two pending calls at threshold three. After `reset(0)`, the count is zero, the threshold is still three, and both calls remain blocked at that checkpoint. The test then verifies that the first two new arrivals wait and all three new calls finish at the retained threshold, with the count cleared by automatic reset. IEEE 1800.2-2020 §§10.3.2.2–10.3.2.4 provide the basis for those observations.

For the earlier fixture, Ghost left the two original calls blocked after the new group finished, while Verilator 5.054 released them. Both observations reproduced on seeds 1 and 73. The barrier clauses leave room for interpretation about whether the original calls join that later release. The revised fixture observes their state at the reset checkpoint and observes completion of the new group. Ghost and Verilator 5.054 both match the revised expectations at both seeds with pinned Accellera UVM 2020.3.1. The retained kirimasim 0.2.1 build continues to report the same unsupported construct. Library-mode comparison baseline

## 2026-11-28 GREEDY allocation history

The [GREEDY low-history fixture](../tests/u18/test_mam_greedy_fresh_low_history_89.sv) reserves two regions, releases the lower one and checks that the next default-policy request uses fresh space under its reading of IEEE 1800.2-2020 §18.12.2.1. In pinned Accellera UVM 2020.3.1, `release_region` deletes the region from the active list. `request_region` passes the bounds and active list into the policy, which randomizes the start address. This implementation neither uses the configured allocation mode nor tracks released regions. [Library evidence](../coverage/known_causes.json)

Both simulators ran seeds 1–26, 73 and 231 with the pinned library. At least one of the eight requests overlapped the released region at 16 of the 28 seeds in Verilator 5.054 and 25 in Ghost. Both exited normally and matched the reservation, validity, active-region and cleanup checks at every seed. Verilator matched at seeds 1, 73 and 231 and differed at seed 2. Ghost differed at seeds 1 and 73 and matched at seed 231 in this sweep.

The fixture keeps its expected output and moves to `spec` with a library cause. The ordinary runner reproduced the difference with the revised metadata and returned `known` for `--seeds 1 73 2`. The same kirimasim 0.2.1 build still reports the earlier unsupported construct.

On December 4, kirimasim `d9d77154` completed the same 28 seeds with the pinned library. At least one request overlapped a released region in 13 seeds. All 224 requests matched the setup, bounds and validity, held-region state, and cleanup checks. The sweep used verified SIR, with matching source observations at seeds 0, 1 and 73. kirimasim seed sweep (local, `out/kirimasim-mam-seed-sweep/result.json`)

## 2026-11-28 Sequencer ownership and relevance

The [new M2 sequencer test](../tests/u15/test_sequencer_owner_relevance_holds_peer_until_release.sv) queues an irrelevant owner and a relevant peer under an active lock, then repeats under an active grab. Neither request is available while the owner remains irrelevant. The owner becomes relevant, sends payload 11 and retains ownership after acknowledgement. The peer then sends payload 22 after explicit release. The fixture directly checks the two eligibility conditions of IEEE 1800.2-2020 §15.3.2.17 on the same pending request and checks both transfers through the pull port.

Verilator 5.054 and Ghost with pinned Accellera UVM 2020.3.1 matched all observations at seeds 1 and 73. pyslang 12.1.0 elaborated the fixture. The existing kirimasim 0.2.1 build reports `uvm_object_wrapper` as unsupported while compiling the pinned library. The requirement ledger links the test directly and the bring-up index places it at stage 4. [Current measurements](results.md#current-snapshot)

## 2026-11-28 Killing a child sequencer owner

The [new M2 test](../tests/u15/test_sequencer_kill_of_gated_child_restores_parent_lock.sv) holds a parent lock and a nested child grab while the child waits for relevance. The parent and an unrelated peer have pending requests, and the driver is blocked on its first item. Killing only the child removes its grab and request and restores the parent as the current owner. The driver receives the parent's item 11, then receives the peer's item 22 once the parent unlocks. The fixture reopens the killed child's relevance gate before the second transfer so that a stale request can affect the observation. The expectations follow IEEE 1800.2-2020 §§15.3.2.16 and 14.2.5.11. This is the first primary citation of §15.3.2.16 in the suite.

Verilator 5.054 and Ghost with pinned Accellera UVM 2020.3.1 matched at seeds 1 and 73. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped on the existing unsupported `uvm_object_wrapper` type while compiling the library. The requirement ledger links all six expected observations and the test is registered at bring-up stage 4. [Current measurements](results.md#current-snapshot)

## 2026-11-28 Adapter read data and byte enables

The [new M3 test](../tests/u19/test_reg_tlm_adapter_bus2reg_preserves_enabled_data_pairs.sv) builds a successful TLM read payload directly with four distinct bytes. It calls only `bus2reg`, using complementary alternating byte enables. The returned enable bits select data from source entries 0 and 2 in the first conversion and entries 1 and 3 in the second. Each result also carries READ, address `0x320` and `UVM_IS_OK`. The comparison uses the association between each enabled byte and its data, which keeps the expectation independent of absolute byte order. It follows IEEE 1800.2-2020 §§19.2.2.2.2, 19.1.2.3, 19.1.2.5 and 12.3.4.2.12.

Verilator 5.054 and Ghost with pinned Accellera UVM 2020.3.1 matched at seeds 1 and 73. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 reported the existing unsupported `uvm_object_wrapper` type before execution. The new requirement links both observations and the fixture is recorded at bring-up stage 6. [Current measurements](results.md#current-snapshot)

## 2026-11-28 Adapter write data and byte enables

The [new M3 test](../tests/u19/test_reg_tlm_adapter_reg2bus_preserves_enabled_data_pairs.sv) converts two 32-bit writes through `reg2bus` and reads the resulting payload fields directly. The first write enables one lane and the second enables three. Both payloads describe four bytes, with the enabled values matching the lanes selected by each source mask. The fixture compares enabled byte membership without prescribing their order. The expectations follow IEEE 1800.2-2020 §§19.2.2.2.1, 19.1.2.3–19.1.2.5, 12.3.4.2.10 and 12.3.4.2.12.

Verilator 5.054 and Ghost with pinned Accellera UVM 2020.3.1 matched at seeds 1 and 73. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped on the existing unsupported `uvm_object_wrapper` type before execution. The requirement ledger links both observations, and the fixture is registered at bring-up stage 6. [Current measurements](results.md#current-snapshot)

## 2026-11-28 Sequence library member item delivery

The [new M2 test](../tests/u14/test_sequence_library_default_rand_delivers_items_from_members.sv) registers one child sequence type and starts the library on a typed sequencer. The default RAND budget starts and completes ten children. Each observes the library as its parent and sends a distinct ordinal to a connected pull driver. The driver delays each `item_done()` to check that the child and the library are still waiting before acknowledgement. The test combines IEEE 1800.2-2020 §§14.4, 14.4.4.6 and 14.2.6.3.

The initial Ghost run delivered every ordinal and matched every other check, but the test's nonzero-based bitmap recorded the wrong bit positions. A separate SystemVerilog reproducer confirmed that a fork branch could misaddress a local packed bit-select. The final fixture maps ordinals 1–10 to bitmap indices 0–9 and still requires every ordinal. Verilator 5.054 and Ghost with pinned Accellera UVM 2020.3.1 matched at seeds 1 and 73. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped before execution on the existing unsupported `uvm_object_wrapper` type. [Current measurements](results.md#current-snapshot)

## 2026-11-28 Report handler reset and pair actions

The new M1 test sets `UVM_NO_ACTION` on the same INFO ID in two independent report handlers that share a server. It resets the first handler only. Under IEEE 1800.2-2020 §6.3.8.3, the first handler should restore the default action and verbosity, accept a message at the restored threshold and filter one above it. The peer should still suppress the configured ID and deliver a different ID. The server counts accumulated before reset should be preserved. [Regression test](../tests/u06/test_report_handler_reset_clears_only_target_pair_action.sv)

At seeds 1 and 73, Verilator 5.054 and Ghost in library mode both restored the first handler's verbosity, and the peer's settings and existing counts matched. The first handler's `UVM_NO_ACTION` persisted. After the final reports, the tracked-ID, peer-ID and INFO counts were 1, 2 and 3, with expected counts of 2, 2 and 4. Accellera UVM 2020.3.1 calls `initialize()` from `reset_report_handler()`. That initializer rebuilds the ID action table and leaves the severity-and-ID action table in place. The test preserves the standard-derived expectations as a known library difference. [Cause record](../coverage/known_causes.json)

In a local control, explicitly restoring only the selected action immediately after reset made all four observations match in both simulators at both seeds.

pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped on the existing unsupported `uvm_object_wrapper` type before execution. The requirements ledger links the four observations, and the test is registered at bring-up stage 1. [Current measurements](results.md#current-snapshot)

## 2026-11-28 Direct delivery in ITEM mode

The M2 fixture configures an ITEM-mode sequence library with one registered member and an explicit count of three. Its typed pull driver receives three requests with the library as their direct parent. The registered member never enters its body. The driver delays each acknowledgement, and the test checks that the corresponding `post_do` callback runs after it. The expectations follow IEEE 1800.2-2020 §§14.4, 14.4.4.6 and 14.2.3.7. Setup uses the public configuration fields in pinned Accellera UVM 2020.3.1. Existing spec-only cases retain the standard accessor requirements. [ITEM mode regression](../tests/u14/test_sequence_library_item_mode_delivers_requests_without_starting_members.sv)

Verilator 5.054 and Ghost in library mode matched at seeds 1 and 73. Changing only the mode to RAND in a local Ghost control started the member three times and changed the request parent to the member sequence at both seeds. pyslang 12.1.0 elaborated the fixture, and kirimasim 0.2.1 stopped before execution on the existing unsupported `uvm_object_wrapper` type. The requirement links both observation rows, and the test is registered at bring-up stage 4. [Current measurements](results.md#current-snapshot)

## 2026-11-28 USER mode selector and member delivery

The M2 fixture registers two sequence types that each send one distinguishable payload. A USER-mode library calls its overridden `select_sequence` three times with an inclusive maximum of one. The override returns indices 1, 1 and 0. The test reads the public index-to-type mapping before launch and checks the corresponding payload order at the driver, including the repeated selection. It also checks that each request's parent is a child of the library. The expectations follow IEEE 1800.2-2020 §§14.4, 14.4.4.9 and 14.4.4.10. Setup uses the public configuration fields in pinned Accellera UVM 2020.3.1. The standard mode and count accessors have separate spec-only fixtures. [USER mode regression](../tests/u14/test_sequence_library_user_mode_executes_selected_members.sv)

Verilator 5.054 and Ghost in library mode matched at seeds 1 and 73. Changing only the first returned index in a local Ghost control changed the delivery order at both seeds, while the call count, maximum and parent context still matched. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped before execution on the existing unsupported `uvm_object_wrapper` type. The requirement ledger links both observations, and the test is registered at bring-up stage 4. [Current measurements](results.md#current-snapshot)

## 2026-11-29 RANDC mode cycles and delivery

The M2 test registers three child sequence types with distinct request IDs. In one RANDC run with a count of six, a typed pull driver receives one request from each child type in each group of three. The test permits any order within a cycle and also checks each request's parent chain. The expectations follow IEEE 1800.2-2020 §§14.4, 14.4.4.6 and 14.4.4.8, and IEEE 1800-2023 §18.4.2. Setup uses the pinned release's public configuration fields. [RANDC delivery regression](../tests/u14/test_sequence_library_randc_mode_delivers_each_member_per_cycle.sv)

Accellera UVM 2020.3.1 disables the index constraint in the constructor and enables it in the RANDC execution path. The existing direct-field tests retain their constructor-time findings, and the earlier two-member fixtures track child body execution. This test observes the cycle at the driver with three members. [Direct-field cause record](../coverage/known_causes.json) · [Earlier mode fixtures](#ninety-second-thin-area-expansion-sequence-library-modes-and-heartbeat-windows)

Verilator 5.054 matched at seeds 1, 73, 2, 3, 11 and 29. Ghost in library mode matched at seeds 1 and 73. A local Ghost control forced RAND to select the same member six times. It delivered all six requests and failed both cycle checks at both seeds. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped before execution on the existing unsupported `uvm_object_wrapper` type. The requirement ledger links all three observations, and the test is registered at bring-up stage 4. [Current measurements](results.md#current-snapshot)

## 2026-11-29 Cancellation after grant and driver recovery

The M2 test starts a pull while the grab owner and an unrelated peer both have requests pending. Once the owner returns from `start_item()`, it waits at a gate. The controller calls `kill()` and opens that gate in the same time slot. The pending pull receives the peer's item 22, and its next pull receives item 23. Both are acknowledged, the victim sends nothing and its grab is released. IEEE 1800.2-2020 §§15.2.1.2.1, 14.2.5.11 and 14.2.5.12 supply the expectations for the pull, cancellation and kill callback. [Driver recovery regression](../tests/u15/test_sequencer_kill_after_grant_rearbitrates_pending_pull.sv)

An initial prototype used `#0` between grant and send. In Ghost, sending had already occurred when the controller observed the grant. The regression uses a same-time gate and records a zero send count before cancellation. Verilator 5.054 matches at seeds 1 and 73. Ghost's pinned-library runner crashed at both seeds, and direct runs of the same fixture also completed successfully. Eight repeat trials on the November 29 local build yielded two matches, five segmentation faults and one bus error. In every trial the owner reached `UVM_STOPPED` and released its grab before the pending pull could deliver an item.

The standalone SystemVerilog reproducer in private Ghost issue #3995 records a separate confirmed observation. The target's status becomes `KILLED`, and the class-task waiter remains blocked in `process::await()`. Four trials across seeds 1 and 73, and a default-options run, reached the watchdog. Verilator 5.054 returned from `await()` and reported no send. The relationship between this finding and the intermittent UVM crash remains open.

pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped before execution on the existing unsupported `uvm_object_wrapper` type. The requirement links all four observations, and the test is registered at bring-up stage 4. [Current measurements](results.md#current-snapshot)

## 2026-11-29 Sequencer cancellation fix verification

The fix for #3995 makes the caller of a forked class task observe completion after a suspended `process::await()` returns. #3996 tracks the UVM crash independently. Its fix keeps the fork branch's execution state and scope across the next wait.

On the same newer local build, the standalone reproducer and the original UVM fixture each passed eight trials. Both used seeds 1 and 73, with two attempts per seed in ordinary mode and two in strict mode. The standalone case reported `KILLED` and resumed its waiter. The library-mode driver received 22 and 23 in order with zero sends by the cancelled sequence, zero UVM errors or fatals and exit 0. These are targeted records on the newer build. Rerun results (local, `out/sequencer-recovery-retest-20261129/result.json`) · [Earlier cancellation fixture](#2026-11-29-cancellation-after-grant-and-driver-recovery)

## 2026-11-29 Sequence library start without a sequencer

The M2 test starts one default RAND library with a sequencer and a second with null. Each registers one member type whose body performs timed work. Under IEEE 1800.2-2020 §§14.4, 14.2.3.1 and 14.1.3, starting as a sequence without a sequencer allows that body-only work. Both starts should complete ten children. Each child checks its parent and its sequencer handle, and both libraries should reach `UVM_FINISHED`. [Unbound start regression](../tests/u14/test_sequence_library_default_rand_runs_body_members_without_sequencer.sv)

At seeds 1 and 73, Verilator 5.054 and Ghost with the pinned library completed the bound control, then reported `SEQLIB/VIRT_SEQ` from the null-sequencer guard before the unbound member could run. The test keeps the completion expectation and the cause record classifies the difference as library runtime. The newer Ghost build reproduced the same library outcome. pyslang 12.1.0 elaborated the fixture, and kirimasim 0.2.1 stopped on the existing unsupported `uvm_object_wrapper` type. The test is registered at bring-up stage 4. [Current measurements](results.md#current-snapshot)

## 2026-11-29 Partial-byte write conversion

The new M3 test calls `reg2bus` with 9-bit and 13-bit write operations. Both source lanes are enabled. The payload must preserve the command and address, provide enough storage for the stated transfer, and contain two enabled bytes. One must match the full source byte. The other must match the low one or five valid bits of the partial byte. The check permits either byte order and any value in the unused bits. It follows IEEE 1800.2-2020 §§19.2.2.2.1, 19.1.2.3–19.1.2.5 and 12.3.4.2.9–12.3.4.2.12. [Partial-byte write regression](../tests/u19/test_reg_tlm_adapter_reg2bus_preserves_partial_byte_bits.sv)

Verilator 5.054 and Ghost in library mode matched at seeds 1 and 73. In a local Ghost control, changing a padding bit and reversing the enabled byte order preserved the result at both widths. Flipping one valid bit made the data check fail at both widths and both seeds. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped on the existing unsupported `uvm_object_wrapper` type. The requirement ledger links both observations, and the test is registered at bring-up stage 6. [Current measurements](results.md#current-snapshot)

## 2026-11-29 Recent Ghost failure triage

The library-mode retest on `2fa2287e` covered the 15 fixtures affected by test-input changes since `6cc4c0c2`. On the November 29 build, both seeds 1 and 73 recorded 11 passes and the same four failures. Fixed Accellera UVM accounts for three differences: the action retained after a report-handler reset, the null-sequencer guard in the sequence library and GREEDY reuse of a released region. For the fourth, Ghost and Verilator 5.054 both retained the initiator provider binding after the invalid same-kind TLM2 connection. The expected absence of a binding is the suite's qualified interpretation. [Cause record](../coverage/known_causes.json) · Targeted retest (local, `out/ghost-recent-triage-20261129/triage-summary.json`)

The original cases for #3985, #3995 and #3996 passed at both seeds in ordinary and strict modes. In the earlier cancellation prototype, the waiter still observed the send after the producer's `#0`. A standalone class-method fork reproduced the ordering difference in all four seed and mode combinations. Ghost sampled `sent=1` with `wait (ready)` and `sent=0` with `wait (this.ready)`. Verilator 5.054 sampled `sent=0` in both forms. The original #3850 reproducer passed on the same Ghost build. Private Ghost issue #4011 (with the standalone reproducer)

## 2026-11-29 Repeating byte enables in bus2reg

The new M3 test constructs a successful four-byte read with distinct data entries. It converts the same two complementary enable patterns as explicit four-byte masks and as two-byte repeating masks. Under IEEE 1800.2-2020 §§12.3.4.2.12, 19.1.2.3, 19.1.2.5 and 19.2.2.2.2, the two encodings select the same source entries, either 0 and 2 or 1 and 3. Each conversion checks the command, address, success status and enabled entries. [Repeated byte-enable test](../tests/u19/test_reg_tlm_adapter_bus2reg_repeats_byte_enable_pattern.sv)

Verilator 5.054 and Ghost with pinned Accellera UVM 2020.3.1 matched the explicit controls at seeds 1 and 73. With the short mask, both returned one enabled entry. The same four observations were reproduced on the updated Ghost build. The pinned `bus2reg` clears the destination mask and copies only the available mask array entries. The test retains the spec-only expectation of repetition and records the library runtime difference. pyslang 12.1.0 elaborated the fixture, and kirimasim 0.2.1 stopped on the existing unsupported `uvm_object_wrapper` type. [Cause record](../coverage/known_causes.json) · [Current measurements](results.md#current-snapshot)

## 2026-11-29 Nested fork wait after the Ghost fix

The updated local Ghost build passed all twelve standalone #4011 trials, including the qualified-member and positive-delay controls. The current UVM cancellation fixture passed at seeds 1 and 73 in both ordinary and strict modes. The earlier prototype with `#0` still sent the cancelled sequence's request before the observer woke in all four conditions. Retest data (local, `out/ghost-wait-fix-retest-20261129/results.json`)

A standalone reproducer retained the mismatch when a producer is launched inside a nested fork and a sibling waits through its class handle. Ghost sampled `sent=1` in all four conditions. Removing the inner fork or replacing `#0` with `#1` yielded `sent=0`. Adding `this` to the waiter expression retained the mismatch. Verilator 5.054 sampled `sent=0` with the inner fork present. Private Ghost issue #4026 (with the standalone reproducer)

## 2026-11-29 Empty byte enables in bus2reg

The stage-6 register-layer test converts the same successful four-byte read with an explicit all-enabled mask, an explicit all-disabled mask, and an empty mask. IEEE 1800.2-2020 §12.3.4.2.12 specifies that an empty mask leaves byte enables unused. The test expects the empty mask to select all four data bytes, as the explicit all-enabled control does. It checks the command, address, success status and selected byte values while allowing either byte order. [Empty-mask test](../tests/u19/test_reg_tlm_adapter_bus2reg_enables_all_bytes_when_mask_is_empty.sv)

Verilator 5.054 and Ghost in library mode agreed at seeds 1 and 73. The two explicit masks selected four and zero bytes respectively. The empty mask selected zero because pinned UVM 2020.3.1 clears `rw.byte_en` before copying entries from the payload mask. The updated Ghost build reproduced the same rows. The expectation remains spec-only and the cause record identifies a library runtime difference. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Cause record](../coverage/known_causes.json) · [Current measurements](results.md#current-snapshot)

## 2026-11-29 Nested fork wait fix verification

After the #4026 fix, the standalone reproducer and three controls all observed `sent=0` at the wait and `sent=1` after the fork. All 16 trials passed across seeds 1 and 73 and ordinary and strict modes. The earlier UVM cancellation prototype with `#0` passed in the same four conditions, as did the current cancellation test. In all eight UVM trials the pending peer delivered items 22 and 23, the cancelled sequence sent nothing, and there were zero UVM errors and fatals. Retest data (local, `out/ghost-nested-wait-fix-retest-20261129/results.json`)

## 2026-11-29 Partial-byte write lane selection

The stage-6 test converts 9-bit and 13-bit writes with `reg2bus`. At each width it enables the full byte alone and then the partial byte alone. The two source bytes differ even in their shared valid bits. This lets the test detect a swapped enable without requiring a byte order. It checks that the payload preserves WRITE and the address, covers the bit extent, and enables exactly one byte whose valid bits match the selected input. The check follows IEEE 1800.2-2020 §§19.2.2.2.1, 19.1.2.3–19.1.2.5 and 12.3.4.2.9–12.3.4.2.13. [Regression fixture](../tests/u19/test_reg_tlm_adapter_reg2bus_preserves_partial_byte_lane_selection.sv)

All four cases matched on seeds 1 and 73 in Verilator 5.054 and Ghost library mode. In Ghost, reversing the payload byte order along with the mask and changing padding and disabled data preserved the result. Selecting the other byte or flipping one valid bit produced the expected mismatch in all four cases at both seeds. pyslang 12.1.0 elaborated the fixture, and kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Current measurements](results.md#current-snapshot) · Control results (local, `out/tlm-adapter-partial-byte-lane-selection/mutation-results.json`)

## 2026-11-29 Read transfer length and array capacity

The stage-6 `bus2reg` test converts two successful non-streaming reads using the same four-byte backing array and four-entry enable mask. It sets the transfer length to four, then to two. IEEE 1800.2-2020 §12.3.4.2.10 defines the length as the number of bytes that participate in the transfer. At length two, the operation should enable only the first two stored values. The test checks enabled data membership, command, address and status, and allows either output byte order and any value in inactive lanes. [Read-length regression](../tests/u19/test_reg_tlm_adapter_bus2reg_limits_active_bytes_to_data_length.sv)

Verilator 5.054 and Ghost with pinned UVM 2020.3.1 enabled all four bytes at both lengths and both seeds. The pinned adapter loops over the full data and mask arrays. In an isolated library copy, bounding the mask loop by the declared length made the test match on both engines at seeds 1 and 73. The pinned run remains a spec-only library difference. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Cause record](../coverage/known_causes.json) · Control results (local, `out/tlm-adapter-read-length/bounded-mask-control.json`)

## 2026-11-29 Cancellation after delivery and driver acknowledgement

In the new stage-4 test, a driver holds item 11 from the sequence that owns the grab. An unrelated peer has requested an item and is blocked by the grab. The driver kills the owner while holding its item, checks the stopped state and grab release, and waits for the owner's `start()` call to return. Under IEEE 1800.2-2020 §§14.2.5.11, 14.2.5.12, 15.4.1 and 15.2.1.2.1–15.2.1.2.3, the held handle stays current until `item_done()`. The driver acknowledges it, observes an idle sequencer, then pulls and completes items 22 and 23 from the waiting peer. The killed sequence makes no further progress through `finish_item()`. [Individual cancellation test](../tests/u15/test_sequencer_kill_after_delivery_preserves_driver_acknowledgement.sv)

Verilator 5.054 and Ghost in library mode matched at seeds 1 and 73. Ghost also matched in strict mode, with zero UVM errors and fatals, and passed the existing cancellation-before-send and `stop_sequences()` controls at both seeds. The latter flushes its held request and proceeds directly to a fresh pull. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Current measurements](results.md#current-snapshot) · Comparison trials (local, `out/sequencer-kill-after-delivery/comparison-trials.json`)

## 2026-11-29 Polling after cancellation

The stage-4 test polls an empty sequencer, then kills the only selected sequence after grant and before send during a second `try_next_item()` call. Both calls should return null. IEEE 1800.2-2020 §15.5.2.4 requires acknowledgement for a non-null returned item. The caller can therefore poll again when an unrelated sequence has a request ready. The test expects that request, item 22, to reach the driver and complete. [Polling regression](../tests/u15/test_sequencer_try_next_item_recovers_after_selected_sequence_is_killed.sv)

At seeds 1 and 73, Verilator 5.054 and the updated Ghost build in library mode returned null after the cancellation. Both reached a ready peer and rejected the next poll as an unacknowledged pull. The pinned UVM 2020.3.1 path sets both outstanding-pull flags upon selection and leaves them set when re-arbitration after cancellation finds nobody. Clearing those flags on that path in an isolated UVM copy restored delivery and completion in both simulators at both seeds. The updated Ghost build also reproduced the fixed-library difference in strict mode. In time-limited replays on earlier Ghost builds, including the snapshot after #4011, the test did not finish the cancelled poll. The snapshot containing the #4026 fix completed and exposed the same library difference as Verilator. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Cause record](../coverage/known_causes.json) · Isolated control (local, `out/sequencer-try-next-after-cancel/clear-stale-pull-control.json`) · Ghost snapshot comparison (local, `out/sequencer-try-next-after-cancel/snapshot-comparison.json`)

## 2026-11-29 Byte enables in wide-register prediction

The stage-6 fixture observes a 32-bit RW register over a 16-bit little-endian bus. The low beat enables its low byte and the high beat enables its high byte. The first observation leaves mirror `11223344` intact and produces no notification. Completion should change the two enabled bytes to give mirror `dd2233aa` and publish one item for the register. The test applies IEEE 1800.2-2020 §§19.3.2.1, 19.1.2.5, 18.4.4.15 and 18.5.5.17 in both arrival orders. [Wide-register predictor test](../tests/u19/test_reg_predictor_wide_write_preserves_per_beat_byte_enables.sv)

At seeds 1 and 73, Verilator 5.054 and Ghost with pinned UVM 2020.3.1 held the mirror after the first beat and published once on completion. The final mirror was `1122bb44` with the low beat first and `112233aa` with the high beat first. The predictor places each beat's data but passes the final beat's unshifted mask to `do_predict()`. Accumulating the masks at their respective offsets in an isolated UVM copy produced `dd2233aa` in both orders and both simulators at both seeds. pyslang 12.1.0 elaborated the test. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Cause record](../coverage/known_causes.json) · Isolated control (local, `out/predictor-wide-beat-masks/accumulated-mask-control.json`)

## 2026-11-29 Protecting a reused reservation

The stage-6 test reserves eight bytes at offset 8 on a manager with two bytes per location, alongside a reservation at offset 12. It releases the first region through its descriptor and re-reserves locations 8 through 11 with a distinct handle. IEEE 1800.2-2020 §18.12.5.3 requires an error when a descriptor is no longer allocated. The fixture checks that the replacement and its neighbor remain in the public iterator and that an overlapping reservation returns null. Releasing the live replacement leaves the neighbor and makes the range available again. The observations follow §§18.12.5.1, 18.12.5.3, 18.12.6.2 and 18.12.7.2.5. [Memory-manager test](../tests/u18/test_mam_stale_descriptor_cannot_release_replacement.sv)

Verilator 5.054 and Ghost in library mode matched at seeds 1 and 73. In an isolated library copy, changing release to match by start and end offsets let the stale handle remove the replacement. The Ghost control detected the missing error, missing live handle and unexpected overlapping reservation at both seeds. pyslang 12.1.0 elaborated the test. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Current measurements](results.md#current-snapshot) · Offset-matching control (local, `out/mam-stale-replacement/offset-matching-control.json`)

## 2026-11-29 Active virtual-register region protection

The stage-6 test implements an array of two eight-bit virtual registers at memory offset 8. IEEE 1800.2-2020 §18.9.1.1.5 prohibits releasing its implementation through the memory allocation manager. The fixture expects the manager to retain the original descriptor and reject an overlapping reservation. In a separate model, the virtual register releases its own region under §18.9.1.1.6. The array becomes unimplemented and the range can be reserved again. The observations cover allocation state and avoid requiring a particular diagnostic for the direct manager call. [Virtual-register region test](../tests/u18/test_mam_cannot_release_active_virtual_register_region.sv)

At seeds 1 and 73, Verilator 5.054 and both the baseline and November 29 Ghost binaries in library mode found that pinned UVM 2020.3.1 removed the descriptor and allowed the overlapping reservation while the array still held its region and memory handles. The virtual register release passed in the separate model. In an isolated UVM copy, guarding manager release when a registered virtual register still owned the descriptor restored both checks in both simulators at both seeds. pyslang 12.1.0 elaborated the test. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Cause record](../coverage/known_causes.json) · November 29 Ghost measurements (local, `out/mam-active-vreg/latest-results.json`) · Isolated UVM control (local, `out/mam-active-vreg/control-results.json`)

## 2026-11-30 Reconfiguration with a crossing reservation

The stage-6 fixture attempts to shrink the managed range from 4–27 to 8–23 with two bytes per location. A reservation at 14–15 stays active. Two separate managers each hold a second reservation, at 6–9 or 22–25, so the shrink would cut through a live region at the lower or upper bound. Under IEEE 1800.2-2020 §§18.12 and 18.12.4.2, both descriptors must stay allocated and the original range remains usable. After explicitly releasing the crossing region, the same candidate applies, the inner descriptor survives, the old-only range is rejected and the new boundary is usable. The test checks the reported old configuration after the successful retry. [Reconfiguration test](../tests/u18/test_mam_reconfigure_preserves_regions_crossing_candidate_bounds.sv)

Verilator 5.054 and Ghost verified the tagged fixture at seeds 1 and 73. The newer Ghost build matched in both default and strict library mode. In an isolated UVM copy, bypassing the live-region check installed the proposed bounds early and blocked the old-only reservations. Both seeds detected that change at each bound. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Current measurements](results.md#current-snapshot) · Bounds check control (local, `out/mam-shrink-crossing/control-comparison.json`)

## 2026-11-30 Preserving byte width on reconfiguration

IEEE 1800.2-2020 §18.12.4.2 fixes the number of bytes per location when a memory allocation manager is constructed. The stage-6 test attempts to change two bytes to four and four to two, starting with an empty manager and keeping its bounds. A later five-byte reservation at location 4 occupies locations 4–6 and six bytes at width two, or locations 4–5 and eight bytes at width four. A compatible change to bounds 3–12 returns the previous width, retains the new reservation, and still uses the original width. [Location-width test](../tests/u18/test_mam_reconfigure_keeps_location_width.sv)

Verilator 5.054 and Ghost in library mode matched the tagged fixture at seeds 1 and 73. The newer Ghost build also matched in strict mode. An isolated UVM copy that skipped the width check used the requested width for new reservations, and both seeds detected the changed geometry in both directions. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Current measurements](results.md#current-snapshot) · Width check control (local, `out/mam-location-width/control-comparison.json`)

## 2026-12-02 Switching bounds and allocation settings

Under IEEE 1800.2-2020 §18.12.4.2, the stage-6 test changes the bounds from 0–15 to 4–19 and the settings from GREEDY/BROAD to THRIFTY/NEARBY, then restores the original configuration. Throughout, the manager uses two bytes per location and retains a reservation at 8–9. Each call returns the previous settings, and a query shows the requested configuration. A three-byte probe at the old-only edge returns null. The same size at the newly available edge reserves exactly two locations. The fixture checks the mode and locality as configuration values and probes the bounds with explicit reservations. [Combined reconfiguration test](../tests/u18/test_mam_reconfigure_switches_bounds_and_allocation_settings.sv)

Verilator 5.054 and Ghost in library mode matched the tagged fixture at seeds 1 and 73. The newer Ghost build also matched in strict mode. In two isolated UVM copies, keeping either the old mode or the old locality caused the initial configuration check and the returned configuration on restoration to differ at both seeds. The bounds probes still matched. pyslang 12.1.0 elaborated the fixture. kirimasim 0.2.1 stopped at the existing unsupported `uvm_object_wrapper` type. [Current measurements](results.md#current-snapshot) · Configuration controls (local, `out/mam-settings-switch/control-comparison.json`)

## 2026-12-02 Allocation choices after reconfiguration

Two cases change bounds from 0–23 to 4–27 with a reservation at 12–15. The THRIFTY case releases 8–11 before reconfiguration and allows either that released region or the fresh 24–27 range. The NEARBY case gives two fresh choices, 16–19 next to the held region and 24–27 farther away. The two-choice policies treat the starts equally. Separate GREEDY/BROAD controls with both ranges fresh prove that each fixed start fits the new bounds. The placement expectations follow IEEE 1800.2-2020 §§18.12.2.1 and 18.12.2.2. [THRIFTY test](../tests/u18/test_mam_thrifty_reuses_released_space_after_reconfiguration.sv) · [NEARBY test](../tests/u18/test_mam_nearby_uses_adjacent_space_after_reconfiguration.sv)

On seeds 1 and 73, configurations, controls, allocated geometry and the held descriptor all matched. Out of eight trials per seed, pinned UVM on Verilator 5.054 selected the THRIFTY range 4 and 5 times and the NEARBY range 6 times on each seed. Both Ghost builds selected the THRIFTY range 4 times on each seed and the NEARBY range 3 and 4 times. The current Ghost build gave the same results in strict mode. The pinned manager delegates start selection to the allocation policy, without using the mode or locality or tracking released ranges. [Cause record](../coverage/known_causes.json)

## 2026-12-02 First offset past a memory-region boundary

Two adjacent regions in one mapped memory occupy 4–5 and 6–7. An original user backdoor lets the test observe calls and storage values. Read, write, peek and poke work at the first region's last valid offset, and the neighboring descriptor can read its own first location. The fixture takes the within-region wording of IEEE 1800.2-2020 §§18.12.7.2.8, 18.12.7.2.9, 18.12.7.2.12 and 18.12.7.2.13 to confine access through the first descriptor. The test records this reading as qualified because the clauses describe in-range offsets. [Region-boundary test](../tests/u18/test_memory_region_first_offset_past_end_protects_neighbor.sv)

At seeds 1 and 73, Ghost in library mode and Verilator passed the valid controls. Pinned UVM let all four methods reach the neighboring reservation when the first descriptor received an offset equal to its length. The write and poke changed the neighbor's value. In an isolated UVM copy, including equality in each bounds check produced the expected results at both seeds. All three new fixtures elaborated under pyslang 12.1.0. kirimasim 0.2.1 reached the existing unsupported `uvm_object_wrapper` type. Boundary control (local, `out/repository-continuation-20261202/placement/region-control.json`) · [Cause record](../coverage/known_causes.json)

## 2026-12-02 Parameterized factory instance overrides across source files

The packet package defines 8-bit and 16-bit specializations. A second package installs a type-based instance override for the 8-bit proxy at `env.active.packet`. The test changes one criterion at a time while keeping the leaf name constant. Two requests matching both criteria return the replacement wrapper, while the same type at `env.preview` and the wider type at `env.active` retain their respective wrappers. Both packet widths preserve independent data. The expectation follows from 8.3.1.4.1, 8.3.1.5, 8.2.4.2.4 and B.2.1.2. [Fixture](../tests/u08/test_parameterized_factory_instance_override_matches_type_and_path.sv)

pyslang 12.1.0 elaborated the files with its default compilation-unit behavior. Verilator 5.054 and Ghost library mode matched at seeds 1 and 73. Ghost also matched under `--lrm-strict`. kirimasim 0.4.0 stopped at the existing unsupported `uvm_object_wrapper` type. Observations (local, `out/repository-continuation-20261202/factory/test_parameterized_factory_instance_override_matches_type_and_path/replay.json`)

## 2026-12-02 Region burst write through memory storage

A reservation covers absolute locations 8 through 11. A two-element `burst_write` from relative offset 2 reaches absolute locations 10 and 11 through a real `uvm_mem` and a user frontdoor. The case first validates the same storage model with a direct memory burst at locations 6 and 7. The two sentinels that would be overwritten by using the untranslated offset and the sentinels immediately before and after the burst stay intact. Section 18.12.7.2.10 describes the region transfer. The underlying memory method uses the starting offset specified in the prose of 18.6.5.3, whose printed declaration omits it. [Fixture](../tests/u18/test_memory_region_burst_write_updates_only_its_absolute_locations.sv)

Verilator 5.054 and Ghost library mode matched all three observations at seeds 1 and 73, including the exact end of the region. Ghost also matched in strict mode. pyslang 12.1.0 elaborated the fixture, and kirimasim 0.4.0 reached its existing unsupported `uvm_object_wrapper` type. Observations (local, `out/repository-continuation-20261202/burst/test_memory_region_burst_write_updates_only_its_absolute_locations/replay.json`)

## 2026-12-02 Requested size in a region burst read

A probe used the same kind of full-width storage to compare direct `uvm_mem::burst_read` with `uvm_mem_region::burst_read`. The direct call received two elements and returned the values at locations 6 and 7. When the caller allocated two elements for the region call, the frontdoor reached the translated offset 10, but the array returned empty with `UVM_IS_OK`. Ghost library mode and Verilator 5.054 agreed at seeds 1 and 73. Changing the region method's argument from `output` to `ref` in an isolated pinned UVM copy returned both values on Ghost at both seeds. Probe (local, `out/repository-continuation-20261202/region-read-probe/region_burst_reads.sv`) · Observations (local, `out/repository-continuation-20261202/region-read-probe/summary.json`)

Section 18.12.7.2.11 prints `output` and refers to 18.6.5.4, which takes `ref` and derives the number of beats from the existing array size. The result is recorded as a contract question for review. The existing region delegation fixture supplies the burst data in its memory double, so it exercises a different premise. [Delegation fixture](../tests/u18/test_memory_region_burst_read_delegates_relative_offsets_context_data_and_status.sv)

## 2026-12-02 FIFO flush with a pending producer

The original check assumed that a producer blocked on the full FIFO must leave its value in storage after a concurrent flush. Pinned UVM drains the mailbox until it is empty. A put that resumes while the drain is still active can complete and have its new entry removed by the same flush. The earlier Ghost run returned from the put with an empty FIFO and reached the watchdog in the subsequent blocking get. Earlier diagnosis (local, `out/library-retest-20261126/triage-483/findings.json`)

The revised fixture observes acceptance of the pending value through `put_ap` and checks the FIFO after both calls finish. An empty FIFO or a FIFO retaining the new value is valid. The old value must be absent, and a later put/get checks that an independent transfer still works. The observations follow 12.2.4.2.1, 12.2.8.1.5 and 12.2.8.2.6. Verilator 5.054 and both Ghost library-mode builds matched at seeds 1 and 73. The updated Ghost build also matched in strict mode. A separate replay logging occupancy found one retained entry on Verilator and zero on Ghost at both seeds. The historical bundled-mode run has a different input fingerprint for this case. [Revised fixture](../tests/u12/test_tlm_fifo_flush_releases_capacity_to_an_already_blocked_producer.sv) · Observations (local, `out/repository-continuation-20261202/fifo/test_tlm_fifo_flush_releases_capacity_to_an_already_blocked_producer/replay.json`) · Occupancy control (local, `out/repository-continuation-20261202/fifo/occupancy-control/results.json`)

## 2026-12-02 Failed beats in wide register reads

A 32-bit RW register is read in two 16-bit beats. The fixture fails the first beat and the final beat in separate trials. An incomplete read leaves the mirror intact and publishes nothing. The expectation to preserve the mirror and desired value after a failed read follows a joint reading of 19.3.2.1, 19.1.2.6, 17.2.2.1 and 18.4.4.15. Per-beat status aggregation is implicit in those clauses, so the cause record marks this as an interpretation. Each successful read immediately afterward predicts and publishes the retry's own value, `b6d29a13`. [Fixture](../tests/u19/test_reg_predictor_wide_read_preserves_mirror_after_failed_beat.sv) · [Cause record](../coverage/known_causes.json)

At seeds 1 and 73, Ghost in library mode and Verilator 5.054 preserved the original value `11223344` when the first beat failed. When only the final beat failed, both changed the mirror and desired value to `cf77a53c`. The pinned predictor caches the first beat's status in the pending item. Propagating `UVM_NOT_OK` before completing the pair in an isolated UVM copy made both trials match on Ghost. Both retries succeeded in every run. pyslang 12.1.0 elaborated the case, and kirimasim 0.4.0 stopped at its existing `uvm_object_wrapper` limitation. Replay (local, `out/predictor-failed-beat/test_reg_predictor_wide_read_preserves_mirror_after_failed_beat/replay.json`) · Isolated control (local, `out/predictor-failed-beat/control.json`)

## 2026-12-04 Three-word register reads in different arrival orders

A 16-bit little-endian bus supplies a 48-bit register's middle, high, and low words in that order. Under 19.3.2.1, the first two words leave the mirror and publication count intact. When all three arrive, the predictor places the words by address and publishes `fed12ea57a36`. A second read arrives high, low, then middle and publishes `54abcf980312` only at completion. The fixture also checks the publication's target, address map, and read kind. [Fixture](../tests/u19/test_reg_predictor_three_word_reads_complete_in_address_order.sv)

With pinned UVM 2020.3.1, Verilator 5.054 and Ghost in library mode matched all six lines at seeds 1 and 73. pyslang 12.1.0 elaborated the fixture successfully. The kirimasim development build `d9d77154` loaded the SIR compiled from the same input and matched all six lines across seeds 1 and 73 and the `vm` and `native` tier settings. Verilator result (local, `out/kirimasim-uvm-main-d9d77154/three-word-verilator.json`) · Ghost seed 1 (local, `out/kirimasim-uvm-main-d9d77154/three-word-ghost-raw-1.json`) · Ghost seed 73 (local, `out/kirimasim-uvm-main-d9d77154/three-word-ghost-raw-73.json`) · kirimasim result (local, `out/kirimasim-uvm-main-d9d77154/three-word-kirimasim-results.json`)

## 2026-12-04 Dynamic array direction in a region burst read

In a standalone SystemVerilog control, a caller allocates a dynamic array of two words. An `output` wrapper passes an empty array to the backend's `ref` parameter. A `ref` wrapper preserves both elements, and an `output` wrapper that allocates the explicitly requested count also reads two words. These expectations follow IEEE 1800-2023 clauses 7.5 and 13.5. Verilator 5.054, Ghost in default and strict modes, and kirimasim development build `d9d77154` with the VM tier matched all seven lines at seeds 1 and 73, for eight trials. [Standalone fixture](repro/2026-12-04/region_burst_array_direction.sv) · [Expected observations](repro/2026-12-04/region_burst_array_direction.expected) · [IEEE 1800-2023](https://ieeexplore.ieee.org/document/10458102)

In the pinned UVM library, `uvm_mem_region::burst_read` passes its `output` array directly to `uvm_mem::burst_read`, which uses the length of its `ref` array. That accounts for the empty result when the caller preallocates the array. How to supply a requested word count through the region API remains an interpretation question under IEEE 1800.2-2020 clauses 18.12.7.2.11 and 18.6.5.4. [Earlier UVM replay](#2026-12-02-requested-size-in-a-region-burst-read) · [IEEE 1800.2-2020](https://standards.ieee.org/ieee/1800.2/7567/)

## 2026-12-04 A frontdoor byte mask on a real RTL word

A 16-bit RTL word begins at `0xab5d` and the register model contains only its high-byte field. With a byte-enabled frontdoor, writing `0x43` to that field should issue mask `2` under 18.5.5.9 and leave `0x435d` for a full readback. [Fixture](../tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv) · [IEEE 1800.2-2020](https://standards.ieee.org/ieee/1800.2/7567/)

Pinned UVM 2020.3.1 reports the field as individually accessible. Its mask counts the leading byte added by the eight-bit shift as enabled. Verilator 5.054 and Ghost in default and strict modes produced mask `3` and read back `0x4300` at seeds 1 and 73. An isolated UVM copy that disabled the leading lane matched all expectations on Ghost at both seeds in both modes. The cause record attributes the discrepancy to the pinned library. Replay and isolated control (local, `out/rtl-field-mask-isolation/summary.json`) · [Cause record](../coverage/known_causes.json)

The kirimasim development build `d9d77154` reported the RTL driver's virtual-interface class property as unsupported. Its existing standalone `property` control produced the same diagnostic on that build. kirimasim result (local, `out/rtl-field-mask-isolation/kirimasim.json`) · [Standalone upstream control](https://github.com/kurochan001/kirimasim/blob/d9d771544d5579a976824dc7eb6d4f119ba50a24/tests/cli/run_virtual_interface_tests.py#L36)

## 2026-12-05 Icarus Verilog, iverilog-uvm and Lyra comparison

Following the proposal of Issue #1, the UVM fork iverilog-uvm, the official Icarus Verilog at master and at 13.0, and Lyra were built from source on x86-64 Ubuntu 24.04 and measured. The conditions were pinned UVM 2020.3.1, `UVM_NO_DPI` and the time scale `1ns/1ps`, and no expectation was changed. [Issue #1](https://github.com/kurochan001/kirimasim-uvm-tests/issues/1) · [Results and method](results.md#icarus-verilog-and-lyra-comparison)

iverilog-uvm `ab8fcba0` passed stage 0 and the 31 representatives on both seeds. Over all 2,826 inputs it matched 2,244 runtime observations on both seeds 1 and 73, with 2 expected compiler rejections. Of the official builds, master `df626f7b` reports a struct of the pinned UVM as unsupported and 13.0 stops at a syntax error in the pinned UVM, so neither passes stage 0. Lyra `3bdf49ae` matched stage 0 and the 31 representatives; its full run is in [Lyra over every input](#2026-12-05-lyra-over-every-input).

Three things were learned during the measurement. The Lyra runner was a draft that had not run against a Lyra build. It ran `clang++` under the name of the link's target, which made every link fail; that is fixed, and a build that reports no version is now identified by the SHA-256 of its executable. In three tests of iverilog-uvm `vvp` keeps allocating memory, so the full runs limited the address space of each process to 8 GB. For 80 of the tests that expect a compile rejection, the only reason for the mismatch was that Icarus Verilog diagnostics have no column. [Lyra runner](testing.md#lyra) · [Icarus Verilog runner](testing.md#icarus-verilog)

For step 4 of the Issue, the manual workflow [Compare](../.github/workflows/compare.yml) builds iverilog-uvm `ab8fcba0` from source on GitHub Actions and runs the 31 representatives on seeds 1 and 73. It is separate from Check and Regression and changes no record. Its first run, [run 47492798698](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/47492798698), matched all 31 on both seeds. The official Icarus Verilog stops in `uvm_pkg` and has no job. Lyra has no job either. [Compare in the testing guide](testing.md#icarus-verilog)

## 2026-12-05 kirimasim 0.5.0 release over every input

The kirimasim 0.5.0 release commit `f4013f2c` was built with the `release` preset and ran all 2,826 inputs of `2c0bff25` under the conditions of the `56bf484f` run: pinned UVM 2020.3.1, the default seed, DPI disabled and 900 seconds per input. It had 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported, with no timeouts or crashes. In the README figure its row replaces that of `56bf484f`; on the figure's 2,822 inputs it has 2,170 runtime matches, 97 expected rejections, 385 failures and 170 unsupported. The timeline card of `56bf484f` stays, because it is a dated checkpoint. In the English figure the row is named `kirimasim 0.5.0`: with the word release, the name runs into the summary in wide fonts. [0.5.0 full run](kirimasim-stages.md#kirimasim-050-release-full-run)

## 2026-12-05 Lyra over every input

Lyra `3bdf49ae` ran all 2,826 inputs of `2c0bff25` with pinned UVM 2020.3.1, `UVM_NO_DPI` and the time scale `1ns/1ps`, once with the default seed, with 3,600 seconds per input and a limit of 16 GB on the address space of each process. It had 2,260 runtime matches, 99 expected compiler rejections, 400 failures and 67 unsupported, 61 of them because the runner passes no DPI. No test timed out. The 99 expected rejections are the same tests as for the kirimasim 0.5.0 release. Of the 2,250 tagged runtime tests, 2,242 match. On the figure's 2,822 inputs Lyra has 2,259 runtime matches, 97 expected rejections, 399 failures and 67 unsupported, and its row in the README figure no longer has unmeasured inputs. [Results and method](results.md#icarus-verilog-and-lyra-comparison)

The measured executable was built with `bazel build -c opt //:lyra`. The first full run used the executable of `bazel build //:lyra` from Lyra's README, which uses Bazel's default compilation mode `fastbuild`. Its build of the stage 0 test took 510 seconds, against 95 seconds for the `-c opt` executable under the same load, so that run was stopped after 912 tests and the full run was started again with the `-c opt` executable. For those 912 tests the verdicts and recorded reasons of the two executables are the same. The `-c opt` run took 4 hours 40 minutes with 16 tests at once. The figures for build time in the [Lyra runner](testing.md#lyra) section now name the build mode.

## 2026-12-06 kirimasim 5fc42115 over every input

kirimasim `5fc42115`, the head of `main` after the 0.5.0 release, was built on the Mac with the `release` preset and ran all 2,826 inputs of `27f6eee4` under the conditions of the 0.5.0 run: pinned UVM 2020.3.1, the default seed, DPI disabled and 900 seconds per input. It had 2,171 runtime matches, 99 expected compiler rejections, 386 failures and 170 unsupported, with no timeouts or crashes, and every stage has the counts of 0.5.0. Compared with `56bf484f`, 13 tests that had been unsupported for a class property of virtual interface type match and 2 fail. In the README figure its row replaces that of 0.5.0, with the same counts on the 2,822 inputs. The `v0.5.0` tag points to `ec31382c` on `release/0.5.0-counts`, and its source changes after `f4013f2c` are also on `main`. [5fc42115 full run](kirimasim-stages.md#kirimasim-5fc42115-full-source-run)

## 2026-12-11 Nightly results on the results branch

At the owner's request, Nightly ([`nightly.yml`](../.github/workflows/nightly.yml)) runs the suite every night as the Nightly of kirimasim-tests does, and the README shows the latest night. It builds the latest `main` of kirimasim and of iverilog-uvm from source, runs every test with the pinned UVM 2020.3.1 library, DPI disabled and 900 seconds per test, kirimasim with its default seed and iverilog-uvm with seeds 1 and 73, and adds the results to the history on the `results` branch. [`results_history.py`](../tools/results_history.py), adapted from kirimasim-tests, writes the report and its charts there; the README of `main` shows `charts/summary.svg` of that branch. [`merge_seeds.py`](../tools/merge_seeds.py) merges the two seeds of iverilog-uvm, and [`results_ratchet.py`](../tools/results_ratchet.py), copied from kirimasim-tests, fails the kirimasim job when a test that matched the night before no longer does. The runners, the tests and the stored records are unchanged. [Nightly](results.md#nightly) · [Provenance](provenance.md#nightly-history-and-ratchet)

## 2026-12-12 Nightly separates differences caused by the pinned library

At the owner's request, the Nightly report counts apart the differences whose test has the cause `library` or `interpretation` in [the cause record](../coverage/known_causes.json): the pinned library keeps those tests from their expectation on any simulator. They remain differences, as the requirement was not observed, but no longer mix with the differences that measure a simulator. In the run of 2026-12-11, 380 of kirimasim's 386 differences and 381 of iverilog-uvm's 519 are of this kind. The record of that run on the `results` branch was completed from its job logs, which list every test that did not match with its reason. [Nightly](results.md#nightly)

## 2026-12-12 Nightly also runs UVM 2020.3.2

At the owner's request, Nightly also runs kirimasim and iverilog-uvm on every test with UVM 2020.3.2, the release that Accellera published as an archive in August 2026, beside the pinned 2020.3.1. The owner chose to keep 2020.3.1 as the pinned release and add 2020.3.2 to Nightly, rather than move the suite: every input fingerprint names the lock, so a move would need the Verilator tags and the 474 entries of the cause record measured again, and kirimasim cannot compile 2020.3.2 yet ([kirimasim#203](https://github.com/kurochan001/kirimasim/issues/203)). [`third_party/uvm-2020.3.2.lock`](https://github.com/kurochan001/kirimasim-uvm-tests/blob/f36e8093c2a0fea6399a54461ec7a6af761e9873/third_party/uvm-2020.3.2.lock) names the archive and its 339 files; `tools/fetch_uvm.py --lock` fetches it, and [`tools/run_with_uvm.py`](../tools/run_with_uvm.py) runs a runner with it without changing the runner or the fingerprinted files. The history keeps these results as `kirimasim@2020.3.2` and `iverilog-uvm@2020.3.2`, and the report compares each with the pinned release. Before the first run, a check of the 2020.3.2 sources found that the library text cited by 2 of the 333 library entries of the cause record changed; its release notes list 21 fixed errata, among them Mantis 8599 (name lookups that work only after `lock_model()`), which is the cause of some recorded differences although its cited text is unchanged. Only the runs show which results change. [Nightly](results.md#nightly)

## 2026-12-12 Nightly also runs Xezim

At the owner's request, Nightly also builds the latest `main` of [Xezim](https://github.com/aionhw/xezim), an open-source SystemVerilog simulator written in Rust (Apache-2.0), and runs every test with it under the conditions of iverilog-uvm: the pinned UVM 2020.3.1, DPI disabled, 900 seconds per test and seeds 1 and 73, a test matching only when it matches on both. The owner chose Nightly over a local measurement, and chose not to add Xezim to the results that a report may cite ([Q63](faq.md#q63-does-this-project-run-or-reuse-results-from-commercial-simulators), [Q64](faq.md#q64-may-an-issue-include-commercial-simulator-output-or-diagnostics)); the UVM 2020.3.2 runs stay those of kirimasim and iverilog-uvm. The new runner [`run_xezim.py`](../tools/run_xezim.py) runs Xezim once per test with the pinned library before the test, and reports as unsupported only the tests that need DPI, as Xezim has no form for an unsupported construct. Before Nightly ran it, a temporary workflow built Xezim `d79a26a4` (0.11.7) on `ubuntu-24.04` as Xezim's own CI does and ran every test once with seed 1 with a draft of the runner: 2,198 runtime matches, 13 expected compiler rejections, 554 failures and 61 unsupported tests, all of them DPI cases. Of the failures, 369 are differences that the cause record gives to the pinned library; 81 tests that expect a rejection were rejected without the expected place or words, and 6 were accepted; 57 simulation tests stopped before the simulation. The build took about 10 minutes and the run 11 minutes on four cores. [Xezim runner](testing.md#xezim) · [Nightly](results.md#nightly)

## 2026-12-12 The packer capacity tests lose their Verilator tag

[Issue #2](https://github.com/kurochan001/kirimasim-uvm-tests/issues/2) asked why Verilator 5.054 matches [the 8-bit](../tests/uB/test_size_version_packer_minimum_capacity_8_83.sv) and [the 64-bit](../tests/uB/test_size_version_packer_minimum_capacity_64_83.sv) packer capacity tests while kirimasim and iverilog-uvm do not. The pinned packer stores its two positions in the first 64 of its 32768 bits, so the last 64 bits of a 32768-bit history lie beyond the vector, and a standalone example showed that Verilator writes and reads bits beyond a 32768-bit vector in its lowest bits. Whether the 32768-bit minimum of 1800.2-2020 B.6.3 counts the bits that an implementation reserves is not settled by its text; the owner approved reading it as a capacity for fields. Both tests lost their `verilator@5.054` tag, and the cause record gives them the cause interpretation with the basis `ambiguity`. So that a test that Verilator matches only through its own difference from IEEE 1800-2023 can have an entry, the record's format (schema version 3) adds `verilator_match`, the reproducer that shows the difference: `check --results` expects a pass for such an entry, and Check rebuilds the reproducer. The expectations and `:spec_check:` are unchanged. There are now 2343 tagged tests, 475 entries of known differences and 398 inputs that the pinned library keeps from their expectation. [The note on the capacity tests](known-differences.md) · [Causes](known-differences.md#causes-of-the-known-differences)

## 2026-12-12 The Xezim runner reads a place after the message

At the owner's request, [`run_xezim.py`](../tools/run_xezim.py) moves the place of an elaboration error that Xezim writes after the message, as in `Simulation error: Illegal access to protected member 'new' at <file>:<line>:<column> (…)`, to the front, in the form `Simulation error: <file>:<line>:<column>: …` of Xezim's other elaboration errors, before it checks the messages. Xezim's source gives there the place of the offending code; the runner changes nothing else, and the tests and their `:expected_stderr_regex:` are unchanged. Of the 81 tests that Xezim `d79a26a4` rejected in the Nightly of 2026-12-12 without the expected place or words, seven name their place after the message and would match at both seeds. Seventy-three name no place, which the tests require so that the error is that of the test's own illegal code, and one uses other words; they still fail. [Xezim runner](testing.md#xezim)

## 2026-12-12 Lyra and Ghost in the Nightly report

At the owner's request, the report and the charts of the `results` branch also show Lyra and Ghost, which the Nightly cannot run: Lyra needs x86-64 Linux and took 4 hours 40 minutes for every test with 16 at a time, and Ghost's executable is private. Their rows are local runs, marked local and kept with their dates: Lyra `3bdf49ae` on December 5 at suite `2c0bff25`, once with its default seed (2,359 matches, 400 differences, 67 unsupported), and Ghost on December 4 at suite `8c78e3b2`, seeds 1 and 73 merged (2,333 matches, 493 differences). The input fingerprints of all 2,826 tests in each record were checked to be those of its suite commit. So that such a run is counted with the tests, stages and causes of the suite it ran, [`results_history.py`](../tools/results_history.py) `update` takes `--suite`, a checkout of that commit; the notes of the report describe the two rows. [Nightly](results.md#nightly)

## 2026-12-12 A full Regression also runs the spec-only tests and keeps its record

So that the Nightly report can show Verilator 5.054, which the owner asked for, a full run of [Regression](../.github/workflows/regression.yml) now also runs the 475 two-state spec-only tests, selected with the new `--all` of [`ci_select.py`](../tools/ci_select.py): 2,818 tests in 20 shards of 141 or 140. The runner reports a spec-only test that differs as `known`, so only a tagged check fails a shard, as before; the eight four-state tests are not run. Each shard of a full run keeps its record, and the last job merges the 20 records with the new [`merge_parts.py`](../tools/merge_parts.py), which requires every selected test exactly once, into the artifact `verilator-regression`, kept for 90 days. A narrowed run still selects only tagged checks and keeps no record. The full run took about 11.5 hours on December 5, and the added tests lengthen each shard by about a fifth. [Continuous integration](results.md#continuous-integration)

## 2026-12-12 The Nightly adds the latest full Regression of Verilator

The Nightly report also shows Verilator 5.054, as the owner chose, from the weekly Regression rather than from a nightly run, as a full run takes many hours and the results of the fixed release change only with the tests. Before each night, the publish job of the [Nightly](../.github/workflows/nightly.yml) adds the newest record `verilator-regression` of a full Regression on `main` that the history does not hold yet, at the time of that record, counted with `--suite` in a checkout of the commit that Regression ran; it needs the permission to read the artifacts of Actions. A failure of that step leaves Verilator out of the night without stopping it. The note of the report says that the tests are tagged where Verilator matched, so its matches are a reference rather than an independent measurement. The first such record is that of the next full Regression. [Nightly](results.md#nightly)

## 2026-12-12 Moving the pinned UVM to 2020.3.2: the plan and its first stage

The owner decided to move the pinned UVM library from 2020.3.1 to UVM 2020.3.2. The expectations stay those derived from IEEE 1800.2-2020; what moves is the library the tests are measured with and the records tied to it: the `:uvm:` of all 2,826 tests, the lock, the input fingerprints, the 476 entries of the cause record, the Verilator tags and about 106 mentions in the documents. Of the 558 places of library code that the cause record quotes, 555 are unchanged in 2020.3.2, but behavior can change around an unchanged quote, as for `get_reg_by_name`, so the move is decided by runs. In a trial of 11 tests on the Mac, Verilator 5.054 compiled 2020.3.2; six of the seven tests whose difference the record gives to the pinned library and that matched on kirimasim with 2020.3.2 matched too, and three tagged tests no longer matched. One of these shows a new difference of 2020.3.2 from the standard: its `uvm_coreservice_t` adds a pure virtual method `get_test_runner`, which F.4.1.4 does not list, so a concrete class with the 26 methods of the standard is illegal with it. The owner chose these steps: first, Verilator 5.054 runs the 2,818 two-state tests with 2020.3.2 on the WSL2 machine, before `main` changes ([`HANDOFF.md`](../HANDOFF.md)); then the tests whose result changes are checked against the standard; then the release is switched item by item. Differences of 2020.3.2 from the standard, such as `get_test_runner`, are recorded with the cause library as before, and a report upstream is the owner's decision. After the move, the Nightly no longer runs 2020.3.1, and Ghost and Lyra are measured again with 2020.3.2. For the first stage, [`run_with_uvm.py`](../tools/run_with_uvm.py) also accepts `run_verilator.py`, whose record then names the release in `uvm` and is not evidence for a tag.

## 2026-12-13 Local records are named instead of linked

In 11 documents, 270 Markdown links pointed to local records under `out/`. As `out/` is ignored by Git, none of them could be opened on GitHub or in a fresh clone. Each now names its path as text, such as `out/issue1/iverilog-uvm-full-seed-1.json`, and keeps its label and the word local; [`HANDOFF.md`](../HANDOFF.md) says that these paths are not on GitHub. The records, results and counts are unchanged. Every other relative link points to a tracked file and anchor, and every link to this repository on GitHub opens.

## 2026-12-13 Verilator reasons without the path of the checkout

When a build error is in an included file, such as a helper of a test or a UVM source, Verilator names the file by the path it was found under, which begins with the path of the checkout; the runners recorded that path in the reason. A local record of the WSL2 machine held it in 24 reasons, which were trimmed by hand with the owner's approval before the record was pushed. The four Verilator runners ([`run_verilator.py`](../tools/run_verilator.py), [`run_verilator_cmdline.py`](../tools/run_verilator_cmdline.py), [`run_verilator_hdl.py`](../tools/run_verilator_hdl.py) and [`run_verilator_regex.py`](../tools/run_verilator_regex.py)) now remove the path of the checkout from each reason, so that such an error reads `tests/u18/helpers79/hdl_views79.svh:12:8: …` on any machine. Verdicts are unchanged; the runner fingerprint changes.

## 2026-12-13 The pinned UVM moves to 2020.3.2

The pinned library is now UVM 2020.3.2 ([`third_party/uvm.lock`](../third_party/uvm.lock)), as the owner decided on December 12. Accellera publishes this release only as an archive on accellera.org, so every job now fetches it through [`.github/actions/fetch-uvm-release`](../.github/actions/fetch-uvm-release/action.yml), which keeps the checked tree in the Actions cache and asks the host once. All 2,826 tests name 2020.3.2 in `:uvm:`; nothing else in a test changed except as said below, so the expectations, which come from IEEE 1800.2-2020, are unchanged. The input fingerprints of [the test index](../coverage/test_index.json) and [the cause record](../coverage/known_causes.json) were recomputed: the lock is an input of every test, and the change of each test file is only that line, which a script checked, so the links of the requirement ledger were not reassessed.

The WSL2 run of Verilator 5.054 with 2020.3.2 over the 2,818 two-state tests ([`HANDOFF.md`](../HANDOFF.md)) compared with the pinned 2020.3.1 changed ten results; one of them, [the GREEDY low-history fixture](../tests/u18/test_mam_greedy_fresh_low_history_89.sv), was already known to match at seeds 1 and 73 and to differ at seed 2 ([2026-11-28](#2026-11-28-greedy-allocation-history)), and an unchanged `uvm_mem_mam.svh` matches at the same six of twelve seeds on both releases, so nine changed with the release. kirimasim and iverilog-uvm with 2020.3.2 in the Nightly of December 12 changed the same nine. Six tests that the record gave to the pinned library match, because 2020.3.2 fixed what their entries quote: a register looked up by name before `lock_model` ([0](../tests/u01/test_case_sensitive_register_0_101.sv), [1](../tests/u01/test_case_sensitive_register_1_101.sv), [local scope](../tests/u18/test_block_register_name_lookup_prefers_local_scope_and_finds_descendants.sv)), a block under a child ([block lookup](../tests/u18/test_block_name_lookup_uses_simple_descendant_names_and_excludes_external_roots.sv)), the deletion of a run-test callback ([bracket](../tests/uF/test_run_test_callbacks_bracket_real_phasing_and_observe_core_lifecycle_states.sv)) and the core state that `pre_run_test` sees ([without deletion](../tests/uF/test_run_test_callbacks_without_deletion_observe_each_registered_hook_and_core_states.sv)). Their entries are removed and they name `verilator@5.054`. 2020.3.2 also declares three more pure methods in `uvm_coreservice_t` (`get_test_runner`, `set_core_state` and `initialize`), so [the shared helper](../tests/uF/helpers64_decl_control/core_decl_control_bodies64.svh) of [the pinned-hook control](../tests/uF/test_pinned_core_extra_hook_control_dispatches_all_twenty_six_standard_methods.sv) and the 26 fixtures that each omit one printed method implements them beside `get_phase_hopper`, and their comments say "extra hooks"; the 27 tests match with Verilator 5.054 and 2020.3.2 at seeds 1 and 73, and slang elaborates all 2,826 tests without a new problem. The two tagged tests that 2020.3.2 keeps from their expectations are recorded in the next entry. [The API census](../coverage/api_census.json) is unchanged except for the release: both releases carry 1,764 clause annotations.

## 2026-12-13 Two differences of UVM 2020.3.2 from the standard

Two tagged tests that matched with 2020.3.1 do not match with the pinned 2020.3.2, with Verilator 5.054, kirimasim or iverilog-uvm, because the library departs from the standard. Their expectations stay, they no longer name `verilator@5.054`, and [the cause record](../coverage/known_causes.json) gives them the cause library, as the owner decided for such differences.

- [Combined pack and unpack flags](../tests/u05/test_field_op_rejects_combined_pack_unpack_flags.sv): 5.7.2.2 makes it an error when the reserved bits of `op_type` match more than one operation. The 2020.3.2 `set` tests `flag_check & !$onehot(flag_check)`; under IEEE 1800-2023 Table 11-21 the 1-bit result of `!` is extended to the width of `flag_check`, so only bit 0 (`UVM_COPY`) can make the condition true. [Combined copy and compare flags](../tests/u05/test_field_op_rejects_combined_copy_compare_flags.sv), whose flags include bit 0, still report the error on all three simulators.
- [Pre-abort callbacks after the component hooks](../tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv): F.7.3.2 lists in order the state `UVM_CORE_PRE_ABORT` (a), `uvm_component::pre_abort` on the hierarchy (b) and the `pre_abort` of the run-test callbacks (c). The 2020.3.2 `die` calls the callbacks from the state change of a), through `core_state_change`, before the component hooks.

The entry of [the test that implements every declared core-service method](../tests/uF/test_core_service_all_declared_methods_dispatch_through_the_abstract_base_view.sv) now quotes all four pure methods that the pinned `uvm_coreservice_t` adds to F.4.1 (`get_phase_hopper`, `get_test_runner`, `set_core_state` and `initialize`). Accellera's `DEVIATIONS.md` of 2020.3.2 lists none of these differences. Whether to report them upstream is the owner's decision.

## 2026-12-13 The Nightly runs only the pinned release

With 2020.3.2 pinned, the Nightly no longer runs kirimasim and iverilog-uvm a second time with another release, as the owner decided: the release it ran beside the pinned one is now the pinned one, and 2020.3.1 is not kept. The history keeps the earlier runs, and the report ([`results_history.py`](../tools/results_history.py)) no longer shows a track of a release that has since become the pinned one (`kirimasim@2020.3.2` and `iverilog-uvm@2020.3.2`), names the release in a row measured with another one, such as `Lyra (UVM 2020.3.1)` until Lyra is measured again, and says from which run the pinned release applies. A Ghost record names its release as `test_uvm`, which the history now reads too. [`third_party/uvm-2020.3.1.lock`](../third_party/uvm-2020.3.1.lock) replaces the lock of 2020.3.2, which is now [`uvm.lock`](../third_party/uvm.lock), so that [`run_with_uvm.py`](../tools/run_with_uvm.py) can still compare the earlier release locally.

## 2026-12-13 The documents follow the pinned UVM 2020.3.2

The documents name UVM 2020.3.2 as the pinned library and give the counts that follow from the switch: 2347 tagged tests and 479 spec-only, 471 of them two-state; 471 known differences, of which 328 have a library cause; 2432 inputs that measure kirimasim against the standard and 394 that the pinned library keeps from their expectation; and 778 recorded tests in stage 6. The result tables name the release of each row: the earlier rows stay those of UVM 2020.3.1, and a row gives the run of Verilator 5.054 with UVM 2020.3.2 on WSL2 before the switch, with its three failures and what the switch made of them. No full Regression has run with 2020.3.2 yet. In the [known differences](known-differences.md#pinned-library-limitations), the six tests that 2020.3.2 fixes leave the list of spec-only tests, and the two that differ with 2020.3.2 alone are described with their clauses. The stage tables keep their links to the commit of 2020.3.1, as 2020.3.2 is not on GitHub, and say that its `run_test` moved to `uvm_test_runner.svh`. The request to WSL2 in [`HANDOFF.md`](../HANDOFF.md) becomes a record of the run, with a link to the steps as they were. In local runs on the Mac with 2020.3.2 at seeds 1 and 73, the separate conditions gave the results that they gave with 2020.3.1: the 20 tagged command-line checks and the 26 regex-DPI variants matched, the three untagged command-line tests stayed `known`, and 37 of the 38 HDL tests matched while the one that the cause record describes under its HDL condition differed, each in the way its entry says. The result tables say so for those three rows.

## 2026-12-13 The first night of a new pinned release

The Nightly ratchet fails the kirimasim job when a test that matched in the previous night no longer does, and the report lists the tests whose result changed since the previous run. On the first night with 2020.3.2 pinned, the previous night's results of kirimasim are those of 2020.3.1, so a change of the release would have been counted as a change of kirimasim and could have failed the job. When the night before also ran the newly pinned release, kept as `kirimasim@2020.3.2` with the same run, the ratchet and [`results_history.py`](../tools/results_history.py) now compare with those results instead; from the next night on, they compare with the pinned track again.

## 2026-12-13 A Regression record of another release is left out

The owner chose to bring the move to 2020.3.2 to `main` before a full Regression had run with it, instead of after one on the branch. The weekly Regression of December 13 ran on `main` with 2020.3.1, and the Nightly would have kept its record under `verilator@2020.3.1`, a row that would have stayed in the report beside the results of the pinned release, as a local trial of [`results_history.py`](../tools/results_history.py) showed. The [Nightly](../.github/workflows/nightly.yml) now leaves out a record of a full Regression made with another UVM release than the pinned one, so the report shows Verilator 5.054 from the first full Regression with 2020.3.2 on `main`. [Nightly](results.md#nightly)

## 2026-12-14 Ghost over every input with UVM 2020.3.2

With UVM 2020.3.2 pinned, Ghost ran all 2,826 inputs of `e68e039a` in library mode at seeds 1 and 73, with the private executable `bab5ba40edd9`, the DPI library and the seed profiles of its December 4 run. Each seed had 2,339 matches and 487 failures, with no crash or timeout. With the two seeds merged, there are 2,288 runtime matches and 51 expected compiler rejections, and 391 of the failures have a pinned-library cause. Against December 4, the six tests whose pinned-library differences 2020.3.2 removed now match, the order of the pre-abort callbacks, which 2020.3.2 changed, no longer matches, and the revised constant-field fixture matches as in its separate remeasurement. The four-state results are unchanged. Results and comparison

The merged record was imported into the history of the `results` branch as a local run, with the suite commit checked out as a worktree, after the input fingerprints of all 2,826 tests were checked to be those of `e68e039a`. The script of the run follows that of December 4 and did not write the release into the configuration. `test_uvm: 2020.3.2`, which `run_ghost.py` writes, was added to the merged record, so that the report names the release once another one is pinned. The Ghost rows of the report and of the README now show this run; the Lyra row stays the December 5 run with 2020.3.1 until it is measured again.

## 2026-12-16 Check the base declarations of the resource pool methods

The remaining test in [Issue #2](https://github.com/kurochan001/kirimasim-uvm-tests/issues/2) now omits the optional `virtual` qualifier on the derived `lookup_regex` and `lookup_scope` methods. The expected output and review status are unchanged. The test loses the `verilator@5.054` tag and gains a runtime entry with cause `library`. [Pinned library and control runs](known-differences.md#virtual-methods-of-the-resource-pool)

Of 2,826 tests, 2,346 are tagged and 480 are spec-only (472 two-state and eight four-state). The kirimasim targets are 2,431 measurable inputs and 395 with a library or interpretation cause. The December 14 full Regression measured the earlier fixture.

## 2026-12-17 Tests from the comparison with Accellera uvm-tests PR #1

The [comparison with the 27 proposed cases](accellera-pr1.md) found two behaviors that no standard test checked. [One new test](../tests/uF/test_first_init_selects_statically_constructed_core_service.sv) calls `uvm_init` for the first time with a core service built during static initialization and checks that this service and its factory are selected (F.3.1.3). [The other](../tests/u06/test_report_server_counts_repeated_errors_across_ids.sv) repeats an error ID and checks the severity total and the count of each ID (6.5.1.2.6, 6.5.1.2.8). Both match Verilator 5.054 at seeds 1 and 73 and carry its tag. The two files in `tests/compat/` stay outside the inventory. With these tests the suite had 2,828: 2,348 tagged and 480 spec-only.

## 2026-12-18 Regression tests for the three Accellera reports

The tests behind [issues #42 to #44](uvm-findings.md#regression-tests-for-the-three-reports) now observe the defects more directly. The [RTL field write](../tests/u18/test_rtl_field_frontdoor_write_preserves_unmodeled_byte.sv) samples the byte enables at the clock edge where the DUT accepts the write. The [pre-abort order](../tests/uF/test_run_test_pre_abort_callbacks_follow_component_cleanup_and_precede_final_aborted_state.sv) adds a child component and records what the callback reads. A [new packer test](../tests/uB/test_packer_byte_snapshot_preserves_payload_at_minimum_capacity.sv) restores byte arrays of 4,087 to 4,096 bytes with a second packer; its entry in the cause record is an interpretation, like those of the two direct-unpack tests. The suite has 2,829 tests: 2,348 tagged and 481 spec-only (473 two-state and eight four-state). 2,433 of them measure a simulator against the standard, and the pinned library keeps 396 from their expectation.

In pinned mode, `run_ghost.py` can now check the exact reports of a test whose expected errors change Ghost's exit code, listed in `ghost_report_exits.json` for 33 tests, and select options for each test. Per-test options

## 2026-12-18 Corrections from a review of the repository

- Ghost issues are cited by number alone. The documents linked to their tracker, which readers cannot open. [`test_public_names.py`](../tools/test_public_names.py), which Check runs with the other unit tests, accepts links to the owner's public repositories only and the simulator names that the suite uses.
- [`slang_elaborate.py`](../tools/slang_elaborate.py) and [`api_census.py`](../tools/api_census.py) quote each argument for slang. In a checkout whose path contains a space, slang had split the path and reported an error for every test.
- The test count of annex B in [the root table](requirements.md#review-work-queue-and-root-totals) (246) and the number of spec-only tests in [the handoff](handoff.md#files-and-local-material) (481) follow the current suite.

No test, expectation, runner or fingerprint changes.

## 2026-12-18 The test of two waiting processes becomes spec-only

The [test](../tests/uC/test_resource_modified_waiters_ignore_equal_values_and_all_wake_for_a_changed_write.sv) of two processes in `wait_modified()` loses its `verilator@5.054` tag and gets an entry with the cause `library`. The pinned task clears a shared flag as soon as one process resumes, so the process order, which IEEE 1800-2023 leaves open, decides whether the other returns. Four of the six simulators do not match. [Cause and control experiment](known-differences.md#two-processes-waiting-for-one-resource)

The expected output and the review status are unchanged. Of 2,829 tests, 2,347 are tagged and 482 are spec-only (474 two-state and eight four-state). 2,432 measure a simulator against the standard, and 397 have a library or interpretation cause. The December 14 full Regression measured the test while it was tagged.

## 2026-12-19 Four library differences measured with DPI enabled

A review of [the library findings](uvm-findings.md) ran four tests with the cause `library` again, this time with the library's command-line and regular-expression DPI code enabled. Verilator 5.054 ran each at seeds 1 and 73 with UVM 2020.3.2.

Three match there: two argument queries ([no match and repeated queries](../tests/uG/test_command_arg_values_clear_on_no_match_and_repeat_without_appending.sv), [several matches](../tests/uG/test_command_arg_values_collect_matching_suffixes_without_stale_entries.sv)) and [`+` in simplified notation](../tests/uF/test_is_match_plus_requires_at_least_one_character.sv). They join [the regex-DPI variants](testing.md#verilator-regex-dpi-variants), which now number 29. They keep the cause `library` for the ordinary run, because the code that the library uses under `UVM_NO_DPI` differs from the cited clauses, and their notes now give this limit.

The fourth, [a resource lookup with a regular expression](../tests/uC/test_resource_pool_regex_alternation_filters_names_and_scopes_without_queue_order.sv), still differs. C.2.4.4.7 calls the argument a regular expression and does not mention slashes. The library follows F.3.3.1, which treats an expression without slashes as simplified notation. A copy of the test that adds the slashes matches. Its cause is now `interpretation`.

No test file or expected output changed. The 474 two-state spec-only tests now have the causes library 329, interpretation 67, simulator 21 and condition 57. The library and interpretation causes together still cover 397 tests.

## 2026-12-20 Survey of a Verilator development build

Verilator 5.054 is still the newest release. To prepare for the next one, all 2,821 two-state tests ran with the development build 5.055 at [`3dd6e3d4`](https://github.com/verilator/verilator/commit/3dd6e3d4668a404ba1742dc7b4274220f5b606d1), with UVM 2020.3.2 and seeds 1 and 73 ([full run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50402783897), finished on December 19). The twenty command-line checks and the twenty-nine regex-DPI variants were not run.

- All 2,347 tests tagged `verilator@5.054` match.
- Of the 21 tests with the cause `simulator`, 13 match, two stop for another reason and six differ as before.
- Six of the ten [reproducers](known-differences.md#causes-of-the-known-differences) no longer show their defect ([separate run](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/50397555190) of the same build).

| Reproducer | Defect still shown | Tests | Result of the tests |
|---|---|---|---|
| `typedef-through-specialization-alias` | no | 1 | match |
| `class-event-trigger-then-wait` | no | 1 | match |
| `parameterized-base-pure-virtual` | no | 4 | match |
| `package-class-cast` | no | 4 | match |
| `finish-stops-the-caller` | no | 3 | match |
| `post-randomize-after-failure` | no | 2 | expected rows, but an undeclared `UVM_ERROR` |
| `dependent-type-parameter-default` | yes | 3 | still differ |
| `class-event-merge-old-waiter` | yes | 2 | still differ |
| `class-event-trigger-then-reassign` | yes | 1 | still differ |
| `wide-vector-out-of-range-index` | yes | 2 | still match only through this defect |

The two tests of a contradictory allocation policy ([0](../tests/u18/test_mam_policy_contradiction_then_repair_0_90.sv), [1](../tests/u18/test_mam_policy_contradiction_then_repair_1_90.sv)) now print the expected rows at seed 1. They stop at `UVM_ERROR [RegModel] Unable to randomize policy`, which [the report declarations](testing.md#time-unit-and-report-declarations) do not allow for them. IEEE 1800.2-2020 18.12.5.2 requires the null result and does not mention a report. Whether to declare it remains open until the suite moves to a newer release.

The suite stays on 5.054. No tag, expected output, cause or reproducer changes, and a release of 5.055 needs its own full measurement. [Every Regression](results.md#continuous-integration) now warns when Verilator has a release newer than the pinned one.

## 2026-12-27 The suite with the two modes of Kirima UVM

[Kirima UVM](https://github.com/kurochan001/kirima-uvm) is a modified UVM 2020.3.2 that builds two modes from one source: a compatible mode meant to keep the output of the official release, and a fix mode that adds corrections toward the standard. All 2,829 tests ran three times with kirimasim [0.7.4](https://github.com/kurochan001/kirimasim/commit/52b90da9e71db162c4394e8cb304a5aff1f72f81), a Release build on macOS arm64: with the pinned UVM 2020.3.2, and with each mode of the release [v2020.3.2-1](https://github.com/kurochan001/kirima-uvm/releases/tag/v2020.3.2-1) (patches 0001 to 0135). The runs had the settings of [the Nightly](results.md#nightly): the default seed, `UVM_NO_DPI` and 900 seconds per test. The compatible mode is the release archive as published. The runners pass no extra macro, so the fix mode is the same tree with `` `define KIRIMA_UVM_FIX_ALL `` below the guard of `src/kirima/mode.svh`, which is how the project's own preparation tool selects that mode. Each build had its own lock, and [`run_with_uvm.py`](../tools/run_with_uvm.py) ran [`run_kirimasim.py`](../tools/run_kirimasim.py) with it.

| | UVM 2020.3.2 | Compatible mode | Fix mode |
|---|---:|---:|---:|
| Match | 2,373 | 2,373 | 2,702 |
| of which expected compiler rejections | 99 | 99 | 100 |
| Fail | 394 | 394 | 65 |
| Unsupported by kirimasim | 62 | 62 | 62 |

- The compatible mode gives every test the status and the recorded reason of UVM 2020.3.2. The runner keeps only the `UT:` lines it compares and the first difference, so this does not show that the whole output is the same.
- With the fix mode, 329 tests that failed now match, among them the rejection of [direct construction of a virtual built-in sequence](../tests/uE/test_builtin_dispatcher_virtual_class_rejects_direct_construction.sv). No test that matched fails, and the unsupported tests are the same. No run crashed or ran out of time.

By the causes of [the cause record](known-differences.md#causes-of-the-known-differences), which were assigned with Verilator 5.054 and UVM 2020.3.2:

| Cause | Tests | Match with 2020.3.2 | Compatible mode | Fix mode |
|---|---:|---:|---:|---:|
| `library` | 330 | 1 | 1 | 297 |
| `interpretation` | 67 | 0 | 0 | 33 |
| `simulator` | 21 | 19 | 19 | 19 |
| `condition` | 57 | 0 | 0 | 0 |
| none | 2,354 | 2,353 | 2,353 | 2,353 |

A match of an `interpretation` test shows that the build takes the reading of the test; it does not settle the reading.

Of the 65 tests that still fail with the fix mode, 34 have the cause `interpretation`, 29 `library` and 2 `simulator`. Nine of them print the expected rows with the expected exit, and fail only on a `UVM_ERROR` line that [the report declarations](testing.md#time-unit-and-report-declarations) do not allow for them:

- Seven tests with the cause `library` expect an error report and have no declaration: [a report handler reset](../tests/u06/test_report_handler_reset_clears_pair_severity_override.sv), two response queue depths ([below two replies](../tests/u14/test_sequence_response_depth_shrink_below_two_replies_reports_error.sv), [to zero](../tests/u14/test_sequence_response_depth_shrink_to_zero_with_one_reply_reports_error.sv)), two default sequences ([object wrapper](../tests/u15/test_default_sequence_rejects_object_wrapper_with_required_error.sv), [sequence item wrapper](../tests/u15/test_default_sequence_rejects_sequence_item_wrapper_with_required_error.sv)) and two root guards ([build](../tests/uF/test_root_guard_error_in_build_88.sv), [end of elaboration](../tests/uF/test_root_guard_error_in_end_of_elaboration_88.sv)). With UVM 2020.3.2 they differ earlier, so the missing declarations did not show.
- The two tests of a contradictory allocation policy stop at `UVM_ERROR [RegModel] Unable to randomize policy` with all three builds, as with [the Verilator development build](#2026-12-20-survey-of-a-verilator-development-build).

[Kirima UVM's own evaluation](https://github.com/kurochan001/kirima-uvm/blob/v2020.3.2-1/docs/fix-build.md) counts 2,620 matches for the fix mode with kirimasim 0.7.0, which left 148 tests unsupported; 0.7.4 leaves 62.

The runs are local, and their records are not published. No test, expected output, declaration, cause or workflow changed, and the Nightly still runs only UVM 2020.3.2. Whether to declare the seven reports is open.

## 2026-12-27 Declarations for the seven expected reports

The user decided to declare the reports of the seven tests found in [the run with Kirima UVM](#2026-12-27-the-suite-with-the-two-modes-of-kirima-uvm). Each test expects a report that a clause in its `:lrm:` requires, and [the report declarations](testing.md#time-unit-and-report-declarations) now allow that report with the clause as the basis:

| Tests | `UVM_ERROR` | `UVM_FATAL` | Basis in 1800.2-2020 |
|---|---|---|---|
| [Report handler reset](../tests/u06/test_report_handler_reset_clears_pair_severity_override.sv) | allowed | not allowed | 6.3.8.3: the reset clears the severity override, so the test's own error report stays an error |
| Response queue depth ([below two replies](../tests/u14/test_sequence_response_depth_shrink_below_two_replies_reports_error.sv), [to zero](../tests/u14/test_sequence_response_depth_shrink_to_zero_with_one_reply_reports_error.sv)) | allowed | not allowed | 14.2.7.7: an error when the maximum depth is set below the number of responses in the queue |
| Default sequence ([object wrapper](../tests/u15/test_default_sequence_rejects_object_wrapper_with_required_error.sv), [sequence item wrapper](../tests/u15/test_default_sequence_rejects_sequence_item_wrapper_with_required_error.sv)) | allowed | not allowed | 15.3.5: an error when the object that the wrapper creates is not a sequence |
| Root guard ([build](../tests/uF/test_root_guard_error_in_build_88.sv), [end of elaboration](../tests/uF/test_root_guard_error_in_end_of_elaboration_88.sv)) | allowed | allowed | F.7.3.6: the root reports a fatal when the default server has counted an error by the end of elaboration; the error is the test's own report. [The control with the same fixture](../tests/uF/test_root_guard_build_before_start_control_88.sv) already had both |

kirimasim 0.7.4 ran the seven again with the three builds of that run. With the fix mode all seven match. With the fatal permission of the two root guards taken away, both failed on `UVM_FATAL [BUILDERR]`, so they need it. With UVM 2020.3.2 and the compatible mode the seven still fail at the same first difference, and the control matches with all three builds. A declaration only allows a line, so it cannot make another test fail; the fix mode would then have 2,709 matches and 58 failures, but the whole suite was not run again.

The two tests of a contradictory allocation policy are not declared. 18.12.5.2 asks for a null result and does not mention a report, unlike 18.12.5.3, which requires an error from `release_region`, and none of the clauses they cite requires the report. Three declared tests, however, already allow the same `UVM_ERROR [RegModel] Unable to randomize policy`: with their declarations removed, kirimasim 0.7.4 and UVM 2020.3.2 failed them on that line. Their basis is 18.12.5.2 and 18.12.8.2.2 (a request after [expanding](../tests/u18/test_mam_reconfigure_expand_request_115.sv) or [shrinking](../tests/u18/test_mam_reconfigure_shrink_request_115.sv) the managed space) or 18.9.1.1.4 and 18.12.8.2.2 ([a virtual register array](../tests/u18/test_vreg_allocate_returns_null_when_its_policy_has_no_free_start.sv)), and none of these requires a report either. [Issue #4](https://github.com/kurochan001/kirimasim-uvm-tests/issues/4) proposes the same declaration for the two tests. The written rule and these three declarations disagree; the question stays open, as recorded on [2026-12-20](#2026-12-20-survey-of-a-verilator-development-build).

No test, expected output, cause or workflow changed, and the Nightly still runs only UVM 2020.3.2. A change of `coverage/uvm_reports.json` narrows the Verilator part of Check to the canary ([`ci_select.py`](../tools/ci_select.py)); the weekly Regression runs every two-state test with the new file.

## 2026-12-27 Declarations for the two allocation policy tests

The user decided to follow the three existing declarations described in [the previous entry](#2026-12-27-declarations-for-the-seven-expected-reports). The two tests of a contradictory allocation policy ([0](../tests/u18/test_mam_policy_contradiction_then_repair_0_90.sv), [1](../tests/u18/test_mam_policy_contradiction_then_repair_1_90.sv)) now allow `UVM_ERROR`, on the same basis as the requests after [expanding](../tests/u18/test_mam_reconfigure_expand_request_115.sv) or [shrinking](../tests/u18/test_mam_reconfigure_shrink_request_115.sv) the managed space: 1800.2-2020 18.12.8.2.2 and 18.12.5.2. This settles [Issue #4](https://github.com/kurochan001/kirimasim-uvm-tests/issues/4) and the question left open on [2026-12-20](#2026-12-20-survey-of-a-verilator-development-build). The Ghost report expectations already expected one `UVM_ERROR [RegModel] Unable to randomize policy` in each.

The wording of [the report declarations](testing.md#time-unit-and-report-declarations), which says that `basis` names the clauses that require the report, is unchanged. These five declarations name the clauses whose null result the library reports with that error.

With kirimasim 0.7.4 both tests now match with UVM 2020.3.2 and with both modes of Kirima UVM. A declaration only allows a line, so the run of that day would have given 2,375 matches and 392 failures for UVM 2020.3.2 and the compatible mode, and 2,711 and 56 for the fix mode; the whole suite was not run again. With Verilator they still differ earlier, because a failed randomization still calls `post_randomize`, so their cause record is unchanged.

## 2026-12-30 Measurement scope

Removed Ghost from measurement and result imports, retired the dedicated runner and instructions, and removed its entries from the READMEs, reports and charts on `results`. Earlier entries describe past work. All 2,829 tests and their expectations are unchanged.

## 2027-01-01 Kirima UVM v2020.3.2-2 in the fix-mode lock

[Kirima UVM v2020.3.2-2](https://github.com/kurochan001/kirima-uvm/releases/tag/v2020.3.2-2) includes [the fix](https://github.com/kurochan001/kirima-uvm/commit/7fbe950cee3cd540babb88d8bf55af1569995469) for the two problems that the [Nightly of December 31](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53046942322) showed with v2020.3.2-1 in fix mode. On iverilog-uvm, all 2,768 attempted tests stopped at the same package compilation error ([kirima-uvm #2](https://github.com/kurochan001/kirima-uvm/issues/2)). On Xezim, ten tests matched only with Accellera UVM ([kirima-uvm #3](https://github.com/kurochan001/kirima-uvm/issues/3)). [The fix-mode lock](../third_party/kirima-uvm-fix.lock) now names v2020.3.2-2 for [suite issue #5](https://github.com/kurochan001/kirimasim-uvm-tests/issues/5).

Checked before the lock changed:

- The SHA-256 of the archive matches its `.sha256` file and the digest on the release page. Built again from the tag `ea64f61` and the pinned UVM 2020.3.2 with Kirima UVM's `prepare_build.py` and `make_release.py`, the archive is the same byte for byte. The fix mode built from the tag has the digest of the build that Kirima UVM verified ([N5 record](https://github.com/kurochan001/kirima-uvm/blob/7fbe950cee3cd540babb88d8bf55af1569995469/checks/n5.md)).
- [`fetch_uvm.py`](../tools/fetch_uvm.py) fetched the release and checked it against the new lock.
- On macOS arm64 with iverilog-uvm `d199cc16`, [the package import test](../tests/u01/test_uvm_pkg_import_only_reaches_package_items.sv) matched with v2020.3.2-2 at seeds 1 and 73. With v2020.3.2-1 it failed at `uvm_vreg.svh:647: syntax error`, as in the Nightly.
- With Xezim 0.11.8 (`51ef8736`), [the ten tests](https://github.com/kurochan001/kirima-uvm/blob/v2020.3.2-2/checks/n5-xezim.txt) matched at seeds 1 and 73 with Accellera UVM 2020.3.2 and with v2020.3.2-2. None matched with v2020.3.2-1. The Nightly uses Xezim 0.12.0, which was not run here.

These runs covered single tests on a different machine from the Nightly. This suite has not yet run every test with v2020.3.2-2. The history on `results` keeps each release under its own id. [`results_history.py`](../tools/results_history.py) shows one Kirima row per simulator, and a row that has not run with v2020.3.2-2 names v2020.3.2-1. Verilator and Lyra keep their v2020.3.2-1 rows until they run again. No test, expectation, declaration or cause changed.
