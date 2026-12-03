# MXC-STREAMS: Bounded full-duplex process IO and backpressure

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Bounded full-duplex process IO and backpressure. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C01: architecture-api](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C03: ownership-async-io](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C03-ownership-async-io.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/io/` | Input/output adapters, bounded buffers, pumps and per-stream completion state. |
| `tests/io/` | Binary/Unicode/large stream, backpressure, half-close and shutdown cases. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement the C01 streaming and capture APIs over native IO using the C03 buffer ownership and scheduling model.
2. Drain stdout and stderr independently while accepting stdin. Do not wait for process exit before draining pipes, and do not serialize full-duplex directions behind one blocked lock.
3. Enforce the exact bounded-memory/backpressure policy. A slow consumer must not trigger unbounded accumulation or hold a native pointer past callback/read validity.
4. Preserve bytes and documented decoder boundaries across partial reads/writes. Handle zero-byte progress, EOF, broken pipe and closed stdin explicitly.
5. Coordinate consumer cancellation, pump failures, process exit and close so every producer has a defined wakeup and cleanup path.
6. Implement capture limits and truncation/failure behavior from C01; do not silently discard output or retain unlimited data.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.

Follow C03's Linux descriptor path: one bounded poll/pump loop coordinates stdin,
stdout and stderr using FFM nonblocking descriptor operations. Record descriptor
ownership and close ordering explicitly. Do not assume Java interruption can
cancel an arbitrary blocking native stream call. Bubblewrap supports inherited
stdio; LXC rejects it in this source version. Capture, pipe and explicit PTY
semantics remain separate and retain their upstream backend dispositions.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-PROCESS`, `MXC-OWNERSHIP`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

```bash
python3 eng/ci/run.py --check mxc-streams
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- A real child saturating both stdout/stderr while reading stdin completes without deadlock.
- A deliberately slow consumer respects the measured memory bound and backpressure semantics.
- Binary payloads and split multibyte text round-trip exactly under the chosen byte/text APIs.
- Early consumer close, broken pipe, cancellation and child exit wake all affected IO operations.
- Capture-limit boundary and over-limit behavior match C01 in JVM and Native Image.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
