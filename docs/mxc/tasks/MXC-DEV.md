# MXC-DEV: Explicit dev API and Schema evolution boundary

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Explicit dev API and Schema evolution boundary. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `5b55507403c5e32da17297d1091e66e4185b5b49`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C05-native-image.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-DEV`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement seven Dev public types: `JsonOptions`, `TestFeature`,
`DevContainerRequest`, `ExactRequest`, `LifecyclePhase`, `LifecycleResponse`
and `MxcDev`. `MxcDev.attach(Mxc)` borrows the parent and validates the same compiled SDK,
upstream, ABI and sorted Schema cohort before scheduling/loading. There is no
independently versioned Dev artifact or second Maven dependency to compare. It
cannot own/close a hidden second client. `ExactRequest.of` validates registered
0.9.0-alpha/1.0.0/1.1.0-alpha structure while retaining the original valid JSON
text; explicit `JsonOptions.experimental` controls permission and defaults false.
Typed Dev requests combine the stable common request and the exact TestFeature.
Consume SCHEMA's single generator for Dev-private validators; do not access
stable private codecs via reflection or export the internal SPI. Implement
C01's exact unexported same-module `DevGateway`, `DevAccess` and immutable invocation seam jointly with
API's facade hook; no stable public signature refers to a Dev type. Every
unsupported Linux/remote route keeps its precise refusal disposition.

Route handleless `lifecycleJsonAsync` and dry-run through the parent's shared
admission/ownership system: one platform control owner, no IO owner and no
hidden client/executor. Before native entry cancel prevents dispatch; after entry
it only detaches the observer, with no rollback/kill promise. Keep inputs/results
until native return and matching destruction, and preserve the parent's overdue
cleanup stage. Synchronous interruption requests that same operation-specific
cancellation. Process-returning Dev gateways use the ordinary process protocol.

Compute the shared Schema cohort exactly as C01: hash each original upstream
Schema file's bytes, form objects with `version` and `sha256`, sort the three
objects by version, serialize using Python `json.dumps(rows, sort_keys=True,
separators=(',', ':'), ensure_ascii=True)` and hash its UTF-8 bytes without BOM
or final newline. The pinned cohort is
`34ec6be35a4ceec032e8ed28f214cc415e760488b3af01e122a938152fd02809`.
This is independent of original-byte runtime-manifest hashes and the complete
ABI-manifest canonical fingerprint. Do not substitute a hash of just the active
Dev version, a file-system enumeration order or reconstructed Schema JSON.

`ExactRequest` equality/hash compares stored original JSON text and exact version
identity. It does not parse-and-canonicalize semantically equivalent object order
or whitespace into equality. Test repeated construction from the same valid
text, same-version whitespace/property-order variants, and different registered
version texts. Exact text preservation remains independent from typed
`JsonValue.NumberValue` mathematical numeric equality.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/dev/` | Only C01/C04 dev declarations, typed dev models and private adapters. |
| `tests/dev/` | Stable/dev separation, wire version and dev compatibility fixtures. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Consume the complete dev Schema and SDK coverage disposition without adding Dev types to stable-package signatures; place the Dev surface in its explicit public package within the single product module.
2. Reuse core native lifetime/loading/error mechanisms through the exact supported unexported same-module seam from C01; do not duplicate the engine or expose FFM to dev consumers.
3. Hand-maintain the exact seven Dev public types from the declaration catalog. Consume the shared generator's Dev-private validators/codecs with explicit version identity; do not generate a competing public API from Schema names.
4. Implement the dev lifecycle/helper differences that the C ABI can support and surface explicit limitations where upstream only offers another language-layer helper.
5. Keep stable/Dev API and wire-version rules explicit in consumer docs. Both surfaces arrive in one product dependency; using that dependency never opts a call into experimental execution.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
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
**Acceptance dependencies:** `MXC-API`, `MXC-SCHEMA`, `MXC-CONTAINER`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-dev
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Stable and Dev public packages resolve from the same product JAR. Stable calls do not implicitly authorize experimental behavior. JPMS consumers cannot access the unexported internal SPI; classpath use of internals remains unsupported. No second product dependency is required.
- Every dev Schema field and public helper has a traceable disposition/test.
- Wrong stable/dev wire version is detected without silently reinterpreting configuration.
- A consumer declares only the one product dependency and deliberately selects Dev API calls on JVM and AOT; explicit experimental permission still defaults false.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
