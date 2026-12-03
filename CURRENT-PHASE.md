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
- Maven-based consumption and native-runtime distribution.
- Linux-only research, experiments, implementation planning and acceptance.
- Java public APIs consumable by Kotlin; no QML, ORM or other product work.

The fixed upstream baseline is Microsoft MXC `v1.1.0`, full commit
`c66201839d63cae2239db5e92f1f1d6076cf5181`. Design's pinned source manifest is the
authority for scope and version details. A newer upstream release requires an
impact review; it does not automatically invalidate this baseline.

## Readiness

The graph and all 29 implementation packets pin actual merged Design `mxc`
`8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6` with state `integrated`. That revision
contains all seven candidate contracts: C01/C03/C07 revision 1 and
C02/C04/C05/C06 revision 2. The public catalog contains 86 Java types and 763 symbols;
all 2,212 source API/Schema/ABI rows have exact dispositions and task/test links.
The six-input binding and seven exact contract revision/path entries have been
generated and checked against immutable Git objects at that merged SHA,
including reachability from fetched Design `mxc`. All 106 packet contract
references and both dependency declarations agree with those maintained inputs.

The engineering system, precise API, source research, JVM/AOT mechanism evidence,
consumer compilation, distribution design and concrete implementation packets
are maintained together. Local Plan document CI passed 68 real temporary-Git
self-tests and all four checks; it remains separate from product testing.
Independent review closed the PTY finalization and empty-JPMS bootstrap findings.
The continuation also fixed explicit CI acceptance prerequisites and automated
packet-pin/contract/dependency consistency. Design PR #5 and its merge-push CI
passed. The synchronized Plan PR #2 is merged into `mxc` as
`e50d00344e03acd3f3d5acdd16e166adb103db0e`; its reviewed head's PR document CI
`47145772971` and merge-push CI `47145994893` both passed. The handoff records
those actual integration events; this phase update changes no task or contract.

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
