# Korda.Mxc Plan

This repository contains the Linux research program and future implementation
plan for a Java 25 MXC SDK with FFM, GraalVM Native Image and Maven distribution.
Java owns the library, runtime, native binding and public API. Kotlin is a normal
consumer; future Kotlin DSL products are outside this research.

All current work integrates into **`mxc`**. No PR or push may target `main`.
Product implementation and publication are not authorized.

## Read in this order

1. [Current phase](CURRENT-PHASE.md) and [contributor guidance](AGENTS.md).
2. [Research plan](docs/mxc/research-plan.md) and the sole
   [continuation handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md).
3. [Implementation graph](docs/mxc/implementation-graph.json),
   [immutable Design inputs](docs/mxc/design-inputs.json),
   [parallel ownership](docs/mxc/parallel-work.md) and
   [task packets](docs/mxc/tasks/).
4. [Test and acceptance plan](docs/mxc/test-and-acceptance-plan.md) and
   [future product CI](docs/mxc/product-ci-plan.md).
5. [Independent integrated-plan review](docs/mxc/reviews/integrated-plan-review.md).

Architecture and normative contracts live in
[IzuLoom/Korda-Design `mxc`](https://github.com/IzuLoom/Korda-Design/tree/mxc).
The implementation graph pins one actual full Design commit. Read that commit
when implementing; the moving branch is only an entrypoint for ongoing research.
The current candidate pins merged Design
`596c6b714375291d5b00dc246b9ceea7882488b4`. Its 29 task packets preserve the exact
contract revisions and API/source/test bindings. Required host-dependent research
and future product acceptance remain open, as the handoff records explicitly.

## Documentation checks

```bash
python3 eng/ci/run.py --all --install-dependencies
python3 eng/ci/run.py --event pull_request --base origin/mxc --head HEAD --list
```

[The CI registry](eng/ci/registry.py) owns document types and check dependencies.
Ordinary prose selects zero checks. Structured task graphs validate their schema,
references, packets, authorization state and start/acceptance dependency graph.
The real-Git self-tests cover PRs, push ranges, renames, deletions and dependency
changes. The [CI guide](eng/ci/README.md) explains local and Actions execution.

These are documentation checks. Product native calls, Linux isolation, AOT,
performance, package consumption and release behavior have separate future gates.
Only maintained documents and necessary document CI belong in this repository;
all experimental material stays local.
