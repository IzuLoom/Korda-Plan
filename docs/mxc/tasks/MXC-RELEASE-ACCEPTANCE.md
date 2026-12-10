# MXC-RELEASE-ACCEPTANCE: Complete local release candidate and publication readiness

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Complete local release candidate and publication readiness. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `59761bcdc01911fa4dd3f87403252e9981da53e5`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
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

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-RELEASE-ACCEPTANCE`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Consume the exact independently reviewed product commit and the same
artifact bytes exercised by JVM/AOT/security/package gates. Require both embedded Linux CPU
runtime families on compatible matching-CPU Linux hosts, all applicable real backends,
complete ABI/Schema/public compatibility, reproducible inputs, licenses,
POM/source/Javadoc artifacts, SBOM/provenance and hashes. Do not silently rebuild
a different artifact after tests or treat source compilation as package evidence.
Prepare the complete local publish bundle with upload disabled, including
separate namespace/provisioning requirements. Current implementation_authorized
remains false and product publication is separately unauthorized even after a
complete research handoff.

Require the fixed three-sidecar CycloneDX 1.6 JSON set: the sole Maven product plus each
native CPU target. Verify every sidecar's hash, exact artifact/target association,
schema, production dependency set and notice review; keep native ELF system
dependencies explicit in runtime manifests. Do not flatten the targets, invent
a different SBOM format/tool, or mistake a dependency-management BOM for an SBOM.

Use Central Publishing Maven Plugin 0.12.0 with skipUpload for the local bundle
rehearsal. The signing profile is GPG Plugin 3.2.8, signer=bc,
bestPractices=true and useAgent=false. Only a separately authorized future secret
mechanism supplies MAVEN_GPG_KEY, MAVEN_GPG_KEY_FINGERPRINT and
MAVEN_GPG_PASSPHRASE; never interpolate values into commands, POMs or logs.
Sign the final fixed POM/main/attached artifacts at verify and check detached
signatures in the local bundle. Missing authorized signing input blocks signature
acceptance; an unsigned dry run cannot count as signed-release validation.
No signing or publishing action is authorized in the current research phase.

## Existing publication workflow and one-product inventory

Read the actual existing product registry, release workflow and release scripts
before proposing any later implementation change. Preserve product-specific
selection, verified tag/version agreement, exact file inventory, signing,
Central submission/readback and consumer smoke checks; none may accidentally
publish the root aggregator or an old Dev/runtime/BOM artifact. The registry
contains one product entry, and the release candidate uses the reviewed new
version rather than mutating the immutable `0.1.0` Hello release.

Require only one consumable product GAV and its standard POM/main/source/Javadoc
attachments, signatures and checksums in the Central bundle. The product POM
must resolve independently of the unpublished root aggregator. Both matching
Linux lanes consume the same exact main-JAR hash with all supported runtime
families present; no per-CPU rebuild may replace the tested artifact before
publication. Record the proposed `0.2.0` Hello-removal migration and exact new
catalog identity. An existing successful Hello Central release proves that
bootstrap's pipeline/result only, not this SDK's native, AOT or release readiness.

Future pipeline tests must exercise product selection, malformed/duplicate tag
or wrong-version refusal, extra product artifact/root-parent rejection, missing
native family, changed main-JAR bytes, missing signatures and stale readback.
Use the local upload-disabled harness until publication is separately authorized;
this research neither changes the product repository nor invokes its release.

## Canonical release helpers and independent verification

CI owns `products.json`, canonical `eng/ci/product_release.py`,
`check_release_pom.py`, `verification.py`, `release_tag.py`, `release_notes.py`,
`products.py`, `plan.py`, `sync_product_choices.py`, their tests and workflows.
The existing same-named `scripts/ci` CLIs and `set-release-version.sh` remain thin
adapters. This task owns the local candidate driver under eng/release and calls
those canonical implementations; submit any shared helper/profile/workflow change
to CI or FOUNDATION instead of maintaining a parallel registry or verifier.

Start from committed 0-SNAPSHOT development POMs. In a disposable release or
rehearsal checkout, use the preserved release-version command to stamp the chosen
candidate exactly once, before native builds, final manifests, original-byte
hashes and RuntimeExpectations. Read the effective product POM for sdkVersion in
all outputs. Preserve the immutable tag/source/POM/JAR of 0.1.0; the proposed
0.2.0 is not a hard-coded runtime version and 0.2.0-design is not a release.

Verify the migrated `CI / Verification` final gate uses actual declared lane
names/results, and that release-control/sparse checkouts include canonical eng/ci
from the trusted triggering revision. Empty Hello smoke metadata cannot remove
JVM or AOT SDK gates. No SDK artifact has a Main-Class: build an independent
consumer with its own main and use it for JVM, Native Image and public-readback
checks. Public readback first compares the four expected POM/main/source/Javadoc
files and their audited hashes, then resolves and exercises the downloaded SDK.
It must not fall back to `java -jar` on the library or treat a greeting as engine
validation. An unavailable environment remains a blocked required gate.

The only legacy Hello route is read-only replay of exact published 0.1.0,
source `26191a0c92f611b55055d427abee7ccc61aa5a7e` and its audited publication
fingerprints. Tests reject an unknown older version, forged tag, arbitrary smoke
field or failed SDK lane attempting to select that route. The old successful
release run is historical evidence and cannot accept the future migrated release.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `eng/release/` | Local release-candidate validation and explicitly gated future publication commands. |
| `docs/releases/` | Maintained release checklist, compatibility statement and concise acceptance outcome. |
| `docs/releasing.md` | Migrate the actual existing Hello-centric release guide to candidate versions and independent SDK consumer/readback; retain 0.1.0 as historical. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Create a disposable checkout of the reviewed product commit, stamp the chosen candidate version once before native/trust generation, then build and run the exact required JVM/AOT/Linux/security/package/compatibility gates.
2. Verify the sole published product coordinate, signatures, licenses, checksums, source/Javadoc artifacts and runtime architecture manifests form one version cohort.
3. Use fresh isolated Maven consumers to exercise the actual candidate artifacts rather than reactor project references.
4. Prepare a concrete release inventory and rollback/withdrawal process from C06. Keep actual remote publication behind separate explicit authorization.
5. Update the actual existing docs/releasing.md: preserve 0.1.0 as historical, use the chosen candidate version, and replace java -jar SDK commands with independent consumer/JVM/AOT/readback checks. Existing product release-branch policy is not authority to change main or publish during this Design/Plan research.
6. Record the release candidate commit, gate results, declared limitations and reviewer disposition. Do not claim publication when only local staging succeeded.

## Behavior and edge cases

Even after this future task is accepted, actual Maven publication requires its own authorization. The current research task authorizes none of these product implementation or publication actions.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

For this local `mxc` rehearsal, inspect both real runtime families and execute the
available host-matching one with the reviewed candidate digest. Record missing
required outcomes and their replay conditions. The two-CPU release and promotion
matrix and external publication require separate evidence and authorization.
See the [current local Linux integration profile](../test-and-acceptance-plan.md#current-local-linux-integration).

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-REVIEW`, `MXC-PACKAGING`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

```bash
python3 eng/ci/run.py --check mxc-release-acceptance
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Every required gate passes on the declared Linux CPU/backend/JVM/AOT lanes.
- No blocking finding, skipped required isolation test or mismatching artifact remains.
- Candidate jars/native assets are identical to those consumed by acceptance tests.
- Publication dry-run produces a reviewable inventory without changing a remote Maven repository.
- Canonical legacy CLI adapters and actual CI / Verification job expectations agree with the shared registry; absent Hello smoke never bypasses JVM/AOT acceptance.
- Public-readback SDK verification compares actual published-file bytes and invokes an independent consumer; forged/unknown legacy selection and stale/version-mismatched readback fail.
- The final readiness statement preserves the exact supported/limited capability boundary.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
