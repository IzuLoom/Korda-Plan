# MXC-OWNERSHIP: Linearizable handle and arena lifetime management

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Linearizable handle and arena lifetime management. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `5b55507403c5e32da17297d1091e66e4185b5b49`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C05-native-image.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-OWNERSHIP`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement private ownership behind `Mxc`, `MxcProcess`, `MxcOperation.cleanup`,
`CleanupReport` and `MxcCleanupException`. Every sandbox downcall, including
getters, native try-wait, kill, resize and destructor, belongs to the same control
owner; every transferred descriptor belongs to the IO owner. Do not add a
second kill/free caller to interrupt blocking Rust. Use per-call/owner confined
arenas and process-global library lookup; no concurrent shared-arena closure.
Native stdio transfer and opaque stream acquisition are mutually exclusive.
A cancelled start keeps its input arena alive until native spawn returns and
releases any returned handle even if no Java process was published. Explicit
cleanup must cover every partial allocation and both owners before releasing
the admission slot.

Handleless Dev lifecycle and dry-run calls also retain one shared admission
slot and their single platform control owner. Keep confined inputs/out-results
through the entire native call even after observation cancellation or client-close
timeout. On return, copy/discard, run the exact native result destructor and only
then complete cleanup and release admission. There is no native process to kill,
and no IO owner unless a process handle is actually produced.

Synchronous client-native discovery/telemetry queries use a separate counted
query lease, acquired atomically with the client's open/close gate. They do not
consume one of the 64 default process/lifecycle admission slots or create an
executor. The calling thread owns confined inputs/results; matching native
destruction and lease release run in finally. Client close/closeAsync waits for
these leases as part of the same aggregate cleanup; a query admitted before close
may finish, but a new native query after close fails CLOSED. Cached runtimeInfo
remains readable after close and acquires no query lease. Test concurrent query
entry/close, native exception, result-copy failure and lease underflow/leak.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/lifetime/` | HandleState, handle lease, operation reference and close coordination implementation. |
| `tests/lifetime/` | Deterministic close/use/race/native-free assertions and leak stress. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement the exact C03 resource state machine and linearization points. Distinguish facade close, native destruction, operation leases and parent/child ownership.
2. Give every accepted native call a valid operation lease before it can race with close. Prevent new operations after closing begins and release the lease on every completion path.
3. Use the fixed per-call/owner confined arenas and process-lifetime library arena from C02/C03; never retain a pointer into an arena that can close first or select a competing shared-arena lifetime strategy.
4. Make close idempotent and concurrent-close coordination explicit. Do not free a handle while a blocking call or callback can still touch it.
5. Apply the approved leak fallback only as a last-resort safety measure; deterministic close remains the documented lifecycle. Do not claim a Cleaner can safely terminate arbitrary live native work.
6. Expose internal counters/test hooks sufficient to assert native create/free parity without publishing raw native resources to consumers.

## Behavior and edge cases

Implement the accepted protocol, not a generic synchronized wrapper. A native function that may block while holding a handle requires the C03-specific release/wakeup proof.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Revision 1 ownership protocol

Track each native allocation with an acquired/released bit independently of the
public process state. The control owner serializes every sandbox call, including
getters, try-wait, wait, kill, resize and free. Only the IO owner operates or
closes transferred descriptors; fd zero is valid and -1 is absent. Never mix
native-stdio transfer with opaque stream acquisition for the same handle.

The client retains live ownership records through STARTING, in-flight handleless
lifecycle calls and overdue cleanup.
An admission slot remains charged until both owners finish physical cleanup.
A timed close reports MxcCleanupException with its eventual cleanup stage; the
internal CleanupPending state cannot free a live arena/handle or
start a second native caller. Client close signals all children first and uses
one total monotonic five-second default budget, followed by one aggregate eventual
cleanup report. Do not wait five seconds separately for each child.

Test every partial-transfer boundary, retained cancelled spawn, stalled cleanup,
exactly-once fd/handle release and aggregate client-close timeout. Cleaner fallback
may enqueue a request only; it cannot perform native destruction.

For PTY, terminal try-wait observation is not permission to destroy the handle.
The IO owner first reports natural bridge-output EOF or explicitly records
incomplete output at the Java drain deadline/forced-close boundary and closes
its descriptors. Only then may the control owner invoke native wait/free.
Preserve this barrier during cancellation, client close and stalled readers;
the native bridge's shorter finalization cutoff is not a safe drain protocol.
Native bridge threads belong to the native handle's cleanup accounting, in
addition to the two Java owner threads.

`CleanupReport.nativeResourcesReleased` accounts for this process/client's owned
sandbox/stream handles, transferred fds, query leases and borrowed operation
storage. It excludes the intentionally process-lifetime verified library lookup
and cohort caches. A true value does not promise that an upstream cleanup failure
left no host mounts, containers or other backend remnants. Tests must verify this
scope instead of unloading the shared library to force the flag true.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-ABI-GENERATOR`, `MXC-LOADER`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-ownership
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Use racing close is rejected or completes under a valid lease; no use-after-free occurs.
- Concurrent close calls observe one native destructor and the same terminal state.
- Parent/container close follows the exact treatment of active processes and callbacks.
- All exceptions, timeouts and cancellations release Java/native allocations once.
- JVM/AOT stress stays within the defined handle and buffer resource bounds.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
