# MXC test and acceptance plan

This plan defines product acceptance and the research evidence needed to settle
its contracts. The pinned Design and the
[handoff](../../ledger/evidence/batches/Korda-Mxc-01/handoff.md) record what ran.

## Evidence separation

| Gate | Execution required | Passing means |
| --- | --- | --- |
| Documentation | Python Schema/reference checks and real-Git CI self-tests | Formal documents are structurally coherent |
| API consumer | Independent Java 25 and Kotlin compilation against jars | Declared API is usable by those compilers |
| ABI/layout | Native C layout/export probe plus Java binding assertions | Target widths/layouts/signatures agree |
| FFM mechanism | Actual downcalls/upcalls/memory/threading through a controlled native fixture | The stated FFM mechanism works under recorded conditions |
| MXC JVM | Real MXC engine on ordinary JVM | The tested SDK/native behavior works |
| MXC AOT | Build and execute an actual Native Image binary with real MXC | The tested native executable and packaged FFM metadata work |
| Linux isolation | Real declared backend and allowed/denied actions | The observed policy is enforced on that host/backend |
| Package | Fresh independent Maven consumers of one parent-free product POM/main JAR | The exact single product, embedded runtimes and standard attachments are consumable without extra product coordinates |

Mock/fixture results can isolate error and race behavior but never satisfy a real
backend gate. Compilation and document CI never establish native behavior.

## Complete behavioral matrix

| Area | Required positive cases | Required negative/race cases | Owners |
| --- | --- | --- | --- |
| ABI | Every applicable function/layout/constant/callback maps correctly | Missing export, signature/layout/width drift, unsupported ABI shape | ABI-GENERATOR, NATIVE-BUILD |
| Loading | The same product JAR on classpath/JPMS and JVM/AOT selects and extracts only its matching runtime | Unsupported OS/CPU/libc, missing selected family, version mismatch, tamper, noexec/read-only extraction, concurrent first load and no other-family fallback | LOADER, PACKAGING |
| Stable/dev Schema | Every definition/field/enum and helper has a disposition | Omitted/null/empty/default distinctions, unknown field/value, invalid combination, stable/dev mismatch | SCHEMA, DEV |
| Public API | Every declared type/signature compiles in independent Java/Kotlin use | Inaccessible internals, invalid typed input and unintended overload use fail as designed | API, CONSUMERS |
| Native ownership | Handle lease and deterministic close cover every call | Use/close races, concurrent close, partial construction failure, callback after teardown, abandoned waits | OWNERSHIP |
| Container/session | Actual one-shot LXC name claims, persistence choices and teardown | All unsupported local generic phase routes, malformed/stale identity, duplicate claim and cleanup failure | CONTAINER |
| Process | Arguments/environment/cwd, launch, state, exit, wait and terminate | Launch error, signal/nonzero exit, concurrent waits, terminate/exit/close races | PROCESS |
| Async | Correct completion, bounded workers and deadline behavior | Cancel before/after start, timeout/completion/close races, native wait wakeup, interrupt handling | ASYNC |
| IO | Simultaneous stdin/stdout/stderr, binary/text fidelity, bounded capture | Saturation/deadlock, slow consumers, partial IO, EOF/half-close, broken pipe, capture limit | STREAMS |
| PTY | Actual terminal, dimensions, resize and interactive IO | Invalid size, blocked read cancellation, terminal close/exit and cleanup races | PTY |
| Security | Allowed operations under exact requested policy | Denied filesystem/network action, unsatisfiable policy, missing backend, no-isolation fallback sentinel | POLICY, SECURITY-TESTS |
| Diagnostics | Exact Linux telemetry/not-applicable actions and SDK-owned diagnostics | Null presenter, zero real Linux callback count, controlled native-thread callback fixture, redaction and teardown | ERRORS, TELEMETRY |
| AOT | Every finite FFM signature family, codec, resource and callback executes | Missing metadata/configuration, unsupported version, build-host state accidentally frozen | AOT |
| Resource cost | Startup, operation latency, throughput, main-JAR/per-runtime/cache bytes and all-resource AOT size | Long concurrent wait/IO/close stress, descriptor/handle/buffer growth, limit enforcement and unintended extraction of another family | PERFORMANCE |
| Compatibility | Same-product API/ABI/Schema/native cohort and explicitly documented 0.1.0 to proposed 0.2.0 migration | Drift, unexpected removed symbols, mismatched embedded runtime, old classifier accessor, stale Hello entrypoint and changed policy defaults | COMPATIBILITY |
| Maven | Sole product POM/main JAR, standard source/Javadoc attachments, every active runtime family and matching license/provenance | Product parent/BOM/Dev/runtime dependency, missing runtime family, source attachment native payload, stale local cache, absent metadata and checkout-only assumptions | PACKAGING |

