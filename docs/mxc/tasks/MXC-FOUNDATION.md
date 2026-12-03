# MXC-FOUNDATION: Java 25 Maven reactor and module boundaries

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Java 25 Maven reactor and module boundaries. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C01: architecture-api](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C06: maven-distribution](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C06-maven-distribution.md).
- [MXC-C07: testing-product-ci](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `pom.xml` | One reactor parent and central plugin/dependency/version management; sole owner of root Maven files. |
| `modules/korda-mxc/pom.xml` | Published stable Java API plus private binding/runtime/codec implementation. |
| `modules/korda-mxc-dev/pom.xml` | Explicit opt-in dev surface depending on the stable module. |
| `modules/korda-mxc-runtime/pom.xml` | Resource-only Linux native runtime classifier packaging. |
| `modules/korda-mxc-bom/pom.xml` | Aligned dependency-management BOM for the release cohort. |
| `modules/korda-mxc/src/main/java/module-info.java` | Stable JPMS module io.github.izuloom.korda.mxc; export only C01 public packages. |
| `modules/korda-mxc-dev/src/main/java/module-info.java` | Dev JPMS module io.github.izuloom.korda.mxc.dev. |
| `eng/build/check.py` | Task-owned toolchain/reactor/JPMS acceptance entrypoint. |
| `eng/build/toolchains.md` | Pinned reproducible Java/GraalVM/Maven/Linux toolchain requirements and version checks. |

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

## Behavior and edge cases

Pin Maven 3.10.2 and the exact C06 wrapper/plugins/toolchains. The stable module
has one qualified export of `internal.spi` to `io.github.izuloom.korda.mxc.dev`;
other internal packages stay unexported. That seam reuses the one loader and
lifetime implementation. The data-only runtime classifier jar may be supplied on
the classpath alongside named SDK/application modules, as tested by C06; do not
invent an architecture-specific public Java module.

This task creates product build infrastructure only after product implementation is separately authorized. It owns shared Maven and JPMS files throughout all later tasks.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** None; this is the product foundation task..
**Acceptance dependencies:** The task-owned validation and reviewed input contracts..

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

- Java 25 builds the empty coherent reactor; Java below 25 fails at the toolchain gate.
- Classpath and module-path consumers resolve only the intended public packages.
- Dependency tree contains no JNI/C++ bridge, accidental test dependencies or production Kotlin requirement.
- All four published module coordinates and BOM versions agree.
- Default verify does not download an unrelated backend or publish anything.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
