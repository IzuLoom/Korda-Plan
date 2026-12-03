# Korda-Mxc-01 canonical handoff

## Scope and authority

Linux-only complete research/design/implementation planning for Korda.Mxc:
Java 25, direct MXC Rust/C ABI reuse through FFM, ordinary JVM and GraalVM Native
Image, Maven distribution. QML, ORM and other products/OSes are outside scope.
Production implementation and Maven publication are not authorized.

All product tasks remain `planned_candidate`; `implementation_authorized` is
`false`. Every Design/Plan task PR targets `mxc` and may be self-merged after
checks/review. `main` must never be modified. No temporary experiments, raw logs,
generated bindings, binaries or Actions artifacts belong in either repository
or any remote storage service.

## Fixed source and reference versions

| Input | Full commit and interpretation |
| --- | --- |
| Microsoft MXC | `c66201839d63cae2239db5e92f1f1d6076cf5181`, release tag `v1.1.0` |
| Stable wire Schema | `1.0.0`; distinct from the upstream SDK release version |
| Dev wire Schema | `1.1.0-alpha`; separate opt-in API surface |
| Legacy Design engineering reference | `ca66e1150122377a893d44b0c6456cabaa2e4233` in IzuSharp/Korda-Design, read only |
| Legacy Plan engineering reference | `ab712769a54d1870a73c07f2b8f356aa4821d545` in IzuSharp/Plan, read only |

## Integration checkpoint

