# MXC-CONSUMERS: Independent Java and Kotlin API compilation

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Independent Java and Kotlin API compilation. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 1: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C04 revision 2: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C05 revision 2: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C05-native-image.md).
- [MXC-C06 revision 2: Maven modules, runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C06-maven-distribution.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-CONSUMERS`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Compile independent Java 25 and Kotlin 2.5.0 projects against installed
public artifacts, covering every public type/member in the declaration catalog,
not merely an in-reactor test source set. Cover idiomatic run/capture, spawn with
concurrent drains, cancel/timeout/eventual cleanup, PTY, typed policies and
borrowed Dev usage. Compile both classpath and JPMS Java variants; Kotlin uses
ordinary Java interoperability without a production Kotlin dependency. Expected
negative compilation includes sealed-subtype violations, forbidden internals
and wrong typed inputs. JSpecify-aware nullness tooling/negative runtime tests
must distinguish compiler guarantees from annotations alone. Verify BOM import
with no SDK/runtime dependency version and both classifier identities. Compile
examples from maintained consumer documentation instead of copying drift-prone
unverified snippets.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `tests/consumer/check.py` | Task-owned independent Java/Kotlin consumer check entrypoint. |
| `tests/consumer/java/` | Independent Java 25 classpath and module-path consumers. |
| `tests/consumer/kotlin/` | Independent Kotlin consumers using the supported compiler baseline. |
| `tests/consumer/negative/` | Expected compilation failures for inaccessible/incorrect API use. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Compile from separate consumer roots against built jars, never by including product source or bypassing module exports.
2. Cover every public type/signature through representative exhaustive declaration-use fixtures, with real examples for lifecycle, configuration, process, async, streams, PTY and diagnostics.
3. Exercise Kotlin nullability, overload resolution, Java records/builders, functional interfaces and async consumption according to C01.
4. Verify stable-only and opt-in dev consumers independently; exercise classpath and JPMS boundaries.
5. Add negative compile cases for internal FFM access, wrong typed configuration, unsupported overloads and cross-version assumptions.

## Behavior and edge cases

This is compile/API evidence. Real JVM and AOT package execution is accepted separately; no compiler success is described as native behavior validation.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-API`, `MXC-SCHEMA`, `MXC-DEV`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-consumers
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- All intended Java/Kotlin declarations compile from independently produced artifacts.
- Negative fixtures fail for the expected compile diagnostic, not a missing dependency or syntax typo.
- Consumer code contains no Rust, FFM, raw pointer or manual native lifetime management.
- Javadoc example snippets compile with the same signature catalog.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
