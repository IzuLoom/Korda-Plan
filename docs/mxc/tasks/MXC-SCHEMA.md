# MXC-SCHEMA: Complete stable typed configuration and static JSON codecs

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Complete stable typed configuration and static JSON codecs. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `810366750845a5e3d43cb3369f6d53475ff4552a`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C05-native-image.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-SCHEMA`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Own every public `.config` declaration from the catalog, including
`ContainerRequest`/Builder, `Containment` (Process, Bubblewrap, Lxc),
`Environment` (BackendDefault, Replace, Overlay), `EnvironmentEntry`, the sealed
`JsonValue` algebra, filesystem/network/lifecycle/UI/telemetry/legacy values,
and the declaration files `FilesystemPolicies`/`FilesystemPolicyFragment`.
POLICY supplies those two helpers' internal behavior; it does not concurrently
edit their public files. Implement fixed public types and Javadoc from the
catalog, not schema-name guesses.

The single `eng/generate/schema/` generator emits main stable 1.0.0 private
codecs/validators under `modules/mxc/target/generated-sources/mxc-schema`
and all three exact-version validators under
`modules/mxc/target/generated-sources/mxc-schema-dev` in a Dev-private
implementation package of that same module. The two generated roots and package
assignments must not collide or emit duplicate class names. DEV consumes this generator and owns its handwritten adapters. Use
Jackson Core 3.3.0 streaming; no Databind, reflective model registry or handwritten
JSON tokenizer. Cover the exact draft-07 subset, including `pattern`, local refs,
composition and conditionals; fail unknown assertions during generation.

Preserve absence/empty/false/zero/null distinctions. `timeoutMillis()` is
`Optional<Long>` with 0..4294967295; `timeout(Duration)` rejects any fractional
millisecond or overflow instead of rounding. C04 revision 2 fixes distinct
complete encoded-UTF-8 document budgets: typed request serialization and
`ExactRequest.of` cap at 1 MiB; generic `JsonValue.parse` and native envelopes cap
at 4 MiB. All share depth 64, a decoded-string cap of 1 MiB of UTF-8 bytes and
a number-lexeme cap of 1024 characters. Request serialization must reapply its
1 MiB aggregate bound when embedding an already parsed or constructed JsonValue;
the larger generic budget does not authorize a larger request. Count syntax,
escaping and whitespace as part of each complete document.
Reject duplicate keys, malformed UTF-16, leading BOM, trailing roots,
unknown fields/versions and forbidden NUL; arbitrary `_comment` JSON may contain
escaped NUL. Exact decimals never pass through double. Validate all 785 source
rows and every exact version's positive/negative corpus.

Test the inclusive total limits and one-byte-over failures for each entrypoint,
with individual strings/numbers/depth still inside their separate limits. A
generic array/object larger than 1 MiB and no larger than 4 MiB can parse, while
that value's embedding in an oversized request must fail. Keep these prospective
product assertions separate from the recovered 191-case Schema research corpus;
the corpus reconstruction itself is not new JVM/AOT behavior evidence.

`JsonValue.NumberValue` uses mathematical decimal equality
(`BigDecimal.compareTo` equals zero), not scale-sensitive BigDecimal.equals.
Compute its hash from the unscaled BigInteger coefficient with trailing decimal
zeros removed and an adjusted scale held in long; all numeric zero forms use
coefficient 0/scale 0. Do not call BigDecimal.stripTrailingZeros as the hash
normalizer: a valid value at Integer.MIN_VALUE scale can overflow its int scale.
Test 1/1.0/1.00, negative/equivalent decimal forms, zero at both extreme scales,
and equal values represented by coefficient 10 at Integer.MIN_VALUE scale and
coefficient 100 at Integer.MIN_VALUE+1. Equal values require equal hashes and no
normalization overflow. Preserve number lexeme/boundary validation independently
from the in-memory mathematical equality rule.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `eng/generate/schema/` | Pinned Schema-to-private-validator/codec generator; public declarations follow the exact catalog. |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/config/` | Stable public immutable types/builders exactly declared by C01/C04. |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/json/` | Handwritten bounded Jackson support and exact public-to-wire integration; no reflective model discovery. |
| `modules/mxc/target/generated-sources/mxc-schema/` | Build output: stable 1.0.0 private codecs/validators. |
| `modules/mxc/target/generated-sources/mxc-schema-dev/` | Build output: Dev-private exact validators for all three registered versions. |
| `tests/schema/` | Exhaustive field/default/null/enum/round-trip/unknown-property fixtures. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Consume every stable Schema definition, field, enum value and composed constraint in the coverage manifest. Preserve wire names and version boundaries independently of natural Java names.
2. Implement C04 distinctions between omitted, explicit null, empty collection and default. Do not collapse states that change the upstream policy meaning.
3. Hand-maintain the exact public immutable Java 25 values/builders from the declaration catalog and generate private static codecs/validators using the accepted mapping. Do not derive a different public shape from Schema definition names. Validate numeric ranges, discriminators and cross-field constraints at the specified boundary.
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
**Acceptance dependencies:** `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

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
