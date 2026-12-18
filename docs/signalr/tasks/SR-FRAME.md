# SR-FRAME · Implement handshake, message model and framing

Design commit `07c7798234b10a14c1d8bace16970843af16d057`

Start dependencies `none`

Acceptance dependencies `SR-API, SR-BUILD`

Write scopes `modules/signalr/src/main/java/io/github/izuloom/korda/signalr/internal/wire/frame/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/internal/wire/frame/**`

Validation `SR-P02, SR-P03, SR-P11, SR-C02`

## Inputs

- [SR-WIRE revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/wire.md)
- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/api/java.md)
- [SR-HTTP revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/transports.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-P02](../acceptance/protocol.md) · [SR-P03](../acceptance/protocol.md) · [SR-P11](../acceptance/protocol.md) · [SR-C02](../acceptance/runtime.md)

## Implementation sequence

1. Write W01–W06 against split-at-every-byte buffers and malformed versions. Add tests for EOF inside each prefix and payload and an invocation coalesced with the handshake.
2. Implement the closed frame and message result types, immutable payload views, UTF-8 and length-prefix state machines, handshake codec and single-use format switch. Publish both body codec interfaces to the two format owners.
3. Preserve caller position on unread suffixes. Enforce the aggregate and per-frame limits before allocation. Model explicit result null separately from void and absence.
4. Inject format readers through the common codec boundary. On final integration run W07–W12 with both real implementations. Route a rejected handshake through each physical transport.

## Exit

Exercise the independent framing tests and limits. A partial record must dispatch zero handlers. A complete record advances exactly once. Defer the combined codec and live transport verdict to SR-ACCEPT.