The task names above have the `MXC-` prefix in the graph. Each family expands to
named cases covering every entry in the pinned manifests and declaration catalog.
Counts alone are not completion criteria: every row needs an explicit expected
behavior, evidence class and observable result.

C04's JSON budget cases distinguish complete 1 MiB typed/exact
requests from complete 4 MiB generic `JsonValue.parse`/native envelopes. Keep
the shared depth/string/number limits separate. Test the inclusive limits and
one-byte-over failures with valid per-token limits; embedding a previously
parsed generic value must reapply the smaller aggregate request bound. The
recovered 191-case source-Schema corpus is finite research evidence, not the
complete product resource-limit or diagnostic acceptance suite.

## Single-product migration and evidence

Consumers declare only `io.github.izuloom.korda:mxc` at the selected SDK version.
Test the parent-free published POM from a fresh Maven cache without installing
the root aggregator. Stable and Dev packages are both visible through one JPMS
module; selecting an experimental operation still requires the specified API
permission. Verify the unexported internal SPI is inaccessible on the module path.
No published product parent, BOM, Dev artifact or native classifier is required.

The existing 0.1.0 Hello release is immutable and already uses Java 25. The
proposed first complete SDK is 0.2.0 and intentionally removes HelloWorld and the
library Main-Class. Keep the development version 0-SNAPSHOT; stamp a chosen
candidate version only in a disposable release/rehearsal checkout before native
manifests and trusted expectations are generated. Runtime sdkVersion comes from
that effective POM, not from the declaration catalog's design version. Test the
old Hello consumer against immutable 0.1.0 and its documented failure against
the complete SDK. Public readback must invoke an independent SDK consumer,
not `java -jar` on the library.

The historical complete Java 25/Kotlin catalog compilation predates runtimeId()
and the single-module package. E-SINGLE-01 is the later JDK 21.0.13.1
marker-resource probe: new RuntimeInfo, classpath/JPMS, same-product Stable/Dev
behavior, unsupported OS/CPU and missing selected-resource rejection. It did not
execute real MXC, Java 25, Maven packaging, Native Image or AArch64; its failed
cold-cache JVM DNS lookup remains part of that historical record.

[E-SINGLE-02](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/research/single-artifact-jvm-aot.md)
is a separate Java 25/GraalVM retry using standard Maven proxy configuration and
the environment's existing Java CA store, with certificate verification retained.
The real-MXC producer and independent consumer each began with an empty Maven
cache and completed packaging. The consumer declared only
`io.github.izuloom.korda:mxc:0.2.0-probe`; its main JAR and parent-free POM came
from a disposable local file repository, while third-party dependencies and
plugins resolved remotely. The initial main JAR executed on JVM
classpath and JPMS with 48 native handles, 15 descriptor shapes, v1.1.0 native
identity/JSON/telemetry paths and 64 error cleanups. A static presenter upcall
stub was created and passed to the real engine; Linux invoked it zero times.
The AArch64 marker stayed available and only the x86_64 SO was extracted.

The initial classpath/Maven-plugin Native Image built and executed successfully.
The initial JPMS/CLI image compiled, then failed at execution because its manifest
was unavailable through unqualified resource metadata. The corrected JAR pairs
every exact resource path with unqualified and module-qualified entries. That
same corrected JAR passed fresh-cache producer/consumer packaging, both JVM modes
and both actual AOT builds/executable runs with the listed native/resource
assertions. Design retains distinct hashes for the initial and corrected JARs.
The correction requires ordinary packaged metadata, not a hosted Feature or
consumer tracing configuration. The application still grants native access.

Keep both resource registrations and actual classpath/JPMS executable runs in
the future AOT acceptance gate; compilation alone missed the original defect.
The bounded pass does not accept every native function or Java symbol. Preserve
the full current 763-symbol catalog compilation, Kotlin consumer,
hardened loader/cache failures, matching AArch64,
release-floor and paired isolation/security gates. This local probe is not a
published SDK, release rehearsal or full production acceptance result.

## Windows x64 qualification

1. Record the original Korda `mxc` revision, the candidate revision, Windows
   edition and build, CPU, MSVC and Rust toolchain versions, Java and GraalVM.
   Use the pinned upstream MXC v1.1.0 source to build and exercise the reference
   DLL on native Windows x64. Check the official Windows binary where available.
   Run the original SDK on that same host and capture its platform result.
