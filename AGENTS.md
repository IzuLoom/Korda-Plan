# Korda-Plan contributor guidance

## Responsibility and current authority

This repository contains maintained research plans, implementation task packets,
dependencies, progress and concise handoff conclusions for Korda.Mxc.
[Korda-Design](https://github.com/IzuLoom/Korda-Design/tree/mxc) owns source research,
architecture, public APIs and technical contracts. Product implementation belongs
in a separately authorized product repository.

Read [CURRENT-PHASE.md](CURRENT-PHASE.md), the
[research plan](docs/mxc/research-plan.md) and the sole
[handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md) before working.
The current scope is Linux, Java 25, FFM, GraalVM Native Image and Maven.
QML, ORM, other operating systems, production implementation and publication are
not authorized. Every product task remains `planned_candidate` and the graph's
`implementation_authorized` remains `false`. A documentation check does not prove
product behavior, AOT support, isolation, performance or package readiness.

## Branches and integration

`mxc` is the long-lived integration branch. Create a task-named branch and isolated
worktree from its current remote tip. The only permitted integration flow is
`task branch -> pull request -> mxc`. Verify the actual base is `mxc` immediately
before PR creation and again before merging. Review the diff and pass applicable
local and remote document checks, then self-merge into `mxc` under the user's
standing authorization. Do not leave completed work in a permanent Draft PR.

Never push or commit to `main`, create a PR targeting `main`, merge anything into
`main`, force-push formal history or rewrite existing commits. Completion of all
research does not change that restriction. Read-only inspection of upstream and
legacy repositories is allowed; those repositories must not be modified.

## Document placement and quality

All maintained repository documents are English and modular. Communicate with
the user in Chinese. Follow [the documentation policy](documentation-policy.md)
and [task template](templates/implementation-task.md).

Every added or moved document must have the right CI classification in
[eng/ci/registry.py](eng/ci/registry.py). Prefer an existing directory rule.
Ordinary prose legitimately selects zero checks. Add a structured type and
validator only when there is a real programmable rule. Types are additive and
matching checks are deduplicated. Register actual dependency relationships;
schema changes and deletions must invalidate surviving consumers.

Implementation tasks must identify exact Design contract inputs, product file
ownership, ordered implementation steps, edge behavior, start dependencies,
acceptance dependencies, runnable validation commands and acceptance criteria.
Task references must stay inside the independent MXC task graph. The graph pins
one full commit already merged into Design `mxc`; a branch name, abbreviated SHA,
unmerged task commit or fabricated placeholder is not a final Design binding.

When the graph is `integrated`, maintain `docs/mxc/design-inputs.json` and run
`python3 eng/ci/design_inputs.py --design-root "$MXC_DESIGN_CHECKOUT"` against a
freshly fetched Design checkout. The check reads the pinned Git commit, requires
its reachability from `origin/mxc`, and verifies source/API/task/test mappings and
file fingerprints. Normal document CI validates local binding consistency; it
must not be represented as the cross-repository or native-behavior check.
An integrated task packet must repeat the graph's exact Design pin, assigned
contract revisions/paths and start/acceptance dependencies. Update these together
when advancing a pin; the packet consumer checks reject inconsistent instructions.

## CI and local verification

Python owns path classification, dependency impact, Git diff interpretation and
check scheduling. GitHub Actions YAML only handles `mxc` events, checkout and
launching the same Python entrypoint used locally. PRs compare the merge base of
the target and head with the actual PR head. Pushes compare the event's actual
before and after commits, including multi-commit pushes. Both rename paths and
deleted paths participate. CI changes rerun current structured checks and the
real temporary-Git self-tests. No product build belongs to this repository's CI.

```bash
python3 eng/ci/run.py --all --install-dependencies
python3 eng/ci/run.py --event pull_request --base origin/mxc --head HEAD --list
python3 eng/ci/run.py --event pull_request --base origin/mxc --head HEAD
```

Read [the CI guide](eng/ci/README.md) before extending the registry. Inspect both
the selected checks and the final file responsibilities before each commit.

## Temporary material

Keep all experiments on the local execution machine, outside both formal
repositories. Do not commit experimental code, probes, generated bindings,
upstream source copies, raw logs, command output, benchmark data, screenshots,
binaries, JARs, shared objects, archives, caches or temporary recovery files.
Do not upload Actions artifacts. Do not move temporary material to another
repository or remote storage service. Keep only concise maintained conclusions,
fixed source versions, conditions and reproducible commands in formal documents.

Do not delete another project, another executor's active work or unsaved formal
work. On a new session, verify formal results are committed and pushed before
removing this project's stale worktrees, research directories and build caches.
Reconstruct from the two remote `mxc` branches and the handoff. Do not repeat
completed experiments whose evidence remains valid. Record real limitations
without substituting compiler success, mocks or document CI for product behavior.

## Continuous handoff

The only formal handoff entrypoint is
`ledger/evidence/batches/Korda-Mxc-01/handoff.md`. Update it after every meaningful
integrated batch with actual Design/Plan versions, PRs, CI results, experiments,
coverage, blockers and independent next work. After Design integration, synchronize
the Plan pin, contracts and task packets promptly. Never claim the current file's
own future commit SHA; use the containing remote commit and an explicit previous
integrated Plan SHA when an exact prior anchor is needed.
