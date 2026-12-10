# MXC-LOADER: Verified runtime selection and process-lifetime native loading

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Verified runtime selection and process-lifetime native loading. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `810366750845a5e3d43cb3369f6d53475ff4552a`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C05-native-image.md).
- [MXC-C06 revision 5: Single Maven artifact, internal runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C06-maven-distribution.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-LOADER`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement the engine behind `Mxc.create(ClientOptions)` and `RuntimeInfo`
using C02/C06 runtime manifests. `RuntimeInfo` exposes SDK/native versions,
upstream commit, ABI fingerprint, runtimeId, target triple, absolute library
path and Native Image mode; it never exposes a pointer. The explicit override
is `ClientOptions.runtimeDirectory(): Optional<Path>`, not an arbitrary library
search path. Load only the verified absolute selected file through
`SymbolLookup.libraryLookup(path, Arena.global())`; retain the exact cohort for
process lifetime. Require all 48 Linux symbols and compare SDK/native/source,
ABI and Schema identities and binary digests before use. Test duplicate runtime
resources, secure extraction races, classloader cohort conflict, missing native
access and descriptor/platform rejection without a system lookup fallback or
runtime downloader.

No separate runtime dependency, public native classifier or product BOM
participates in selection. `RuntimeInfo.runtimeId()` reports the internal target
identity. All supported bundles ship in the same product JAR, and both Linux
acceptance hosts must consume the exact same main-JAR digest. Unsupported OS/CPU,
a missing selected family or invalid manifest fails before loading; do not
substitute another target or fetch a runtime from the network. Future Windows
resources retain the same product coordinate after separate acceptance.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/loading/` | NativeLibrary, RuntimeLocator, RuntimeManifest and extraction/verification helpers. |
| `eng/generate/runtime/` | Hash final native manifests, generate compiled expectations/audit metadata and copy the verified native resource trees. |
| `modules/mxc/target/generated-sources/runtime/` | Build output: package-private RuntimeExpectations constants. |
| `modules/mxc/target/generated-resources/runtime/` | Build output: both complete `META-INF/korda-mxc/<runtimeId>/` native/notice/manifest trees plus `META-INF/korda-mxc/expected-runtimes.json` audit metadata. |
| `tests/loader/` | Concurrent extraction, tamper, architecture, symbol and native-access fixtures. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement exactly the C02/C06 runtime selection order and version-cohort checks. Detect Linux architecture/libc/system prerequisites before loading a mismatching library.
2. Select the OS/CPU-compatible runtimeId embedded in the sole product JAR, verify its manifest and checksum, and extract only that family to the reviewed private location using collision-resistant atomic creation. Never trust an existing same-named file without verification.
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

## Trusted runtime generation and process claim

Generate `RuntimeExpectations` under
`modules/mxc/target/generated-sources/runtime/` from the two complete
native runtime manifests. The package-private compiled constants are the loader
trust anchor. The matching generated `META-INF/korda-mxc/expected-runtimes.json`
is an audit resource, never a shadowable replacement authority. Hash the exact
runtime manifest bytes before parsing at most 64 KiB; then validate every
identity, field and file digest. Identical duplicate resources are allowed only
when original bytes and complete identity match; conflicting duplicates fail.

Use C02's complete ABI-manifest canonicalization without filtering annotations:
reject duplicate keys/non-JSON numbers; Python `json.dumps` with sort_keys=True,
compact separators, ensure_ascii=True, allow_nan=False; preserve array order;
UTF-8 without BOM or final newline. Runtime-manifest digests instead use their
original bytes. No manually edited expected digest is a production input.

The same generator owns the resource-copy step. First consume both final
`modules/mxc/target/native-runtime/<runtimeId>/` trees from NATIVE-BUILD,
including native binaries, target notices and each completed `runtime.json`.
Hash their exact original manifest bytes, then copy those verified complete trees
into `modules/mxc/target/generated-resources/runtime/META-INF/korda-mxc/<runtimeId>/`
and generate the compiled constants and audit JSON. Register this generated
resource root through FOUNDATION with `filtering=false`. Recheck manifest and
file digests inside the final main JAR; copied bytes must be identical to the
hash inputs. PACKAGING consumes these results without rewriting them. Both
families must be complete before Java compilation or packaging proceeds.

The managed cache uses absolute XDG_CACHE_HOME, otherwise absolute
user.home/.cache, then `izuloom/korda-mxc/v1/<sdkVersion>/<runtimeId>/<digest>`.
Ignore relative XDG; never fall back to cwd. Validate single path segments and
no-follow ownership. Managed directories are 0700; lock/staged files begin 0600;
final library/notice/manifest files use 0400 and helpers 0500. Use FileChannel locking,
private staging, CREATE_NEW, atomic publication and rehash before load. Check
NIO unix:uid against FFM geteuid; managed files belong to euid, external expanded
bundles may belong to euid or UID 0 and must lack group/other write. External
runtimeDirectory is an already expanded bundle, not a cache-root override.

Immediately before the first MXC load attempt, atomically claim the reserved
System Properties key `io.github.izuloom.korda.mxc.loader.claim.v1` under that
shared object's lock, using only `v1:<ownerUUID>:<runtimeId>:<manifestSHA>`.
Same definition/cohort reuses it; another defining SDK classloader, malformed
value, non-string value or changed cohort fails before load. Once loading was
attempted, both claim and first load failure are sticky until process exit.
Do not implement unload, claim removal on close or hidden retry. Applications
must delegate SDK classes to the shared parent definition. This is correctness
coordination, not a security boundary against same-JVM hostile code.

Test manifest tamper, file tamper plus rewritten untrusted digest, shadowed
audit resources, same-definition reuse, competing defining classloaders,
concurrent first claim, sticky failure and external/cache permissions on JVM;
execute actual packaged trust checks in AOT without claiming dynamic classloader
support in Native Image.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-NATIVE-BUILD`, `MXC-ABI-GENERATOR`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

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
