# MXC-PACKAGING: One self-contained product JAR and automatic native resource consumption

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

One self-contained product JAR and automatic native resource consumption. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `59761bcdc01911fa4dd3f87403252e9981da53e5`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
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

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-PACKAGING`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Assemble only `io.github.izuloom.korda:mxc` at the effective candidate version;
`0.2.0` is the proposed first complete SDK. The main JAR contains the stable and Dev API, internal implementation,
automatic metadata and both Linux native runtime families. Consumers declare
one product dependency with a version; they do not import a product BOM or
choose a Dev/runtime artifact or CPU classifier. Normal third-party transitive
dependencies remain explicit in the parent-free product POM.

Consume C06's verified native outputs and runtime/expectation schemas. Native
selection uses internal runtime IDs and preserves checksum, version, host and
no-fallback checks. Inspect exact archive paths, ELF dependencies, complete
licenses/notices, source/Javadoc attachments, POM, SBOM and provenance. A clean
local repository consumer must work without the unpublished root aggregator,
product sources or a system-installed MXC. No upload, signing or publication is
authorized by the current research task.

Preserve committed 0-SNAPSHOT development POMs. For a local release candidate,
use CI's retained release-version adapter once in a disposable checkout before
native manifests, hashes and trust generation. Every sdkVersion must equal the
effective product POM version; 0.2.0 is proposed, not a hard-coded runtime value.
The SDK JAR has no Main-Class or HelloWorld bootstrap type. Package consumers
own executable entrypoints and use the selected candidate version and exact JAR
digest. Coordinate canonical release-helper changes through MXC-CI; do not create
a second product registry, collector or public verifier under eng/package.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/resources/META-INF/LICENSE` | Maintained SDK license text for the sole product. |
| `modules/mxc/src/main/resources/META-INF/NOTICE` | Maintained SDK notices; no generated native bundle is stored here. |
| `modules/mxc/src/main/resources/META-INF/licenses/` | Maintained SDK/transitive notice material required by C06. |
| `eng/package/` | Single-coordinate inventory, artifact-content, checksums, licensing and reproducibility verification. |
| `target/release/sbom/maven-product.cdx.json` | Sole-product Maven production SBOM; native target SBOMs remain NATIVE-BUILD-owned. |
| `tests/consumer/package/` | Fresh local-repository Java/Kotlin/JVM/AOT consumers declaring one product dependency. |

FOUNDATION owns both root aggregator and parent-free product POM plus the single
module descriptor. AOT owns its separate native-image source-resource subtree.
NATIVE-BUILD owns complete native/notice/manifest staging, and LOADER owns runtime
expectations and generated bundle resource copying. PACKAGING consumes those
bytes and must not write either owner's generation tree. MXC-CI owns registration.

## Implementation steps

1. Package the default, unclassified main JAR of modules/mxc with all reviewed Linux runtime families, the stable/Dev classes and automatic metadata. Publish no product parent/BOM/Dev/runtime coordinate or native classifier attachment.
2. Inspect the final POM and effective dependencies: exact GAV/version, no parent, no hidden unpublished reactor dependency, normal third-party dependencies only. Root aggregation must not cause root install/deploy/publication.
3. Verify the JAR contains only the intended classes, every required verified native resource/manifest/notice and the automatic metadata. Exclude raw build trees, probes, caches and unsupported platform assets.
4. Install only the product and normal standard attachments into an isolated local Maven repository. Build independent Java/Kotlin/classpath/JPMS consumers with a single explicit product dependency and no classifier or product BOM.
5. Exercise normal JVM and packaged AOT startup with internal OS/CPU selection, private extraction, offline cache reuse and fail-closed unsupported/missing/tampered runtime cases. A selector fixture is not real native or backend acceptance.
6. Preserve immutable published 0.1.0 Hello bytes and use the separately versioned proposed 0.2.0 SDK. Require the documented breaking migration and the reviewed exact release inventory before any later publication authority.

## One product and automatic resource acceptance

The main JAR includes `META-INF/korda-mxc/<runtimeId>/runtime.json`, each native
library and its notices, and the generated expected-runtimes audit resource.
`linux-x86_64` and `linux-aarch64` are internal runtime IDs; neither is a Maven
dependency classifier. A future operating-system resource family belongs to the
same coordinate after separate acceptance. It is not supported by this Linux
research or by adding an empty directory.

