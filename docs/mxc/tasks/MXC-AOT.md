# MXC-AOT: Automatic GraalVM Native Image FFM integration

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Automatic GraalVM Native Image FFM integration. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C02: abi-binding-loader](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03: ownership-async-io](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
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
| `modules/korda-mxc/src/main/resources/META-INF/native-image/` | C05 metadata and build arguments required by the finite FFM surface. |
| `eng/generate/native-image/` | Deterministic metadata generation from the same binding signature inventory. |
| `tests/native-image/` | Independent native executables exercising all signature/loader/callback families. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement the exact GraalVM Java 25 FFM support path selected by C05, including required feature/options/metadata. Do not substitute the JNI route.
2. Generate automatic configuration from the same complete native signature registry as the JVM binding. Include dynamic symbol lookup, upcalls, loader resources and required initialization policy.
3. Keep native resource extraction and environment-sensitive platform decisions at the correct runtime phase; avoid baking the research machine path or capability result into the executable.
4. Use static codecs and direct known declarations so ordinary consumers need no hand-written reflection configuration for SDK-owned types.
5. Build and execute independent packaged consumers that run real downcalls, callbacks, process/IO/PTy/cancellation and errors. Verify unsupported Native Image configurations fail with actionable diagnostics.

## Behavior and edge cases

Generate `native-image.properties` and `reachability-metadata.json` under
`META-INF/native-image/io.github.izuloom/korda-mxc/`. The 48 MXC Linux functions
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

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-LOADER`, `MXC-ABI-GENERATOR`, `MXC-SCHEMA`, `MXC-ASYNC`, `MXC-PTY`, `MXC-TELEMETRY`, `MXC-DEV`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

```bash
python3 eng/ci/run.py --check mxc-aot
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- A clean consumer with only documented Maven dependencies builds a real native executable.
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
