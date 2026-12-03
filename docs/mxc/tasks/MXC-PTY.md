# MXC-PTY: Real terminal IO, resize and session shutdown

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Real terminal IO, resize and session shutdown. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C01: architecture-api](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C03: ownership-async-io](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C04: schema-security-linux](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C04-schema-security-linux.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/pty/` | PTY launch, byte IO, terminal size and closure adapters. |
| `tests/pty/` | Real terminal behavior, resize, EOF, close and cancellation fixtures. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Expose only the PTY operations and options in C01 and map each to the actual Linux C ABI behavior.
2. Implement PTY IO with its terminal semantics rather than pretending it is two independent stdout/stderr pipes. Preserve the upstream stream-merging and EOF behavior.
3. Validate resize dimensions and race resize with process exit/close under the handle lease protocol.
4. Use bounded buffering and the accepted async cancellation/wakeup mechanism for blocking terminal reads.
5. Drain or cancel terminal pumps in the precise C03 shutdown order and release native terminal/process/container resources once.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-PROCESS`, `MXC-STREAMS`, `MXC-ASYNC`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

```bash
python3 eng/ci/run.py --check mxc-pty
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- A real PTY child observes a terminal and the declared initial dimensions.
- Resize changes are observed by the child; invalid dimensions fail before a native unsafe call.
- Binary/control input, EOF and terminal close follow documented Linux behavior.
- A blocked PTY read exits under cancellation/close within its contract without leaking a native descriptor.
- JVM and Native Image run the same actual terminal interaction corpus.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