Build a fresh single-dependency consumer and inspect its resolved product
closure: no old Dev, runtime, BOM or root-parent product is required. Verify that
runtime selection chooses exactly one matching family and extracts/loads only
that family. Missing or incompatible families fail before native entry; no
network retrieval, weaker backend or unrelated classpath runtime resource fills
the gap. Standard source/Javadoc classifiers remain attachments to the same GAV.

Both JVM and AOT consume the same product-owned foreign/resource/runtime-init
metadata. The AOT rule includes all bundled runtime families unconditionally;
this accepts larger native executables in exchange for a simple deterministic
resource set. Runtime selection still extracts/loads only the current matching
family. Inspect C05 revision 4's paired resource registrations for every exact
path: one unnamed and one for `io.github.izuloom.korda.mxc`, preserved by any
metadata deduplication. Execute both classpath and JPMS images against the same
candidate JAR; successful image compilation without resource-backed native
execution does not pass this gate. Do not add a custom Graal Feature for pruning.
Native Image executables remain target-specific; one multi-runtime JAR does not make them portable across
CPUs or operating systems. Application native-access permission remains one
mode-specific argument, not two conflicting dependency-owned arguments.

## Exact bundle and compiled-trust assembly

The mandatory producer order is: verified native target files and notices,
complete runtime manifests, original-byte manifest hashes, compiled
RuntimeExpectations plus audit/generated resources, Java compilation, one main
JAR assembly and independent consumers. NATIVE-BUILD stages complete bundles at
`modules/mxc/target/native-runtime/<runtimeId>/`. LOADER generates expectations
under `modules/mxc/target/generated-sources/runtime/` and copies the exact bundles
and audit metadata under `modules/mxc/target/generated-resources/runtime/`.
PACKAGING uses these final bytes without rehash-triggering mutation or a
post-test rebuild. Resource filtering is disabled.

Validate the runtime and expected-runtimes format schemas plus their semantic
identity/path/notice/hash rules. The runtime format uses `runtimeId`; its
unreleased format version remains the exact C06 version. The audit JSON is
inspectable data, while compiled constants are the trust authority. Test a
changed native file, a rewritten untrusted file-hash/manifest pair, unexpected
resource shadows, missing platform entries and native/SDK fingerprint mismatch.
Shared-library/notice entries retain executable:false; the current optional
helper list is empty. Both Linux families must be present, even though each
execution gate loads only its matching family.

## Licenses, sources and release sidecars

Retain all SDK and native notices required by C06, including both bundled Linux
families and all six Jackson notices where the distribution obligation applies.
The larger single JAR does not remove third-party attribution or AOT application
distribution duties. Verify notice/file identities against the final trusted
manifests and inspect the source/Javadoc attachments independently.

Use Source Plugin 3.4.0 `jar-no-fork` and Javadoc Plugin 3.12.0 `jar` for the sole
product. Source resources exclude `META-INF/korda-mxc/**` and
`META-INF/native-image/**`; no native binary or native-image metadata is copied
into the source attachment. Preserve required generated Java source and strict
Javadoc validation as C06 specifies. Main resources use filtering=false.

The release retains three separate CycloneDX 1.6 JSON sidecars: this task produces
`target/release/sbom/maven-product.cdx.json`; NATIVE-BUILD produces the two
native-target sidecars. Use
`org.cyclonedx:cyclonedx-maven-plugin:2.9.3:makeBom` only for modules/mxc;
do not create a reactor SBOM product or use makeAggregateBom. Keep
schemaVersion=1.6, outputFormat=json, skipAttach=true and
includeBomSerialNumber=false, include compile/provided/runtime and exclude
test/system scopes. Reject actual system-scoped dependencies rather than hiding
them. Preserve component/dependency/hash/license identities, timestamps and
exact artifact/target associations. SPDX remains license-expression syntax,
not an alternative SBOM format. No SBOM merger or extra published module is added.

The local Central Portal bundle uses the fixed upload-disabled profile. Inspect
that it contains only the one product's POM/main/source/Javadoc artifacts and
required signatures/checksums. A local unsigned assembly is not signed-release,
backend or publication evidence. Actual release credentials and publication
remain separately unauthorized in this research.

For local `mxc` integration, inspect both real runtime families and run the
empty-cache consumer on the available matching CPU. Record the same installed JAR
digest for JVM and Native Image.
See the [current local Linux integration profile](../test-and-acceptance-plan.md#current-local-linux-integration).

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

- The one-product inventory, internal runtime CPU/libc identities and all compiled-cohort trust checks pass.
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
