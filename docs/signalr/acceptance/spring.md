# Spring host and application acceptance

These future Korda runs qualify the packaged adapter against the assigned SR-SPRING, SR-API, SR-HTTP, SR-RUN, SR-ACK and SR-LAB revisions. Keep the [protocol fixtures](protocol.md) and [application routes and clients](interop.md) identical across hosts. The standalone Servlet probe in Design establishes feasibility only. Record product execution separately.

## SR-S01 · Plain MVC, Boot and independent consumers

Cover SPR-01 with JUnit Jupiter and Platform Launcher from BOM 6.1.3. From the Korda root run the module tests first or in parallel with publication. For host tests reuse the absolute read-only `RUN` manifest prepared once in SR-P01. Give each concurrent process separate writable work, output and cache directories. SR-MVC supplies the adapter assertions, SR-HOST the independent application trials and SR-ACCEPT the complete cross-client comparison. Report unfinished integration rows separately until each consumer has the required inputs.

```sh
./gradlew :signalr-spring:test --rerun-tasks --no-build-cache
./gradlew :signalr-lab:hostTest "-PsrRun=$RUN" --rerun-tasks --no-build-cache
```

Compile with `--release 27` on JDK 27. Create two standalone Gradle consumers under `tests/signalr/spring-host/`. Each declares only the adapter from Korda. Resolve both `io.github.izuloom.korda:signalr` and `io.github.izuloom.korda:signalr-spring` at the exact manifest version exclusively from its sealed repository. Compare resolved and actually loaded JAR hashes before testing. Reject project substitution, duplicate API providers, application classes in either library and imports of Korda internals. Rehash the publication after each run. The following are distinct process classpaths.

| Consumer | Bootstrap and controls |
| --- | --- |
| `mvc/` | Use Framework MVC and WebSocket 7.1.0, embedded Tomcat core and WebSocket 11.0.27, a Servlet 6.1 and Jakarta WebSocket 2.2 container, `WsSci` and async `DispatcherServlet` mapped to `/`. Import `SignalRMvcConfiguration` into an existing `@EnableWebMvc` app. Assert Boot classes cannot load. Run again with no Security dependency. |
| `boot/` | Use Boot 4.2.0 with `spring-boot-starter-websocket` and normal servlet auto-configuration. Do not explicitly import MVC configuration in the automatic case. Inspect the packaged `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` for the sole adapter entry `io.github.izuloom.korda.signalr.spring.SignalRAutoConfiguration`. Run the secured variant with `spring-boot-starter-security`. |
| Both | Check the actual Framework, Tomcat and Jackson Core 3.1.8 versions, plus Security 7.2.0 when enabled. Install the same SR-I01 beans and a host resolver. Bind ephemeral loopback ports and verify the challenged readiness record, actual process runtime and host mode before sending traffic. |

Run each context variant in isolation. Assert the bean counts, exact handler and owning context, routes, startup result and resource delta. A startup failure must be caused by the intended condition. Fail on unrelated linkage errors.

1. With one endpoint, then several registered in reverse order, require one `signalRServer`, one `signalRHandlerMapping` of order −1, sorted endpoint registration and one owner for each pool. Publish through the injected server and observe delivery on the previously established socket. Repeat at the root and under context `/app`. Check exact hub, negotiate and enabled refresh paths before wildcard and static handlers. Unrelated MVC endpoints keep their original behavior.
2. Without endpoints Boot backs off. Explicit import without endpoints fails. Check Boot disabled via `korda.signalr.enabled=false`, non-servlet context, missing required classes in filtered contexts, explicit import with the switch off, manual configuration alongside Boot and a user-supplied server. Assert no duplicate registration or workers. A user server keeps its own wiring and survives adapter destruction. Remove the Jakarta WebSocket classes and, separately, the server container attribute. Require successful HTTP startup, no advertised WS, explicit upgrade 404 and usable LP and SSE.
3. Reject duplicate paths, an endpoint under a reserved child path, an exact MVC mapping collision, conflicting bean names and multiple beans of each optional options, security or resolver type. Test missing resolver, explicit anonymous admission and denial independently. Reject query credentials enabled without a custom resolver. Disable bean replacement. Demand reverse-order cleanup even on partial initialization.
4. Verify owned application pool size `max(2,min(32,availableProcessors))` with queue 1,024, two scheduler threads and eight I/O threads with queue 256. Saturate each bounded queue behind barriers. Require rejection without caller execution, 503 before commitment or abort after commitment. During pending POST, poll, stream, socket send and detached recovery close the context twice. Stop admissions, observe one shutdown, allow 30 s for shutdown and five more total for pool termination. In a controlled module test inject an unresponsive worker and require forced cleanup and a reported failure. Keep this lifecycle clock separate from the lab process-stop deadline. Check host filters, executors and unrelated routes remain unaffected while the host is live.

