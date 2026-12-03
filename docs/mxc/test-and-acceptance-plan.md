# Linux test and acceptance plan

This plan describes future product acceptance and the separate research evidence
needed to settle its contracts. It does not claim these product tests already
exist or passed. Actual research outcomes are in the pinned Design and the
[handoff](../../ledger/evidence/batches/Korda-Mxc-01/handoff.md).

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
| Package | Fresh Maven consumers of produced jars/classifiers/BOM | The exact release cohort is independently consumable |

Mock/fixture results can isolate error and race behavior but never satisfy a real
backend gate. Compilation and document CI never establish native behavior.

## Complete behavioral matrix

| Area | Required positive cases | Required negative/race cases | Owners |
| --- | --- | --- | --- |
| ABI | Every applicable function/layout/constant/callback maps correctly | Missing export, signature/layout/width drift, unsupported ABI shape | ABI-GENERATOR, NATIVE-BUILD |
| Loading | Classpath/JPMS and JVM/AOT resolve the verified runtime | Wrong CPU/libc, version mismatch, tamper, noexec/read-only extraction, concurrent first load | LOADER, PACKAGING |
| Stable/dev Schema | Every definition/field/enum and helper has a disposition | Omitted/null/empty/default distinctions, unknown field/value, invalid combination, stable/dev mismatch | SCHEMA, DEV |
| Public API | Every declared type/signature compiles in independent Java/Kotlin use | Inaccessible internals, invalid typed input and unintended overload use fail as designed | API, CONSUMERS |
| Native ownership | Handle lease and deterministic close cover every call | Use/close races, concurrent close, partial construction failure, callback after teardown, abandoned waits | OWNERSHIP |
| Container/session | Applicable create/open/list/state/shutdown/delete operations | Missing identity, duplicate identity, wrong state, active children and cleanup failure | CONTAINER |
| Process | Arguments/environment/cwd, launch, state, exit, wait and terminate | Launch error, signal/nonzero exit, concurrent waits, terminate/exit/close races | PROCESS |
| Async | Correct completion, bounded workers and deadline behavior | Cancel before/after start, timeout/completion/close races, native wait wakeup, interrupt handling | ASYNC |
| IO | Simultaneous stdin/stdout/stderr, binary/text fidelity, bounded capture | Saturation/deadlock, slow consumers, partial IO, EOF/half-close, broken pipe, capture limit | STREAMS |
| PTY | Actual terminal, dimensions, resize and interactive IO | Invalid size, blocked read cancellation, terminal close/exit and cleanup races | PTY |
| Security | Allowed operations under exact requested policy | Denied filesystem/network action, unsatisfiable policy, missing backend, no-isolation fallback sentinel | POLICY, SECURITY-TESTS |
| Diagnostics | Exact Linux telemetry/not-applicable actions and SDK-owned diagnostics | Null presenter, zero real Linux callback count, controlled native-thread callback fixture, redaction and teardown | ERRORS, TELEMETRY |
| AOT | Every finite FFM signature family, codec, resource and callback executes | Missing metadata/configuration, unsupported version, build-host state accidentally frozen | AOT |
| Resource cost | Startup, operation latency, throughput and steady resource use | Long concurrent wait/IO/close stress, descriptor/handle/buffer growth and limit enforcement | PERFORMANCE |
| Compatibility | Supported ABI/Schema/Java/runtime release cohorts | Drift, removed symbols, mismatched BOM/runtime and changed policy defaults | COMPATIBILITY |
| Maven | Jars/classifiers/BOM/source/Javadoc/license/provenance match | Missing runtime, wrong classifier, stale local cache, absent metadata and checkout-only assumptions | PACKAGING |

The task names above have the `MXC-` prefix in the graph. Each family expands to
named cases covering every entry in the pinned manifests and declaration catalog.
Counts alone are not completion criteria: every row needs an explicit expected
behavior, evidence class and observable result.

## Linux environment lanes

Linux is the entire authorized OS scope. Use the exact supported backend matrix
from MXC-C04 and the CPU/libc/system dependency matrix from MXC-C06. Do not treat
all Linux hosts as equivalent. Record kernel, architecture, libc, namespace and
capability restrictions, backend tools, Java/GraalVM, native engine commit and
configuration for each real run.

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

The distribution design includes `linux-x86_64` and `linux-aarch64` classifier
identities. A successful cross-build is not evidence that the second architecture
executed correctly. Each declared supported classifier needs a matching real
execution lane before future product release acceptance. Research must honestly
identify any architecture/backends not yet executed.

Backend-specific privilege or kernel requirements must be satisfied by the test
host under an authorized runner configuration. If they are absent, fail the
required acceptance lane as blocked and continue other independent work. Never
relax the requested isolation policy to obtain a green test.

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

## Performance interpretation

Follow C07's fixed workload, warmup, repetition, measurement and resource sampling
protocol. Compare equivalent isolation/backend/native engine semantics. Separate
JVM startup, JVM steady state, Native Image startup and native-backend overhead.
Retain distributions and uncertainty in concise conclusions. Do not invent a
parity guarantee or zero-allocation claim from a single short run.

Raw logs/samples/binaries remain local and are reproducible. Formal Design/Plan
retain source/tool versions, conditions, commands, concise outcomes and limits.
Neither repository uploads Actions artifacts.

## Final product acceptance

Product release readiness requires all applicable real JVM/AOT/Linux/security
lanes, clean package consumers, compatibility checks, resource bounds and an
independent review. Required blocked or unverified lanes remain open. The
release-candidate task may prepare a local reviewable inventory; publication is
a separate unauthorized action during the current research phase.