2. Inspect the candidate DLL's PE machine type, exports and imports. Compare
   applicable C exports, layouts, field offsets, version and capabilities with
   the reference. Exercise the C and Java paths for handle ownership, errors,
   process exit, standard streams and PTY where the selected backend provides
   them. Use Windows hosts or Windows containers suited to each check and
   record which backend the library actually reports. Check policy behavior
   with harmless fixtures. Record supported behavior, expected refusals and
   unavailable backend prerequisites separately. Run Linux regression cases
   on matching Linux hosts or containers and macOS cases on native Darwin arm64.
   For Windows ProcessContainer, compare blocking native wait with polling past
   the request's execution deadline. Verify the SDK starts its finite deadline
   after spawn, polls on the serial control owner before `kill_for_timeout` and
   publishes the final native timeout result. Exercise a natural exit before
   expiry, an observation timeout and explicit termination. The original Linux
   path applies its execution deadline through the native poll.
3. Install the parent-free `io.github.izuloom.korda:mxc` POM, main JAR, sources
   and Javadoc into an isolated local Maven repository. Record the tested
   runtime set. The complete distribution has `linux-x86_64`, `macos-aarch64`
   and `windows-x86_64`.
   Use fresh external Java and Kotlin consumers with the sole product dependency.
   Run the JVM and compiled Native Image consumers in classpath and JPMS modes
   against the same main JAR SHA-256. Record executable results, runtime ID and
   the SHA-256 of the DLL actually loaded against its JAR resource.
4. Record each required job's local command, host, outcome and artifact digest
   in the canonical handoff. Include prerequisites and the rerun condition for
   any blocked case. Keep earlier Linux arm64 and macOS arm64 results tied to
   the original host and artifact digests.

## macOS arm64 qualification

1. Record the original `mxc` commit, the candidate commit, macOS version, CPU,
   compiler, Java and GraalVM versions. On the same Apple Silicon host compare
   both revisions with the fixed upstream C ABI. Record applicable exports,
   layouts, version and capability queries, ownership and error results.
2. Run backend-dependent cases against the backend reported by the native
   library. Compare supported operations and documented refusals. Record each
   prerequisite, operation and observed outcome separately. Linux containers
   run Linux regressions. macOS native calls and Seatbelt require Darwin.
3. Install the parent-free `io.github.izuloom.korda:mxc` candidate in a local
   Maven repository. Inspect the POM, main JAR, sources and Javadoc. Use a clean
   external Java/Kotlin consumer with that one product dependency. Check the
   actual loaded library and compare its digest with the selected JAR resource.
   Run JVM and Native Image classpath and JPMS consumers against the same JAR
   SHA-256 and record the executable results.
4. Keep Linux results tied to their original host and artifacts. Record any
   missing runtime, backend or consumer evidence against its own check before
   reporting macOS support.

## Linux environment lanes

For Linux use the exact supported backend matrix from MXC-C04 and the
CPU/libc/system dependency matrix from MXC-C06. Do not treat
all Linux hosts as equivalent. Record kernel, architecture, libc, namespace and
capability restrictions, backend tools, Java/GraalVM, native engine commit and
configuration for each real run.

### Local Linux milestone

For the original local `mxc` milestone, use the available Linux host, including
Debian 13 with glibc 2.41. Record its distribution, kernel, CPU, libc, loaded native
resource digest, backend tools and execution identity. Build and inspect the
two real Linux runtime families, their ELF dependencies, exports and manifest
hashes. Use the same reviewed JAR SHA-256 for ordinary JVM and Native Image
execution in classpath and JPMS modes on the matching CPU.

Attempt each requested backend profile available to the execution identity.
Generic isolation behavior needs a real successful launch. A denial needs its
matching allowed control. For a profile or assertion that lacks a concrete
prerequisite, record the attempted control, affected behavior and retest
conditions, then continue the independent cases. Keep applicable failures
visible, including Java/upstream differences. A required component outcome
without execution evidence stays pending. Record unexecuted profile-specific
cases separately from the behaviors actually exercised.

During ordinary GitHub-hosted integration, execute every runnable case in
the selected job. For each independently demonstrated runner permission limit,
record which assertions could not run there and the local execution from the
same immutable reviewed product source. Record the hosted and local JAR and
loaded-library digests separately. Local JVM and Native Image qualification
uses the same local JAR bytes. Without that local result, keep the affected
behavior pending. Hosted jobs still execute all backend-independent assertions.

The later release and promotion matrix requires Linux x86_64 and AArch64
execution, with JVM and Native Image on each CPU. Record the same main-JAR
digest in both lanes. Use JUnit BOM 6.1.3 and Surefire/Failsafe 3.5.4 for
JVM tests and executable consumer mains for Native Image.

