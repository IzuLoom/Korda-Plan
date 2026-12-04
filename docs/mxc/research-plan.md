# Korda-Mxc-01 research and design program

## Required outcome

Resolve the complete Linux Java SDK design before production implementation.
The result must let an implementer follow pinned contracts and concrete packets
without choosing the ABI strategy, ownership model, async semantics, public API,
AOT integration, security semantics or distribution architecture again.

The reference engineering systems are the read-only IzuSharp repositories at
`IzuSharp/Korda-Design@ca66e1150122377a893d44b0c6456cabaa2e4233` and
`IzuSharp/Plan@ab712769a54d1870a73c07f2b8f356aa4821d545`. Reuse their modular
contracts, independent task graph, detailed task packets, Python document CI and
strict temporary-material boundary. Do not import their C# product designs,
historical graphs, raw evidence or unrelated task IDs.

## Parallel research workstreams

| ID | Workstream | Deliverable and decisive evidence | Primary owner |
| --- | --- | --- | --- |
| MXC-R01 | Source baseline and inventory | Exact tag/commit, all tracked paths, explicit deeply reviewed scope; no claim that indexing equals review | Source researcher |
| MXC-R02 | C ABI and public coverage | Every function, type, layout, constant and callback; stable/dev Schema fields and SDK helpers; exact source references | ABI researcher |
| MXC-R03 | Java API and Kotlin consumption | Complete signatures, defaults, exceptions, thread/ownership/Javadoc contracts; separate real javac/Kotlin consumers | API designer |
| MXC-R04 | FFM and native loading | Mature binding strategy, target ABI layouts, symbol/version failure, library selection and safe load lifetime; real native calls | FFM researcher |
| MXC-R05 | Ownership and concurrency | Native blocking source audit, resource state machines, close races, cancellation, termination and bounded waiting probes | Runtime researcher |
| MXC-R06 | Streams and PTY | Full duplex flow, backpressure, EOF/half-close, process exit, terminal resize and bounded shutdown | IO researcher |
| MXC-R07 | Linux backend and security | Feature applicability, prerequisites, filesystem/network policy semantics, denial behavior and explicit unsupported outcomes | Linux researcher |
| MXC-R08 | Schema and stable/dev separation | Exhaustive field disposition, typed mapping/default/null/unknown behavior and compatibility; deterministic generation | Schema researcher |
| MXC-R09 | Native Image | Supported FFM configuration, automatic metadata, downcalls/upcalls/foreign threads, resource packaging and genuine native executables | AOT researcher |
| MXC-R10 | Maven and native runtime | One product GAV/JAR, automatic embedded runtime selection, CPU/libc/system dependencies, licenses, checksums and independent consumers | Packaging researcher |
| MXC-R11 | Testing and cost model | Functional parity, fault cases, safety tests, reproducible resource/performance protocol and explicit unverified limits | Validation researcher |
| MXC-R12 | Engineering and implementation plan | Repo policies, schemas, modular document CI, independent task packets, ownership, product CI and recoverable handoff | Plan/CI owner |
| MXC-R13 | Independent integration review | Cross-contract consistency, exhaustive coverage, evidence claims, task executability and real PR/CI verification | Independent reviewer |

These are research workstreams, not production implementation nodes. Their
current results belong in Design and their status in the handoff. A blocked
backend or unavailable tool must not stop unaffected source, API, CI or planning
workstreams.

