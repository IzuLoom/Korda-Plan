# MXC-OWNERSHIP: Linearizable handle and arena lifetime management

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Linearizable handle and arena lifetime management. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C02: abi-binding-loader](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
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
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/lifetime/` | HandleState, handle lease, operation reference and close coordination implementation. |
| `tests/lifetime/` | Deterministic close/use/race/native-free assertions and leak stress. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement the exact C03 resource state machine and linearization points. Distinguish facade close, native destruction, operation leases and parent/child ownership.
2. Give every accepted native call a valid operation lease before it can race with close. Prevent new operations after closing begins and release the lease on every completion path.
3. Choose confined/shared arenas only according to actual call/callback threading and C02/C03 lifetimes; never retain a pointer into an arena that can close first.
4. Make close idempotent and concurrent-close coordination explicit. Do not free a handle while a blocking call or callback can still touch it.
5. Apply the approved leak fallback only as a last-resort safety measure; deterministic close remains the documented lifecycle. Do not claim a Cleaner can safely terminate arbitrary live native work.
6. Expose internal counters/test hooks sufficient to assert native create/free parity without publishing raw native resources to consumers.

## Behavior and edge cases

Implement the accepted protocol, not a generic synchronized wrapper. A native function that may block while holding a handle requires the C03-specific release/wakeup proof.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-ABI-GENERATOR`, `MXC-LOADER`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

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