The fixed upstream source establishes these actual Linux SDK boundaries:

| Backend/capability | Required Linux SDK disposition |
| --- | --- |
| Bubblewrap | Stable local backend; the process backend resolves to this by default. Test capture, pipe streaming, explicit PTY and inherited stdio. |
| LXC | Stable local backend selected explicitly. Test capture, pipe streaming and explicit PTY; inherited stdio must retain the upstream rejection. |
| Generic phase lifecycle on Bubblewrap/LXC | Preserve `unsupported_phase`; do not invent persistent lifecycle support to make a cross-platform example pass. |
| Hyperlight | Linux x86_64/KVM exists in the upstream CLI, but the pinned SDK/C ABI streaming dispatch has no route. Record the SDK gap; no CLI fallback is allowed. |
| W365 Agents | Dev client reaches a remote Windows service. It is not local Linux isolation; remote-service experiments are outside this Linux-only research. |
| WSLC, IsolationSession, ProcessContainer, WindowsSandbox, NVX MicroVM | Windows capabilities, explicitly not applicable to this local Linux SDK scope. |
| Seatbelt | macOS capability, explicitly not applicable to Linux. |

Use Design's `docs/mxc/research/linux-backend-capabilities.md` and MXC-C04 for
the exact source references and backend limitations. LXC's PID1/firewall model,
DHCP renewal interval and IPv6 limitations must remain visible in security
expectations; Java must not claim a stronger network boundary than upstream.

The single main JAR contains `linux-x86_64` and `linux-aarch64` internal runtime
families. A successful cross-build is not evidence that the second architecture
executed correctly. Each declared runtime needs a matching real execution lane
before release acceptance. Record the same main-JAR digest in both lanes and
prove the selected family's extraction and failure behavior without another-family
fallback. Build target-specific Native Image consumers from that same JAR, with
all bundled resource families retained. Research must honestly identify any
architecture/backends not yet executed.

Backend-specific privilege or kernel requirements must be satisfied by the test
host under an authorized runner configuration. If they are absent, fail the
required acceptance lane as blocked and continue other independent work. Never
relax the requested isolation policy to obtain a green test.

During this restricted continuation, use Design's pinned
`docs/mxc/research/environment-gates.md` as the exact E01-E05 research restriction
record. Do not repeatedly retry an unchanged denial or recreate an unavailable
host setup. This instruction permits unaffected research/planning integration;
it does not mark any required future product lane passed.

## Race and resource protocol

Use barriers/latches and controlled native test hooks for specific interleavings;
do not make elapsed sleeps the only proof. Include cancellation immediately
before native entry, while blocked, during completion publication and during
concurrent close. Count native create/free, Java operation leases, descriptors,
threads and buffers before/after repeated workloads. Assert defined bounds and
eventual quiescence under the exact C03 shutdown protocol.

Real process and PTY tests must drain both output directions as appropriate,
exercise a blocked/slow consumer, and verify termination/EOF wakeup. Run enough
data to exceed pipe and configured buffer capacity so a deadlock cannot hide
behind a small happy-path example.

The C03 implementation direction uses Linux native file descriptors with FFM
nonblocking polling for streaming, rather than hiding an opaque blocking stdin
write behind a future. Its accepted per-process scheduling/buffer limits must be
tested directly. In particular, the process control worker and the combined
stdin/stdout/stderr pump have separate progress obligations; one blocked direction
must not hold the lock or worker needed to release another direction.

Revision 1 uses two Java platform owners per admitted process. Defaults are
64 shared admissions including starts/children, handleless Dev lifecycle calls
and overdue cleanup, plus 256 KiB per present endpoint; their configurable ranges
are fixed by the public catalog. The
per-process limits are 1024 removable wait observers and 64 queued resizes, with
a 64 KiB pump quantum and 20 ms polling cadence. Capture defaults to 16 MiB per
output, FAIL, empty input
and a two-second post-terminal drain deadline. Explicit finite input is capped
at 16 MiB. Client close signals every child before waiting within one total
five-second default budget. Exercise all bounds and retained-resource behavior,
including 10000 repeated timed synchronous waits without leaked observers.

Handleless Dev lifecycle/dry-run calls use one platform control owner and no IO
owner. Test before-entry cancel skips native dispatch, in-flight cancel detaches
the observer without rollback, and late results/errors are disposed with their
matching native destructor. The shared slot and confined storage remain retained
through physical completion, including concurrent client close and timeout.
Process-returning routes use the normal two-owner protocol. A controlled blocked
fixture proves lifetime ordering; actual Linux generic phase outcomes remain
unsupported and must not be replaced with synthetic success.

