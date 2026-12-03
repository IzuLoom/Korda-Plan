# MXC-ASYNC: Cancellable asynchronous operation protocol

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Cancellable asynchronous operation protocol. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C01: architecture-api](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C03: ownership-async-io](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C05: native-image](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C05-native-image.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/async/` | Operation state, scheduler, deadlines, cancellation registration and completion dispatch. |
| `tests/async/` | Deterministic cancellation/deadline/close race and bounded-worker integration tests. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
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

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-PROCESS`, `MXC-STREAMS`, `MXC-OWNERSHIP`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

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
