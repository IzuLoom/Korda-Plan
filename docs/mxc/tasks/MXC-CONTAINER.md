# MXC-CONTAINER: Container and isolation-session lifecycle

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Container and isolation-session lifecycle. Implement only this bounded component after separate product authorization.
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
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/container/` | Create/open/list/state/terminate/delete adapters for C01 container/session operations. |
| `tests/container/` | Real lifecycle and state-transition tests by applicable Linux backend. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement every Linux-applicable lifecycle operation from the cross-language coverage matrix using the exact C ABI path.
2. Serialize stable/dev configuration through its versioned codec and validate security-relevant input before acquiring native resources.
3. Bind native handles to the C03 ownership graph and public state model. Preserve persistent versus transient lifetime distinctions from upstream.
4. Handle create/open failure, duplicate/nonexistent identity, process children, shutdown and deletion according to upstream actual semantics.
5. Publish a resource only after successful initialization; unwind partial allocations in reverse ownership order on every failure.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.

At the pinned source, Bubblewrap and LXC do not implement the generic phase
lifecycle. Preserve the native `unsupported_phase` outcome for those public
operations. Implementing a Java convenience method must not invent persistent
container lifecycle or route through an unrelated CLI. Ordinary native container
handle setup/teardown and process execution are distinct from phase operations.
Run positive phase lifecycle cases only where a future approved Design/source
revision provides an actual Linux SDK route; this baseline tests the explicit
unsupported behavior instead.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-API`, `MXC-OWNERSHIP`, `MXC-SCHEMA`, `MXC-PLATFORM`, `MXC-ERRORS`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

```bash
python3 eng/ci/run.py --check mxc-container
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Native handle create/use/close runs against the actual engine/backend. Bubblewrap/LXC generic phase operations return the documented `unsupported_phase`; persistent reopen/list/delete positive behavior is not claimed in this baseline.
- Partial creation failure does not leak handles, files or background processes.
- Close with active child processes follows C03 exactly under concurrent operations.
- Wrong state, missing identifier and unsupported lifecycle operation produce the defined public errors.
- A security prerequisite failure leaves no executable unisolated fallback.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
