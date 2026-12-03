# MXC-CONSUMER-DOCS: Verified consumer guides and complete API documentation

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Verified consumer guides and complete API documentation. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 1: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C04 revision 2: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C05 revision 2: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C05-native-image.md).
- [MXC-C06 revision 2: Maven modules, runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C06-maven-distribution.md).
- [MXC-C07 revision 1: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-CONSUMER-DOCS`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Document `Mxc`/ContainerRequest entrypoints, Maven BOM/runtime classifier
selection, the one mode-specific native-access flag, normal JVM and packaged
Native Image execution, and explicit environment/prerequisites. Demonstrate
try-with-resources plus eventual cleanup on deadline, capture budgets and
concurrent claimed-stream drains, observation timeout versus owning cancel,
side-effect-free poll, PTY ordering/range, and borrowed Dev exact requests.
Explain trusted command-line text without inventing shell/argv quoting safety.
State Linux UI refusal, unsupported phase routes, Hyperlight SDK absence,
LXC boundaries and host Unix-socket implications precisely. Every executable
snippet is extracted into the independent consumer checks and appropriate real
integration gate; do not publish an example claiming an unexecuted guarantee.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `docs/consumers/` | Installation, JVM/AOT, lifecycle/async/IO/PTY/security and troubleshooting guides. |
| `tests/consumer/documentation/` | Compilation/execution extraction for the maintained guide examples. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Document the exact Maven coordinates/classifiers, Java/GraalVM prerequisites, JVM native-access setup and supported Linux requirements from C05/C06.
2. Explain ordinary typed configuration and deterministic resource scope without requiring Rust, FFM or pointer knowledge.
3. Provide complete examples for execution, capture/streaming, PTY, cancellation/deadlines, backend capability checks, security policy and diagnostics.
4. Mark stable/dev boundaries, backend restrictions and known limitations where they affect an actual consumer decision.
5. Compile all API snippets from independently packaged Java/Kotlin consumers and execute the applicable JVM/AOT examples against real native assets.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-API`, `MXC-CONSUMERS`, `MXC-PACKAGING`, `MXC-DEV`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-consumer-docs
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Every complete example compiles with the documented dependencies and public signatures.
- Installation and AOT instructions work from a clean Linux consumer directory.
- Cancellation/timeout/close examples reflect the exact C03 semantics.
- Unsupported security capabilities are clear and no guide recommends an implicit unisolated fallback.
- Documentation contains no implementation-only paths or required developer checkout assumptions.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
