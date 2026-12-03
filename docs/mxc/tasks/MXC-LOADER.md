# MXC-LOADER: Verified runtime selection and process-lifetime native loading

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Verified runtime selection and process-lifetime native loading. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C02: abi-binding-loader](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C05: native-image](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C05-native-image.md).
- [MXC-C06: maven-distribution](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C06-maven-distribution.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/loading/` | NativeLibrary, RuntimeLocator, RuntimeManifest and extraction/verification helpers. |
| `tests/loader/` | Concurrent extraction, tamper, architecture, symbol and native-access fixtures. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement exactly the C02/C06 runtime selection order and version-cohort checks. Detect Linux architecture/libc/system prerequisites before loading a mismatching library.
2. Resolve the resource-only runtime classifier, verify its manifest and checksum, and extract to the reviewed private location using collision-resistant atomic creation. Never trust an existing same-named file without verification.
3. Load through the chosen FFM symbol lookup and keep the library lifetime compatible with all downcalls/upcalls. Do not unload while any operation, handle or callback can still reach the library.
4. Resolve the complete required symbol set before publishing the runtime singleton. Distinguish unsupported platform, missing runtime, failed extraction, incompatible ABI and denied native access.
5. Make concurrent first use idempotent and failure publication deterministic. Apply the C02 override policy without searching the current working directory or silently loading another engine.

## Behavior and edge cases

Use the exact runtime manifest fields in C06, resolve one compatible runtime
cohort, verify all digests and ABI identity, and load the verified absolute
`libmxc_ffi.so` with `SymbolLookup.libraryLookup(path, Arena.global())` for the
process lifetime. Resolve all 48 Linux symbols before publishing the loader.
Do not combine MXC symbol lookup with default/system lookup or unload the library.
`mxc_version()` is a package version, not ABI negotiation. Explicit external
runtime directories receive the same identity/hash checks as embedded assets.

Check native-access permission before FFM initialization. Named-module consumers
use `--enable-native-access=io.github.izuloom.korda.mxc`; classpath consumers use
`ALL-UNNAMED`. A dependency jar cannot grant itself permission. Test the real
calling module's `Module.isNativeAccessEnabled()` and an actionable denied case.

Loading configuration must preserve isolation and ABI integrity. A failed isolated backend must never become unsandboxed process execution.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-NATIVE-BUILD`, `MXC-ABI-GENERATOR`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

```bash
python3 eng/ci/run.py --check mxc-loader
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Classpath and module-path runtime resources load the intended real engine once.
- Concurrent processes/threads and interrupted extraction never expose a partial shared object.
- Tampered checksum, wrong ELF class/CPU, missing ABI symbol and version mismatch fail before handle creation.
- Read-only or noexec extraction paths produce actionable errors without insecure fallback.
- Ordinary JVM and Native Image use the same reviewed selection and integrity policy.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