The current Plan batch is prepared on `task/mxc-foundation-01`. The graph pins
Design `mxc` commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed` with state
`foundation_only`. This is the actual merge of
[Design PR #1](https://github.com/IzuLoom/Korda-Design/pull/1), verified to target
`mxc`; its PR document CI run `47118129842` passed and the independent foundation
review passed. This commit contains engineering foundations, not C01-C07 or the
complete catalogs. The task contract links remain intended inputs until the
corresponding Design research batch is actually merged and the pin is advanced.

The previous integrated Plan anchor is
`ec5fea2e36e332dfebd4070c45f086ff620780b1`. The containing future Plan merge commit
will identify this handoff revision; do not invent its own not-yet-created SHA.
The integrator records actual Plan PR/merge/remote CI and Design push-CI outcomes
only after observing them. No Plan remote CI success is claimed in this draft.

## Current contracts and implementation tasks

Seven contract identities are allocated in Design:

| ID | Normative responsibility |
| --- | --- |
| MXC-C01 | Architecture and complete public API |
| MXC-C02 | ABI, FFM binding and native loading |
| MXC-C03 | Ownership, async, cancellation, IO and PTY |
| MXC-C04 | Schema, exact security semantics and Linux capabilities |
| MXC-C05 | Native Image support and automatic configuration |
| MXC-C06 | Maven modules/runtime distribution/licenses/release process |
| MXC-C07 | Testing, resource/performance protocol and future product CI |

The independent graph contains **29** concrete implementation packets. It records
separate start/acceptance dependencies and explicit write ownership. The four
published modules are `korda-mxc`, `korda-mxc-dev`, `korda-mxc-runtime` and
`korda-mxc-bom` under group `io.github.izuloom`. Runtime classifier identities are
`linux-x86_64` and `linux-aarch64`; execution evidence remains architecture-specific.

## Completed in the current local batch

- Read-only audit of the legacy AGENTS, task packets, graph and modular Python CI.
- English Plan policies, templates, Schema, task graph and 29 detailed packets.
- Python document routing, actual PR/push bounds, path/dependency checks and
  mxc-only event guards, with a thin Actions entrypoint and no artifact uploads.
- 37 real temporary-Git CI self-tests passed locally; graph Schema and reference
  checks passed for 29 unique nodes with an acyclic combined dependency graph.
- Future Maven product check/ownership/test maps are separate from document CI.

These are local documentation/infrastructure outcomes, not native product tests.
The integrator must replace this subsection with the actual committed/remote
checkpoint when the batch is merged.

## Research and experiment state

Upstream source inventory, complete ABI/API/Schema manifests, precise Java API,
ownership/security contracts and real JVM/AOT probes are progressing in parallel
in Design. Java 25, Native Image, Maven and the pinned native engine build tools
have become available during this session. Do not continue an obsolete assumption
that these tools are unavailable. Use Design's maintained experiment conclusions
for actual versions, outcomes and remaining blockers.

No complete consumer-compile, full MXC AOT, every-backend Linux or final source
coverage result is asserted by this Plan foundation. Those gates remain open
until the corresponding Design conclusions and review are integrated.

The source researcher reports that the unmodified engine built, all 48 expected
C exports and five native layouts were checked, 73 unit tests passed with one
ignored test, and 12 FFI integration tests passed. The attempted real isolated
echo failed because this host denies `NETLINK_ROUTE`. These claims must be bound
to the integrated Design experiment report before final delivery; they are not a
claim that process/IO/PTy/security positive paths passed here. Do not weaken the
policy to turn that host restriction into an apparent pass.

Source-backed stable Linux backends are Bubblewrap and explicit LXC. LXC rejects
inherited stdio; both local backends preserve unsupported generic phase lifecycle.
Hyperlight's Linux CLI does not supply the absent SDK/C ABI route. Remote W365
Agents and Windows/macOS backends are not local Linux isolation. See the
test plan and Design Linux capability matrix for precise dispositions.

## Coverage and remaining acceptance

The graph covers all required work families: complete ABI and Schema generation,
loading, Java/Kotlin API, resources, lifecycle, processes, async/IO/PTY, policies,
callbacks/errors, JVM/AOT, native builds, Maven packaging, real Linux/security,
compatibility, resource costs, consumer docs, CI and independent review.

This is task coverage, not a counted full source/API audit. The actual native,
SDK and Schema entry counts and dispositions must be imported as concise totals
from Design's versioned manifests after audit. No unknown capability should be
silently treated as supported or outside Linux scope.

Remaining work before research completion:

1. Integrate complete source/ABI/API/Schema audit and all seven concrete contracts.
2. Complete independent Java/Kotlin consumer compilation of every public surface.
3. Resolve and execute critical FFM/AOT, native wait/cancellation/close and IO/PTy
   mechanisms against the real engine under recorded Linux conditions.
4. Complete real backend/security evidence and explicitly record host restrictions.
5. Finish Maven/automatic AOT/package design evidence and performance/resource
   conclusions without substituting mocks or document checks.
6. Independently review contract consistency, coverage and packet executability;
   synchronize Plan to the actual merged Design SHA and verify both remote CIs.

## Reproduction commands

From a clean Plan checkout on the task branch or `mxc`:

```bash
python3 eng/ci/run.py --all --install-dependencies
python3 eng/ci/run.py --event pull_request --base origin/mxc --head HEAD --list
python3 -m unittest discover -s eng/ci/tests -v
```

Experimental native/JVM/AOT reproduction commands belong in the pinned Design
research conclusions. Recreate their source and local temporary directories from
the fixed upstream commit; do not rely on this conversation, prior scratch files
or raw logs having survived.

## Next independent work

- Source researcher: finish exhaustive disposition/link checks, including helpers
  absent from the C ABI and backend-specific Linux limitations.
- API/runtime designer: finish C01/C03/C04 exact declarations and state machines,
  then bind every task to those reviewed contract sections.
- FFM/AOT researcher: finish real JVM/Native Image mechanics and package-consumer
  evidence, preserving failed/limited cases and automatic configuration details.
- Plan/CI owner: replace the bootstrap pin with the observed merged Design SHA,
  refine packets against the completed contracts and retain all unauthorized states.
- Independent reviewer: verify the final staged file responsibilities, contract
  coherence, real CI outcomes and actual PR bases before integration.

If interrupted, restore only from the remote `mxc` branches, task PRs, this handoff
and fixed source versions. First verify formal work was pushed; then delete only
obsolete project-owned local worktrees/research/build caches. Do not delete active
work or another project and do not rerun still-valid completed experiments.