The [handoff's workstream checkpoint](../../ledger/evidence/batches/Korda-Mxc-01/handoff.md#research-workstream-checkpoint)
is the current R01-R13 status authority. The complete candidate contract/API set
is now present at the graph's actual merged Design pin, and the six-input binding
has been checked against its immutable Git objects. The remaining research work
is matching-host validation and review of new evidence, not re-selection of the
resolved ABI, API, owner, Schema, AOT or distribution architecture. Keep genuine
backend/floor/CPU blockers separate from future unauthorized production tasks.

The single-product continuation pins actual merged Design
`a9bc752ae6461ff6bde5a46846f5fab0504c1e4b`. It retains the fixed upstream engine and resolves
consumer distribution to `io.github.izuloom.korda:mxc`, one parent-free POM/main
JAR and one Java module. Both Linux native families and automatic AOT metadata
are embedded; Dev is an explicit operation choice inside the same artifact.
C03's owner/IO semantics are unchanged. RuntimeInfo.runtimeId() replaces the
unreleased classifier accessor, so historical complete consumer compilation
must retain its old-catalog identity instead of being relabeled current evidence.

Read Design's [single-artifact publication research](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/research/single-artifact-distribution.md) for the actual
existing product/release inspection and bounded JDK 21 marker-resource experiment.
The immutable 0.1.0 release is a Hello bootstrap without native resources. The
proposed complete SDK 0.2.0 removes Hello but retains the actual Java 25 baseline.
The committed product version remains 0-SNAPSHOT; release stamping comes before
native manifests/trust generation. The plan now covers migration of the existing
Hello-driven CI/public verifier to canonical eng/ci and independent consumer
JVM/AOT checks, without parallel registries or publication in this phase.

The single-JAR mechanism probe does not prove Java 25, real MXC, Native Image,
AArch64 or a fresh Maven package. Its cold-cache Maven plugin lookup failed JVM
DNS; record that condition and resume only after the prerequisite changes. The
recovered 191-case Schema corpus and unchanged engine mechanisms retain their
existing evidence. Do not rerun them merely because the packaging plan changed.

Design's [environment-gate record](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/research/environment-gates.md)
keeps E01 Bubblewrap, E02 LXC, E03 matching AArch64, E04 distribution-floor and
E05 genuine sandbox performance evidence explicit. Under the user's continuation
instruction, record these restrictions and continue unaffected work; do not
repeat an unchanged permission denial or wait for it before integrating coherent
design/plan corrections. Resume an affected lane only when its actual authorized
prerequisites change. Future required product acceptance is not waived.

## Batches and synchronization

1. Establish the fixed upstream baseline and complete engineering foundations.
   Inspect prior uncommitted local material without treating it as remote evidence.
2. Integrate the initial source/ABI/Schema inventory and first coherent contracts.
   Start task packets immediately against those contracts, retaining honest gaps.
3. Resolve FFM/JVM/AOT, ownership, async and Linux isolation questions through
   local probes. Amend the affected contracts and packets as one coherent batch.
4. Finish complete public API/Javadoc and independent Java/Kotlin consumer
   compilation. Check that each coverage row maps to a contract and task.
5. Review packaging, security, test gates, resource/performance conclusions and
   product CI. Close every critical technical design question.
6. Perform independent completeness and consistency review. Verify local and
   remote document CI, merge all task PRs into `mxc`, pin the final Design commit
   in Plan and update the sole handoff. Product tasks remain unauthorized.

Every useful coherent batch follows `task branch -> PR -> mxc` in each repository.
Design integrates first when a Plan pin changes. The Plan reviewer verifies the
full SHA is actually reachable from remote Design `mxc` before publishing the pin.
No artifact upload, history rewrite or `main` mutation belongs to any batch.

## Evidence classes

| Class | What it establishes | What it does not establish |
| --- | --- | --- |
| Source audit | Actual implementation contract at the pinned commit | Behavior on an untested machine |
| Independent consumer compilation | Public declarations are usable by that compiler | Native execution or isolation |
| FFM/native probe | The specified real call and memory path works under the recorded conditions | Every backend or all concurrent interleavings |
| Linux backend integration | The tested real engine/backend enforces the observed case | Other kernel configurations or architectures |
| Native Image executable | The built native binary executed the stated real paths | All API/AOT reachability unless exhaustively covered |
| Document CI | Current structured documents and dependencies satisfy machine rules | Product, security, release or performance correctness |

Keep failed experiments, missing prerequisites and unverified capability limits
explicit. Do not replace a blocked real-engine test with a stub and call it
accepted. A controlled ABI fixture can isolate FFM mechanics, but its scope must
remain separate from Microsoft MXC integration evidence.

## Research completion gate

Completion requires exhaustive public capability dispositions, exact Java API
contracts, all seven coherent technical contracts, credible JVM/AOT and Linux
evidence, no unresolved core architecture choice, independently reviewed packets
with actual inputs, and synchronized remote Design/Plan `mxc` commits. If the
environment prevents required validation, document the precise blocker and keep
the affected research/acceptance gate open. Do not reduce the scope to declare
success.
