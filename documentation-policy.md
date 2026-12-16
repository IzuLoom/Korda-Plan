# Plan documentation policy

## Maintained locations

| Location | Responsibility |
| --- | --- |
| `CURRENT-PHASE.md` | Scope, authorization and honest readiness |
| `docs/mxc/research-plan.md` | Research workstreams, review gates and current status |
| `docs/mxc/implementation-graph.json` | Independent task graph and one Design commit pin |
| `docs/mxc/design-inputs.json` | Exact integrated Design catalog fingerprints and per-task public symbol ownership |
| `docs/mxc/tasks/MXC-*.md` | Directly executable future product implementation packets |
| `docs/mxc/parallel-work.md` | Module ownership and parallel integration rules |
| `docs/mxc/test-and-acceptance-plan.md` | Platform, JVM, AOT, packaging and security acceptance |
| `docs/mxc/product-ci-plan.md` | Product CI responsibilities and checks |
| `docs/mxc/reviews/` | Independent implementation-plan and document-infrastructure reviews; not product acceptance |
| `ledger/evidence/batches/Korda-Mxc-01/handoff.md` | The sole maintained continuation entrypoint |
| `templates/` | Reusable authored document templates |
| `schemas/`, `eng/ci/`, `.github/workflows/` | Necessary document validation infrastructure |

Use English, stable IDs, relative links inside this repository and full-commit
GitHub links for pinned Design inputs. Do not duplicate Design contracts or
upstream source. A short necessary code explanation belongs inside the relevant
document; executable experimental source does not belong in this tree.

## Claims and state

Distinguish source inspection, consumer compilation, a native-call probe, real
backend integration and release acceptance. Record what actually ran, the fixed
versions, observed outcomes and limitations. Never turn an unavailable experiment
into a pass. Proposed commands in implementation packets are future acceptance
instructions; they are not evidence that a product already exists.

Research progress and implementation status are separate. The research plan can
record investigated or blocked work. The pinned research specification keeps
its `planned_candidate` nodes and `implementation_authorized: false`, including
the original packets, schemas and Design-input fingerprints. A complete graph
does not establish complete research or authorize implementation.

The separately granted Task-01 execution authority is recorded in
`CURRENT-PHASE.md`; its actual progress, PRs, checks and remaining acceptance
belong in the sole canonical handoff. These current records supersede the
historical research-only authority for the named package without changing the
pinned technical inputs or granting execution authority to every graph node.
Do not copy the execution checkpoint into a second ledger. Documentation CI
continues to validate the research specification and does not certify product
implementation or infer authorization from a passing check.

## Task quality

Each packet must name its outcome, exact inputs, owned product paths, execution
steps, normative behavior, dependencies, tests and stopping condition. Start
dependencies determine when implementation may begin; acceptance dependencies
determine when the result can be accepted. Shared files have one integration
owner; other tasks supply a bounded change proposal to that owner.

If a missing technical decision would require the implementer to choose core
architecture, record it as an unresolved research item and block the relevant
acceptance. Do not hide it in a task named "research the implementation". Resolve
and merge the Design contract, then amend the pinned task input.

## Source and evidence retention

Formal reports retain concise conclusions, source commit links, experimental
conditions and exact reproduction commands. Temporary material stays local and
is regenerated. No Actions artifacts, copied archives, raw output, screenshots,
probe source trees or private recovery ledgers are permitted.

## H1 headless Java libraries

`docs/libraries/` contains one index, one [graph](docs/libraries/graph.json)
and one English Markdown packet per family. `engineering` and `qualification`
are the shared rules. Each artifact section is keyed by its exact artifact ID.
`usage` is shared by two artifacts and creates no extra runtime library.
The graph records the revision and SHA-256 of each scoped packet.
Use the `next` PR base. The sole active H1 handoff lives in
`Korda-Plan/ledger/libraries/handoff.md`. MXC-specific authority and
history above do not carry over. Never commit upstream source, scratch output,
validation reports or production code to this documentation batch.
