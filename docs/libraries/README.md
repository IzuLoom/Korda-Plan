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

## Packet index

| Family | Read | Coverage |
| --- | --- | --- |
| Build and release | [engineering](engineering.md) · [release](release.md) · [qualification](qualification.md) | Independent coordinates, verification, Gradle marker, BOM, external consumers |
| Execution | [workspace](workspace.md) · [sandbox](sandbox.md) · [execution](execution.md) | Leases, MXC adapter, trusted and isolated launch, transfer and receipts |
| Connectivity | [device](device.md) · [execution-device](execution-device.md) · [mcp](mcp.md) · [mcp-bridges](mcp-bridges.md) | WSS gateway, remote jobs, MCP client, server and adapters |
| Agents | [harness](harness.md) · [usage](usage.md) · [adk](adk.md) · [harness-tools](harness-tools.md) | Skills, recovery, context and provider facts, model and tool adapters |
| CI jobs | [ci](ci.md) | Single job executor and replaceable GitLab Runner driver |
| Optional data | [documents](documents.md) · [search](search.md) | Versioned extraction, citations, indexes and retrieval |

## Assign one worker

Read one record in [graph.json](graph.json) with its packets, [engineering](engineering.md) and [qualification](qualification.md). For example `execution-sandbox` can compile after `execution-api`, `workspace` and `sandbox` are public. Its integration proof waits for `sandbox-mxc`. It does not need to wait for the device gateway, Google SDK, GitLab or any UI.

Run from the Plan repository with the pinned documentation dependencies installed. Use a local Design checkout with the PR commit fetched. `--public` is a planning simulation over **already verified** public artifact IDs, never a publisher or network check. List the complete transitive set and never use a simulated output as promotion evidence.

```bash
python3 eng/ci/libraries.py --design ../Korda-Design
python3 eng/ci/libraries.py --waves --optional
python3 eng/ci/libraries.py --public mxc
python3 eng/ci/libraries.py --public mxc,workspace,sandbox,execution-api
```

Start when `compileMissing` is empty and all actual inputs and launch prerequisites in the packet are available. Finish only when `acceptMissing` is empty and every validation, review and host gate passes. A frozen candidate cannot satisfy another node. Only after readback of the authorized publication add its ID to the input set. Absent evidence blocks exactly the affected cells. `--optional` displays the nine conditional nodes. It cannot activate them.

### Rehearse the entire schedule

