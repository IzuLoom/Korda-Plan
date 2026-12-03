# MXC-NATIVE-BUILD: Reproducible unmodified MXC engine builds for Linux

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Reproducible unmodified MXC engine builds for Linux. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C02: abi-binding-loader](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C04: schema-security-linux](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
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
| `eng/native/` | Fixed-source fetch/verify/build and target prerequisite checks. |
| `modules/korda-mxc-runtime/native-manifest.json` | Maintained product runtime source/target/license/checksum descriptor format. |
| `tests/native-build/` | Export, dependency, architecture and engine version checks. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Build the pinned upstream Rust engine using its authoritative Cargo lockfile/build steps and required system dependencies. Keep an upstream patch policy explicit; do not invent a replacement engine.
2. Build the declared Linux x86_64 and aarch64 artifacts in their C06 target environments. Cross-compilation success is not a substitute for the matching architecture execution lane.
3. Inspect ELF machine, dynamic dependencies, libc floor and symbol exports. Record actual host requirements separately from backend runtime prerequisites.
4. Generate exact SHA-256 and license/provenance inputs for the runtime classifier artifacts. Exclude build caches, test roots and unrelated upstream platform assets from the published native jar.
5. Run a real engine initialization/platform/version smoke and deterministic error path before handing artifacts to LOADER and PACKAGING.

## Behavior and edge cases

Build `mxc_ffi` without `test-support` and unnecessary `dotnetsdk` features. The
selected Linux SDK executes the engine in-process and needs no `lxc-exec` CLI
sidecar. Inspect the actual release ELF dependency/symbol-version floor; the local
debug build's OpenSSL 3/libgcc/libc dependencies do not establish portability to
an older target distribution. Both GNU target classifiers require matching real
execution; musl is outside this selected binary format until separately accepted.

This task owns native production builds after authorization. During research, equivalent builds are local experiments only. Do not label an unexecuted CPU lane supported solely because Cargo produced a file.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** The task-owned validation and reviewed input contracts..

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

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
