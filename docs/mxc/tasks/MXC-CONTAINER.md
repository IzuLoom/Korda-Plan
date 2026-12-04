# MXC-CONTAINER: One-shot container ownership and exact lifecycle routing

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

One-shot container ownership and exact lifecycle routing. Implement only this bounded component after separate product authorization.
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

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-CONTAINER`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Connect the common `ContainerRequest.containerId` and one-shot
`LifecyclePolicy` behavior to C04's native routes. For Dev use
`LifecyclePhase`, `LifecycleResponse` and `MxcDev.lifecycleJson*`,
`runInContainer*`, `spawnInContainer*`, `spawnPtyInContainer*` via C01's unexported same-module
`DevGateway`; there is no new public persistent-container facade. All generic
phase routes for local Bubblewrap/LXC remain native unsupported-phase or
unsupported-containment outcomes. Test exact request/expected-phase/dry-run
validation and refuse synthetic successful states. Real positive LXC cases
cover one-shot name claims, documented persistence and handle teardown only;
this does not imply provision/list/open/delete lifecycle support.

The handleless `lifecycleJsonAsync` native call, including dry-run, uses C03's
single platform control owner and shared client admission slot. Provide its
exact native invocation/result-copy/destructor body to the ASYNC owner. Accepted
pre-dispatch cancel skips entry; in-flight cancel detaches the observer without
rollback, kill or arena destruction. Retain the call through eventual return and
cleanup; client close tracks an overdue call. Process-returning Dev routes use
the normal process/IO owners. Do not create a second generic executor or infer
confirmed child death from a lifecycle failure.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/container/` | One-shot native handle ownership, Dev lifecycle dispatch and explicit unsupported local phase outcomes. |
| `tests/container/` | Real one-shot ownership and exact positive/unsupported transitions for this Linux baseline. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement every Linux-applicable lifecycle operation from the cross-language coverage matrix using the exact C ABI path.
2. Serialize stable/dev configuration through its versioned codec and validate security-relevant input before acquiring native resources.
3. Bind native handles to the C03 ownership graph and public state model. Preserve persistent versus transient lifetime distinctions from upstream.
4. Handle native one-shot creation failure, LXC name claims, process children and shutdown according to upstream actual semantics. Test opaque-ID validation and local generic phase refusal without implementing synthetic open/list/delete success.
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

### Linux-only routing preflight

Before any state-aware native dispatch, including dry-run, reject excluded
containment values and known nonlocal sandbox ID prefixes `iso`, `microvm`,
`wsb`, `wslc` and `w365` (the text before the first `:`). Return
UNSUPPORTED_CONTAINMENT with empty native detail and make zero native calls.
Do not parse or reconstruct the rest of an opaque ID. The fixed native dispatch
can actually route `w365` to a remote Windows service from Linux; platform
compilation is not a local-isolation boundary. Unknown/malformed prefixes may
reach native parsing for its exact error, since the fixed source has no external
route for them. Test both explicit containment and ID routing, with dryRun true
and false, and assert the gateway invocation count stays zero for every excluded
case. No remote Windows probe or network request is authorized by these tests.

Also reject any present top-level excluded backend block: `appContainer`,
`macos_sandbox`, `processContainer`, `seatbelt`, `wslc`, `hyperlight`, `microvm`,
`windowsSandbox`, `isolationSession` or `w365Agents`. This includes a mixed
request whose containment is otherwise valid Bubblewrap/LXC. Check structural
version/phase validation first, then Linux scope, then the separate UI policy
refusal; never ignore an inapplicable policy block. Test each field and a legal
Linux-containment/mixed-excluded-block request with zero native dispatch.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-API`, `MXC-OWNERSHIP`, `MXC-SCHEMA`, `MXC-PLATFORM`, `MXC-ERRORS`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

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
- Handleless lifecycle cancellation/close retains storage and the admission slot until native return and matching result destruction; before-entry cancellation makes zero native calls and late results cannot revive a cancelled observer.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
