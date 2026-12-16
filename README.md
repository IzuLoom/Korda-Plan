# Korda library plans

Start with the [headless library plans](docs/libraries/README.md) and [current phase](CURRENT-PHASE.md).
Use one working PR per documentation repository targeting **`next`** only.
English documentation and documentation CI are in scope. The earlier
MXC records below remain available as a reference.

[Resume the current batch](ledger/libraries/handoff.md)

## Historical Korda.Mxc Plan

This repository contains the Linux research program, pinned implementation
specification and platform qualification plans for a Java 25 MXC SDK with FFM,
GraalVM Native Image and Maven distribution.
Java owns the library, runtime, native binding and public API. Kotlin is a normal
consumer; future Kotlin DSL products are outside this research. The sole product
coordinate is `io.github.izuloom.korda:mxc`: one parent-free POM and main JAR
contain Stable/Dev packages, automatic AOT metadata and every supported
native runtime. Selection is internal; no separate product BOM, Dev/runtime
artifact or native classifier is required.

The current work qualifies Windows x64 against the upstream C ABI and exercises
independent Maven consumers on the JVM and with GraalVM Native Image. This section describes the earlier MXC batch. The [current phase](CURRENT-PHASE.md)
defines the scope and the [canonical handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md)
records execution and integration evidence.

## Read in this order

1. [Current phase](CURRENT-PHASE.md) and [contributor guidance](AGENTS.md).
2. [Research plan](docs/mxc/research-plan.md) and the sole
   [continuation handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md).
3. [Implementation graph](docs/mxc/implementation-graph.json),
   [immutable Design inputs](docs/mxc/design-inputs.json),
   [parallel ownership](docs/mxc/parallel-work.md) and
   [task packets](docs/mxc/tasks/).
4. [Test and acceptance plan](docs/mxc/test-and-acceptance-plan.md) and
   [product CI plan](docs/mxc/product-ci-plan.md).
5. [Independent integrated-plan review](docs/mxc/reviews/integrated-plan-review.md).

Architecture and normative contracts live in
[IzuLoom/Korda-Design `mxc`](https://github.com/IzuLoom/Korda-Design/tree/next).
The original Linux implementation graph pins one integrated Design commit.
The [Design input index](docs/mxc/design-inputs.json) records the exact
contract revisions and API, source and test bindings for its 29 task packets.
The [current phase](CURRENT-PHASE.md) links to the integrated Design contracts
that govern Windows qualification.
The graph and packets retain the historical research baseline's
`implementation_authorized: false` and `planned_candidate` values. Their
dependencies, ownership and acceptance criteria remain the specification;
current scope and progress are recorded separately in the phase and handoff.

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
python3 eng/ci/run.py --event pull_request --base origin/next --head HEAD --list
```

[The CI registry](eng/ci/registry.py) owns document types and check dependencies.
Ordinary prose selects zero checks. Structured task graphs validate their schema,
references, packets, authorization state and start/acceptance dependency graph.
The real-Git self-tests cover PRs, push ranges, renames, deletions and dependency
changes. The [CI guide](eng/ci/README.md) explains local and Actions execution.

Korda runs native calls, platform isolation, AOT, performance, package
consumption and release checks through its product CI entry points.
Only maintained documents and necessary document CI belong in this repository;
all experimental material stays local.