Attempt to substitute an incorrect host role, PID and challenge before test traffic. Reject each even if an Echo call would succeed. Run both consumers on Linux x64 with the same JDK 27 as the producer. Execute SR-S02 and the full SR-I01 through SR-I12 matrix on each host. Include both official clients over WS JSON and WS MessagePack with Echo, streaming, denied authentication and orderly shutdown. Bind the results of the interop selectors to the same manifest. Context tests alone cannot satisfy the client rows.

## SR-S02 · Servlet I/O, WebSocket and security boundaries

Exercise SPR-02, SPR-03 and SPR-05 with the SR-S01 selectors. Pair deterministic listener and clock tests inside the adapter module with real Tomcat TCP and TLS trials through the raw lab peer. Keep real external consumers on public APIs. Instrument request generations, listener registrations, thread ownership, admitted bytes, response commitment, terminal callbacks and released resources. Assert each SR-HTTP case HTTP-01 through HTTP-11 against [SR-P07 through SR-P11](protocol.md). Preserve protocol errors, statuses, bodies, media types and byte order exactly.

1. **Dispatch.** Force WS and LP with JSON and MessagePack and SSE with JSON. Refuse binary SSE. Exercise negotiate 0 and 1, direct WS, fallback, split handshake, coalesced first invocation, duplex streams, cancellation, reverse results and group delivery. Use a relay to cut an eligible v2 socket, then verify the replacement Sequence, ordered replay, same ID and one lifecycle. Repeat without eligibility and verify retirement. Cross-check original bytes with independent Microsoft readers.
2. **Async HTTP.** Require async-enabled filters and servlet. Verify a single `startAsync` with timeout zero, listener registration before admission and re-registration on a new async cycle. Control input and output readiness independently. At each false boundary count zero further reads or writes. Resume at the saved offset, signal new queued output while ready, stall the flush and verify its stage stays pending. Inject timeout, error, disconnect and completion in competing orders. Require one final response or abort, one context completion and no recycled request access. Reject compressed or ambiguous bodies. Compare fixed length and chunked bodies at 65,536 and 65,537 bytes. Oversize gives empty 413 with no admitted prefix. Exercise one active POST, 16 waiting and one excess yielding 503.
3. **Read timeout.** With an authenticated SSE or LP session, POST the first half of a framed Counted call as a chunk, leave the body open and queue a valid successor. Start the read clock at the active permit. At 9,999 ms require no timeout. At 10,000 ms require one `Exchange.cancelRead()`, a cancelled pending stage, zero admitted bytes, one released permit and empty 408 before completing the writable exchange. Force late EOF, data and error callbacks after the successor begins. Only the successor can invoke its method. Repeat after commitment and require abort without a second status. Run the ten-second stall over the network as well. Test a control that finishes just before expiry.
4. **Half-duplex.** Capture the first flushed SSE comment, each complete event and final EOF. Compare every CR, LF, blank line and record separator. No second serializer, buffering or compression. Check LP initial empty 200, handshake before the next poll, binary data, 90 s empty wait, overlap before and after claim, aborted winner and DELETE. A 204 has no entity or length. Execute both final-read cases in SR-P08, including a 15 s unclaimed deadline, one authorized reader, a separate 10 s send deadline and no second delivery after abort.
5. **Upgrade refusal.** Send raw HTTP/1.1 requests with valid auth and vary one prerequisite at a time. Use a valid version 13 request with a fresh base64-encoded 16-byte key as control. Malformed WS markers or simultaneous SSE and WS give empty 400. Changing the authenticated owner gives 403 and `The user associated with this connection changed.` An unknown private token gives 404 and `No Connection with that ID`. Duplicate ordinary attachment gives empty 409. Compare nonempty UTF-8 plain text without a trailing newline. Check no 200 fallback, no upgrade, no lost current reader or leaked claim. A refusal via `Exchange.start` enters async mode on the request thread before installing a body listener. A pre-engine synchronous rejection uses no listener. An unrelated h2c offer stays HTTP. Follow every negative with a valid upgrade.
6. **Socket ownership.** On successful 101 require synchronous container upgrade on the original request thread without Servlet async. Check the per-request endpoint, origin recheck, no negotiated compression or subprotocol and safe reentrant open. Fragment text across a surrogate pair and binary across a length prefix. Mutate the borrowed storage after return. Reject an unfinished surrogate. Verify one async send at a time, a 10 s stalled-send failure, 5 s close grace and stale callback isolation. Fail upgrade before commitment and again after switching protocols. No second HTTP status after commitment.
7. **Security.** Run real host filters ahead of the mapping. Test bad issuer, audience, signature, expiry and missing credentials (401), resolver exception (sanitized 500), denied connection (403) and denied invocation (Hub error before binding). Assert one resolver call on the original thread for each valid admission. Clear thread-local identity before worker dispatch. Try a different subject, tenant, issuer and user routing key on every transport. Verify the rightful owner still receives data. Run explicit and implicit refresh, stale expiry, policy denial, permission change and detached expiry per SR-P09. Assert the correct principal revision at each admitted handler.
8. **Browser boundary.** Reject encoded separators, traversal, duplicate reserved parameters, multiple credentials and malformed escapes before allocation. Check trusted and spoofed forwarding, missing Origin, exact allowlist, default denial, hostile origin and failed WS origin recheck. For valid preflight require 204, exact origin, allowed method, requested permitted headers and all three Vary dimensions without connection lookup. Deny forbidden methods or headers and missing cookie CSRF proof on POST or DELETE with 403. Permit one query credential only on enabled TLS browser WS or SSE GET. Reject an empty, repeated, competing or disallowed credential. Search response bodies, logs, proxy records, metrics and exception text for distinct canaries. Fail any exposure or unauthorized dispatch.

