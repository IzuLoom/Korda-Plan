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
| `eng/ci/*.py`, requirements, workflow | CI tooling | Self-tests and current structured checks |

Patterns use Python `fnmatch`; `*` can match directory separators. Multiple rules
may match a path. An added or moved unregistered destination fails. A removed
obsolete unregistered path need not become a permanent document type just to be
deleted. CI edits revalidate current structured users, so removing a path rule
cannot hide a broken surviving reference.

## Git event interpretation

- PR: checkout the event's actual head, verify the target ref is `mxc`, find its
  merge base with the target SHA and compare that base with the head. Target-only
  changes do not select checks. Bounded shallow-history fetches recover missing
  endpoints and merge bases without checking out historical acceptance commits.
- Push: require `refs/heads/mxc` and the checkout equal to `event.after`; compare
  `event.before` to `event.after`. This includes every commit in a multi-commit
  push and a merge commit's complete effect. A first push compares the empty tree.
- Rename: `git diff --no-renames --name-only -z` routes both deleted and added
  paths. NUL-delimited names handle Unicode, whitespace and unusual path names.
- Delete: the old document type still selects reference validation against the
  surviving current tree. A missing required graph, schema or packet is an error.

The workflow handles `pull_request` with base `mxc` and `push` to `mxc`. Python
also rejects a mismatching event target. No schedule, publication, product build,
upstream checkout or Actions artifact upload is part of this workflow.

## Local commands

Use Linux with Python 3.10+ and Git. The only nonstandard check dependency is
`jsonschema==4.23.0` for Draft 2020-12 validation.

```bash
python3 -m pip install -r eng/ci/requirements.txt
python3 eng/ci/run.py --all
python3 eng/ci/run.py --event pull_request --base origin/mxc --head HEAD --list
python3 eng/ci/run.py --event pull_request --base origin/mxc --head HEAD
python3 eng/ci/run.py --event push --base BEFORE_SHA --head HEAD
```

Alternatively, use `--install-dependencies` to install only dependencies of the
selected checks into an automatically deleted temporary directory. A prose-only
change installs nothing. `--list --json` emits the check plan without execution.
Actions invokes this identical runner using its standard event environment.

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