Synchronous native discovery/telemetry has a counted open-query lease separate
from process/lifecycle admission. Race acquisition with close; preserve admitted
call storage through its final destructor and include those leases in aggregate
close completion. New queries after close fail CLOSED; cached runtimeInfo is the
documented read-only exception. Caller-thread query concurrency creates no SDK
executor and must not be confused with the bounded process-owner population.

`poll()` observes cached state without claiming streams. First wait or public
terminate drains unclaimed output by discard and closes unclaimed stdin; directly claimed streams
remain the caller's responsibility and capture-owned streams are untouched.
Internal operation-cancellation/termination flags do not perform that public
observer transition. Full stdin close is deadline-bounded and
reports incomplete delivery. Preexisting pending SIGPIPE must survive the IO
write guard. PTY is merged output with no stderr and dimensions 1..32767.

PTY native stdio is a pair of ordinary bridge pipes, not a terminal master.
Keep EIO as a pipe error. The upstream bridge adds two native threads per PTY;
the default 64-PTY bound can therefore mean 128 Java owner threads plus 128
native bridge threads, before other engine threads. Record these costs separately.
On terminal observation, start the configured Java output-drain deadline (two
seconds by default) but defer native wait/free until natural output EOF, a
recorded IO/drain failure, or explicitly selected endpoint closure/cancellation.
The native bridge's shorter finalization cutoff can otherwise silently truncate
backpressured output. Include a short-lived child emitting more than pipe
capacity, a slow direct reader, capture/discard/TRUNCATE, deadline expiration and
concurrent close. Successful full capture needs natural observable-transport EOF;
Java cannot detect every native bridge reader failure hidden by that EOF.

PTY input close asks the native bridge to send canonical VEOF. Raw-mode child
protocols may need explicit termination; terminal half-close is not guaranteed.
Flush only reaches the input bridge pipe, not the terminal or child application.
Terminal settings can transform bytes, so raw binary equality tests must choose
and verify the intended line discipline rather than assume a transparent channel.

Every security deny assertion needs a working corresponding positive control.
Implement C07's disposable file/listener, symlink/mount, DNS/port/CIDR/proxy,
missing-tool/no-fallback sentinel, UI-refusal and LXC-limit cases as specified.
Do not count upstream-ignored UI as enforced: Linux Java preflight refuses any
present UI block and reports the intentional stricter behavior explicitly.

Known state-aware sandbox ID prefixes `iso`, `microvm`, `wsb`, `wslc` and
`w365`, plus excluded containment values, are refused before every native
execution/dry-run dispatch with UNSUPPORTED_CONTAINMENT and absent native detail.
Assert zero gateway calls; the native Linux client can otherwise reach the
remote W365 service. Inspect only the prefix before `:`, not the opaque remainder.
Unknown malformed IDs retain native error semantics without a fabricated Java ID.

Also reject any present top-level excluded backend block: `appContainer`,
`macos_sandbox`, `processContainer`, `seatbelt`, `wslc`, `hyperlight`, `microvm`,
`windowsSandbox`, `isolationSession` or `w365Agents`. This includes a mixed
request whose containment is otherwise valid Bubblewrap/LXC. Check structural
version/phase validation first, then Linux scope, then the separate UI policy
refusal; never ignore an inapplicable policy block. Test each field and a legal
Linux-containment/mixed-excluded-block request with zero native dispatch.

## Performance interpretation

Follow C07's fixed workload, warmup, repetition, measurement and resource sampling
protocol. Compare equivalent isolation/backend/native engine semantics. Separate
JVM startup, JVM steady state, Native Image startup and native-backend overhead.
Retain distributions and uncertainty in concise conclusions. Do not invent a
parity guarantee or zero-allocation claim from a single short run. Record total
main-JAR bytes, each runtime family's compressed/uncompressed resource and native
bytes, and selected-only cache extraction. Report AOT executable size with all
runtime resources included; no pruning Feature or target-specific resource
elimination is claimed. When comparing release CPU lanes, use the same input JAR digest.

Raw logs/samples/binaries remain local and are reproducible. Formal Design/Plan
retain source/tool versions, conditions, commands, concise outcomes and limits.
Neither repository uploads Actions artifacts.

## Final product acceptance

Product release readiness requires all applicable real JVM/AOT/Linux/security
lanes, clean package consumers, compatibility checks, resource bounds and an
independent review. Required blocked or unverified lanes remain open. The
release-candidate task may prepare a local reviewable inventory; publication is
a separate unauthorized action during the current research phase.
