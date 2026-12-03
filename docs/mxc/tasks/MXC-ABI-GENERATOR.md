# MXC-ABI-GENERATOR: Deterministic private FFM bindings from the pinned C ABI

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Deterministic private FFM bindings from the pinned C ABI. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C02: abi-binding-loader](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C05: native-image](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C05-native-image.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `eng/generate/abi/` | Pinned header acquisition/verification and deterministic binding generation driver. |
| `modules/korda-mxc/target/generated-sources/` | Build-generated package-private FFM declarations in internal.ffi.generated; not committed source. |
| `modules/korda-mxc/target/generated-native/` | Build-generated headers and normalized ABI inputs; not committed source. |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/ffi/generated/` | Hand-written narrow gateway in the same package as package-private generated bindings. |
| `tests/abi/` | Native sizeof/alignof/offsetof and export-set comparison fixtures. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Consume the fixed MXC commit and the C02 selected mature generation mechanism. Verify input header hashes and generator/tool versions before producing source.
2. Generate every Linux-relevant function, opaque handle, concrete layout, enum/constant and callback from the Native ABI Manifest. Preserve explicit non-Linux dispositions instead of dropping unknown declarations.
3. Represent C widths, signedness, alignment and pointers using the exact Linux target ABI. Do not infer size_t from Java long without the target layout proof; preserve null pointer and sentinel semantics.
4. Separate raw generated calls from ownership-aware adapters. Keep MemorySegment, Arena, Linker and raw function handles outside exported API packages.
5. Produce a finite downcall/upcall signature inventory consumed by Native Image metadata generation. Fail regeneration when an unknown ABI shape lacks an accepted mapping.
6. Compare generated bindings, native compiler layout results and the engine export set for every packaged target; byte-identical regeneration is required with identical inputs.

## Behavior and edge cases

Use `cbindgen` 0.29.4 -> C header -> OpenJDK `25-jextract+2-4`, with the
pinned archive/checksum and exact allowlists in C02. The fixed package is
`io.github.izuloom.korda.mxc.internal.ffi.generated`, header class `MxcAbi`.
Conform all 50 production cross-platform exports to the 48 Linux exports, with
Windows request probes and five test-support exports excluded. Reconcile five
native layouts, four opaque types, 23 constants and one declared callback.

Perform only C02's checked normalization: replace the single generated lookup
with the verified Korda lookup, remove its unused library arena, make top-level
generated classes package-private and force downcall tracing off. Fail if the
expected transformation shape/count changes. Do not access jextract descriptor
getters during image building: they may initialize native symbol lookup.

Generated source belongs only in the future product repository under its build policy. It must never be committed to Design or Plan. ABI generation does not establish ownership or thread safety.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-NATIVE-BUILD`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

```bash
python3 eng/ci/run.py --check mxc-abi-generator
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- All manifest function signatures and layout members have exactly one generated binding or explicit Linux disposition.
- Native sizeof/alignof/offsetof results match every concrete FFM layout for x86_64 and aarch64 lanes.
- Missing export, changed signature, changed enum width and added callback fail the compatibility fixture.
- Clean regeneration twice produces identical source and metadata descriptors.
- No generated public signature exposes FFM or Rust details to a consumer.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
