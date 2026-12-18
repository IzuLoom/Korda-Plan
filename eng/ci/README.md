# Plan document CI

`registry.py` defines additive path -> document type -> check rules. `run.py`
interprets actual Git changes, follows affected types, deduplicates checks and
executes their commands. `checks.py` validates the current independent MXC graph.
GitHub Actions YAML contains no document classification or dependency logic.

## Registered document types

| Paths | Types | Selected checks |
| --- | --- | --- |
| Root guides, `docs/*.md`, `ledger/*.md`, `templates/*.md`, CI guide | Prose | None |
| `docs/mxc/implementation-graph.json` | Task nodes and task dependencies | Graph Schema and task links |
| `docs/mxc/tasks/*.md` | Task packets and prose | Task links, exact integrated Design pins/contract links and declared dependencies |
| `schemas/independent-graph-v1.schema.json` | Graph Schema | Revalidate current graph and references |
| `docs/mxc/design-inputs.json` | Integrated Design inputs | Full pin, source counts, file identities, contract revision/path inputs, task/test ownership references and packet consumers |
| `schemas/design-inputs-v1.schema.json` | Design input Schema | Revalidate the maintained input index |
| `docs/signalr/implementation-graph.json`, `schemas/signalr-plan-v1.schema.json` | SignalR graph and schema | `signalr-plan` checks the graph, packets, contracts, acceptance cases, links and handoff |
| `docs/signalr/README.md`, `docs/signalr/{tasks,acceptance,reviews}/*.md` | SignalR overview, task packets, acceptance cases and reviews | `signalr-plan` |
| `ledger/evidence/batches/SignalR-Java-01/handoff.md` | SignalR handoff | `signalr-plan` |
| `eng/ci/*.py`, requirements, merge ruleset, workflow | CI tooling | Self-tests and current structured checks |

Patterns use Python `fnmatch`; `*` can match directory separators. Multiple rules
may match a path. An added or moved unregistered destination fails. A removed
obsolete unregistered path need not become a permanent document type just to be
deleted. CI edits revalidate current structured users, so removing a path rule
cannot hide a broken surviving reference.

## Git event interpretation

- PR: checkout the event's actual head, read the event's base branch, find its
  merge base with the target SHA and compare that base with the head. Target-only
  changes do not select checks. Bounded shallow-history fetches recover missing
  endpoints and merge bases without checking out historical acceptance commits.
- Push: require a branch ref and the checkout equal to `event.after`; compare
  `event.before` to `event.after`. This includes every commit in a multi-commit
  push and a merge commit's complete effect. A first push compares the empty tree.
- Rename: `git diff --no-renames --name-only -z` routes both deleted and added
  paths. NUL-delimited names handle Unicode, whitespace and unusual path names.
- Delete: the old document type still selects reference validation against the
  surviving current tree. A missing required graph, schema or packet is an error.

The workflow handles PRs targeting any branch and pushes to any branch.
The runner rejects tag pushes and branch deletions. No schedule, publication, product build,
upstream checkout or Actions artifact upload is part of this workflow.

## Required verification and merge enforcement

The unconditional `documents` job prepares the selected Python dependencies
once. Its validators read the same checkout and use independent temporary
directories, so the runner executes them concurrently. A failure in any validator
fails the job. Prose-only changes complete selection with zero content checks.

The dependent final job has `if: always()` and passes GitHub's `needs` result to
`verification.py`. The verifier accepts only `documents.result == "success"`;
missing, malformed, failed, cancelled, skipped or neutral results fail. Pull
requests publish the exact check name `CI / Verification`; branch pushes
publish `Branch verification`, so a push result cannot satisfy the PR gate.
The workflow also handles PR base edits and has no path filter. A cancelled
document job cannot produce a successful final check; the latest PR commit must
have a passing gate before merge.

