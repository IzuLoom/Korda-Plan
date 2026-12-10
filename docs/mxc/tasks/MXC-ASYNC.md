# MXC-ASYNC: Cancellable asynchronous operation protocol

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Cancellable asynchronous operation protocol. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `59761bcdc01911fa4dd3f87403252e9981da53e5`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C05-native-image.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-ASYNC`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement `MxcOperation<T>` completion/cancel/await/cleanup, process wait
observers and owning start/capture cancellation with C03's explicit races.
Cancel on an owning run/spawn/capture requests termination; cancel on wait only
detaches that observer. A handleless lifecycle call has the separate no-rollback
contract below. Completion and accepted cancellation have one synchronized winner.
No synchronous native operation is made safe merely by wrapping it in a future.
Use at most 1024 live wait registrations per process, an O(1) removable token
and the same lock for registration/cancel/terminal publication. Remove private
synchronous wait registrations on timeout/interruption; an explicitly retained
operation survives await timeout. Dispatch completion through virtual
notification tasks, never native owner threads or locks. Public stages cannot
forge completion. Test 10000 repeated timed waits and resource-pressure/close
interleavings, including one blocked control owner while another process moves.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/async/` | Operation state, scheduler, deadlines, cancellation registration and completion dispatch. |
| `tests/async/` | Deterministic cancellation/deadline/close race and bounded-worker integration tests. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement the C03 operation protocol from the native blocking/concurrency audit; do not create async by indiscriminately wrapping every synchronous method in CompletableFuture.supplyAsync.
2. Use the accepted worker/virtual-thread/native-wait strategy and bounded ownership of waiting resources. Identify each operation cancellation point and how the underlying wait is actually released.
3. Represent deadlines with the selected monotonic-clock semantics. Check before starting, while waiting and at completion without converting wall-clock changes into deadline drift.
4. Linearize cancellation, timeout, completion and concurrent close according to C03. Complete the public result once and dispose cancellation registrations/pumps/leases afterward in the required order.
5. Keep observer cancellation separate from process termination unless the API contract explicitly combines them. Preserve interrupt status and Kotlin completion consumption as declared.
6. Do not invoke user continuations while holding native handle locks or on an upcall thread whose progress is required for resource cleanup.

## Behavior and edge cases

Worker capacity and cancellation semantics are fixed by Design evidence. The implementer must not choose a new scheduler or invent a cancellation mechanism to make a test pass.

The current C03 direction is a dedicated platform control worker and a separate
platform poll/pump worker per active process, with bounded Java queues. The pump
uses Linux native descriptors and FFM nonblocking `poll` for all three pipe
directions. It must not call an opaque potentially blocking stdin write while
holding a handle lock or the only worker capable of draining output. Use the
exact finalized limits, state transitions and wakeup protocol in the integrated
C03; a successful future completion alone does not prove the native wait ended.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Revision 1 scheduling and observer protocol

Admission is fail-fast with 64 shared slots by default, including STARTING,
cleanup-retained children and in-flight handleless Dev lifecycle calls. Each
admitted process has one platform control owner and one platform IO owner;
a handleless lifecycle invocation has only its platform control owner.
Cancellation/termination/close are coalesced flags. Resize has a 64-entry bounded
queue and must reject overflow explicitly.
Native owners never run consumer code or a common-ForkJoinPool native task.

The control cadence is 20 ms after spawn. A native try-wait call can still block;
a stalled process must not prevent another process owner from progressing.
Observation deadlines are monotonic and separate from native execution timeout.
Accepted cancellation of an owned run/spawn/capture completes its observer and
signals termination; it does not claim immediate native cleanup. Cancellation of
an individual wait observer only removes that observer and never kills the child.

Public `terminate()` uses the first-wait unclaimed-stdio transition because it
observes terminal completion. Internal owning cancel/close flags only request
their selected action and must not invoke that public transition or steal a
capture's endpoints. Both forms preserve direct/capture ownership and the PTY
drain barrier; cached `poll()` never assigns or closes endpoints.

Use an explicitly removable waiter registry. Registration, cancellation and
terminal publication share one lock; each registration has an O(1) removal token.
Do not retain cancelled observers as CompletableFuture dependent nodes on a
long-running process promise. Synchronous waitFor timeout/interruption must remove
its private observer, while an explicit MxcOperation.await timeout preserves the
caller-held operation. Test repeated cancelled/timed-out waits for stable retained
observer count and exactly one terminal publication.

After a PTY child is observed exited, start the Java drain deadline and keep
native finalization queued until natural output EOF or explicit incomplete-output
closure. Observation timeout/cancel only detaches the waiter; it must not bypass
this barrier. Owning cancel/client close may force bounded cleanup only after
recording the partial-output condition. A stalled direct reader must yield a
drain failure rather than a successful full capture caused by the upstream
bridge's own premature-finalization cutoff. Keep process terminal cause and
stream cleanup failure separate under C03's precedence rules.

## Handleless Dev lifecycle calls

`lifecycleJsonAsync`, including dry-run, reserves the same client admission slot
as process operations. Before dispatch, accepted cancellation prevents the call.
After native entry, accepted cancellation only detaches/completes its public
observer; it cannot roll back, kill or interrupt a handleless Rust operation.
Keep the confined request/output storage alive until the control downcall returns,
then copy or discard its result, invoke the matching result destructor and release
the slot only when cleanup finishes. A result arriving after accepted cancellation
must never be published as success. Client close signals the operation and tracks
overdue completion in its aggregate cleanup stage within the same total budget.
The synchronous convenience wrapper requests this same cancellation when
interrupted. A failed lifecycle call does not establish child death or rollback.

CONTAINER supplies the exact native invocation/result translation; ASYNC owns
operation/admission scheduling and cancellation. No IO owner is created unless
the operation actually produces a process handle; process-returning Dev routes
use the existing process protocol instead. Test a blocked handleless fixture,
cancel before/after native entry, late result/error, destructor counts, concurrent
client close and slot retention/reuse. Keep fixture evidence separate from real
native unsupported-phase outcomes for this Linux baseline.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-PROCESS`, `MXC-STREAMS`, `MXC-OWNERSHIP`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-async
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Cancel before start causes no native launch; cancel during each native blocking shape follows its real wakeup protocol.
- Completion versus timeout/cancellation races yield exactly one documented terminal result.
- Concurrent close cannot deadlock a callback, native worker or user continuation.
- Thousands of waiting operations stay inside the configured worker/buffer/handle bounds.
- AOT executes cancellation and callback paths rather than merely compiling their declarations.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
