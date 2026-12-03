# MXC-SCHEMA: Complete stable typed configuration and static JSON codecs

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Complete stable typed configuration and static JSON codecs. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C01: architecture-api](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C04: schema-security-linux](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C05: native-image](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C05-native-image.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `eng/generate/schema/` | Pinned Schema-to-Java model and static codec generator. |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/config/` | Stable public immutable types/builders exactly declared by C01/C04. |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/json/` | Generated or static codecs with no runtime reflective model discovery. |
| `tests/schema/` | Exhaustive field/default/null/enum/round-trip/unknown-property fixtures. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Consume every stable Schema definition, field, enum value and composed constraint in the coverage manifest. Preserve wire names and version boundaries independently of natural Java names.
2. Implement C04 distinctions between omitted, explicit null, empty collection and default. Do not collapse states that change the upstream policy meaning.
3. Generate immutable Java 25 values/builders and static codecs using the accepted mapping. Validate numeric ranges, discriminators and cross-field constraints at the specified boundary.
4. Handle unknown properties and enum values according to the explicit stable compatibility contract. Never silently drop a security field, coerce an unsupported backend or change a default.
5. Provide deterministic serialization and deserialization without classpath scanning, unsafe reflection or consumer-authored AOT metadata.
6. Map every Schema coverage row to a concrete model/codec case; fail generation for an unmapped construct instead of emitting an untyped Map escape hatch.

## Behavior and edge cases

This task owns stable config types. API owns the facade/operation declarations; DEV owns dev-only types. Shared generator changes require one generator owner and explicit consumers.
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
python3 eng/ci/run.py --check mxc-schema
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Every stable Schema field and enum value has positive/negative codec coverage.
- Omitted/null/empty/default cases preserve the native wire distinction.
- Unicode, large numbers, integer bounds and invalid discriminator cases follow C04.
- Unknown security fields and unsupported backend values fail in the documented way.
- The same wire corpus has equal JVM and Native Image behavior.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
