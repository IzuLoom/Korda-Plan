# Repository mechanisms

## Responsibility

This repository owns plans, tasks, dependencies, acceptance criteria and the
canonical handoff; technical specifications stay in the design repository.
Read the overview, document policy and phase record for current scope and
authority. Planning status does not grant implementation or release authority.

## Integration

Start from the current remote integration tip in an isolated task branch/worktree.
Submit SignalR-Java-01 as one PR per repository against `SignalR`. Verify its base
before opening it. Integrate after review and applicable checks under existing
authorization. Preserve published history and review the staged diff.

## Documentation CI

A registry maps paths to document types, checks and consumer dependencies.
Select each affected check once. Schedule independent builds and tests in
parallel, including within a Maven package and across operating systems. A
consumer waits for the exact artifacts it uses. Concurrent jobs need separate
writable outputs and the OS, architecture and backend their checks exercise.
Unreferenced prose may need no checks. Structured documents validate schemas,
references and revisions; changed or deleted inputs recheck surviving consumers.

Pull requests compare merge-base to head; pushes compare before to after across
all commits. Deletions and both rename paths participate. The workflow handles
checkout and event entry, then invokes the same runner used locally.
New types extend the registry, validators and tests instead of the dispatcher or
workflow. CI infrastructure changes run all registered checks and real temporary-Git
self-tests; ordinary changes run only their applicable checks.

An unconditional final verification job accepts only a successful document job,
including a valid selection of zero checks. Failed, cancelled, skipped or missing
results cannot pass. Pull requests and branch pushes use distinct check names;
an active, non-bypassable repository rule requires the pull-request check before
merge. Verify the rule and the latest commit's result before integration.

## Task and version binding

Tasks define exact inputs, owned files, steps, checks and acceptance criteria.
Start dependencies permit work; acceptance dependencies require integrated results.
Shared files have one owner. Task text and the graph agree on dependencies,
contract revisions and the full, already integrated design commit.

Local CI validates the recorded binding. A separate cross-repository check reads
immutable Git objects, verifies integration ancestry, fingerprints and source/
interface/test mappings, ignoring dirty working files. Advancing the pin updates
the binding, task inputs and handoff together.

## Evidence and recovery

Keep source review, compilation, mechanism probes and real execution distinct.
Record missing prerequisites and continue independent work; retry blocked work
when its prerequisites change. A single canonical handoff records actual versions,
checks, blockers, reproduction and next work so continuation uses remote records.

Commit only formal deliverables and documentation CI. Experiments, generated
output, upstream copies, raw logs, binaries and caches stay local outside formal
repositories; no workflow artifact uploads or remote transfer. Retain concise
conclusions and reproduction steps. Clean stale project work only after formal
results are committed and pushed; protect active work and unsaved changes.
