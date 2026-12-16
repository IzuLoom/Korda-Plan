# Ship the three optional agent bridges

[Design input 148aa2696229aaee0ddcceb9a88e0a44238c65f1](https://github.com/IzuLoom/Korda-Design/blob/148aa2696229aaee0ddcceb9a88e0a44238c65f1/docs/libraries/harness-tools.md) · H1 candidate · No implementation or publication.

API input · [harness-mcp declarations](https://github.com/IzuLoom/Korda-Design/blob/148aa2696229aaee0ddcceb9a88e0a44238c65f1/docs/api/harness-mcp.md) · [harness-execution declarations](https://github.com/IzuLoom/Korda-Design/blob/148aa2696229aaee0ddcceb9a88e0a44238c65f1/docs/api/harness-execution.md) · [harness-spring-boot-starter declarations](https://github.com/IzuLoom/Korda-Design/blob/148aa2696229aaee0ddcceb9a88e0a44238c65f1/docs/api/harness-spring-boot-starter.md)

HBT-01 revision 4 · planned candidate. Execute the three workstreams concurrently once their own public Maven inputs are available. They do not wait for one another. The host-level joint matrix is separate and never adds a sibling build dependency. All paths below start at `modules/<artifact>/` with production sources beneath `src/main/java/io/github/izuloom/korda/harness/` and mirrored test packages. Every owner supplies its build file, README, standalone consumer, declared negative tests and handoff.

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
| HB-T02 | Enabled, remove identity, instruction source, policy, egress policy, durable stores and required model configuration one by one. Add a second unresolved SPI. | Specific startup failure before egress, no exposed credential or unclosed resource. |
| HB-T03 | Explicit EPHEMERAL then supplied complete DURABLE graph with synthetic credentials. Supply a host-owned Harness in a third context. | Correct durability, one managed lifecycle where applicable, zero starter lifecycle actions on borrowed Harness. |
| HB-T04 | Close with one suspended run and one pending receipt. Repeat close. | One drain and cleanup per owned dependency. Pending references recoverable, no duplicate effect. |
| HB-T05 | Fill prompts, secret references and tool output with independent canaries. Inspect status, logs, beans, listeners and sampled metrics. | Zero content leaks. No automatic network route, account or execution backend. |

Run `./gradlew :harness-spring-boot-starter:check :harness-spring-boot-starter:integrationTest :harness-spring-boot-starter:aiJvmTest` with the actual Boot application. A synthetic context-only test cannot certify the starter. The full ADK exception does not extend to either bridge.

### Host integration and handoff

Run the four HBT-01 placement combinations in isolated host processes, using previously released dependencies and only one staged target at a time. Use the same synthetic source, stable tool definition and result digest. Run each with (a) both transfers authorized, (b) model egress denied, (c) tool transfer denied and (d) wrong destination generation. For (a) require one authorized effect, matching receipt and deduplicated usage. For (b) expect zero model sends. For (c) and (d) expect zero tool dispatches to the denied target. Do not use a real paid model for placement fault injection.

Preserve per-case process and package versions, grant epoch, target identity, dispatch count, ledger watermark, receipt status and cleanup evidence. Do not record private data. Follow ENG-01 with immutable candidate inputs, clean public Maven and Gradle consumers and separate verification jobs. Block only the affected combination when an optional peer, provider or host is missing. A required artifact-level check cannot be replaced by that conditional status.

### HE-T07 · Preparation persistence

The HE binding owner implements PreparationKey, PreparationRow, PreparationStore and registration before wiring the handler. Add `PreparationRaceTest` and `PreparedRestartTest`. Barrier-start 32 reserves, use one winning ID, commit one plan, restart the owner and require the same ID and original fingerprint. Race two incompatible plans at revision 1. Exactly one can commit. Rotate authority or generation, change arguments and replay an approval without an observed receipt. Reject all unauthorized replays. No invoke before trusted consumption, at most one submit afterwards and zero submits from reconciliation. Run this section in `:harness-execution:check` and `:harness-execution:nativeTest`.

## Execution and verification

### 1. Independent work and producer bindings

Assign one owner per public artifact. HM can implement discovery and invocation in parallel once McpBinding and the grant interface compile. HE can implement the journal contract suite and receipt projection while the planner is being built. HB can bind configuration against synthetic Boot settings before a real provider assembly is legally consumable. A public declaration's Java filename follows the top-level type. The table names the integration point responsible for behavior and acceptance. The host provides the durable PreparationStore, exercised through a shared conformance test within this module. Do not make the public MCP server, local sandbox provider or device host part of a production bridge POM.

| Artifact | Public top-level types | Owned source or test file | Case | Observable requirement |
|---|---|---|---|---|
| DEC-harness-mcp | McpSelection, McpBinding | src/main/java/io/github/izuloom/korda/harness/mcp/internal/Discovery.java | HM-D01 | Stable schema and name digests across page orders. No stale directory. |
| DEC-harness-mcp | McpGrantGate, McpTools | src/main/java/io/github/izuloom/korda/harness/mcp/internal/Invocation.java | HM-D02 | Atomic guarded call, bounded projection and one cancel request. |
| DEC-harness-execution | ExecutionTemplate, GrantMapper | src/main/java/io/github/izuloom/korda/harness/execution/internal/Planner.java | HE-D01 | Exact workspace and spec digest, no widening or launch during plan. |
| DEC-harness-execution | PreparationKey, PreparationRow, PreparationStore, PreparedExecution | src/main/java/io/github/izuloom/korda/harness/execution/internal/GrantBinding.java | HE-D02 | One reservation, one winning immutable plan, no ID reuse. |
| DEC-harness-execution | ExecutionTools, ExecutionBinding | src/main/java/io/github/izuloom/korda/harness/execution/internal/BoundHandler.java | HE-D03 | One terminal projection and zero repeated effects across restart. |
| DEC-harness-spring-boot-starter | HarnessProperties | src/main/java/io/github/izuloom/korda/harness/spring/HarnessProperties.java | HB-D01 | Defaults, overrides, unknown-key denial and safe diagnostics. |
| DEC-harness-spring-boot-starter | HarnessAutoConfiguration | src/main/java/io/github/izuloom/korda/harness/spring/HarnessAutoConfiguration.java | HB-D02 | One owned lifecycle, no startup charge, no control of host-owned instances. |

### 2. Exact MCP vectors

Implement `src/test/java/io/github/izuloom/korda/harness/mcp/DiscoveryVectorsTest.java` and `InvocationRaceTest.java`. Independently construct the following fixtures without invoking a production name or digest helper. Preserve exact byte order, UTF-8 and no newline.

- Input schema `{"type":"object","properties":{},"additionalProperties":false}` and absent output schema. Using 32-bit big-endian length prefixes, schemaDigest must be `4345d7ec6fc88319d755fd35af2a1db065124e9e91c1827235f17b4ead6fe274`.
- Key (fixture,echo,1) maps to `mcp_549d13c3e99e07c581e79ab5307fe001b51a9229`. Key (fixture2,echo,1) maps to `mcp_8a234105363edb26c3e16084deb25c5715ad168f`. Reverse page order and require identical mapping. Change one schema byte and require a different digest and an invalidated binding.
- Use `{}` with argument SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`. Submit an extra field, duplicate key, invalid Unicode and boundary-plus-one payload independently. Require zero writes. Verify one real call for the valid case.

HM-D01 exercises empty allowed set, exact origin, expired grant, duplicate schema, conflicting schema, 32-page maximum, 33rd page, repeated cursor, 513th entry and byte budget exceeded by one. Count remote work before filtering. Hold the final page, rotate the peer revision and release. Expect VERSION with no partial result. Hold an authorization callback, rotate the revision after approval but before the guarded send, and require no transport write. Repeat with a public record rebuilt from visible fields. Assert the registry rejects a binding without issuer provenance.

HM-D02 spins two concurrent invocations for different scopes and changes one epoch. The unaffected scope completes. The revoked result is withheld. Inject duplicate progress and nonmonotonic data, then race two cancellations against a terminal reply. Verify at most one cancellation transmission and one externally effective result. Receive 16,383 ASCII bytes followed by a supplementary scalar at a 16,384-byte limit. Preserve the prefix, emit no malformed suffix, mark truncation and return only an authorized reference. A resource link must cause zero HTTP or file reads. Recreate the peer after a dropped accepted write and assert the effect counter stays at one.

### 3. Real protocol host acceptance

HM-D03 extends HM-6. Run a clean external process using the reviewed public mcp-server version fetched directly from Central and an independently staged target bridge consumer. Bind to a disposable loopback endpoint with isolated test trust and an explicit grant. Register one no-argument echo returning a single text block `ok`. Exercise the modern profile and the traditional initialization handshake separately. Probe both approved transports, with a separately supervised child for stdio. Assert one advertised echo, one schema-validated invocation, exact bounded response, original correlation and a single server-side handler count. Revoke the tool while an old listing is held. The stale call cannot increase the counter. Stop and verify listener, child, stream and credential owner counts return to baseline. A package with no downloadable public server still permits independent HM-D01/02 research. Its live acceptance remains blocked.

Require `:harness-mcp:nativeTest` with the public client, caller API and MCP core on every target. Verify actual guarded dispatch in the native consumer, including the stale-revision refusal and cancellation race. A successful Java fixture alone is insufficient. For G0 keep the tool worker separate. For M1 run the one-version graph, both protocols and the ADK test suite in a disposable compatibility consumer. A graph mismatch prohibits that host combination without weakening the independent bridge gate.

### 4. Execution preflight and intent durability

HE-D01 owns `src/test/java/io/github/izuloom/korda/harness/execution/PlanIdentityTest.java`. Recreate the execution producer's documented WS-A neutral binary vector literally within this module's fixture. Before selecting production resource limits, cross-check the framing oracle with ExecutionDigests.spec. Use ID e9, the producer's exact workspace and tool hash, arguments one and 二, one input mapped to the three bytes abc, CLOSED input, GAP output policy and one required result artifact. The base framing is 570 bytes and `1a5bae8e934e47f19683a0900553cf0d6e2496d6464a9a4c88d9bc4d13e57e38`. This is a codec probe only. The real controlled process fixture uses an approved actual binary, a newly measured digest and mandatory enforceable restrictions.

Check grant mapping separately for changed subject, larger scope set, extended deadline, unrelated trace, substituted operation ID, target substitution and mutable files. Each must fail before submit. For an allowed request change the plan digest, policy, evidence, workspace generation and expiry independently between planning and approval. Verify a fresh decision is required and the old authorization cannot transfer.

HE-D02 owns `PreparationStoreContractTest.java` and a test-only external database consumer. Create a table with the documented primary and unique keys. The independent baseline first inserts (run/call,e1,1,empty), then tries the same operation with e2, then installs p1 by revision-1 CAS and retries with p2. Require affected-row counts 1,0,1,0 and the stored winner (run/call,e1,2,p1). Repeat with 32 competing reservations, two valid plans and a process restart. All authorized equal requests recover one execution ID. One plan wins. Unauthorized or changed keys do not reveal the stored row. A lost commit ACK followed by identical commit returns the winner. A different plan cannot replace the existing row. Verify that an expired/tombstoned ID can never be reused.

HE-D03 owns `IntentRecoveryTest.java`. Use an independent effect counter in the target process. Cut the owned driver at each barrier and reopen the same durable stores in a second process.

| Last durable observation | Recovery procedure | Required proof |
|---|---|---|
| Reservation with no plan | Reload the immutable key and permit the side-effect-free preflight only. | Same execution ID and no launch. |
| Stored plan without approval | Revalidate and present the exact original proposal if still current. | No automatic grant or process. |
| Decision committed, no intent | Acquire latest authority before any consumption. Revoke in one trial. | Revocation consumes zero uses. A valid handoff consumes one use at most. |
| Intent written, submit unobserved | Reconcile using the original ID. Simulate target unreachable. | Explicit unresolved ID. Never send a speculative retry. |
| Target accepted, submit ACK missing | Reopen target observation and attach or inspect. | One target effect and original execution identity. |
| Terminal receipt persisted, model handoff missing | Rebuild bounded projection from stored proof. | No second effect, one durable result. |
| Cleanup pending, stale receipt after newer revision | Reconcile under current permission and compare receipt identity. | Newest valid revision prevails. Outstanding references clear only on actual cleanup proof. |

HE-D04 runs the independent external host against public execution-sandbox and sandbox-mxc. On each admitted platform record actual provider, backend, native resource digest, enforced restrictions and execution identity. Use one fixed benign synthetic workload that reads authorized bytes abc and publishes exactly those three bytes through the approved artifact directory. Verify the resulting bytes and SHA-256 `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`. Revoke transfer before retrieval and observe zero leaked bytes. Request an unavailable mandatory capability and verify no process. Compare JVM and Native Image outcomes and release resources. A local provider that cannot enforce a mandatory policy cannot pass the successful real case. Keep remote execution in the separate post-publication placement matrix.

### 5. Boot binding, wiring and lifetime

HB-D01 owns `src/test/java/io/github/izuloom/korda/harness/spring/BindingContractTest.java`. Reproduce the independent Boot 4.2.0 Binder observation with MapConfigurationPropertySource, Bindable, a record with enabled, runTimeout and maxParallelTools and NoUnboundElementsBindHandler. Verify the four results recorded in Design before testing the complete starter properties. Test defaults, explicit 1500ms timeout, 7 parallel tools within a limit of 32, zero duration, malformed duration, 33 parallel tools, unknown property and credential-shaped input separately. The synthetic binder probe tests Boot behavior only. The production property constructor must also enforce the declared application bounds.

HB-D02 owns `ManagedContextTest.java` and `src/integrationTest/java/io/github/izuloom/korda/harness/spring/ManagedRestartTest.java`. Use a non-web ApplicationContextRunner and a filtered loader. Missing classes, disabled settings and a preexisting host Harness yield zero starter-owned beans. A valid enabled configuration creates exactly one each of kordaHarnessBindings, kordaHarnessFactory, kordaHarness and kordaHarnessLifecycle. Remove required beans individually, inject competing unqualified identities and incompatible schema heads. All fail before the first provider send. Validate per-call ceiling reduction and the absence of automatically discovered tools.

Launch a second actual non-web Boot JVM from the frozen candidate with the supported AI graph. Script one synthetic exchange and checkpoint. Force stop during startup, then independently at a pending tool and a pending usage delivery. On reopen, verify the same durable authority, no repeated side effect, one pending reference until settlement, no startup generation and no borrowed executor shutdown. Count lifecycle callbacks and owned close operations. Exactly one completion per callback, no inferred second close, no HTTP listener. Scan diagnostics, configuration failures and condition reports for synthetic secret canaries. No credential or message content may appear.

### 6. Promotion decision

Run each independent artifact's ENG-01 candidate verification and external-consumer matrix. Collect stable dispatch, effect, receipt, cancellation, drain and resource counts. Repeat each deterministic race at least 100 times with an isolated process, database or owner namespace. Use the protected ai-jvm lane only for the real Boot composition. A platform without an admitted backend must be explicitly unqualified. Hold promotion for any missing mandatory case, unverifiable receipt, leaked transfer, stale authority success or inconsistent resolved graph. Publish no artifact as part of this documentation task.

## Rehearsal cases

Use independent external test consumers on the same candidate and profiles as HM-D03, HE-D04 and HB-T03 respectively. Each adapter owns its own fixtures. Use a fake clock at epoch second 1999999970, namespace n, subject u, sole scope read, grant revision 7, run1, tool1, outer key outer and reserved per-call key `AAECAwQFBgcICQoLDA0ODw`. Keep the fixture's fixed keys out of real randomness tests.

- HM-R01, `McpProposalTest.java`. Reuse HM-D01 key (fixture,echo,1), exact input schema, absent output and `{}`. Policy epoch 3, revision D, policy digest 64 lowercase a characters, READ/ONCE, absent target and workspace, 16384 result bytes and all deadlines (2000000000,0). Require scopeDigest `b1aae312d5300fb2fa86745801c5996351521b7647e4d8b5c7e33427ca1d64cc` and planDigest `3e9a398181ce0dabc47763b76691ee979212a8aa01d8d3a04becd0d1bc021d04`, complete proposal fields and zero calls before a trusted decision. Commit the decision and intent. Observe one gate callback with the exact run, caller, call and reserved key, one guarded call at D with that key, safe text ok and absent typed output. A changed effect key, caller, origin, policy or argument must fail the original proof.
- HM-R02, `McpProposalTest.java`. Run the same toolCallId concurrently in run1 and run2 with different keys. Approve only run1. Replay its proof under run2 and inject a gate timeout on a fresh third call. Transport count stays one. Replace the peer with equal labels and revision and reuse the old binding. Require refusal without discovery or dispatch on the replacement.
- HE-R01, `RestartObservationTest.java`. For the fixture caller and target (d,a,i), workspace w generation 12, require scopeDigest `772912b6141c0fe1ef978e95599fd5f8e9ba18d512be0f74a1425f871a48582d`. Stub deterministic execution ID `EBESExQVFhcYGRobHB0eHw`. Plan once, recover the same revision-2 row, compare mapped trace and request in the execution API's own constructor order, consume authorization, exchange proof and drop the submit ACK. Counts for plan, approve and submit are 1,1,1. A mapper swapping trace and request or returning outer as effect key must fail before planning in separate runs.
- HE-R02, `RestartObservationTest.java`. Restart after plan expiry with only the execution ID and a fresh observation caller at revision 8. Expect one indexed lookup, one read-only mapping with original workspace and reserved key and one reconcile returning the matching receipt. No change to 1,1,1. Try foreign namespace, wrong subject, pending revision 1, retired row, unknown ID and denied observer. Require indistinguishable refusals, zero worker calls. Inject store outage and crossing of the observation deadline during lookup. Require no side effect and retained pending evidence.
- HB-R01, `InstructionBindingTest.java`. In both durability modes with other bindings valid, remove InstructionSource, then supply two unresolved candidates. Each must fail before owned construction or network activity. Select exactly one primary fake source and AD-R01's pinned bytes. Run one authorized request with a fake provider and verify the selected source receives that scope, the other is untouched and the provider receives the exact literal once. Substitute changed bytes and require zero additional provider sends. For disabled and host Harness cases install a lazy throwing source. Assert zero resolutions, reads and starter-owned shutdowns.

| Binding | Public types | File | Cases | Observation |
| --- | --- | --- | --- | --- |
| DEC-harness-mcp | McpTools, McpGrantGate, McpBinding | src/main/java/io/github/izuloom/korda/harness/mcp/internal/Invocation.java | HM-R01, HM-R02 | Exact proposal bytes, run-bound proof and one guarded request. |
| DEC-harness-execution | PreparationStore, ExecutionBinding, GrantMapper | src/main/java/io/github/izuloom/korda/harness/execution/internal/BoundHandler.java | HE-R01, HE-R02 | Read authority resolves the original ID and key without a second launch. |
| DEC-harness-spring-boot-starter | HarnessAutoConfiguration, HarnessProperties | src/main/java/io/github/izuloom/korda/harness/spring/HarnessAutoConfiguration.java | HB-R01 | Exactly one borrowed instruction source in managed contexts only. |
