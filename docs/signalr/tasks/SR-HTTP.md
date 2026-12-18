# SR-HTTP · Serve negotiated and direct transports

Design commit `07c7798234b10a14c1d8bace16970843af16d057`

Start dependencies `none`

Acceptance dependencies `SR-API, SR-BUILD`

Write scopes `modules/signalr/src/main/java/io/github/izuloom/korda/signalr/internal/transport/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/internal/transport/**`

Validation `SR-C03, SR-P07, SR-P08, SR-P09, SR-P11`

## Inputs

- [SR-HTTP revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/transports.md)
- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/api/java.md)
- [SR-RUN revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/runtime.md)
- [SR-ACK revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/reconnect.md)
- [SR-WIRE revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/wire.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-C03](../acceptance/runtime.md) · [SR-P07](../acceptance/protocol.md) · [SR-P08](../acceptance/protocol.md) · [SR-P09](../acceptance/protocol.md) · [SR-P11](../acceptance/protocol.md)

## Implementation sequence

1. Translate every HTTP status and header row to a table-driven exchange test. Supply independent fake identity revisions, monotonic ticks, cancellable body reads, delayed writes and explicit old-epoch callbacks. Verify denial before allocating a registry entry.
2. Implement TransportEngine, reserved token index, authenticated owner, endpoint matching, negotiation v0/v1, direct WebSocket and opt-in refresh. Reserve before publishing, enforce capacity and preserve endpoint affinity. Release exactly once on success, failure, deadline and shutdown.
3. Implement WS, SSE and LP exchange paths independently. Serialise FIFO POST admission, poll replacement and send completion. Discard stale callbacks. Test long poll terminal drain with and without an outstanding GET and recheck identity before claiming it.
4. Couple physical epochs to the session port. Verify late data after cancelRead, no application re-entry on a valid resume, stale credentials, unsupported methods, invalid query and framing errors. Do not infer a handshake from successful HTTP negotiation.

## Exit

Run HTTP-01 through HTTP-11 and SR-C03. Check exact bytes, status, token secrecy, resource counts and deterministic timers using the SPI. Live server acceptance follows in SR-HOST and SR-ACCEPT.
