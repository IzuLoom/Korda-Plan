# Ship the three optional agent bridges

[Design input 9b5f1c47516d3d5139214e2bb1a5193a13e6a789](https://github.com/IzuLoom/Korda-Design/blob/9b5f1c47516d3d5139214e2bb1a5193a13e6a789/docs/libraries/harness-tools.md) · H1 candidate · No implementation or publication.

API input · [harness-mcp declarations](https://github.com/IzuLoom/Korda-Design/blob/9b5f1c47516d3d5139214e2bb1a5193a13e6a789/docs/api/harness-mcp.md) · [harness-execution declarations](https://github.com/IzuLoom/Korda-Design/blob/9b5f1c47516d3d5139214e2bb1a5193a13e6a789/docs/api/harness-execution.md) · [harness-spring-boot-starter declarations](https://github.com/IzuLoom/Korda-Design/blob/9b5f1c47516d3d5139214e2bb1a5193a13e6a789/docs/api/harness-spring-boot-starter.md)

HBT-01 revision 2 · planned candidate. Execute the three workstreams concurrently once their own public Maven inputs are available. They do not wait for one another. The host-level joint matrix is separate and never adds a sibling build dependency. All paths below start at `modules/<artifact>/` with production sources beneath `src/main/java/io/github/izuloom/korda/harness/` and mirrored test packages. Every owner supplies its build file, README, standalone consumer, declared negative tests and handoff.

## harness-mcp

Inputs are public harness-api, mcp-client and mcp-core at the versions bound by the reviewed graph. Read HBT-01 and MCP-01. Compile without ADK or Spring. Own `mcp/` and fixture peer scripts in Java test sources. Run ordinary, external consumer, integration and native tests.

1. HM-1 implements McpTools, McpBinding, McpSelection and McpGrantGate. First freeze the exact canonical name and source-key mapping. Use a fake bounded peer implementing the public interface. Validate the full allowed list before registering descriptors.
2. HM-2 owns `mcp/internal/Discovery.java` and `BoundDirectory.java`. Handle cursor expiry, pagination, version identity, schema digests, cursor limits and stale mappings. Generate deterministic disjoint host grants for concurrency tests.
3. In parallel HM-3 owns `mcp/internal/Invocation.java` and `ResultProjection.java`. Map the handler to one ToolCall. Implement progress demand, cancellation and terminal classification. Validate schema before transport and validate results before projection. Do not expose raw links or sensitive descriptions to unauthorized callers.
4. HM-4 joins HM-2 and HM-3. Run against a real client with an isolated protocol fixture for each advertised version, then an external app on JVM and Native Image. Verify independent process ownership, cancellation and teardown. The separate worker scenario requires an independently authenticated host test port. HM-6 acceptance additionally resolves a real public `mcp-server` from Central in its own process, outside the bridge runtime graph. Register a scoped echo tool, discover, call once, validate the echo and receipt correlation, then revoke access and verify no second effect. Exercise both protocol profiles over live loopback. Record public GAV, hashes, handler count and clean peer/server shutdown. A simulator cannot replace this gate.

| ID | Fixture | Pass condition |
|---|---|---|
| HM-T01 | Two origins offer `lookup`, with different schemas. One grant covers only the second origin. Reverse page order and insert duplicate cursors. | No disclosure from the first origin. Stable local mapping across reordering. Cursor loop fails boundedly. |
| HM-T02 | Change directoryRevision mid-page and again between authorization and dispatch. Change schema after discovery, revoke permission or replace the peer before call. Include a forged read-only hint and malformed JSON. | All stale or invalid invocations fail before dispatch. Remote description never enlarges scope. |
| HM-T03 | Send a valid call with progress 1,2,2,4, then oversized valid text, a resource link and a receipt. Repeat with malformed structured output. | One request, bounded progress, reference and truncation marker, zero link fetches. Malformed result quarantined. |
| HM-T04 | Invoke an effect and drop transport after acceptance. Cancel twice and reconnect. Return UNKNOWN, then deliver a separately authorized late receipt. | One dispatch and at most one cancellation. Unresolved status persists until reconciled. No automatic retry. |
| HM-T05 | Run 32 concurrent callers with disjoint policy epochs on both protocol profiles. Drop one worker connection, expire one grant and add a third-party definition with overlapping names. | Zero cross-subject leakage. Each result maps to its original scope. Isolated worker receives only permitted metadata and payload. |

Run `./gradlew :harness-mcp:check :harness-mcp:integrationTest :harness-mcp:nativeTest`. Require an external native consumer on each declared host with no ADK runtime. If an application asks for same-process ADK composition, run the ADK owner's separately approved M1 compatibility lane first. A conflict or missing full evidence keeps that host combination disabled.

## harness-execution

Inputs are public harness-api, execution-api and workspace. The concrete runner is injected. Own `execution/`. A deterministic simulated service exercises API logic. An independent acceptance host supplies already public providers for real controlled-workload claims.

1. HE-1 creates ExecutionTools, ExecutionBinding, PreparedExecution, GrantMapper and ExecutionTemplate. Prepare a static, read-only synthetic tool definition with exact resource, workspace and output limits. Record its expected arguments, grant digest, policy digest and execution ID before testing retries.
2. HE-2 owns `execution/internal/Planner.java` and `GrantBinding.java`. Perform scope attenuation, workspace checks and plan-to-approval binding. Persist IDs before plan. Reject changed or expired plans before submit.
3. HE-3 owns `execution/internal/ReceiptMapper.java` and `ArtifactProjection.java` concurrently. Convert receipts and BlobRef values, enforce transfer authorization, bounded offsets and redacted output. Keep cleanup and execution status distinct.
4. HE-4 integrates a scoped dispatcher in `execution/internal/BoundHandler.java`. Simulate pre-submit denial, post-submit disconnect, cancel and completion races. Reopen the scope with fresh grants and reconcile known IDs. Verify a read-only authorized report never invokes an execution.
5. HE-5 runs a plain Java and native consumer with the same fixtures. Mandatory local acceptance resolves public `execution-sandbox` and `sandbox-mxc` from Central in an external host only. Execute one approved deterministic synthetic process in a real sandbox and verify a denied capability causes no launch. Record provider hashes and matching backend evidence. Remote execution is separate post-publication proof through a public execution-device host in the placement matrix. Compare target binding, input/output digest, receipt revision and cleanup. No implied acceptance of other providers or hosts.

| ID | Fixture | Pass condition |
|---|---|---|
| HE-T01 | Try an arbitrary executable, shell interpolation, parent-relative file, missing resource limit and LOCAL_TRUSTED. | Zero submissions. No fallback to an unrestricted process. |
| HE-T02 | Plan against workspace generation 7, authorize, then advance to 8. Independently change evidence digest, policy, inputs and expiry. | Every stale plan requires a fresh decision. No dispatch against another generation or device. |
| HE-T03 | Valid plan with one approval, force lost submit acknowledgement after one effect. Recover using the original ID. | One effect. One intent. No submit retry. Receipt binds exact spec, target and digests. |
| HE-T04 | Cancellation responses REGISTERED, RECEIVED, UNKNOWN and ALREADY_FINISHED. Deliver a late success receipt with CLEANUP_PENDING. | No fabricated rollback. Outstanding cleanup remains visible until a fresh reconciliation. |
| HE-T05 | Return one authorized artifact and one revoked artifact. Corrupt a byte in a separate run and stream large output. | Only authorized verified content is exposed. Bounded output references, no stdout in logs, zero model-token increments from byte counts. |
| HE-T06 | Cancel event observation while the process runs. Race receipt revision 2 against stale revision 1 after reconnect. | Observer cancellation leaves the task intact. Receipt projection stays at revision 2. No duplicate model-facing completion. |

Run `./gradlew :harness-execution:check :harness-execution:integrationTest :harness-execution:nativeTest`. Capture exact target, host, backend and evidence validity with each real provider result. A mock-only pass qualifies no real sandbox behavior. Fail claims for an unavailable provider explicitly.

## harness-spring-boot-starter

Inputs are the public harness-api and harness-adk plus the reviewed Boot 4.2.0 graph. Own `spring/`, `src/main/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` and independent non-web Boot consumer. Do not add either optional tool bridge to this artifact.

1. HB-1 creates HarnessProperties and validation. Test every default, malformed duration, inline credential, ambiguous SPI and unknown property. Enable the configuration only with an explicit boolean property and required classes.
2. HB-2 implements HarnessAutoConfiguration, the adapter factory and conditionals. Use a filtered class loader for the missing-adapter case. Check overrides one at a time and together. No second Harness if the user supplies one. No environment key fallback.
3. In parallel HB-3 develops `OwnedHarnessLifecycle.java`, redacted status and diagnostics. Simulate partial startup, failure after client allocation, shutdown timeout and late receipt. Verify borrowed resources still serve another context.
4. HB-4 launches a fresh non-web application from each external consumer graph. Register no controller or public actuator endpoint. Validate cold start, one synthetic run, context shutdown and a second launch reading a test journal. Use the same safety limits as the plain-Java case.

| ID | Fixture | Pass condition |
|---|---|---|
| HB-T01 | Missing enable flag, false flag and filtered optional classes. | No managed instance, no cloud request, no new server listener. |
| HB-T02 | Enabled, remove identity, policy, durable stores and required model configuration one by one. Add a second unresolved SPI. | Specific startup failure before egress, no exposed credential or unclosed resource. |
| HB-T03 | Explicit EPHEMERAL then supplied complete DURABLE graph with synthetic credentials. Supply a host-owned Harness in a third context. | Correct durability, one managed lifecycle where applicable, zero starter lifecycle actions on borrowed Harness. |
| HB-T04 | Close with one suspended run and one pending receipt. Repeat close. | One drain and cleanup per owned dependency. Pending references recoverable, no duplicate effect. |
| HB-T05 | Fill prompts, secret references and tool output with independent canaries. Inspect status, logs, beans, listeners and sampled metrics. | Zero content leaks. No automatic network route, account or execution backend. |

Run `./gradlew :harness-spring-boot-starter:check :harness-spring-boot-starter:integrationTest :harness-spring-boot-starter:aiJvmTest` with the actual Boot application. A synthetic context-only test cannot certify the starter. The full ADK exception does not extend to either bridge.

### Host integration and handoff

Run the four HBT-01 placement combinations in isolated host processes, using previously released dependencies and only one staged target at a time. Use the same synthetic source, stable tool definition and result digest. Run each with (a) both transfers authorized, (b) model egress denied, (c) tool transfer denied and (d) wrong destination generation. For (a) require one authorized effect, matching receipt and deduplicated usage. For (b) expect zero model sends. For (c) and (d) expect zero tool dispatches to the denied target. Do not use a real paid model for placement fault injection.

Preserve per-case process and package versions, grant epoch, target identity, dispatch count, ledger watermark, receipt status and cleanup evidence. Do not record private data. Follow ENG-01 with immutable candidate inputs, clean public Maven and Gradle consumers and separate verification jobs. Block only the affected combination when an optional peer, provider or host is missing. A required artifact-level check cannot be replaced by that conditional status.

### HE-T07 · Preparation persistence

The HE binding owner implements PreparationKey, PreparationRow, PreparationStore and registration before wiring the handler. Add `PreparationRaceTest` and `PreparedRestartTest`. Barrier-start 32 reserves, use one winning ID, commit one plan, restart the owner and require the same ID and original fingerprint. Race two incompatible plans at revision 1. Exactly one can commit. Rotate authority or generation, change arguments and replay an approval without an observed receipt. Reject all unauthorized replays. No invoke before trusted consumption, at most one submit afterwards and zero submits from reconciliation. Run this section in `:harness-execution:check` and `:harness-execution:nativeTest`.
