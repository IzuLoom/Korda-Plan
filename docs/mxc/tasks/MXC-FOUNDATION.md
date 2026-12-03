# MXC-FOUNDATION: Java 25 Maven reactor and module boundaries

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Java 25 Maven reactor and module boundaries. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 1: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C06 revision 2: Maven modules, runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C06-maven-distribution.md).
- [MXC-C07 revision 1: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-FOUNDATION`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Read C01's four-module table and C06's complete Maven identity. Create only
`korda-mxc`, `korda-mxc-dev`, `korda-mxc-runtime` and `korda-mxc-bom`; public
packages are `io.github.izuloom.korda.mxc`, `.config`, and Dev `.dev`. The sole
qualified export is main `internal.spi` to the Dev module. Package-info files
carry JSpecify 1.0.0 `@NullMarked`; source/Javadoc generation must preserve the
catalog's exact public shapes. Configure Jackson Core 3.3.0 without Databind,
JUnit BOM 6.1.3 and Surefire/Failsafe 3.5.4. Product Java/Kotlin consumers use
Java 25 and Kotlin 2.5.0 as fixed by the catalog. Shared POM edits from AOT,
packaging and Dev owners remain bounded proposals to this task.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `pom.xml` | One reactor parent and central plugin/dependency/version management; sole owner of root Maven files. |
| `mvnw` | Linux Maven Wrapper entrypoint at C06's fixed wrapper version. |
| `.mvn/` | Fixed wrapper distribution/configuration and toolchain bootstrap settings; no downloaded tool archives committed. |
| `modules/korda-mxc/pom.xml` | Published stable Java API plus private binding/runtime/codec implementation. |
| `modules/korda-mxc-dev/pom.xml` | Explicit opt-in dev surface depending on the stable module. |
| `modules/korda-mxc-runtime/pom.xml` | Resource-only Linux native runtime classifier packaging. |
| `modules/korda-mxc-bom/pom.xml` | Aligned dependency-management BOM for the release cohort. |
| `modules/korda-mxc/src/main/java/module-info.java` | Stable JPMS module io.github.izuloom.korda.mxc; export only C01 public packages. |
| `modules/korda-mxc-dev/src/main/java/module-info.java` | Dev JPMS module io.github.izuloom.korda.mxc.dev. |
| `eng/build/check.py` | Task-owned toolchain/reactor/JPMS acceptance entrypoint. |
| `eng/build/toolchains.md` | Pinned reproducible Java/GraalVM/Maven/Linux toolchain requirements and version checks. |
| `target/foundation-jpms/` | Disposable bootstrap fixture: copied final module descriptors and package-private anchors; never a published SDK artifact or maintained product placeholder. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Create exactly the four published modules above under groupId io.github.izuloom; set the Java release to 25. Keep tests/consumer, tests/integration, eng/generate and eng/ci outside the published API.
2. Apply the exact release/plugin versions from C06. Pin wrapper distribution checksums and compiler/test plugin versions; reject an older JDK instead of silently choosing another bytecode target.
3. Keep FFM, native loading and static Schema codecs private inside korda-mxc. Do not create a public FFM artifact, a JNI bridge or an unnecessary additional runtime framework.
4. Create JPMS exports and service/resource declarations from C01/C05. Tests may use controlled module opens without shipping those opens to consumers.
5. Provide normal test and integration-test phases with separate native-image and real Linux prerequisites. A skipped native integration phase must be reported explicitly and cannot satisfy its acceptance gate.
6. Allow other owners to propose bounded edits to root/module POMs and module-info.java; integrate those edits centrally so parallel tasks cannot overwrite reactor definitions.
7. Bootstrap with Maven validate against the real reactor and a target-only JPMS fixture for final descriptors. Do not require compilation of final exports before API/SCHEMA/DEV create the exported packages, and do not add production placeholder classes to make an empty package appear implemented.

## Behavior and edge cases

Pin Maven 3.10.2 and the exact C06 wrapper/plugins/toolchains. The stable module
has one qualified export of `internal.spi` to `io.github.izuloom.korda.mxc.dev`;
other internal packages stay unexported. That seam reuses the one loader and
lifetime implementation. The data-only runtime classifier jar may be supplied on
the classpath alongside named SDK/application modules, as tested by C06; do not
invent an architecture-specific public Java module.

An exported package containing only package-info.java does not satisfy javac's
module export check on the fixed Java 25 compiler. FOUNDATION must therefore
pass independently through real reactor `mvn -B -ntp validate`, toolchain/version
checks and a disposable `target/foundation-jpms/` compilation fixture. Copy the
actual final main/Dev descriptors there, supply package-private anchor classes
only for fixture package existence, and compile with the actual required module
dependencies. Inspect resulting module descriptors for the exact exports,
requires and qualified Dev SPI boundary. This verifies descriptor/build wiring,
not public API behavior. Never install/publish the fixture as an SDK artifact or
retain anchors under modules/*/src. Full product compilation and independent API
consumers run once API/SCHEMA/DEV have materialized real packages; their composed
gates cannot be satisfied by these bootstrap anchors.
Bootstrap checks inspect effective reactor/plugin declarations and the fixture's
fixed external module dependencies without assuming unpublished product-module
JARs are already installed. Full dependency-tree and `verify` execution belong
to the real-package integration gates after those sources exist.

This task creates product build infrastructure only after product implementation is separately authorized. It owns shared Maven and JPMS files throughout all later tasks.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Verified Maven producer inputs

C06's local producer has validated Maven 3.10.2 with compiler plugin 3.16.0,
jar plugin 3.5.1, resources plugin 3.5.0 and install plugin 3.2.0. Keep those exact
accepted versions in parent plugin management. The runtime module uses packaging
pom and attaches resource-only classifier jars with the standard jar goal; it
does not invent a Java runtime module or custom Maven lifecycle.

The BOM needs separate type=jar dependency-management entries for both runtime
classifiers as well as the SDK/Dev coordinates. An unclassified runtime entry is
not a substitute for classifier-specific keys. Independent consumers import the
BOM and declare SDK/runtime dependencies without their own version elements.

Use Maven Wrapper 3.3.4 `only-script`, generated by the exact
`org.apache.maven.plugins:maven-wrapper-plugin:3.3.4:wrapper` goal with
`-Dmaven=3.10.2 -Dtype=only-script`. Pin the Maven 3.10.2 bin.zip distribution URL
from C06, verify its official SHA-512, compute/store distributionSha256Sum and
require unzip. Do not apply a zip digest to a tar.gz fallback. The Linux wrapper
and `.mvn/wrapper/maven-wrapper.properties` are this task's maintained files;
downloaded distributions remain build cache only.

Pin Source Plugin 3.4.0 (`jar-no-fork`), Javadoc Plugin 3.12.0 (`jar`), Toolchains
Plugin 3.3.0, Clean Plugin 3.5.0 and GPG Plugin 3.2.8. Source/Javadoc attachments
belong to the two real Java modules and use strict doclint. PACKAGING supplies
the reviewed CycloneDX Maven Plugin 2.9.3 configuration; RELEASE-ACCEPTANCE
supplies the BC signing/local Central Portal profile. Integrate those bounded
POM proposals as sole POM owner; do not run signing/publication during bootstrap.

## Dependencies

**Start dependencies:** None; this is the product foundation task.
**Acceptance dependencies:** The task-owned validation and reviewed input contracts.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Bootstrap acceptance runs directly from the future product root, before MXC-CI
is eligible to start. This task creates the following entrypoint itself:

```bash
python3 eng/build/check.py
```

After MXC-CI is integrated, register that same script and repeat it through the
common runner. CI availability is not a hidden prerequisite for FOUNDATION:

```bash
python3 eng/ci/run.py --check mxc-foundation
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Java 25 validates the real coherent reactor; Java below 25 fails at the toolchain gate.
- The target-only fixture compiles the actual final main/Dev descriptors with package-private anchors and verifies exact requires/exports, including the qualified SPI. An empty-export negative case fails without an anchor, so descriptor fixtures cannot be confused with product compilation.
- No placeholder type or fixture class is installed under production source or published SDK artifacts; actual classpath/module-path API consumers remain the API/SCHEMA/DEV/CONSUMERS integration gates after real packages exist.
- Effective production dependency declarations and fixture dependency metadata contain no JNI/C++ bridge, accidental test dependencies or production Kotlin requirement; full product resolution is checked again after real packages exist.
- All four published module coordinates and BOM versions agree.
- The configured default lifecycle contains no unrelated backend-install or publication action; full `verify` execution is checked after the real API/SCHEMA/DEV packages exist.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
