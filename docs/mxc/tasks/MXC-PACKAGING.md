# MXC-PACKAGING: Maven jars, runtime classifiers and clean package consumption

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Maven jars, runtime classifiers and clean package consumption. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C02: abi-binding-loader](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C05: native-image](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C05-native-image.md).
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
| `modules/korda-mxc-runtime/src/main/resources/` | Verified resource layout for linux-x86_64 and linux-aarch64 classifier jars. |
| `eng/package/` | Version alignment, artifact-content, checksum, license and reproducibility verification. |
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

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-NATIVE-BUILD`, `MXC-LOADER`, `MXC-AOT`, `MXC-CONSUMERS`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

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
