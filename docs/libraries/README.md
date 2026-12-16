# Headless library execution order

H1 · Candidate implementation packets · No implementation, publication or merge authorization

Read the [handoff](../../ledger/libraries/handoff.md) first. A Design checkpoint on its PR is a review input. Acceptance uses the same bytes reachable from Design `next`. On squash or rebase, recompute the pin and verify every changed input before acceptance. Never infer integration from an open PR or borrow the historical MXC branch instructions.

## Dispatch

1. Split research by capability. Workspace identity, device envelopes, MCP negotiation, release evidence, ingestion and the Google adapter probe can proceed together. Stabilize each producer contract before finalizing its consumers. Record exact dependencies, owned paths and test oracles with each packet.
2. In a future authorized product run, assign shared Gradle conventions, scope registration and workflow integration to one owner. Other workers can immediately write independent fixtures and consumer expectations against the pinned specification. Use one worktree and one writable cache/output root per worker. No worker changes another module.
3. Parallelize independent artifacts and independent verification lanes within each artifact. A dependent implementation waits only for the exact upstream artifacts on its compile path to be public on Central. End-to-end acceptance additionally waits for the named adapters and host evidence. Never unlock a dependent build with a checkout, a locally staged sibling, a handwritten substitute JAR or a version range.
4. Freeze a single candidate per coordinate. Compare its independent Maven and Gradle consumers, matching-host JVM and Native Image results, fault evidence, ABI and packaging checks against the very same bytes. Only the publisher can promote a verified immutable candidate. Publication needs separate authority.
5. After each completed design or plan unit push the revision to its existing PR targeting `next`. Record the immutable design input, result, remaining blockers and next independent work in the canonical handoff. Do not store logs, probe code, binaries or credentials in either documentation repository.

The maintainer reports existing MXC tests complete on Linux x64, macOS arm64 and Windows x64. Use the single published `io.github.izuloom.korda:mxc:0.2.0`. Only new consumer behavior, host admission and integration are in scope.

## Packets

- [Implement deterministic workspace leases](workspace.md)
- [Build skills and harness-api independently](harness.md)
- [Build the three release verification products](release.md)
- [DOC-01 · Implement the headless extraction family](documents.md)
- [Implement isolation and the stable MXC adapter](sandbox.md)
- [Device implementation and acceptance](device.md)
- [First product checkout and shared build owner](engineering.md)
- [Implement capacity, capture and recovery](usage.md)
- [Build and qualify independent MCP libraries](mcp.md)
- [Assemble the Google ADK runtime](adk.md)
- [SEARCH-01 · Implement version-safe search](search.md)
- [Build a replayable execution contract and two independent runners](execution.md)
- [Build and qualify the job executor and GitLab driver](ci.md)
- [Deliver authorized MCP adapters independently](mcp-bridges.md)
- [Implement the remote execution bridge](execution-device.md)
- [Ship the three optional agent bridges](harness-tools.md)
- [Join external consumers and decide release readiness](qualification.md)
