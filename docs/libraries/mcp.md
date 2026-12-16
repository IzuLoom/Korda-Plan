# Build and qualify independent MCP libraries

[Design input 183aa4839fbb90bbab3d85b78ab9291279535c80](https://github.com/IzuLoom/Korda-Design/blob/183aa4839fbb90bbab3d85b78ab9291279535c80/docs/libraries/mcp.md) · H1 candidate · No implementation or publication.

API input · [mcp-core declarations](https://github.com/IzuLoom/Korda-Design/blob/183aa4839fbb90bbab3d85b78ab9291279535c80/docs/api/mcp-core.md) · [mcp-client declarations](https://github.com/IzuLoom/Korda-Design/blob/183aa4839fbb90bbab3d85b78ab9291279535c80/docs/api/mcp-client.md) · [mcp-server declarations](https://github.com/IzuLoom/Korda-Design/blob/183aa4839fbb90bbab3d85b78ab9291279535c80/docs/api/mcp-server.md)

MCP-01 revision 1. Planned candidate. This packet covers three product coordinates and a cross-consumer qualification. No implementation, external account access, merge or publication is authorized. The pinned MCP design is the source of signatures, mapping rules, limits, evidence and fixture profiles. No device, AI or execution adapter is on the critical path.

## Start conditions and ownership

Use the project's wrapper from a clean product checkout. Let `A` equal the literal artifact ID of the lane. All listed paths are under `modules/A/`. The package root is `src/main/java/io/github/izuloom/korda/mcp/` with suffix `client/` or `server/` for the two transport artifacts. Mirror packages under `src/test/java/`, internal names under `internal/`, data under `src/test/resources/mcp/`. One public declaration per matching Java file. Every lane has its own build output, report directory, ports, test identities, HOME and caches. The shared build owner registers project paths, CI scopes and common tasks. Supply requested changes to that owner. Never edit another module.

Begin MC and external transcript authoring independently. Once the core GAV, POM, metadata, main JAR hash and API revision are public on Central, ML and MS can compile independently. No sibling JARs, project substitutions or local Maven fallback. Run each artifact's candidate qualification against an independent external consumer resolving that single candidate and exclusively public dependencies. Reciprocal client/server tests are additional post-publication checks or one candidate against an already public peer. Use official SDK and Inspector counterparts to avoid a circular first release.

## mcp-core

1. **MC-A** owns `build.gradle.kts`, package documentation, all public declarations, API snapshot, README, `ModelTest` and constructor fixtures. Configure a Java library with only the four selected internal Jackson dependencies and NetworkNT from the contract, all locked. Start with validation at value construction and read-only defensive copies. Declare every exception, thread and ownership rule in Javadoc. Prohibit implicit protocol clients, network and classpath scanning.
2. **MC-B** owns `McpValidation` implementation after signature freeze, `internal/JsonLimits`, `internal/SchemaSet`, `internal/ContentChecks` and `ValidationTest`. Configure strict input and token limits before building trees. Compile only offline schemas and reject forbidden vocabulary before passing to the validator. Thread-safe bounded validator cache with 256 entries keyed by exact schema digest. Apply output enforcement to owned and third-party content.
3. **MC-C** owns `src/test/resources/mcp/core/`, `CoreContractTest` and external Java/Kotlin compilation fixtures. Prepare independently. After MC-A and MC-B, execute all cases in the JAR and image consumers. MC-A integrates without changing any public name.

| ID | Setup and action | Observable pass |
| --- | --- | --- |
| MC01 | Identity `d1/u1`, scopes `{read}`, epoch 2. Construct a page with one tool, then clear input scopes and list. Try null Optional, a name of 129 letters and an empty version. | Identity and page unchanged, getters immutable. Null rejected with NPE, malformed values with IAE. |
| MC02 | Echo schema `{"type":"object","properties":{"text":{"type":"string","maxLength":4}},"required":["text"],"additionalProperties":false}`. Validate `{"text":"ok"}`, then `{}`, literal null, five letters, undeclared field, duplicate text keys and trailing input. | First accepted. Every invalid input yields BAD_INPUT and no handler. Error text carries no supplied values. |
| MC03 | Include a network reference, unsupported regex or `x-mcp-header`. Bound a loopback fixture counting requests. Mount 257 valid distinct schemas, revisit first and repeat on 16 threads. | BAD_SCHEMA on all three forbidden inputs and zero requests. Stable validation after eviction, zero cross-schema successes. |
| MC04 | Text block with type image, required structured value absent, 65 blocks, depth 33 and isolated surrogate. Then one matching text block and result `{"text":"ok"}` against the echo schema. | Invalid results rejected with BAD_OUTPUT or rejected earlier by a documented value constructor. Valid result survives a round trip with exact fields. |

## mcp-client

1. **ML-A** owns build, public API, README and `internal/PeerState`, `Deadline`, `SingleCall`. Configure the published Korda core as API and official MCP bundle plus the four selected Jackson artifacts as implementation. Capture resolved versions. Freeze a package-private transport contract returning typed asynchronous operations and separate written/terminal flags. Implement the state machine with a single terminal compare-and-set, monotonic clock and per-peer permit release on every terminal path.
2. **ML-B** owns `internal/modern/`, `ModernClientTest` and modern wire fixtures. Bind explicit mapper and profile to the official asynchronous client and its HTTP and stream builders. Adapt exactly one subscription per operation. Use no convenience cache across users. Include request-scoped metadata, single-page listing, forbidden headers, bounded timeouts and fault classification.
3. **ML-C** owns `internal/legacy/`, `LegacyStreamTransportTest` and legacy fixtures. Use SDK initialize and stock HTTP transport. Implement only SDK stream plumbing for a pre-supervised child. Limit input before JSON conversion, serialize writes, propagate disconnect once, expose version 2025-11-25 only. Exercise cancellation, read EOF and duplicate IDs.
4. **ML-D** owns `internal/ChildLease`, `Partition`, `CursorTable`, `InvocationPolicy`, `ChildLeaseTest` and `CredentialIsolationTest`. After ML-A signatures, implement beside ML-B and ML-C. Use fake supervisor events first and then a separate controlled echo process. Verify arguments and environment via synthetic canary names. ML-A assembles the client, owns `ClientAcceptanceTest` and runs the joined cases.

| ID | Stimulus | Oracle |
| --- | --- | --- |
| ML01 | Trace one modern discovery, list page and echo call. Repeat with legacy initialization. Send a wrong revision to each separately. | Modern has per-request profile, zero initialize. Legacy initialize precedes initialized and list. Mismatch closes without fallback, child and request tables empty. |
| ML02 | Block 16 calls at the server. Submit a 17th. Send progress 1 through 10 without demand, then request one. Race completion with two cancels and a deadline at a barrier 100 times. | 17th REFUSED before write. Latest pending progress 10. No second send, one terminal value, at most one cancel, no permit leak. |
| ML03 | Authenticated fixture receives one invocation and closes the socket before response. Repeat with pre-connect refusal, 401, cross-origin redirect and a repeated cursor. | Lost reply UNKNOWN, pre-connect refusal has zero starts. No credential replay, redirect blocked, cursor loop fails BAD_CURSOR. Count requests per endpoint. |
| ML04 | Child writes 1 MiB stderr, then a valid line. Next fixture emits one oversized unterminated frame and a third ignores stdin EOF. Test missing supervisor. | First responds, retained diagnostics ≤8192 bytes. Other children bounded and reaped, no stdout contamination. Missing supervisor launches nothing. Mark failed cleanup as failed qualification. |
| ML05 | List resources and prompts. Read `korda:sample` yielding `sample` and get `welcome` with `name=A` yielding user text `Hi A`. Revoke epoch after listing. Send an input-required outcome. | First two values agree with contract. Revoked reads and old cursors refused, no second-round response and no implicit external reads. |
| ML06 | A fake peer returns page one. Insert an invalidation before page two, then replace the peer with identical tool names. Repeat with a silent changed schema on the second scan and a grant callback paused across invalidation. | Tokens rotate on each observed change. No partial binding survives. Crossed cursors yield BAD_CURSOR. The two-argument call with the old token yields REFUSED and zero invocation writes. A fresh stable traversal succeeds. |

## mcp-server

1. **MS-A** owns build files, API, README, `internal/Registry`, `DirectoryPage`, `Dispatch` and `DirectoryTest`. Use the published core, SDK 2.2.1, four selected Jackson artifacts and compile-only Servlet API exactly as designed. Implement immutable snapshot replacement and entry leases, cursor partitioning, idempotent removal, grant checks, audit before effect, capacity and output validation.
2. **MS-B** owns `internal/modern/` and `ModernServerTest`. Wire the official request manager and async repositories including list and find. Ensure no client-provided identity path. Use SDK schema validation and a bounded final error mapping. Assert private zero TTL for protected lists and recheck before disclosure.
3. **MS-C** owns `internal/legacy/` and `LegacyServerTest`. Fit one filtered catalog into a legacy profile, isolate resource and prompt registration by authorization partition and enforce the same handler guard. Implement exact session binding, expiry and drain. Start MS-B and MS-C concurrently after MS-A declarations.
4. **MS-D** owns `ServletMount` implementation, `internal/http/`, `internal/stdio/`, `HttpBoundaryTest` and `StdioBoundaryTest`. Register only the exact selected paths and endpoint lifecycle hooks. Reject unverified requests before decoding. MS-A integrates these paths with `McpGateway`. Test a host-injected route and a deliberately malicious return value without adding a production client dependency.

| ID | Fixture and procedure | Acceptance |
| --- | --- | --- |
| MS01 | Give A the aliases `aa` and `bb`, B only `bb`. Barrier-start 32 repeated concurrent list requests per identity for 100 rounds in each profile. Invoke hidden `aa` as B and a missing name as B. | Exact ordered lists, no leak or shared result. Same sanitized error for both B requests and zero handler starts. |
| MS02 | Modern list of 65 aliases. Reuse page 1 cursor as B, then at 61 seconds and after a registration change. Try the same size on legacy. | Modern 64+1 when unchanged, BAD_CURSOR for each incompatible use. Legacy refuses over-capacity catalog. |
| MS03 | Register echo with MC02 schema. Invoke unchanged, omit a required argument, return incompatible structured content and throw with a canary secret. | Success text ok. Input error gives tool error and no dispatch. Output error gives -32603. No secret on wire, in logs or metric labels. |
| MS04 | Exercise expired and wrong-audience access, absent credentials, disallowed Origin, wrong Host, legacy session reuse by B, and mirrored name mismatch. | HTTP authentication or ingress denial, zero dispatches. Valid authenticated request passes separately. |
| MS05 | Hold a leased invocation, unregister twice, register a new handler under the same name, close the old registration and drain. | Removal true then false, old close preserves replacement, newly dispatched request uses the new key, old result verified against its lease. No accepting work after drain. |
| MS06 | Send modern design example, then malformed envelope, duplicate in-flight ID, notification, missing argument, null argument, prohibited content and unknown method. | Only allowed call reaches handler. Assert specified protocol/tool distinction, zero notification replies, all permits reclaimed. |

## Joined verification

Use isolated consumer fixtures in each lane under `src/test/consumers/`. Test classes matching the case IDs must record expected and observed values. A skipped or unobserved case fails its gate. Use `gradlew.bat` on Windows.

```bash
./gradlew :mcp-core:check
./gradlew :mcp-core:nativeTest
./gradlew :mcp-client:check :mcp-server:check --parallel
./gradlew :mcp-client:nativeTest :mcp-server:nativeTest --parallel
./gradlew :mcp-client:dependencyInsight --dependency io.modelcontextprotocol.sdk --configuration runtimeClasspath
./gradlew :mcp-server:dependencyInsight --dependency jackson --configuration runtimeClasspath
```

* **MX01, dependency check.** Execute the applicable lines independently when their public inputs exist. Compare Maven and Gradle runtime trees, require one SDK patch and one provider per process, no hidden full-stack components, no Servlet requirement for stdio. Check no Korda production dependency on sibling source or credentials. Record code, candidate and graph digests.
* **MX02, external protocol check.** Stage the minimal Java echo server in a disposable host home. Produce executable launcher `$ECHO_SERVER` that selects the profile from its sole argument. Use a locked installation of [Inspector 2.19.0 CLI](https://github.com/modelcontextprotocol/inspector/blob/e2a07b2019bc885bc5a36b4a13eb3b37a0d87b0a/clients/cli/README.md), Node 26.13.1, no live tokens. The inspected registry tarball SHA-512 base64 is `ayxixjyC/fkoFxtjEyeZKpzutDx1sUhb3MGlUxg0VOIoxodlLYHg+U3cbwEbjH9AfTCDBuepoduoSPqS8xMmUw==`. Pin transitive lock before installing. Use `$INSPECTOR` for its absolute launcher path. In both runs assert exit 0, exact echo advertisement and one returned text block with text ok. Repeat over HTTPS with the corresponding explicitly profiled synthetic protected endpoint. An unsupported Inspector combination blocks that assertion. Retain separate SDK transcript proof.

```bash
set -eu
for era in modern legacy; do
  "$INSPECTOR" --cli "$ECHO_SERVER" "$era" -- --protocol-era "$era" --method tools/list --format json --connect-timeout 5000
  "$INSPECTOR" --cli "$ECHO_SERVER" "$era" -- --protocol-era "$era" --method tools/call --tool-name echo --tool-arg text=ok --format json --connect-timeout 5000
done
```

* **MX03, native and lifetime.** In independent JVM and Native Image processes repeat all relevant IDs, including HTTPS trust checks, malformed input, mapper lookup, Servlet mounting, legacy and modern stop. Use exact reachability metadata under `src/main/resources/META-INF/native-image/io.github.izuloom.korda/A/`. Validate with no fallback and missing-registration failures enabled. Repeat connect, call and drain 100 times. Assert no child, owned session, subscription or active call remains, no monotonic live descriptor growth after quiescence and no host secrets in the image. Record matching host and image hashes. Full-stack AI compatibility is a separate gate.
* **MX04, interoperability.** After first independent publications run public-client to public-server on two processes with no checkout. Verify alias collisions, credentials, scoped filtering, losing a reply and post-revocation calls. Record ChatGPT remote, Codex stdio/HTTP and Gemini CLI as separate optional external integrations, version and entitlement scoped. Require separate authorization for external accounts. No result implies another platform works.
* **MX05, Jackson parity.** For each artifact, publish a candidate to its isolated target-only repository, resolve externally with Maven, Gradle metadata and Gradle POM-only mode and inspect both compile and runtime graphs. In the Maven fixture run `mvn dependency:tree -Dverbose` using the host-pinned dependency plugin. In each Gradle consumer run `./gradlew dependencies --configuration runtimeClasspath` and `./gradlew dependencyInsight --dependency jackson --configuration runtimeClasspath`. Assert the runtime selects exactly the four Design rows at 3.2.1/2.22, each once with identical JAR hashes and zero stale copies. Record SDK requests 3.1.9/2.21 separately from effective selections. Check the complete SDK routing, schema, metadata and error paths on JVM and Native Image. Mutate the isolated consumer to choose databind 3.1.9 then annotations 2.21 separately. Require a version mismatch failure before launch even when compilation succeeds. A missing or skipped resolver blocks release.

Stop affected promotion on an authorization leak, second effect, ambiguous retry, missing profile, native-only difference, absent consumer or unresolved dependency. Quarantine that candidate, preserve sanitized evidence and re-run from the earliest changed owner. Keep unrelated lanes moving. Hand off exact GAVs, resolved hashes, SDK/JSON versions, observed profiles and unresolved gates in the canonical record.
