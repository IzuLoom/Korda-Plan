# Current phase: Korda-Mxc-01 Linux research

## Authority

The user authorized complete source research, technical design, bounded local
prototypes, documentation CI, detailed future implementation planning and normal
task PR integration into `mxc`. The user did not authorize production SDK
implementation, Maven publication or any modification of `main`.

The independent product graph uses `implementation_authorized: false` and every
node remains `planned_candidate`. Research completion must never change these
values or be reported as completed product implementation.

## Direction

- Java 25 LTS with the finalized Foreign Function and Memory API.
- Direct reuse of Microsoft's MXC Rust engine and C ABI.
- Ordinary JVM and GraalVM Native Image as first-class targets.
- One Maven product coordinate `io.github.izuloom.korda:mxc`, with automatic embedded native-runtime selection.
- Linux-only research, experiments, implementation planning and acceptance.
- Java public APIs consumable by Kotlin; no QML, ORM or other product work.

The fixed upstream baseline is Microsoft MXC `v1.1.0`, full commit
`c66201839d63cae2239db5e92f1f1d6076cf5181`. Design's pinned source manifest is the
authority for scope and version details. A newer upstream release requires an
impact review; it does not automatically invalidate this baseline.

## Readiness

The documentation-CI gate amendment is in Design PR #9 and Plan PR #9, both
targeting `mxc`. Their initial final verification checks passed, but actual
GitHub required-check rules still need administrator application and readback.
The PRs remain unmerged at this checkpoint; the canonical handoff records the
exact candidate heads, runs and next integration steps. The technical Design
pin below remains the last actually integrated revision.

The graph and all 29 implementation packets pin actual merged Design `mxc`
`be8171fd0d93b615cf684a3532bef6d15ba5afb8` with state `integrated`. That revision
contains all seven candidate contracts: C01/C07 revision 2, C03 revision 1,
C02/C04/C06 revision 3, and C05 revision 4. The public catalog contains 86 Java types and 763 symbols;
all 2,212 source API/Schema/ABI rows have exact dispositions and task/test links.
The six-input binding and seven exact contract revision/path entries have been
generated and checked against immutable Git objects at that merged SHA,
including reachability from fetched Design `mxc`. All 106 packet contract
references and both dependency declarations agree with those maintained inputs.

The new distribution decision keeps the existing `modules/mxc` parent-free POM
and one JPMS module, with Stable and Dev packages plus both Linux resource
families in the same main JAR. The root aggregator stays unpublished. RuntimeInfo
uses runtimeId(); AOT includes all bundled resources and extracts only the selected
family at execution. Both CPU lanes must accept the same main-JAR digest and
report its resource/AOT size cost.

The published 0.1.0 Hello bootstrap is immutable; the proposed first complete
SDK is 0.2.0 and removes Hello and the library Main-Class while retaining Java 25.
Development versions remain 0-SNAPSHOT. Candidate stamping precedes both native
manifests and compiled trust generation. The actual products/workflow/release
scripts were inspected read-only; the packets specify their canonical eng/ci
migration, independent-consumer smoke replacement and exact legacy replay boundary.
No product source or release was modified.

Historical full Java 25/Kotlin declaration compilation and four-artifact Maven/AOT
probes retain their original scope. They do not establish the new runtimeId
catalog or single-JAR acceptance. E-SINGLE-01 remains the bounded JDK 21
classpath/JPMS, RuntimeInfo and marker-resource probe whose fresh-cache Maven
plugin lookup failed JVM DNS.

The later [E-SINGLE-02 Java 25 retry](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/research/single-artifact-jvm-aot.md)
used standard Maven proxy settings and the environment's existing Java CA store,
with certificate validation enabled. Separate empty Maven caches successfully
packaged a real-MXC producer and independent consumer of the sole product GAV
`io.github.izuloom.korda:mxc:0.2.0-probe`. Both JVM classpath and JPMS executions
passed with the same single JAR: 48 native handles, 15 descriptor shapes,
v1.1.0 JSON/telemetry paths, 64 error cleanups and a static upcall stub with zero
Linux presenter calls. Only the x86_64 SO was extracted; the AArch64 resource
was a retained marker. The initial JPMS Native Image compiled but failed at
execution because unqualified resource metadata omitted the named module's
manifest. The corrected single JAR pairs each resource path with unqualified
and module-qualified entries. It passed fresh-cache producer/consumer packaging,
both JVM modes, and actual Maven-plugin classpath plus CLI JPMS Native Image
builds and executable runs. The JAR supplies FFM, resource and initialization
metadata; no consumer tracing configuration or hosted Feature was added.
These bounded results do not establish the full 763-symbol Java/Kotlin catalog,
AArch64 execution, complete loader hardening or successful Linux isolation.

The current merged-pin deep comparison and all four local document checks
passed, including 68 real temporary-Git tests. Design PR #8 merged at the full
pin above; actual PR/push checks 47304531098/47304646670 both passed. The previous
Design PR #7 remains a historical checkpoint. Plan's containing task PR establishes
its own remote integration state. The handoff preserves those actual results
separately from earlier compilation, product-release and documentation evidence.

The research-completion gate remains open. The current host refuses NETLINK_ROUTE
during unchanged default Bubblewrap setup, so genuine successful isolation,
paired security tests and isolated IO/PTY acceptance were not established here.
Positive LXC, Ubuntu 24.04/glibc 2.39 release-floor and matching AArch64 execution,
real sandbox performance, and complete future product acceptance are also open.
The reviewed local VM alternative was blocked before boot by unavailable setup
prerequisites; it does not replace these results. No limitation is converted into
an accepted product capability or permission to weaken the requested isolation.

The five environment restrictions are recorded as E01-E05 in the pinned Design
`docs/mxc/research/environment-gates.md`. Under the user's continuation instruction,
they do not prevent coherent candidate design/plan integration and are not retried
until their actual authorized prerequisites change. Future product acceptance
still requires the applicable execution evidence.

Use [the handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md) for actual merged
SHAs, PRs, CI states, experimental results and concrete next research lanes.
`integrated` means the candidate inputs actually exist at the pinned Design
commit; it does not mean research acceptance, product implementation or Maven
publication is complete. Product tasks remain `planned_candidate` and all
implementation/publication authority remains unchanged.
