# Assemble the Google ADK runtime

[Design input 3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/adk.md) · H1 candidate · No implementation or publication.

ADK-01 revision 1 · planned candidate. Use the pinned harness, usage and engineering contracts as inputs. This packet controls the orchestration adapter only. Model credentials, production releases and calls to paid services require separate authorization.

## harness-adk

Own `modules/harness-adk/` including build script, README, `src/main/java/io/github/izuloom/korda/harness/adk/`, mirrored tests and isolated consumers. Delegate the `usage/` subpackage to UA-1 through UA-4. No shared source, sibling test resources, staged siblings or composite substitution. Freeze public versions of harness-api and skills before compiling this artifact. Begin POM/DAG analysis, trace design and sanitized external test vectors in parallel without those releases.

### Freeze the graph

1. AD-1 records the accepted public GAVs, Central hashes and verified dependency graph. Fetch Central POM and source JAR for each pinned SDK. Verify ADK Runner, App, BaseLlm, BaseSessionService, BaseTool and Gemini signatures against the Design fingerprints before coding. Inspect artifacts with `jar tf` and `javap -public`. Compare Gradle `:harness-adk:dependencies --configuration runtimeClasspath` to independent POM-only and Maven consumers. Record resolved Google auth, RxJava, Guava, protobuf, gRPC, Netty, Jackson 2/3, MCP, logging and optional provider paths. Run current CVE, notice and license checks. Never delete a dependency to conceal an incompatible tree.
2. Freeze profile G0 = ADK 2.0.0, Gen AI 2.7.0 and upstream MCP 2.0.0. Profile G1 changes only Gen AI to 2.10.0, observed Central JAR SHA-256 `582520dfa94be016a151409b8e540ed37f4323edc7129eca071e74453dfec976`. Profile M1 changes the G0 MCP family to 2.2.1 for an isolated integration probe, including its required NetworkNT closure with Jackson 3.2.1 core, databind and YAML and shared annotations 2.22. Audit the annotations change against the ADK Jackson 2 graph. Keep incompatible closures in separate processes. Keep G1 and M1 separate, require an additional explicit combination test before considering both changes. A failed upgrade never silently changes G0. If baseline violates a security gate, block release and propose a reviewed update.
3. Record the absence or presence of native metadata in both SDKs and inspect official support statements for the exact version. Apply the ai-jvm profile per ADK-01. No custom compiler workaround. Keep the pure API and bridge native matrices intact. Never interpret a provider-only metadata entry as qualification of the ADK graph.

### Parallel implementation packets

| Owner | Inputs and exclusive paths beneath the adapter package | Steps and exit |
|---|---|---|
| AD-2 | AD-1, `cloud/` and `catalog/` | Build immutable profile validation, identity renewal, explicit Cloud client, catalog expiry and check reasons. Stub credentials with a sentinel. Confirm startup sends no generation and never uses an unrelated API key. |
| AD-3 | AD-1, `session/` and `recovery/` | Implement the journal codec, BaseSessionService adapter, outbox, fenced resume and migration reader. Supply a faulting in-memory fixture and a persistent test-only store reopened in an independent JVM. Prove checkpoint continuity without replaying effects. |
| AD-4 | AD-1 and UA-1, `model/` and `context/` | Implement one metered BaseLlm decorator with explicit run and agent linkage, capacity check, no live path and controlled compaction. Pass metadata once to UA-2. Test reactive resubscription and cancellation with a counting transport. |
| AD-5 | AD-1, `tool/` and `skill/` | Convert verified skill manifests into context and typed handlers into BaseTool adapters. Force expiry, changed input, denied and positive confirmation races. No direct ADK executor or implicit network tool. |
| AD-6 | AD-2 through AD-5, `HarnessBuilder.java`, exposed profile types, `runtime/`, build configuration, samples | Assemble Runner, model graph, callbacks, scheduler, limits and shutdown. Use a single subscriber and durable event bridge. Verify a plain Java consumer can complete a synthetic turn without a Spring container. |
| AD-7 | AD-6 and UA-3, isolated `consumers/` and `src/integrationTest/` | Execute the full fixture matrix and restart sequence, compare G0 to G1/M1, record actual support. UA-4 shares the same authorized cloud run. The build owner serializes changes to the build file. |

### Reproducible acceptance

