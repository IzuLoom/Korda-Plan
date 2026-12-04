# MXC-API: Complete Java public facade and documented behavior

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Complete Java public facade and documented behavior. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `a9bc752ae6461ff6bde5a46846f5fab0504c1e4b`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/contracts/MXC-C04-schema-security-linux.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-API`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

The stable entrypoint is `Mxc`, not a separately invented client name. Own all
public declaration files directly in `io.github.izuloom.korda.mxc`: client/options,
process/PTY/operation interfaces, binary capture/results, errors/cleanup,
platform/runtime and telemetry/consent values. Read each exact overload,
constructor, enum constant and compiler-generated method in `public-api.json`;
`types-and-members.md` is its readable rendering. Use Java 25 records/sealed
values only with the declared components. Override array access/equality and
sensitive `toString` behavior as specified; records do not provide defensive
array copying automatically.

`MxcOperation.completion()`/cleanup stages are observation-only minimal views;
`toCompletableFuture()` cannot mutate owner state. Adapt synchronous owning calls
to cancellation-on-interruption, while observation waits preserve execution.
`MxcPtyProcess` is a `MxcProcess`; PTY output is merged and its stderr Optional
is empty. `PtySize` constructor order is `(columns, rows)`, with default `(80,24)`.
Public typed errors retain optional detail/partial capture; native nonzero exit
remains ordinary `WaitResult` data. Delegate private behavior to the owning
internal tasks without giving those tasks shared public-file write ownership.

Native discovery/telemetry facade methods acquire C03's counted client query
lease before entering native code and reject new queries after close with CLOSED.
They use the calling thread's confined storage without a process admission slot
or new executor. Cached `runtimeInfo()` remains usable after close without native
access; tests must distinguish it from every new native query.

The sole product JAR and module contain both stable and Dev packages. Keep the
stable package's public signatures independent of Dev types; explicit Dev calls
and their execution permission remain distinct from artifact consumption.
`RuntimeInfo.runtimeId()` names the internally selected runtime; the earlier
unreleased `classifier()` declaration is superseded. Match the new catalog's
86 types/763 symbols and current declaration identity, rather than reusing the
historical full-consumer compilation result as proof of this changed catalog.
The internal bridge stays unexported; no qualified export or second module is
created to preserve the old packaging topology.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/*.java` | Exact C01 facade, lifecycle/process abstractions, options/results and public exceptions outside config subpackages. |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/spi/` | Unexported same-module DevGateway/DevAccess/ExactInvocation/CohortIdentity seam and once-installed accessor for the shared client engine. |
| `tests/api/` | Signature, Javadoc and Java language-level checks for all public declarations. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement every C01 public declaration with its exact package, generic bounds, overloads and null contract. Keep FFM/Rust handles, pointer ownership and executor internals private.
2. Connect facade operations to narrow internal services; reserve shared facade files to this task. Other owners implement internal contracts and propose any required facade amendment.
3. Document defaults, blocking behavior, thread safety, lifetime, idempotence, cancellation, timeout, exceptions and return-value ownership for every method.
4. Use Java 25 standard interfaces and immutable result types according to C01. Keep Kotlin consumption natural without a separate required Kotlin runtime or exposing Java implementation internals.
5. Enforce compile-time separation between stable and dev APIs and align public visibility with JPMS exports.

## Behavior and edge cases

This packet does not permit the implementer to invent missing public signatures. A missing declaration is a Design defect that must be resolved before implementation begins.
This task's acceptance covers declarations, Javadoc, immutable values and the
specified private facade seams. Real native behavior is accepted by its owning
component and composed JVM/AOT/Linux tasks; an in-memory fixture used for this
bounded API check cannot become a permanent successful product implementation.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-SCHEMA`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-api
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- All published symbols match the complete Design declaration catalog.
- Javadoc completes with the required doclint policy and links to versioned semantics.
- A consumer cannot reference internal FFM, raw handles or private runtime implementation.
- Java 25 and Kotlin independently compile ordinary container/process/configuration examples.
- Null/default/invalid argument cases produce the documented public result or exception.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