Read [the scenario roster](qualification.md#rehearsal-cases) before selecting tests. Use `candidateCases` for the union of type obligations and whole-module scenarios. For each reference keep every member assertion and test variant. `supplementalCases` separates candidate, post-publication and conditional mobile evidence. `publicConsumers` in each simulated round names newly input-ready independent builds and their complete public closure. No summary number can stand in for a real result.

```bash
python3 eng/ci/libraries.py --design ../Korda-Design --rehearse
python3 eng/ci/libraries.py --design ../Korda-Design --rehearse --optional
```

These offline commands start from the existing MXC label. Each round names newly compilable artifacts, artifacts waiting for independent hosts, then hypothetical readbacks. They assume successful product checks and authorized publication **only inside the simulation**. Every required coordinate is individually removed as a negative control. Use `--task` for actual assignment. Its compileClosure and acceptClosure include transitive producer edges, even when a direct parent is already listed. Treat executionOrder as distinct invocations. Never concatenate producer and consumer selectors. A known public ID is a caller assertion, never evidence.

### Parallel publication example

This is one conservative schedule from an empty new catalog. Run independent nodes and host cells concurrently. Dispatch immediately when an individual predecessor becomes public, including halfway through a row. Do not wait for every entry in the previous row.

| Step | Standard | Only if triggered |
| --- | --- | --- |
| 1 | `device-contracts`, `harness-api`, `mcp-core`, `release-verification`, `skills`, `workspace` | `documents-api` |
| 2 | `device-client-jdk`, `device-spring-boot-starter`, `execution-api`, `harness-adk`, `mcp-client`, `mcp-device`, `mcp-server`, `release-verification-junit`, `sandbox` | `documents-html`, `documents-pdf`, `documents-tika`, `search-api` |
| 3 | `execution-local`, `harness-mcp`, `harness-spring-boot-starter`, `mcp-execution`, `release-gradle-plugin`, `sandbox-mxc` | `bom`, `search-lucene`, `search-pgvector`, `search-sqlite` |
| 4 | `execution-sandbox` | None |
| 5 | `ci-executor`, `execution-device`, `harness-execution` | None |
| 6 | `ci-gitlab` | None |

### Direct public prerequisites

Every artifact owns `modules/<id>/`. Each link leads to the plan for that artifact. A second linked packet supplies its additional cases. The third column adds only external acceptance hosts. All artifact IDs below share `io.github.izuloom.korda`. Use the approved version inventory, proposed 0.1.0 for initial new coordinates and published 0.2.0 for MXC. Resolve exact versions after publication. The graph names Korda edges only. Third-party prerequisites remain in the packets.

| Artifact | Start after | Also require at acceptance | Profile |
| --- | --- | --- | --- |
| [workspace](workspace.md#workspace) | None | None | native |
| [sandbox](sandbox.md#sandbox) | `workspace` | None | native |
| [sandbox-mxc](sandbox.md#sandbox-mxc) | `workspace`, `sandbox`, `mxc` | None | native |
| [execution-api](execution.md#execution-api) | `workspace` | None | native |
| [execution-local](execution.md#execution-local) | `execution-api`, `workspace` | None | native |
| [execution-sandbox](execution.md#execution-sandbox) | `execution-api`, `workspace`, `sandbox` | `sandbox-mxc` | native |
| [device-contracts](device.md#device-contracts) | None | None | native |
| [device-client-jdk](device.md#device-client-jdk) | `device-contracts` | None | native |
| [device-spring-boot-starter](device.md#device-spring-boot-starter) | `device-contracts` | None | spring-native |
| [execution-device](execution-device.md#execution-device) | `device-contracts`, `execution-api`, `workspace` | `execution-sandbox`, `sandbox-mxc`, `device-client-jdk`, `device-spring-boot-starter` | native |
| [mcp-core](mcp.md#mcp-core) | None | None | native |
| [mcp-client](mcp.md#mcp-client) | `mcp-core` | None | native |
| [mcp-server](mcp.md#mcp-server) | `mcp-core` | None | native |
| [mcp-device](mcp-bridges.md#mcp-device) | `mcp-core`, `device-contracts` | None | native |
| [mcp-execution](mcp-bridges.md#mcp-execution) | `mcp-core`, `execution-api`, `workspace` | None | native |
| [skills](harness.md#skills) | None | None | native |
| [harness-api](harness.md#harness-api) + [usage](usage.md) | None | None | native |
| [harness-adk](adk.md#harness-adk) + [usage](usage.md) | `harness-api`, `skills` | None | ai-jvm |
| [harness-mcp](harness-tools.md#harness-mcp) | `harness-api`, `mcp-client`, `mcp-core` | `mcp-server` | native |
| [harness-execution](harness-tools.md#harness-execution) | `harness-api`, `execution-api`, `workspace` | `execution-sandbox`, `sandbox-mxc` | native |
| [harness-spring-boot-starter](harness-tools.md#harness-spring-boot-starter) | `harness-api`, `harness-adk` | None | ai-jvm |
| [ci-executor](ci.md#ci-executor) | `execution-api`, `execution-sandbox`, `sandbox`, `workspace` | `sandbox-mxc` | native |
| [ci-gitlab](ci.md#ci-gitlab) | `ci-executor`, `sandbox-mxc`, `sandbox`, `execution-sandbox`, `workspace`, `execution-api` | None | native |
| [release-verification](release.md#release-verification) | None | None | native |
| [release-verification-junit](release.md#release-verification-junit) | `release-verification` | None | junit-native |
| [release-gradle-plugin](release.md#release-gradle-plugin) | `release-verification` | `release-verification-junit` | gradle-host |
| [documents-api](documents.md#documents-api) | None | None | native |
| [documents-html](documents.md#documents-html) | `documents-api` | None | native |
| [documents-pdf](documents.md#documents-pdf) | `documents-api` | None | native |
| [documents-tika](documents.md#documents-tika) | `documents-api` | None | native |
| [search-api](search.md#search-api) | `documents-api` | None | native |
| [search-sqlite](search.md#search-sqlite) | `documents-api`, `search-api` | None | native |
| [search-lucene](search.md#search-lucene) | `documents-api`, `search-api` | None | native |
| [search-pgvector](search.md#search-pgvector) | `documents-api`, `search-api` | None | native |
| [bom](engineering.md#bom) | `workspace`, `execution-api` | None | platform |

## Run a single assignment

From the Plan repository, use the next command for one complete assignment. Change the ID for another worker. The sample supplies only the verified existing input. An unknown, unpublished or unverified ID must be omitted.

```bash
python3 eng/ci/libraries.py --task execution-sandbox --public mxc
```

The output contains the sole owned directory, direct Central edges, acceptance-only hosts, exact API and behavior links, frozen API/ABI hashes, declaration counts, validation selectors and missing prerequisites. Read the linked E1–E4 and public surface sequence first. Run selectors from the future Korda checkout only. Task output has no approval or release authority.

[Bound API inventory](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/api/README.md) · [Sandboxed ADK dispatch](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/libraries/adk.md#fixed-adk-integration-and-sandbox-routing)

## Resolve every member

The default assignment includes `typeCases` with one or more implementation files, exact scenario references and observable results per simple type. Each caseLines entry lists the Plan packet and all line numbers citing that scenario outside the mapping rows at this exact revision. Read the full scenario and associated tables. These references are checked for existence, not for runtime success. The graph holds an independent SHA-256 over the sorted simple names, ASCII with one LF per name. The immutable Design check recomputes it from the signature manifest. Documentation CI rejects moved, missing, duplicated or unowned rows. Each artifact has unique simple names. Usage contributes cases to harness-api. Platform alignment has E11, EB-05, EB-08 and EB-09, with no Java work items.

For overload-by-overload work, check out the exact Design snapshot. Follow its API guide, adding `--listings ../fresh-abi` to the declaration check. Only after that command succeeds, run from Plan with the same sibling directory.

```bash
python3 eng/ci/libraries.py --task harness-adk --public mxc --members ../fresh-abi
python3 eng/ci/libraries.py --design ../Korda-Design --rehearse --optional --members ../fresh-abi
```

The ABI digest is verified before parsing a listing. Join each member's `binding` to every matching `typeCases` entry. Use the exact binary owner, name and descriptor to distinguish overloads, nested types and generated members. `source` and `test` name the public source and contract test paths. Run the method-kind checks in [engineering](engineering.md#converting-case-rows-to-tests) and applicable module cases. Entries are **obligations**, never PASS results. Do not submit generated listings or expanded JSON in either repository.

The second command checks the entire activated Java inventory. `memberRosters` is null without listings. Otherwise each value includes the number of descriptors, the sum of distinct type-bound scenario IDs per member and the SHA-256 of the sorted arrays [binary owner, member, descriptor, sorted unique case IDs] as compact ASCII-escaped JSON without a trailing newline. These are review obligations even where several members share one check. A missing, tampered or foreign listing for an active module stops the run. The platform has no listing. Module-level RUN cases are additional obligations.

Define a new standalone scenario in its module packet at the start of a table row, paragraph, list item or bold label. Use the existing numbered family with two or three digits or the established workspace, sandbox and execution letter families. Add its DEC assignment or a matching RUN row and validator roster in the same change. Unassigned labels in this form fail the graph check.
