# Wire compatibility and hostile input

SR-P01 through SR-P12 are future acceptance cases for the Korda implementation. Inputs are the assigned Design revisions of SR-WIRE, SR-HTTP, SR-ACK, SR-RUN and SR-LAB, plus [.NET v11.0.1 at eaa350d1b3433cb72cdc1c80529274914e73374e](https://github.com/dotnet/aspnetcore/tree/eaa350d1b3433cb72cdc1c80529274914e73374e/src/SignalR). All upstream paths below start at `src/SignalR/`. All product paths start at the Korda root. ORACLE owns `tests/signalr/vectors/`. DRIVER owns `tests/signalr/raw/`. Module owners run the resulting fixtures against their real APIs. The [external consumer](interop.md) independently checks behavior through sockets.

## SR-P01 · Freeze an independent test inventory

**Source stage.** Before either product publication exists, ORACLE can run
the following independent path. Set UPSTREAM to the verified checkout and
use the same source manifest and checked-in NuGet locks as the later run.
The ORACLE-owned `dotnet/Codec` project implements the codec command shared
with Driver. It uses public Microsoft types and has no project reference
to Driver, any Spring host or any candidate. Check source keys, byte lengths,
body hashes, binding declarations, successful and expected-error cases and
the F01–F16 paired wire probes. Print the observed count by family. A
missing or extra row, changed hash or wrong disposition returns nonzero.

```sh
set -eu
test "$(git -C "$UPSTREAM" rev-parse HEAD)" = eaa350d1b3433cb72cdc1c80529274914e73374e
(
  cd tests/signalr/dotnet
  dotnet restore Codec/Codec.csproj --locked-mode
  dotnet run --project Codec/Codec.csproj --no-restore -- verify --source "$UPSTREAM" --inventory ../vectors
  dotnet restore ReferenceHost/ReferenceHost.csproj --locked-mode
  dotnet build ReferenceHost/ReferenceHost.csproj --no-restore
)
```

**Product stage.** Use an immutable source checkout and a private run tree outside every repository. From the Korda root, export `UPSTREAM` pointing to that checkout and set `RUN` to the absolute path of the SR-LAB run manifest. The following commands specify the future lab interface. Use the wrapper and a separate output root for each host. The shared producer runs prepareRun exactly once for a new manifest. All readers reuse that manifest and omit the producer command. verifyVectors checks the data without a running Spring server. protocolTest exercises the implementations with the selected candidate inputs.

```sh
set -eu
test "$(git -C "$UPSTREAM" rev-parse HEAD)" = eaa350d1b3433cb72cdc1c80529274914e73374e
git -C "$UPSTREAM" ls-tree -r HEAD -- src/SignalR/common src/SignalR/server src/SignalR/clients
./gradlew :signalr-lab:warmInputs
./gradlew --offline :signalr-lab:prepareRun "-PsrRun=$RUN" --no-build-cache --rerun-tasks
./gradlew :signalr-lab:verifyVectors "-PsrRun=$RUN" --no-build-cache --rerun-tasks
./gradlew :signalr-lab:protocolTest "-PsrRun=$RUN" --no-build-cache --rerun-tasks
```

Before staging, read the pinned blobs with `git show <commit>:src/SignalR/<path>`. Abort on a missing object or fingerprint mismatch. Read `docs/specs/HubProtocol.md` and `docs/specs/TransportProtocols.md` with the tests. Build a reviewed, independent table of source keys under `vectors/`. Use the file, containing type, method, data provider, row name or one-based inline ordinal, direction, protocol and options. Retain a blob ID and source range per row. Enumerate inherited tests and active data rows. Exclude comments and keep disabled upstream examples visible as provenance only. Preserve different cases with identical bytes. Do not commit a source checkout, copied test assembly or generated evidence.

Generate deterministic fixtures from the reviewed inputs. Record the unframed octets, complete framed octets, declared binding types, expected consumed length, remainder, semantic fields with presence bits, outcome, dispatch count and follow-up action. Record UTF-8 lengths and SHA-256 for both byte strings. One reviewer matches each input and assertion to the upstream source. Independently reproduce valid encodings with the pinned Microsoft codecs in the lab driver. A changed candidate must never regenerate its expected outputs.

| Pinned source under `common/` | Required extraction |
| --- | --- |
| `SignalR.Common/test/Internal/Formatters/{Text,Binary}Message{Formatter,Parser}Tests.cs` | All inline rows, multiple messages, partial suffixes, size prefixes and round trips. Add a reproducible seeded version of random cases. |
| `SignalR.Common/test/Internal/Protocol/HandshakeProtocolTests.cs` | Request and response rows, segment-per-byte tests and incomplete request. Keep syntactic parsing separate from protocol selection. |
| `SignalR.Common/test/Internal/Protocol/JsonHubProtocolTestsBase.cs` and `JsonHubProtocolTests.cs` | 55 ProtocolTestData, 6 OutOfOrderJsonTestData, 5 CustomProtocolTestData, 14 MessageSizeData and 5 ClientResultData entries. Also extract InvalidMessages, CustomInvalidMessages, ArgumentBindingErrors and the standalone tests for nesting, extra properties, default values, UTC, unknown and wrong-type results. |
| `SignalR.Common/test/Internal/Protocol/MessagePackHubProtocolTestBase.cs` and `MessagePackHubProtocolTests.cs` | 33 BaseTestData, 20 TestData, 36 BaseInvalidPayloads, 10 ArgumentBindingErrors, 14 MessageSizeData and 3 ClientResultData entries. Include the extra-field, partial, deep-skip, UTC/offset and typed-result tests. Base64 baselines represent payloads before framing. |
| `Http.Connections/test/NegotiateProtocolTests.cs`, `HttpConnectionDispatcherTests.cs` and `HttpConnectionDispatcherTests.AuthenticationRefresh.cs` | Both negotiation versions, failures, advertisement, endpoint ownership, concurrent transport use, identity transitions and expiry. Trace the public HTTP outcome separately from unit assertions on the dispatcher. |
| `Http.Connections/test/{WebSockets,LongPolling,ServerSentEvents,ServerSentEventsMessageFormatter}Tests.cs` | Actual content, first response, formatting, segmented sends, termination, cancellation, backpressure and timeouts. |

Resolve the JSON and MessagePack fixtures against the corresponding `TestBinder.cs`, `CustomObject.cs` and `TestHubMessageEqualityComparer.cs` in the same Protocol directory. Mirror wire-visible type choices such as integer width, nullability and property casing. Track CLR-only construction or serializer internals in a source disposition column. Test their observable payload separately. An unsupported required shape blocks the corresponding claim. Run the official reader on Java output and the Java reader on official output. A round trip through one implementation alone cannot close either direction.

Bind SR-WIRE W01–W12 to the same inventory. From Design `docs/signalr/research/wire-cases.md` freeze F01–F16 separately from upstream data rows. Require exact output bytes for all 32 encodings and test all 666 JSON and 141 binary proper prefixes including empty input. For each complete record append F12, require two successive reads and finish on a clean boundary. Test type 99 before F12 in both formats. The upstream decoder can return false while consuming an unknown record. Java must report a skip and continue without scheduling an invocation. A protocol codec check cannot establish that its peer supports dispatching every decoded type.

## SR-P02 · Framing across arbitrary delivery boundaries

Use raw byte slices with guard bytes outside the visible range. Feed each small fixture whole, byte by byte, at every two-part cut including empty edges, and followed by a complete Ping and a partial third record. On incomplete input preserve every byte needed to resume. At a complete boundary consume exactly one record. After supplying the suffix, recover the next record exactly once.

* For text use a single byte `1e` as the separator. Exercise empty content, CR, LF, CRLF, embedded escaped `\u001e`, Chinese and a four-byte scalar split inside its encoding. An empty framed payload parses at the framing layer and fails as a Hub object. An escaped separator inside a JSON value remains data. Truncation at EOF cannot produce a successful invocation.
* For binary run payload lengths 0, 1, 127, 128, 16383 and 16384 with ascending byte values modulo 256. Expected prefixes in hex are `00`, `01`, `7f`, `80 01`, `ff 7f` and `80 80 01`. Also check prefix arithmetic at 2^21 and 2^28 without allocating those payloads. The upstream framing parser leaves `80`, `04 ab cd ef` and `ff ff ff ff 07` without their remaining bytes incomplete. The bounded Java reader must reject the last length as soon as it is known to exceed the configured budget. Reject `80 80 80 80 08`, five `ff` bytes and six `ff` bytes. Never allocate from a claimed length alone. Exercise the host limit independently in SR-P11.

## SR-P03 · Handshake and protocol selection

Use `server/SignalR/test/Microsoft.AspNetCore.SignalR.Tests/HubConnectionHandlerTests.cs` for all handshake cases, especially `SendingHandshakeRequestAndInvocationInSamePayloadParsesHandshakeAndInvocation`. Send UTF-8 JSON plus `1e` even for MessagePack. For each supported pair submit `{"protocol":"json","version":1}` with the appropriate name and integer version, splitting the request in three, then coalescing it with the first Echo. Require one success object without an error, terminated by `1e`, before the encoded result. Validate versions 1 and 2. Exercise mixed-case protocol names and escaped property names. A v1 handshake cannot activate replay.

Use `42` before and after the separator, a missing field, null protocol, string version, unknown protocol, version 3 and MessagePack over SSE. Require no early answer for incomplete bytes. A complete unsupported handshake produces an error and zero calls. Exercise a response with no error, a string error, null error and non-object roots against the official client in isolation. For duplicate protocol/version fields and adjacent objects inside a single record, record the official parser's last-property and first-object observations separately. The pinned codecs also compare the version against an upper limit of 2. Exercise 0 and −1 as explicit edge probes. Require Java to reject duplicate fields, multiple roots and nonpositive versions. Require exactly `7b 7d 1e` on Java success. Report the input and both verdicts, and block unexplained drift.

## SR-P04 · JSON envelopes

Exercise all types 1 through 9 in the extracted data. Count delimiters and compare each upstream size fixture including its separator. Ping occupies 11 bytes. Check `{"type":1,"invocationId":"123","target":"Target","arguments":[1,"Foo"]}` against the typed target, then place arguments before target and type last. Preserve case, sequence, nulls, empty arrays, absent stream IDs and string headers containing escaped newlines. Unknown extension members must leave the known values unchanged. Compare the UTC timestamp with the same characters bound as a string. Round-trip byte array 01 02 03 as `AQID`.

Test omission of each required field, numeric invocation IDs, non-string header values, non-array arguments, malformed nesting, truncated input with separator, missing item, missing sequenceId, boolean or string sequenceId and a Completion with both error and result. Require structural failure and zero target effects. For a valid typed envelope with wrong argument count or wrong argument type, check the binding outcome in SR-P06 separately. A present null result, an omitted result and a string error are three distinct completions.

## SR-P05 · MessagePack envelopes

Decode every baseline and prefix it once. Compare field count, position, map key/value types, array order, binary vs text, signed integers, floating-point width, nulls, empty stream lists and optional fields. As sent on the wire, Ping is `02 91 06`, Ack(42) is `03 92 08 2a`, Sequence(146) is `04 92 09 cc 92`. Verify Completion kind 1 with an error, 2 with no payload and 3 with a result including nil. Check the legacy array layouts defined in SR-WIRE and the two trailing fields in `ParseMessageWithExtraData`. The following frame must remain intact.

Run all 36 invalid rows as structural errors. The official one-string binder treats all ten argument rows as binding failures. On Java distinguish missing and non-array arguments (invalid envelopes) from valid arrays with wrong arity or type (binding failures). Include invalid map headers, empty or absent IDs where required, non-integer message type, result kind 42, a missing error payload and null sequence ID. Test `05 01` before finishing the frame. In a codec-only isolated process reproduce `SkipResult_WithDeeplyNestedStructure` with an unknown completion ID and 100,000 nested one-element arrays ending in nil. The Microsoft skip path consumes the frame. Assert bounded memory and stack, no result delivery and the SR-WIRE limit outcome on Java. In the ordinary 32 KiB server profile the size gate applies first.

Replay `82 00 91 06`, `03 91 06 00` and `07 95 03 80 a1 69 02 c0`. Java must refuse the redundant length group, extra root byte and extra void-completion slot respectively. Confirm `04 93 06 c3 01` still decodes as a Ping with two bounded extension fields. Never discard a known trailing field solely because it arrived in a later fragment.

## SR-P06 · Binding, direction and correlation

Run the following in both encodings. Track each stream ID separately from its parent invocation ID.

| Direction | Exercise | Decisive observation |
| --- | --- | --- |
| Client to server | Invoke Echo with and without an ID, request Stream with a fresh ID, then cancel the active stream | One invocation each, only the addressed call and stream receive their completions. A late cancel cannot affect the next stream. |
| Server to client | Push Echo, then request a result from Calculate. Return a value, an error, a wrong type, an unsolicited ID and a duplicate in separate trials | Push has no pending result. Only the correct outstanding call can complete once. Wrong type faults that call. No result may cross connections. |
| Both ways | StreamItem + Completion for download and upload, including an empty stream, an upload error, a missing or duplicated stream ID and a type mismatch | No item can attach to a different invocation. Preserve ordered prefixes and terminal state. Reuse a stream ID only after its owner releases it. |
| Control | Ping, Close with and without error and reconnect flag, Ack and Sequence with replay on and off | No application dispatch. Preserve the close decision. Unsolicited replay controls cannot create replay state. |

Distinguish corrupt envelopes from recoverable failures. After an unknown method, a typed mismatch or an unexpected client result, send a known Echo on the same usable connection. Require the correct response, no stale callback and no extra invocation. For a terminal parse failure observe closure and reject dispatch of a valid suffix. Follow `HubConnectionHandlerTests.cs` for duplicate upload IDs and connection cleanup.

## SR-P07 · Negotiate and bind the transport

Send POST to `/default/negotiate` with an omitted version and with each of 0, 1, 2, −1 (ASCII minus) and x as `negotiateVersion` in separate requests. With minimum zero, omission and 0 use the public ID as the transport key. Version 1 returns a distinct private connectionToken. Version 2 clamps to 1. Invalid or below-minimum values produce HTTP 200 with a negotiation error and no allocated connection. Repeat omission on the Microsoft host configured with minimum 1. Parse success and error bodies with the Microsoft reader. Check unsupported method 405, legacy ASP.NET response rejection, missing token for v1, missing transport name and missing transfer formats.

With every transport enabled expect WebSockets and LongPolling to offer Text and Binary, and ServerSentEvents only Text. Assert advertised order against the reference. On the Microsoft host disable one transport at a time and check absence plus 404 on forced use. On Java use a scripted public SPI exchange with `TransportRequest.webSocketAvailable=false` to check omission of WS. The public endpoint builder has no per-transport switch. Vary both the server stateful option and the client request flag. Java requires both true, v1 and available WebSockets. Verify omission on v0 or when WS is unavailable even if the reference advertises the flag. Probe missing id on POST and polling GET (400), unknown token, v1 public ID, token from another mapped endpoint and disposed token (404). A directly upgraded WebSocket is a separate case in [SR-I02](interop.md).

## SR-P08 · HTTP and socket boundaries

1. WebSockets. Test fragmented messages, multiple records per message, close from each side, and an interrupted frame. Check the response transfer format after handshake. A POST to an active WebSocket is 405. On a non-replay endpoint a competing active streaming connection is 409. Switching an established transport fails with 400. Observe disposed state and retained byte counts after cancellation.
2. SSE. Use `Accept: text/event-stream`, check content type, disabled caching and prompt initial comment `:\r\n`. Reproduce all six formatter rows in single and multi-segment form. LF and CRLF split lines into separate `data: ` fields, a trailing newline leaves an empty field, and a blank line terminates the event. Deliver inbound records by POST. Reassemble payloads before splitting Hub records. Disconnect mid-event and prove cleanup.
3. Long polling. Check the initial empty successful poll, parallel complete sends, a single poll carrying multiple frames and a timeout with empty 200. Hold a poll, replace it and inspect both responses against the dispatcher fixture. Terminate an empty outstanding poll with DELETE (202) and observe that poll return 204 without a body or Content-Length, then 404 after disposal. Test the race after data was claimed separately. Verify cache prevention and no second status or duplicate final payload. DELETE on an established non-poll transport fails with 400.
4. For all three stall a reader past the configured send timeout and shut down during a pending write. Bound pending bytes and outstanding operations, observe the terminal state and join every writer. Keep this trial separate from an application-level invocation timeout.
5. On Java, try a POST before transport activation (409). On SSE and polling send batches of individually legal records totaling 65,535, 65,536 and 65,537 bytes, with declared length and again chunked. Require 200, 200 and 413 respectively. In the last case no part of the batch may reach the Hub. Abort an upload before admission and check the next writer can finish. Concurrent sends must serialize without mixing bytes. Test 65,536/32,768-byte transport pressure independently of the HTTP body and Hub record limits.

**HTTP-06 · Late chunk after timeout.** Run on Java with an authenticated A session on `/lab`, first with SSE and then with LP. Keep the receiving side live. Complete negotiation and the handshake before testing the POST body. Build a chunked POST containing Counted("late") and stop halfway through its framed bytes. Set time zero at acquisition of the body-read permit. At 9,999 ms require no dispatch, no accepted bytes and no timeout. At 10,000 ms require one `Exchange.cancelRead()`, one permit release and an empty 408 on a writable exchange. Attempt to send the remaining chunk and terminating zero chunk after that response. In the scripted Exchange complete the stale read callback even if the actual HTTP socket has already closed. Neither operation may deliver data, complete a later writer or release its permit.

Use a fresh HTTP request on the **same** logical connection to POST a complete Counted("fresh") while retiring the old read. Expect 200 with no body and one correlated result of 1 for fresh. Inspect independent counters for zero late and one fresh entry. Verify another Echo on the original connection. Repeat with the second POST queued before expiration and with a truncated body instead of a delayed callback. A control completing the entire first body at 9,999 ms succeeds exactly once. Keep the fixed-clock boundary test separate from the real ten-second network stall.

**HTTP-11 · Single final LP read.** Negotiate v1 as A on `/authRefreshHub`, receive the first empty 200 and hold back the next GET. Run two separate trials. In the first POST a complete handshake with version 3. Require one JSON handshake error with RS and no Close. In the second POST a valid handshake, observe successful registration without polling and initiate a terminal Hub Close via the fixture's stored public connection handle. Preserve the queued handshake success followed by exactly one Close in the selected format. No application routes, credentials updates or live handlers may remain reachable through this final-read capability.

* Start the 15 s drain window at logical retirement. A GET while the final batch is being sealed must see no transient lookup gap. Only the original endpoint, key, authenticated owner and still-admissible claims may claim it. Try B, a matching subject in another tenant, expired credentials and a foreign endpoint independently. None can read, consume or prolong the batch. POST, DELETE and refresh after retirement must see a removed connection. Check that no refresh callback runs.
* In fresh trials at 14,999 ms, race two authorized new GETs. Exactly one receives 200, application/octet-stream, the precise length and the sealed bytes in order. Hold the first reader reserved behind a previous write. A competing GET while reserved gets 409. After the atomic claim all new reads return 404. Exercise both interleavings. On the separate Java-only `/anonymous` fixture, require renewed anonymous admission and the private v1 token for a new anonymous reader. Anonymous v0 can only finish a previously admitted poll. Test an already admitted empty poll separately. It takes priority and an admitted empty loser returns 204. Abort immediately after the winning claim. No replacement reader can collect the batch. Enforce the 10 s send deadline after a successful claim.
* Without a winner, GET exactly at 15,000 ms and later returns 404. Verify every retained slice, timer and capacity permit is released once. On live DELETE, revocation, expiration, shutdown or a failed physical write, no final-read capability may be created or retained. These bounded drain rules are Java policy. Record the upstream polling outcome independently.

## SR-P09 · Authentication refresh

Run dispatcher tests and the [official-client flows](interop.md). Use authenticated test identities and POST `/authRefreshHub/refresh?id=<private-token>`. Compare the public response status and JSON fields. Non-POST on the mapped route returns 405. A disabled route is absent (404). Missing key gives 400, unknown, foreign-endpoint or disposed key gives 404, and a v0 connection gives 400. A rejected identity change returns 403 with `user_changed`. A vetoing callback returns 403 with `permission_change_rejected`. Supply valid test authentication on all routing negatives to distinguish authorization middleware rejection.

With a fixed expiration 3,600 seconds ahead check integer `tokenLifetimeSeconds` against the two clock readings bracketing each successful negotiate and refresh. Check omission without expiry and clamping at 2,147,483,647 with an oversized lifetime. For the same subject hold an old refresh at the policy barrier, complete a newer update, then release the first. Assert the newer principal and expiration survive. Repeat with a stale long poll. A send or DELETE cannot substitute for refresh. Reject cross-user mutation without disclosing old claims, tokens or account identifiers.

## SR-P10 · Replay state machine

Reproduce `server/SignalR/test/Microsoft.AspNetCore.SignalR.Tests/Internal/MessageBufferTests.cs` using `common/Shared/MessageBuffer.cs` as a cross-check. For each direction number only HubInvocationMessage descendants starting at 1. Interleave Ping and Ack without moving that counter. Write three distinguishable invocations, acknowledge 1, then replace the connection. Require Sequence(2), the exact retained bytes for 2 and 3 in order, then fresh item 4. If all three were acknowledged expect Sequence(4) with no replay. A duplicate receive prefix after a rewind cannot cause another application delivery. A Sequence beyond the next receivable ID fails. Test ACK during replay, delayed ACK output, canceled flush and loss of the replacement socket. Repeat across 23 messages with acknowledgment through 11.

Meter encoded bytes including framing. Reproduce an upstream pressure run just below, at and over 100,000 bytes with ACKs held. The reference checks the prior buffered count using strict greater-than and releases a waiting writer below the threshold. Prove the next write blocks after crossing, then drains in order on credit, and in another trial cancels on shutdown. Test the SR-ACK safety bound separately. Never infer successful delivery from buffer eviction.

## SR-P11 · Limits and timers

Pad a legal handshake with an ignored property, then a valid Echo with ASCII and multi-byte input to exact total frame lengths 32,767, 32,768 and 32,769 bytes. Count the separator or variable-length prefix. Recompute sizes from bytes before dispatch. Require acceptance through the configured maximum and no call above it. Try a whole delivery, cuts on either side of the limit, a missing terminator and two legal frames whose sum exceeds the cap. Reproduce `ManyHubMessagesOneOverTheMaxMessageSizeThrows` with two legal calls and one oversized call. Preserve the first two results and close without running the third.

Use a controlled scheduler for the exact boundary and repeat on live connections. Test no handshake through 15 s, idle keepalive at 15 s, traffic suppressing redundant pings and a silent client after initial Ping through the 30 s timeout. Keep the server's timeout check separate from the client's own disconnect timer. Respect inherent keepalive on polling. Record elapsed time, timer resolution, heartbeat tick and declared tolerance before the run. No sleep-only success criteria. Verify that a canceled timer for connection A cannot terminate B.

At the Java codec boundary compare depths 63, 64 and 65 including the root, both in an argument and an ignored field. Vary numeric token length through 999, 1,000 and 1,001 ASCII characters, then absolute scale through 9,999, 10,000 and 10,001. The third value in each series exceeds the budget. Use a lossless value binding for these tests. Verify signed 64-bit extrema, unsigned 64-bit maximum, out-of-range sequence IDs, malformed UTF-8, duplicate escaped property names and enormous claimed binary counts. For valid payloads with an unrepresentable application value require a scoped failure, including unsupported binary extensions. On write failure observe zero bytes and no consumed replay number.

## SR-P12 · Prove the verdict can fail

Individually remove a vector, substitute the same key twice, alter one SHA-256, move a framing offset, swap a null and an absent result, reverse two stream items, release the wrong write, accept a foreign token, and mark a missing read as passed. Each corrupted run must be rejected for its own defect. Repeat cleanly with untouched fixtures. Compare the full expected and observed key sets and both directions before aggregating. Record the first divergent byte or event, input key, upstream revision, candidate digest, exact command and remaining prerequisite. Any unexplained difference, unexecuted required row, leak or unsupported required profile keeps the affected claim open.
