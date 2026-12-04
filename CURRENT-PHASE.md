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

The graph and all 29 implementation packets pin actual merged Design `mxc`
`a9bc752ae6461ff6bde5a46846f5fab0504c1e4b` with state `integrated`. That revision
contains all seven candidate contracts: C01/C07 revision 2, C03 revision 1 and
C02/C04/C05/C06 revision 3. The public catalog contains 86 Java types and 763 symbols;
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
catalog or single-JAR Maven/AOT acceptance. A bounded JDK 21 single-JAR probe
established classpath/JPMS, new RuntimeInfo and marker-resource selection only.
Its fresh-cache Maven plugin lookup failed JVM DNS and remains unverified; it
was recorded without repeated retries. The new merged-pin deep comparison and
all four local document checks passed, including 68 real temporary-Git tests.
Independent plan review closed all findings. Design PR #7 and actual PR/push
checks 47298895550/47299038457 passed; Plan's containing task PR establishes its
own integration state. The handoff preserves those actual results separately
from older compilation, product-release and documentation evidence.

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
