# MXC-ERRORS: Lossless native error translation and diagnostics

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Lossless native error translation and diagnostics. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `be8171fd0d93b615cf684a3532bef6d15ba5afb8`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/contracts/MXC-C04-schema-security-linux.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-ERRORS`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Use `ErrorCode`, `NativeErrorDetail`, `MxcException`, `MxcCleanupException`,
`CleanupFailure` and `CleanupReport` exactly as declared. C01 fixes statuses
1..12, 100..103 and unknown-nonzero handling; never infer success from an absent
message. Copy all four optional native strings (message, operation, native code,
remediation), preserve native numeric status and empty-vs-absent distinctions,
and run the exact destructor in finally even on partial translation failure.
Rust arbitrary error-details values are unavailable through this ABI and must
not be fabricated. Preserve the primary failure plus structured/suppressed
cleanup failure and partial output. Automatically emitted messages redact
request, arguments, environment, proxy credentials and output; native details
remain deliberate accessor data. Cleanup deadline failure retains eventual
cleanup rather than freeing an in-flight resource.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/errors/` | NativeErrorReader, exception translation and structured diagnostics adapters. |
| `tests/errors/` | Native failure, allocation cleanup, sanitization and error lifetime fixtures. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Map all native status/error forms in the ABI manifest to the exact public exception hierarchy and result semantics in C01/C02.
2. Copy borrowed native diagnostic text within its valid lifetime, decode the prescribed encoding and free owned error allocations exactly once.
3. Preserve operation/context identifiers and native codes without leaking pointers, credentials, environment secrets or unrestricted policy data into default messages.
4. Keep argument errors, unsupported platform/capability, isolation denial, cancellation, timeout, process exit and internal native failure distinct.
5. Translate failures occurring on workers/callback paths through the owning operation; never let a Java exception escape an upcall into Rust/C.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-ABI-GENERATOR`, `MXC-API`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-errors
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- All documented native error codes and null/malformed diagnostic shapes have controlled outcomes.
- Owned error buffers are freed once on success and on translation failure.
- Native errors survive concurrent failures without cross-thread message contamination.
- Cancellation and timeout retain their distinct semantics from a process nonzero exit.
- Default diagnostics redact controlled secret test values.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