Run `./gradlew :harness-adk:check :harness-adk:integrationTest :harness-adk:aiJvmTest`. Register `:harness-adk:cloudSmoke` separately for a protected, authorized stage. Use ENG-01 sealed candidate parameters in actual acceptance. Select fixtures by ID. The local transport binds to a disposable loopback endpoint with synthetic credentials. Reject production credentials in fixture jobs. Record method, route template, request digest, logical and attempt IDs and response class. Never persist raw request bodies. Make calls from a separate external application using the exact staged target and public dependencies.

| ID | Input, interruption or controlled error | Oracle |
|---|---|---|
| AD-T01 | Start with missing credentials, contradictory backend, unknown region, missing policy, invalid schema or unqualified provider. Then use valid references with an expired grant. | Fail closed at the corresponding boundary, zero generation. No fallback endpoint. Owned resources unwind exactly once. |
| AD-T02 | Submit a committed input, register two observers, disconnect both, reconnect a third. Inject a stream of partial and aggregate events. | Exactly one generation on transport, one current input, one final message, no duplicated aggregate, same run ID. |
| AD-T03 | Script one tool call then a second model response. Ask for confirmation, spoof a model confirmation without an approval row, then provide one matching trusted grant. | Spoof dispatches zero effects. Fresh valid scenario dispatches one tool and two model requests. Receipt persists before the second request. |
| AD-T04 | Crash before effect intent, after intent before dispatch, after external effect before receipt, after receipt before event and after event before acknowledgement. Restart in another JVM. | No lost committed facts or second external effect. Ambiguous sends require reconciliation. Completed receipt only rehydrates its result. |
| AD-T05 | Fork at a known prefix, restart both branches with distinct ADK sessions, rotate a policy revision and load an incompatible journal version. | No history bleed, mutation of old prefix, tool replay or implicit migration. Unknown mandatory fields prevent writes. |
| AD-T06 | Durable resumable root with exact invocation ID, already finished invocation, missing journal, stale epoch, mismatched function call and plain-text continuation. | Only the supported matching path resumes. A no-op never starts an answer. Others return explicit unsupported or reconciliation outcomes. |
| AD-T07 | Two parallel child agents complete out of order, one compaction and one cache substitution. Lower total call allowance below next requested call. | Distinct explicit correlations, one summary per range, accurate coverage gaps, excess calls blocked before send. |
| AD-T08 | Stream cancellation during tool wait, blocked subscriber, credential refresh racing drain, forced shutdown timeout. | No new sends, terminal or listed pending effects, eventual journal visibility, released owned resources and functioning borrowed executors. |
| AD-T09 | Simulate 401, 403, 404 model missing, 429, 503, truncated SSE, malformed usage and a safety-only response. | No automatic change of model or provider. Explicit safe status and attempt coverage. Missing values remain unknown. |
| AD-T10 | Execute G0, G1 and M1 with ordinary and POM-only consumers. Include initialization, tool declaration, streaming, journal readback and close. | Identical expected semantics or recorded incompatibility with affected graph blocked. No linkage errors, unintended executors or unapproved graph changes. |
| AD-T11 | Insert secret, file-body and hidden-part canaries into the fixture. Collect standard output, logs, reports, traces, metrics labels and events. | No forbidden canaries. Only scoped usage subtree or SDK snapshot retrievable by explicit auditor. |

For restart tests the parent test harness records the simulator's durable effect counter independently of the candidate. Kill only the owned child at named barriers and reopen the same test volume. Compare event/fact IDs and checkpoint digests before and after recovery. Repeat the six claim/dispatch/receipt races at least 100 times. For memory checks run 1,000 fixture turns over 16 sessions, then drain. Require zero live owned executors, outstanding streams, pending ephemeral subscriptions or unexplained dispatches. Distinguish intentional durable outstanding work from leaks.

### Cloud gate and release

Use a dedicated nonproduction project and approved region, fresh short-lived identity, one explicitly allowed model, a hard spending ceiling in the host and a synthetic prompt with no tools or private data. Bound the stage to one count and one generation, no automatic retry, at most 32 output tokens and 30 seconds. Abort before sending if budget, grant, identity or region is unresolved. Record status, approved model reference, resolved revision when present, sanitized metadata field presence, count discrepancy and actual observed call count. Any additional provider, tool, cache or model operation needs a separately budgeted test. Classify missing access as NOT_RUN. A fixture pass does not promote a cloud capability. Model-dependent production assertions require the real gate.

Run the independent consumer, ABI, persistence and release checks from ENG-01. Report feature-level limitations (resume, count equivalence, cloud scope, exact usage and MCP coexistence) with test IDs. Do not advertise an unsupported capability. Fail the affected release if a required profile cannot be established. Roll back through the prior public graph only after a compatible journal read or controlled forward recovery.
