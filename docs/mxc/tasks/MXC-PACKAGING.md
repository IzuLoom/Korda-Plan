# MXC-PACKAGING: Maven jars, runtime classifiers and clean package consumption

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Maven jars, runtime classifiers and clean package consumption. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C02 revision 2: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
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

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-PACKAGING`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Consume verified native outputs and `schemas/runtime-manifest-v1.schema.json`
from C06; enforce the manifest's additional semantic digest/path/probe/cohort
checks. Assemble standard resource-only classifier JARs from packaging=pom,
with no runtime dependency download. BOM dependencyManagement keys include
both type=jar/classifier identities independently. Inspect exact archive paths,
ELF dependencies, licenses/transitive notices, source/Javadoc JARs, POM/SBOM and
provenance. Fresh-cache consumers omit SDK/runtime versions under the BOM and
execute JVM/AOT with embedded resources/configuration. Runtime extraction and
absolute override use the same verified cohort. Local Central publish-bundle
checks remain upload-disabled; no credentials/staging/publication is authorized.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/korda-mxc-runtime/src/main/resources/` | Maintained metadata/templates/notices for the classified runtime layout; native binary/manifests are generated target outputs. |
| `eng/package/` | Version alignment, artifact-content, checksum, license and reproducibility verification. |
| `target/release/sbom/maven-cohort.cdx.json` | Aggregate Maven production dependency SBOM; native target SBOMs are NATIVE-BUILD-owned inputs. |
| `tests/consumer/package/` | Fresh local Maven repository JVM/AOT consumers of produced artifacts. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Assemble the exact four-artifact Maven topology in C06, with native classifier jars containing the verified runtime resources and manifests.
2. Check POM dependencies, BOM alignment, JPMS names, source/Javadoc jars and required license/notice/provenance content.
3. Verify no raw build tree, research probe, cache, unrelated platform asset or accidental native dependency is included.
4. Install into an isolated local Maven repository and build fresh Java/Kotlin/JVM/AOT consumers using only those coordinates and documented runtime classifier selection.
5. Exercise package upgrade/mismatch, missing runtime, checksum failure and offline reuse as C06 requires. Do not depend on a developer checkout or system-installed MXC.

## Behavior and edge cases

Use C06's exact `META-INF/korda-mxc/<classifier>/runtime.json` layout, native
library and license paths, and per-classifier resource metadata. The optional
helper list is empty for this baseline. Verify all manifest fields, including
full upstream commit, ABI fingerprint, exact SDK/native versions, target triple,
libc floor, sorted features, system dependencies and file/notice hashes. A local
unpublished Central Portal bundle may use the pinned plugin's `skipUpload` mode;
no remote staging/upload/publication is authorized by this research.

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Classifier/BOM and automatic-metadata acceptance

Use a packaging=pom runtime producer with standard classifier jar attachment.
The BOM must manage type=jar/classifier=linux-x86_64 and
classifier=linux-aarch64 as distinct dependency-management keys. Build a fresh
consumer that imports the BOM and omits version from both SDK and runtime
references. Test that a missing or wrong-classifier dependency cannot silently
resolve the unclassified artifact.

SDK-owned foreign/resource/runtime-initialization metadata belongs in the jars.
Native-access permission remains one application-owned mode-specific argument.
Do not embed both ALL-UNNAMED and the named SDK module in dependency properties:
the tested classpath Native Image consumer rejects an unknown named module.
Exercise real classpath and JPMS JVM/AOT consumers independently.

## Exact manifest and SDK trust-cohort assembly

C06's producer order is mandatory: verified native targets and notices, complete
runtime manifests, original-byte manifest digests, generated compiled
RuntimeExpectations plus expected-runtimes audit JSON, then SDK/runtime/BOM
assembly and independent consumers. Native build supplies the complete bundles
under target/native-runtime; LOADER owns eng/generate/runtime and the main
module's generated expectations. This task assembles the same bytes without
mutating them after hashing. Maintained runtime src/main/resources contains
resource metadata/templates/notices; generated native binaries and complete
manifests are staged under target, not committed into source resources.

Validate both C06 `runtime-manifest-v1.schema.json` and
`expected-runtimes-v1.schema.json`, plus semantic identity/path/notice/hash
checks. The expectations resource is inspectable audit data, while the compiled
constant table is the trust authority; a malicious classpath resource must not
replace it. Test both simple tamper and an attacker rewriting the file hash
inside a new untrusted manifest. Shared-library/notice entries have
executable:false; helpers alone have executable:true, and this baseline has no
required helper. Recheck both classifiers, native-image resource inclusion and
fresh consumer behavior against this exact compiled cohort.

## Fixed release sidecars and attachments

Use CycloneDX 1.6 JSON for the three-file release SBOM set: this task generates
`target/release/sbom/maven-cohort.cdx.json`; NATIVE-BUILD supplies the separate
linux-x86_64 and linux-aarch64 native SBOMs. Do not introduce an SBOM merger or
another Maven product module. SPDX is license-expression syntax within that set,
not an alternative output format to choose during implementation.

Submit `org.cyclonedx:cyclonedx-maven-plugin:2.9.3:makeAggregateBom` configuration
to FOUNDATION with schemaVersion=1.6, outputFormat=json,
outputReactorProjects=false, skipAttach=true, skipNotDeployed=false and
includeBomSerialNumber=false. Include compile/provided/runtime and exclude
test/system scopes; reject any actual system-scoped dependency instead of hiding
it. Keep JSpecify compile metadata and Jackson runtime dependencies. Fix output
to the path above, timestamps to SOURCE_DATE_EPOCH, validate the official pinned
1.6 Schema/references and compare the complete resolved dependency set. Preserve
all component/dependency/hash/license identities and the exact artifact association.

Use the C06 fixed Source 3.4.0 jar-no-fork and Javadoc 3.12.0 jar attachments for
real Java modules. Verify required upstream/native and all six Jackson notices
alongside AOT application distribution obligations. These release tools were
source-reviewed in research; a future successful unsigned assembly still does
not prove signing, license approval, backend execution or remote publication.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-NATIVE-BUILD`, `MXC-LOADER`, `MXC-AOT`, `MXC-CONSUMERS`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-packaging
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Artifact inventory, classifier CPU/libc identity and all version-cohort checks pass.
- A clean consumer resolves exact produced jars and executes real JVM and Native Image scenarios.
- No handwritten SDK-owned reflection/FFM metadata is needed in a normal consumer.
- License, source/Javadoc, checksums and repository metadata meet the specified release requirements.
- This task performs local staging/verification only and never publishes to Maven Central.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