This adapts [Korda's final verification job](https://github.com/IzuLoom/Korda/blob/e2887051fd9aa4bf1f2c2ae31f67d41ce84a9150/.github/workflows/ci.yml)
and [verifier](https://github.com/IzuLoom/Korda/blob/e2887051fd9aa4bf1f2c2ae31f67d41ce84a9150/scripts/ci/verification.py)
at that fixed source commit to one unconditional document runner. Its matrix
inventory and separate security verdict logic are not needed here. Python still
owns classification, dependencies, diff interpretation, execution and final-result
validation. GitHub documents the dependency-failure behavior and use of `always()`
in [`jobs.<job_id>.needs`](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds).
The [`needs` context](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#needs-context)
provides each direct dependency's result.
The settings below follow [Korda's all-branches rule](https://github.com/IzuLoom/Korda/rules/28680676).

The workflow produces a check; GitHub repository rules make it mandatory.
Configure an active branch ruleset with these settings before treating the gate
as merge enforcement:

| Setting | Required value |
| --- | --- |
| Target | All branches (`~ALL`), no exclusions |
| Enforcement | Active |
| Bypass list | Empty |
| Pull request | Required; no additional review-count requirement |
| Required status context | `CI / Verification` |
| Expected source | GitHub Actions, integration ID `15368` |
| Require up-to-date branch | Disabled, matching the reference rule |
| Exempt branch creation | Disabled |

Read back the effective rule,
confirm the exact check name and provider on the PR's latest head, and wait for
success before merging. A pending, missing or failing required check must block
the merge. Record actual rule, PR and run results in the canonical handoff;
this setup specification alone is not proof that remote settings are active.
See GitHub's [required-status-check behavior](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)
and [repository rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).

Merge queues are not enabled by this change. Supporting them later requires a
tested `merge_group` event parser and workflow trigger together.

### Apply and read back the rule

`merge-ruleset.json` is the reviewable GitHub REST request for this rule. Its
critical scope, provider, PR requirement and lack of bypasses are checked by the
CI self-tests. Changing it selects all documentation checks. Committing the file
does not configure GitHub; an administrator must apply it and read back the
effective rules before merging under this mechanism.

From this repository, first inspect existing rulesets:

```bash
CI_REPOSITORY=IzuLoom/Korda-Plan
gh api --paginate "repos/$CI_REPOSITORY/rulesets" --jq '.[] | {id, name, target, enforcement}'
```

Only if `Document CI merge gate` is absent, create it once:

```bash
gh api --method POST "repos/$CI_REPOSITORY/rulesets" --input eng/ci/merge-ruleset.json
```

Save the returned ID in the formal handoff. If the rule already exists, inspect
that ID and its exact branch scope before changing it; do not create duplicates
or overwrite a different rule. An intended update to this same rule uses `PUT`
at `repos/$CI_REPOSITORY/rulesets/RULESET_ID` with the same input file.

Read back the ruleset and its effective rules on individual branches:

```bash
gh api "repos/$CI_REPOSITORY/rulesets/RULESET_ID"
gh api "repos/$CI_REPOSITORY/rules/branches/mxc"
gh api "repos/$CI_REPOSITORY/rules/branches/SignalR"
gh api "repos/$CI_REPOSITORY/rules/branches/main"
```

Replace `RULESET_ID` with the actual returned ID. Confirm the active rule matches
the table above, then verify the latest PR head is blocked until its required
check succeeds. If administration access is unavailable, record the blocker;
passing workflow checks alone do not establish merge enforcement.

## Local commands

Use Python 3.10+ and Git on macOS or Linux. The only nonstandard check dependency is
`jsonschema==4.23.0` for Draft 2020-12 validation.

```bash
python3 -m pip install -r eng/ci/requirements.txt
python3 eng/ci/run.py --all
python3 eng/ci/run.py --event pull_request --base origin/SignalR --head HEAD --list
python3 eng/ci/run.py --event pull_request --base origin/SignalR --head HEAD
python3 eng/ci/run.py --event push --base BEFORE_SHA --head HEAD
NEEDS='{"documents":{"result":"success"}}' python3 eng/ci/verification.py
```

Alternatively, use `--install-dependencies` to install only dependencies of the
selected checks into an automatically deleted temporary directory. A prose-only
change installs nothing. `--list --json` emits the check plan without execution.
Actions invokes this identical runner using its standard event environment.

## SignalR plan verification

Run `python3 eng/ci/signalr.py` from the Plan root for the same offline check
as `signalr-plan`. Start and acceptance edges together must form a DAG. Each
packet declares its graph dependencies, write scopes, validation cases, Design
commit and revision links. The check rejects overlapping write scopes, missing
or orphan packets, unresolved local files, unknown case IDs and handoff drift.
Every case link must point to the document defining that ID. The SR-ACCEPT
packet must include every case except SR-S03 and reach every mandatory task
through acceptance edges. A start dependency alone cannot prove sign-off.
Only SR-NATIVE owns SR-S03 and no required task may wait for SR-NATIVE.

Use an existing Design checkout containing the pinned commit to compare the
contract inventory, revisions, paths and SHA-256 hashes with the Git objects.
The first command accepts a candidate. After integration, refresh the local
remote-tracking branch and require the pin to be an ancestor of it.

```bash
python3 eng/ci/signalr.py --design ../Korda-Design
git -C ../Korda-Design fetch origin SignalR
python3 eng/ci/signalr.py --design ../Korda-Design --require-integrated
```

With `--design`, an `integrated` graph always requires ancestry. The verifier
reads the pinned Git blobs even when the Design working tree has local edits.
Self-tests exercise both ancestry outcomes in a temporary Git repository.

`--all` validates registered tracked paths and all checks against the current
working tree. Stage intended new files before this final local gate so they are
included in path registration validation. Actual PR/push runs validate committed
changes. The runner refuses execution with a head different from checkout.

## Self-tests and extension

```bash
python3 -m unittest discover -s eng/ci/tests -v
```

Tests build real temporary Git repositories and commits. They cover zero-check
prose, multiple types, deduplication, divergent PRs, merge and multi-commit pushes,
first pushes, shallow clones, deletion/rename effects, removed dependency rules,
wrong event targets, missing schemas, unsafe packet paths, duplicate IDs, invalid
Design pins, unauthorized statuses and cycles across both dependency gates.
Integrated packet fixtures also reject stale or moving Design pins, incorrect
contract revisions or paths, missing contracts, dependency drift and
product-authority claims.
Final-gate tests exercise subprocess exit codes for successful, unsuccessful,
missing and malformed dependency results. These are documentation-CI mechanism
tests, not product runtime acceptance.
Fixtures contain synthetic pins solely to isolate validation; they do not claim
those commits exist in Design. Temporary repositories are automatically deleted.

To add a document type, extend `TYPES`, `REGISTRATIONS` and `CHECKS`, register its
real affected types, implement its checker and add positive/negative real-Git
tests. Do not edit the dispatcher or workflow for a new type. Preserve one check
execution per selected name. Document validation remains separate from the
future [product CI](../../docs/mxc/product-ci-plan.md).

## Exact Design coverage verification

`design-inputs.json` is a maintained Plan index, not a copy of Design research or
experimental output. It records the same full Design SHA as the task graph,
six catalog/contract paths and SHA-256 fingerprints, source-entry counts, and
the precise public symbols/test families assigned to each of the 29 tasks.
Its `contract_inputs` list retains each pinned contract's ID, revision and
specification path so packet instructions can be checked without another checkout.
Once the graph enters `integrated`, deleting this index is an error. Foundation
states explicitly make no complete Design binding claim.

Normal document CI validates the index Schema, current graph pin/task set,
source-to-coverage counts and registered product test family names. It performs
no cross-repository checkout or network retrieval. This local consistency check
does not prove that the remote commit exists or that its referenced content
matches; the integrator performs the stronger check before publishing a new pin.

For an integrated graph, `mxc-task-links` additionally requires each packet's
`Read Design commit` line and every Design URL to use the graph's full SHA.
The Inputs section must link the public API and exactly its graph-assigned
contracts, with the revisions/paths from `contract_inputs`. The explicit Start
and Acceptance dependency declarations must agree with the graph; packet status
must preserve the research authorization. A binding revision or Schema change
also selects this consumer check. Ordinary packet edits keep the lightweight
links-only route: no network request or Schema dependency installation is needed.

All future common-runner task gates require MXC-CI as an explicit acceptance
dependency. FOUNDATION accepts its direct bootstrap driver before CI starts;
CI creates and checks its own runner. Neither receives a circular CI dependency.

In a checkout of the already-merged Design `mxc`, fetch that branch and run:

```bash
git -C "$MXC_DESIGN_CHECKOUT" fetch origin mxc
python3 eng/ci/design_inputs.py --design-root "$MXC_DESIGN_CHECKOUT" --write
python3 eng/ci/design_inputs.py --design-root "$MXC_DESIGN_CHECKOUT"
```

Set `MXC_DESIGN_CHECKOUT` to the local Design checkout path. `--write` updates only
the formal Plan input index after the complete cross-reference check succeeds.
The read-only second command verifies the maintained result. The checker reads
`git show PIN:path`, never uncommitted Design working files, and requires the pin
to be an ancestor of local `origin/mxc`. Fetching beforehand makes that local
tracking ref an observed remote integration state.

The stronger check requires every source API, Schema and ABI entry exactly once;
resolves all Java symbol IDs; checks each source disposition and rationale; checks
every implementation task and test-family name; and requires an explicit source
origin or SDK-owned rationale for every Java symbol. No capability may be labeled
`implemented`, and no implementation authorization is introduced. SDK-owned
builders/constructors/operations need explicit ownership without a fabricated
upstream source symbol.

The self-tests use real independent Design Git repositories and prove that an
unmerged task commit, changed working files, missing/duplicate source entries,
invented symbols, unknown tasks/gates, inconsistent upstream pins, unauthorized
claims and a deleted integrated binding cannot silently pass. Their source IDs
are marked synthetic fixtures and make no native product claim.
