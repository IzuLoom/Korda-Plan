# MXC-NATIVE-BUILD: Reproducible unmodified MXC engine builds for Linux

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Reproducible unmodified MXC engine builds for Linux. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `810366750845a5e3d43cb3369f6d53475ff4552a`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C06 revision 5: Single Maven artifact, internal runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C06-maven-distribution.md).
- [MXC-C07 revision 4: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-NATIVE-BUILD`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Build MXC `v1.1.0` at the full upstream SHA in this packet with its locked
Cargo inputs and production feature set. Verify the 48 required Linux exports,
five structure sizes/alignments and 20 offsets against C02's target probe table.
Produce separate x86_64 and AArch64 outputs and C06 provenance on compatible
Linux hosts. Record actual distribution, kernel, CPU, libc and dynamic dependencies;
Ubuntu is an example rather than a required distribution. A cross-build alone
cannot close the matching-CPU execution gate. Historical debug probes do not
replace execution of the actual optimized product library. Inspect ELF dependency versions/RPATH and keep the upstream
license and linked dependency inputs available to packaging.

The native target outputs are private build inputs to one product JAR. They are
not independently published artifacts or Maven classifiers. Every release
candidate includes both accepted Linux runtime families; the same complete
main-JAR digest is exercised on both matching CPU lanes. A future target adds
an internal resource family under the same product coordinate after its own
acceptance, without altering current Linux-only authority.

Consume the effective product POM version. Development remains 0-SNAPSHOT; a
chosen release candidate is stamped once in a disposable checkout before this
build creates either runtime manifest. Both runtime manifests and Java trust
constants must carry that same sdkVersion. Do not hard-code the proposed 0.2.0,
use the catalog's 0.2.0-design identity as a runtime version or stamp after hashing.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `eng/native/` | Fixed-source fetch/verify/build and target prerequisite checks. |
| `modules/mxc/target/native-runtime/` | Build output: complete runtimeId bundle files/manifests supplied before Java trust-constant generation. |
| `target/release/sbom/native-linux-x86_64.cdx.json` | Native x86_64 production dependency SBOM generated from the exact build graph. |
| `target/release/sbom/native-linux-aarch64.cdx.json` | Native AArch64 production dependency SBOM generated from its exact build graph. |
| `tests/native-build/` | Export, dependency, architecture and engine version checks. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Build the pinned upstream Rust engine using its authoritative Cargo lockfile/build steps and required system dependencies. Keep an upstream patch policy explicit; do not invent a replacement engine.
2. Build the declared Linux x86_64 and aarch64 artifacts in their C06 target environments. Cross-compilation success is not a substitute for the matching architecture execution lane.
3. Inspect ELF machine, dynamic dependencies, libc floor and symbol exports. Record actual host requirements separately from backend runtime prerequisites.
4. Generate exact SHA-256 and license/provenance inputs for the internal runtime bundles. Exclude build caches, test roots and unrelated upstream platform assets from the sole published product JAR.
5. Run a real engine initialization/platform/version smoke and deterministic error path before handing artifacts to LOADER and PACKAGING.

## Behavior and edge cases

Build `mxc_ffi` without `test-support` and unnecessary `dotnetsdk` features. The
selected Linux SDK executes the engine in-process and needs no `lxc-exec` CLI
sidecar. Inspect the actual release ELF dependency/symbol-version floor; the local
debug build's OpenSSL 3/libgcc/libc dependencies do not establish portability to
an older target distribution. Both GNU target runtime IDs require matching real
execution; musl is outside this selected binary format until separately accepted.

This task owns native production builds after authorization. During research, equivalent builds are local experiments only. Do not label an unexecuted CPU lane supported solely because Cargo produced a file.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Selected release environment versus observed evidence

Acceptance requires Linux with separate x86_64 and AArch64 GNU target artifacts.
Any Linux distribution satisfying the actual produced binary and backend
prerequisites is eligible, including Debian 13/glibc 2.41. Inspect and record
the measured ELF symbol/dependency requirements and execute the actual artifact
on each matching CPU. There is no additional Ubuntu or minimum-image gate.

## Manifest-before-Java build ordering

Native target verification produces complete C06 runtime manifests and their
exact native/notice bytes before SDK compilation. Stage each runtimeId bundle
under `modules/mxc/target/native-runtime/<runtimeId>/`, including
`runtime.json`, `native/libmxc_ffi.so` and declared relative notices. Use the
reviewed ABI source fingerprint and fixed SDK/cohort inputs; final ABI layout
acceptance still checks these generated inputs against the native target.
LOADER's `eng/generate/runtime/` consumes both complete manifests and generates
compiled expectations/audit resources before Java compile. PACKAGING consumes
these same verified bytes and places them under the exact JAR prefix; it must
not rebuild a different native image after SDK trust digests were compiled.
This artifact-production order is distinct from task acceptance order and
creates no reverse Maven dependency from core to a partially built core.

Generate one CycloneDX 1.6 JSON native SBOM per actual target using
cargo-cyclonedx 0.5.10 at source commit
`769fa7dc5d23ac39d58b3c198421f7bd48d2ef5f`. Use the same mxc_ffi manifest,
production features, lockfile and target triple with `--describe binaries
--format json --spec-version 1.6 --target <triple>`. Work from already resolved
offline dependencies and verify the lockfile before/after generation. Select
exactly the mxc_ffi cdylib subject; missing/duplicate subject or lock mutation
fails. Do not enable all features or include development/unrelated workspace
tools as shipped dependencies. Stage the exact named outputs above.

Set timestamps from SOURCE_DATE_EPOCH, remove only the optional top-level
serialNumber and serialize deterministically without dropping component identity,
dependency, hash or license data. Validate the official fixed 1.6 Schema with
local pinned references and compare the complete resolved production graph.
System ELF DSOs still belong in runtime manifests; a Cargo SBOM does not replace
that inspection or the manual license/notice review. These generator choices
were source-reviewed during research, not executed release evidence.

For local `mxc` integration, build and inspect both real target outputs and run the
host-matching native smoke. The separate matching-CPU executions specified below
apply to the later release and promotion matrix.
See the [current local Linux integration profile](../test-and-acceptance-plan.md#current-local-linux-integration).

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-native-build
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Pinned source and lockfile reproduce the declared engine cohort.
- An artifact with the wrong architecture, libc floor or missing export fails prepackaging.
- Each runtime artifact executes its real smoke on a matching Linux runner.
- Upstream license and transitive native license requirements are represented in package inputs.
- No source mutation, fallback engine or host-built accidental dependency enters the release payload.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
