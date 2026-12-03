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

The baseline under inspection is Microsoft MXC `v1.1.0`, full commit
`c66201839d63cae2239db5e92f1f1d6076cf5181`. Design's pinned source manifest is the
authority for scope and version details. A newer upstream release requires an
impact review; it does not automatically invalidate this baseline.

## Readiness

The initial batch establishes the engineering system, complete work decomposition
and explicit research/validation gates. Source inspection, API declarations and
JVM/AOT experiments proceed in parallel. No claim of complete research is made
until every public capability has a supported disposition and all critical
design decisions have credible evidence.

Use [the handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md) for actual merged
SHAs, PRs, CI states, experimental results and unresolved items. Draft or blocked
contracts must not be treated as accepted implementation inputs merely because a
task packet exists. The current graph's Design integration state distinguishes an
empty bootstrap anchor from a commit containing the referenced contracts.
