# Korda.Mxc Plan

This repository contains the Linux research program, pinned implementation
specification and current execution handoff for a Java 25 MXC SDK with FFM,
GraalVM Native Image and Maven distribution.
Java owns the library, runtime, native binding and public API. Kotlin is a normal
consumer; future Kotlin DSL products are outside this research. The sole product
coordinate is `io.github.izuloom.korda:mxc`: one parent-free POM and main JAR
contain Stable/Dev packages, automatic AOT metadata and every supported Linux
native runtime. Selection is internal; no separate product BOM, Dev/runtime
artifact or native classifier is required.

All current work integrates into **`mxc`**. No PR or push may target `main`.
The user authorized **Task-01: MXC-FOUNDATION and the staged MXC-CI migration**
in Korda. Maven work is limited to local builds, installation and consumption;
publication, release tags and promotion to `main` remain unauthorized. The
[current phase](CURRENT-PHASE.md) records this bounded authority, and the
[canonical handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md#task-01-execution-checkpoint)
records actual execution and integration status.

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
`302002758edd3a49a0dff7180820f0382f74d96f`. Its 29 task packets preserve the exact
contract revisions and API/source/test bindings. Required host-dependent research
and future product acceptance remain open, as the handoff records explicitly.
The graph and packets retain the historical research baseline's
`implementation_authorized: false` and `planned_candidate` values. Their
dependencies, ownership and acceptance criteria remain the specification;
current Task-01 authorization and progress are recorded separately in the
current phase and sole handoff. This preserves the user's pinned inputs without
granting blanket execution authority to all 29 tasks.

The existing immutable Central 0.1.0 release is a Hello bootstrap. The proposed
first complete SDK is 0.2.0, with documented Hello removal and the existing Java
25 baseline retained. Development POMs remain 0-SNAPSHOT; the candidate version is
stamped only in a disposable release/rehearsal checkout before native manifest
and trust generation. The actual product repository and release were inspected
read-only during research. Product source is implemented in Korda; this Plan
records its authorized scope and evidence and publishes no SDK.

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
