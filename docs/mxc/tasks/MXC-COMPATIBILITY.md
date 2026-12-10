# MXC-COMPATIBILITY: ABI, Schema, API and release-cohort compatibility guards

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

ABI, Schema, API and release-cohort compatibility guards. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `59761bcdc01911fa4dd3f87403252e9981da53e5`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C05-native-image.md).
- [MXC-C06 revision 5: Single Maven artifact, internal runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C06-maven-distribution.md).
- [MXC-C07 revision 5: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-COMPATIBILITY`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Compare all exact public signatures, record components, sealed sets,
constants/defaults/exception and ownership rules against the declaration catalog;
compare all 2212 current source dispositions rather than only supported common
methods. Verify ABI/header/layout/descriptor and exact Schema fingerprint drift
plus the one product/embedded-native compiled cohort identity. A changed stable default or
security behavior is a reviewed compatibility change even if Java compilation
still succeeds. Unknown discovery wire values may round-trip, whereas unknown
request versions/fields and unsupported execution routes remain refused.
Regeneration must be byte-deterministic from the fixed source/tool inputs.

Keep the three fingerprint recipes distinct: C01 hashes the version-sorted
three-Schema original-byte-hash array; C02 hashes the complete canonically
serialized ABI manifest; the loader hashes each runtime manifest's original
bytes against its compiled expectation. Assert the C01 baseline Schema cohort
`34ec6be35a4ceec032e8ed28f214cc415e760488b3af01e122a938152fd02809` and reject
compiled SDK/embedded-native disagreement before native dispatch. Whitespace-only runtime manifest
changes intentionally change its trusted original-byte digest.

## Existing release and proposed SDK migration

The actual `0.1.0` coordinate already contains the Hello bootstrap, including
`io.github.izuloom.korda.mxc.HelloWorld.greeting()` and its `main(String[])`.
It contains no MXC native runtime. Preserve its published bytes and release tag;
never overwrite, republish or relabel it as the complete SDK. The first complete
SDK is proposed as `0.2.0` under the same sole product coordinate and explicitly
removes HelloWorld as a documented breaking 0.x migration. It retains the
already established Java 25 baseline for the complete SDK. Do not add a phantom
compatibility claim or an unplanned compatibility artifact.

Create one old consumer that resolves the immutable Hello release and one new
consumer using the proposed SDK. Old Hello code must fail against the new JAR
for the intended missing-type diagnostic, while all current SDK declarations
compile under their required toolchains. `RuntimeInfo.runtimeId()` replaces the
unreleased `classifier()` declaration; the old accessor negative case must fail
for that intended symbol difference. The current 86-type/763-symbol declaration
identity is `17aa1f6c4191d237b67a6669e843d0f7e22c6d0dcab8347708d314b7c380261e`.
Do not treat the historical earlier-catalog full compilation as this result.

Check the published/effective product POM has no parent or old product
BOM/runtime/Dev dependency. Stable and Dev behavior, compiled Schema identity,
private extraction and native validation remain explicit within one versioned
product. No user-selected native dependency classifier participates in version
alignment. A future platform must retain the same GAV and pass a newly reviewed
platform acceptance matrix; current evidence remains Linux only.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `tests/compatibility/` | Version boundary, symbol drift, wire contract and public signature comparisons. |
| `eng/compatibility/` | Reviewed baseline readers and explicit upgrade-impact reports. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Create independent compatibility axes for upstream ABI, stable/dev Schema, Java public API, GraalVM support and Maven artifact cohort.
2. Use the pinned manifests and declaration catalog as baseline; require a reviewed disposition for every added/changed/removed entry.
3. Test supported version combinations and reject incompatible native/API/configuration pairs at the documented point.
4. Verify stable/dev upgrades do not silently change defaults, isolation policy or unknown-field handling.
5. Make upgrade reports explain required regeneration, metadata, test and package changes; do not auto-upgrade the upstream pin.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-ABI-GENERATOR`, `MXC-SCHEMA`, `MXC-DEV`, `MXC-PACKAGING`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-compatibility
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Added/missing exports, layout drift and changed callback descriptors are detected.
- Removed public members and changed stable wire semantics fail without an approved version policy.
- Tampered or incompatible embedded runtime/manifest/SDK identities fail before unsafe native calls; unsupported or missing selected runtime IDs never fall back to another family.
- A supported unchanged cohort passes both package and AOT consumers.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
