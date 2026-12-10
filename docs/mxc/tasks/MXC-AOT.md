# MXC-AOT: Automatic GraalVM Native Image FFM integration

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Automatic GraalVM Native Image FFM integration. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `810366750845a5e3d43cb3369f6d53475ff4552a`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C05-native-image.md).
- [MXC-C06 revision 5: Single Maven artifact, internal runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C06-maven-distribution.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-AOT`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Consume the ABI generator's complete finite downcall/upcall descriptors,
POSIX call-state/variadic options and C05's runtime-initialization set. Package
metadata/resources inside the sole product JAR; consumers supply only their
classpath or JPMS native-access option, never external descriptors, tracing-agent
output or reflection configuration. Do not combine ALL-UNNAMED and the named
module inside dependency native-image properties. Use the pinned GraalVM 25
cohort, default optimization and `-march=compatibility` for the release lane.
Do not adopt the research shared-arena fallback-compilation workaround: the
product uses the independently executed confined-owner mechanism. Build and
execute separate classpath and JPMS consumers against locally packaged real MXC,
then full genuine process/IO/security lanes; symbol-only success is not backend
acceptance.

The PTY suite must execute the same drain-before-finalize ordering in the native
executable: output larger than bridge pipe capacity, short-lived child, slow
reader, natural EOF, explicit drain failure and cancel/close. Keep a standalone
unmodified-native-bridge mechanism fixture separately labeled; it cannot replace
genuine isolated PTY acceptance. Register only the actual ordinary pipe
descriptors exposed to Java, not a fictitious terminal-master path.

Execute the handleless Dev lifecycle owner/cancellation path in AOT with a
separately labeled controlled blocked-call fixture and actual Linux unsupported
native phase outcomes. Verify inputs/results survive observer cancellation and
client-close timeout until native return/destruction, without claiming rollback.

Include all bundled native runtime resources unconditionally in the AOT
resource configuration. The ordinary runtime selector extracts and loads only
the matching runtimeId; do not add a custom Graal Feature or claim target pruning.
For each exact resource path emit both an unqualified entry and an entry with
module `io.github.izuloom.korda.mxc` in the same metadata file. Deduplicate on
`(module-or-unnamed, resource-path)`, preserving both entries. C05 revision 4
records why an unqualified glob alone works on classpath but omits the named
module's bytes. No custom Feature or consumer resource configuration is needed.
Record the resulting executable-size cost and per-runtime resource totals.
Native executables still require target-specific builds/execution. Both Linux
CPU lanes start from the same reviewed main-JAR digest and select their matching
embedded native family. The consumer declares one product dependency, and the
new coordinate owns the metadata resource namespace.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/resources/META-INF/native-image/` | C05 metadata and build arguments required by the finite FFM surface. |
| `eng/generate/native-image/` | Deterministic metadata generation from the same binding signature inventory. |
| `tests/native-image/` | Independent native executables exercising all signature/loader/callback families. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement the exact GraalVM Java 25 FFM support path selected by C05, including required feature/options/metadata. Do not substitute the JNI route.
2. Generate automatic configuration from the same complete native signature registry as the JVM binding. Include dynamic symbol lookup, upcalls, loader resources and required initialization policy.
3. Keep native resource extraction and environment-sensitive platform decisions at the correct runtime phase; avoid baking the research machine path or capability result into the executable.
4. Use static codecs and direct known declarations so ordinary consumers need no hand-written reflection configuration for SDK-owned types.
5. Build and execute independent packaged consumers that run real downcalls, applicable callbacks, process/IO/PTY/cancellation and errors. Keep Linux's zero native consent callbacks distinct from controlled callback mechanism fixtures. Verify unsupported Native Image configurations fail with actionable diagnostics.

## Behavior and edge cases

Generate `native-image.properties` and `reachability-metadata.json` under
`META-INF/native-image/io.github.izuloom.korda/mxc/`. The 48 MXC Linux functions
currently collapse to 15 downcall descriptor identities; compare each member,
not only the count. Add C05's POSIX descriptors with capture-call-state and
variadic options included in descriptor identity. Register the internal consent
trampoline through `foreign.directUpcalls`, return `int`, parameters `void*`,
`void*`; assert valid-stub zero invocation on actual Linux MXC.

The research baseline is GraalVM CE 25.6.5.1 on the Java 25 line and
`native-maven-plugin` 1.1.20. Use the actual finalized C05 version/options and
runtime initialization policy. Preserve the observed shared-arena optimizer
failure as a toolchain limitation. Do not globally enable the narrow
`EnableFallbackCompilation` optimization workaround or disable temporal-safety
checks unless the actual product shape requires the reviewed workaround.
The selected dynamic GNU/Linux executable is not a claim of static/musl support.

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

For local `mxc` integration, execute the classpath and JPMS images on the available
matching CPU from the same inspected JAR. Release and promotion require matching
execution on both CPUs.
See the [current local Linux integration profile](../test-and-acceptance-plan.md#current-local-linux-integration).

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-LOADER`, `MXC-ABI-GENERATOR`, `MXC-SCHEMA`, `MXC-ASYNC`, `MXC-PTY`, `MXC-TELEMETRY`, `MXC-DEV`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-aot
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Clean classpath and JPMS consumers each build and execute against the same candidate product JAR, with only the documented native-access argument and standard application build options.
- Every packaged resource path has both unnamed and named registrations. Inspect the module-aware embedded resource inventory and run real manifest/native digest assertions through the defining SDK class in both executables; no native extraction occurs while building.
- A controlled dynamic-resource-lookup fixture matching E-SINGLE-02, with the named registrations removed, must compile and then fail its JPMS resource lookup. Keep the runtime-selected resource path nonconstant so automatic constant-resource discovery cannot conceal the missing metadata. The intact product must pass both execution modes; the malformed fixture is not an accepted distribution.
- Every downcall family executes in native code; controlled fixtures exercise upcall mechanics, while real Linux MXC consent explicitly verifies its zero-invocation contract.
- Real engine loading, callback threads, cancellation, concurrent close and static codecs work in the executable.
- No developer checkout path or build-machine native handle is frozen into the binary.
- Missing required configuration/version combinations fail explicitly and are not counted as supported.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
