# MXC-FOUNDATION: Single product Maven module and non-published root aggregator

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Single product Maven module and non-published root aggregator. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `302002758edd3a49a0dff7180820f0382f74d96f`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C06 revision 3: Single Maven artifact, internal runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/contracts/MXC-C06-maven-distribution.md).
- [MXC-C07 revision 2: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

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

Implement exactly one published product coordinate:
`io.github.izuloom.korda:mxc`, with proposed first complete SDK version `0.2.0`.
The existing `0.1.0` Hello bootstrap remains immutable; its existence is not
proof of a complete SDK. Keep the existing product source layout
`modules/mxc/`. Its POM is self-contained and has no `<parent>` element. The
root `pom.xml` only aggregates modules and skips install/deploy; no reactor,
parent, Dev, native-runtime or product dependency-management BOM coordinate is
part of consumer resolution. Ordinary third-party dependencies remain ordinary
transitive Maven dependencies, not additional product artifacts.

Use one JPMS module, `io.github.izuloom.korda.mxc`, containing the stable,
configuration and explicitly selected Dev API packages. Keep `internal.spi` and
all other implementation packages unexported; there is no qualified export to
a second Dev module. Package-info files retain JSpecify 1.0.0 `@NullMarked`.
Keep Java 25, Kotlin 2.5.0 consumers, Jackson Core 3.3.0 without Databind, JUnit
BOM 6.1.3 and Surefire/Failsafe 3.5.4 as specified by C01/C06. The third-party
JUnit test BOM is unrelated to the removed product BOM.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `pom.xml` | Non-published root aggregator; install/deploy skip and no product publication execution. |
| `modules/mxc/pom.xml` | Sole parent-free published JAR POM, explicit product GAV/version and complete effective plugin/dependency configuration. |
| `mvnw`, `mvnw.cmd` | Preserve existing Maven Wrapper scripts at C06's fixed version; this acceptance runs the Linux entrypoint. |
| `.mvn/` | Fixed wrapper distribution/configuration and toolchain bootstrap settings; no downloaded tool archives committed. |
| `modules/mxc/src/main/java/module-info.java` | One module descriptor; public stable/config/Dev exports, no exported internal SPI. |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/HelloWorld.java` | Delete the existing production Hello entrypoint in the documented 0.x migration. |
| `modules/mxc/src/test/java/io/github/izuloom/korda/mxc/HelloWorldTest.java` | Remove the old greeting-only unit test; real SDK/consumer tasks supply their own acceptance tests. |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/package-info.java` | Replace bootstrap Hello wording with SDK package documentation and nullness setup. |
| `eng/build/check.py` | Task-owned toolchain/root-aggregator/product-POM/JPMS acceptance entrypoint. |
| `eng/build/toolchains.md` | Pinned Java/GraalVM/Maven/Linux requirements and version checks. |
| `target/foundation-jpms/` | Disposable copy of the final single descriptor with package-private anchors; never a published implementation placeholder. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION. MXC-CI owns check registrations. Other owners
supply bounded integration proposals. Public stable facade files are API-owned,
config declarations are SCHEMA-owned and public Dev declarations are DEV-owned.
FOUNDATION alone performs the initial existing Hello source/test removal and
root package-info migration shown above; API begins after FOUNDATION and owns
later stable package declarations/documentation. This sequencing is an explicit
bootstrap exception, not overlapping parallel permission.

## Implementation steps

1. Preserve the root aggregator and sole `modules/mxc` product shape, including committed `0-SNAPSHOT` development versions. A disposable release/rehearsal checkout may stamp a chosen candidate such as the proposed `0.2.0`; never overwrite or republish immutable Hello `0.1.0`.
2. Put every required product compiler, dependency, generator, test, resource and attachment setting in the product POM itself. Root pluginManagement is not inherited by a parent-free module. Validate the effective product POM independently from the reactor.
3. Configure one descriptor and its stable/config/Dev exports. Keep the internal bridge unexported and use one loader, owner system and compiled SDK/native/Schema identity.
4. Wire disjoint ABI, stable Schema, Dev Schema, runtime-expectation and resource generation roots under the same product module. Native bundles/manifests must be final before trust constants and SDK compilation; no Maven artifact/module cycle is permitted.
5. Keep Java/JVM, Native Image and real backend acceptance lanes separate. Missing required execution prerequisites remain blocked rather than becoming successful skips.
6. Integrate reviewed packaging, AOT, license and release-profile changes as sole POM/descriptor owner. Ordinary build/validate/test/install must not publish, sign or install backends implicitly.
7. Accept FOUNDATION through real root/product Maven validate and a target-only single-descriptor fixture. Do not require unfinished public packages to compile or place anchor classes in production source.

## Behavior and edge cases

The root aggregator retains install/deploy skip. Its identity is not a consumer
parent and must not be present in the product POM's published dependency chain.
Run both root-reactor and direct `modules/mxc/pom.xml` validation. A clean-cache
consumer must resolve the product without that aggregator or an internal parent
POM. Release/plugin executions belong only to the sole product module.

The library has no `Main-Class` and is not an executable Hello application.
Remove the inherited bootstrap's Hello production entrypoint and jar-plugin
mainClass configuration as the explicit 0.x migration. Update the existing POM
name/description and module-info Javadoc from Hello/CLI wording to the SDK
library; do not leave public metadata advertising a removed entrypoint. Independent examples
belong to CONSUMERS-owned test applications. Ask CI to remove the old Hello smoke
expectation from the single product metadata and to select JVM/AOT engine gates
independently of whether a smoke field is present. Do not disable SDK acceptance
because the library is no longer runnable with `java -jar`.

Development stays at `0-SNAPSHOT`. The existing release-version command, retained
as a thin compatibility adapter by CI, stamps the chosen candidate once in a
disposable checkout before native build manifests and RuntimeExpectations.
`effective-pom` version is the sole sdkVersion input for Java, both native
manifests and generated trust constants. `0.2.0-design` identifies the declaration
catalog only; it is never a runtime version or Maven release. Never stamp a version
after hashing manifests, and do not hard-code 0.2.0 into loader/runtime source.

An exported package containing only package-info.java does not satisfy javac's
package-existence check. FOUNDATION copies the actual single final descriptor
into `target/foundation-jpms/`, adds package-private anchors for the exported
stable/config/Dev packages there and compiles with the actual external module
dependencies. Inspect exact exports/requires and the absence of internal exports.
This checks descriptor/build wiring, not the public API or native behavior.
Never install the fixture or retain anchors under product source. Full product
compilation begins after API/SCHEMA/DEV materialize the real packages; those
integration gates cannot be satisfied by bootstrap anchors.

Native runtime IDs identify internal resource families, not Maven classifiers.
The main product JAR contains every supported runtime and selects a matching
resource internally. A future operating-system addition keeps the same product
coordinate, but requires its own design and execution acceptance; current scope
remains Linux. Source/Javadoc attachments share the product GAV and are standard
publication metadata, not additional consumable Dev/runtime/BOM products.

A missing contract decision is a Design defect, not permission to choose a new
architecture. Stop only the affected path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Fixed Maven and publication inputs

Retain C06's pinned Maven 3.10.2, compiler plugin 3.16.0, jar plugin 3.5.1,
resources plugin 3.5.0 and install plugin 3.2.0. Declare required management in
the parent-free product POM; do not rely on the root aggregator for inheritance.
Existing earlier producer experiments establish tool mechanisms under their
recorded conditions; they do not establish this changed SDK artifact's acceptance.

Retain the existing Maven Wrapper 3.3.4 `only-script` scripts and checksum.
The inspected source currently uses Apache's closer URL, not the final selected
Central URL. Mechanically normalize distributionUrl to
`https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/3.10.2/apache-maven-3.10.2-bin.zip`,
retaining `distributionSha256Sum=7d69999d218e025cf1c14691ba748a09706e47999bd505009403cef9d757c2df`.
Do not regenerate a working wrapper as though the repository were empty. If
regeneration is necessary, use
`org.apache.maven.plugins:maven-wrapper-plugin:3.3.4:wrapper` with
`-Dmaven=3.10.2 -Dtype=only-script`, then verify the same URL/checksum. Require
unzip so a tar.gz fallback cannot receive the ZIP checksum. Downloaded distributions
remain in build cache; the audit's successful download is not this task's Maven
package acceptance.

Pin Source Plugin 3.4.0 (`jar-no-fork`), Javadoc Plugin 3.12.0 (`jar`), Toolchains
Plugin 3.3.0, Clean Plugin 3.5.0 and GPG Plugin 3.2.8. Attach sources/Javadoc only
to the product. Exclude `META-INF/korda-mxc/**` and `META-INF/native-image/**`
from source resources; compiled native resources belong only to the main JAR.
Main resource copying uses `filtering=false` to preserve trusted bytes.
PACKAGING supplies CycloneDX Maven Plugin 2.9.3 `makeBom` configuration for the
sole product; RELEASE-ACCEPTANCE supplies the upload-disabled signing/bundle
profile and reviews the existing publication pipeline before any future change.
No root reactor or parent artifact is installed/deployed as a side effect.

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

- Java 25 validates both the root aggregator and direct parent-free product POM; Java below 25 fails the proposed SDK toolchain gate.
- The target-only fixture compiles the one final descriptor with package-private anchors and verifies exact requires/exports and the absence of internal SPI exports. An empty-export negative case fails without an anchor, so descriptor fixtures cannot be confused with product compilation.
- No placeholder type or fixture class is installed under production source or published SDK artifacts; actual classpath/module-path API consumers remain the API/SCHEMA/DEV/CONSUMERS integration gates after real packages exist.
- Effective production dependency declarations and fixture dependency metadata contain no JNI/C++ bridge, accidental test dependencies or production Kotlin requirement; full product resolution is checked again after real packages exist.
- Only io.github.izuloom.korda:mxc is a published product; its effective/published POM has no parent, product BOM or Dev/runtime artifact dependency, and the root aggregator remains non-published.
- The library manifest has no Main-Class and development POMs remain 0-SNAPSHOT; candidate stamping precedes native manifest/trust generation and all generated sdkVersion values equal the effective product POM version.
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