Use SR-LAB deadlines and separate deterministic boundary checks from elapsed network time. Bind each row to the client, server, JDK, scenario and manifest. Require a nonempty exact roster, successful negative controls, no unexpected skips and no residual claims, readers, threads, subscriptions or owned processes. Record the first divergence and all attempts.

## SR-S03 · Optional Boot AOT and GraalVM Native Image

SPR-04 is separate from mandatory JVM qualification. Use Maven 3.10.2 and validate its distribution against `mavenSha256` in `gradle/libs.versions.toml`. For this optional strategy use a standalone Maven Boot application under `tests/signalr/native/` with the same endpoint, filter and resolver configuration as SR-S01. Launch from Korda with the existing manifest.

```sh
./gradlew :signalr-lab:nativeTest "-PsrRun=$RUN" --rerun-tasks --no-build-cache
```

Use two isolated copies of the same host sources and POM. Pin the
[Boot starter parent 4.2.0](https://repo.maven.apache.org/maven2/org/springframework/boot/spring-boot-starter-parent/4.2.0/spring-boot-starter-parent-4.2.0.pom).
Set `java.version` and `maven.compiler.release` to 27. Declare
`spring-boot-maven-plugin:4.2.0` and set the final name to `signalr-host`.
Use the sealed file repository and candidate version from SR-G01. Recheck
dependency provenance and hashes before each compilation. Each trial gets
its own clean Maven repository `M2`, private `SETTINGS`, loopback port,
challenge and process tree. Stop and reap each host after its tests.

### JVM AOT

Run on the same stock JDK 27 as SR-S01, even if Native Image is unavailable.
Add a local `jvm-aot` Maven profile that binds the Boot plugin's
[`process-aot` goal](https://docs.spring.io/spring-boot/4.2/maven-plugin/aot.html)
and uses the parent's `repackage` execution. Keep native tooling out of this profile.

```sh
mvn -v
mvn -B -s "$SETTINGS" "-Dmaven.repo.local=$M2" -Pjvm-aot clean package
java -Dspring.aot.enabled=true -jar target/signalr-host.jar
```

Check that `process-aot` ran. Inspect generated initializers, bean registrations,
proxy and resource hints. Require `AotDetector.useGeneratedArtifacts()` in
the running process. Build distinct enabled and disabled contexts with
properties fixed at processing time. Verify the disabled build exposes no
SignalR routes. Limit added runtime hints to observed members, proxies and
resources. Reject blanket reflection and fallback to ordinary startup.

### Native Image

Require a [GraalVM distribution](https://www.graalvm.org/downloads/) for
JDK 27 capable of consuming the sealed 71.0 classes. If unavailable, record
only this trial as `not_run`. Never recompile either library for another JDK.
Set the native process tree's `JAVA_HOME` and `PATH` to that distribution.
Use the parent's `native` profile, declare
`org.graalvm.buildtools:native-maven-plugin:1.1.18` in that profile alone
and set the image name to `signalr-host`. Record GraalVM, native-image, C
compiler, linker, OS, architecture, resources and reachability metadata.

```sh
mvn -v
native-image --version
mvn -B -s "$SETTINGS" "-Dmaven.repo.local=$M2" -Pnative clean native:compile
./target/signalr-host
```

Verify the [local executable](https://docs.spring.io/spring-boot/4.2/how-to/native-image/developing-your-first-application.html)
by PID, file identity and `NativeDetector.inNativeImage()`. Bind the binary
size and SHA-256 to the build-time library digests since runtime JAR URLs
may be absent.

### Separate verdicts

On each enabled AOT or native process repeat the real SR-S02 transport,
security, refusal, timeout, recovery and shutdown cases with both official
clients and the raw peer. Compare with the matching ordinary JVM host.
Compilation, hints and readiness alone never satisfy SPR-04. For each mode
record `passed`, `failed` for a tested mismatch, or `not_run` with the exact
missing prerequisite, setup failure and retry command. Neither optional
result changes the mandatory JVM verdict.
