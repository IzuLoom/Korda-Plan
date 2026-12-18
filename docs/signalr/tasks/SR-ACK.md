# SR-ACK · Retain and replay unacknowledged frames

Design commit `79422d6408f6243f452c543d0160d9062a5ade42`

Start dependencies `none`

Acceptance dependencies `SR-FRAME`

Write scopes `modules/signalr/src/main/java/io/github/izuloom/korda/signalr/internal/runtime/replay/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/internal/runtime/replay/**`

Validation `SR-C05, SR-P10, SR-I09`

## Inputs

- [SR-ACK revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/reconnect.md)
- [SR-RUN revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/runtime.md)
- [SR-HTTP revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/transports.md)
- [SR-WIRE revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/wire.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-C05](../acceptance/runtime.md) · [SR-P10](../acceptance/protocol.md) · [SR-I09](../acceptance/interop.md)

## Implementation sequence

1. Write an independent list-based model with two sequence spaces and a fake clock. Hand-check the SR-ACK trace, then compare each operation to the model. Keep ACK controls outside the item count.
2. Implement ReplayWindow and ReplayPump. Charge retained framed bytes, preserve original immutable output, wait for capacity without holding a lock, and bound pending writers. Prove new messages cannot overtake a replay.
3. Race cumulative ACK, duplicate input, partial sends, stale epochs and a second loss during retransmission. A transport loss must preserve accepted logical work only in a negotiated live session. Terminal release must be idempotent.
4. Drive the fake transport to each deadline just before, at and after the boundary. Test the largest allowed counter with an injected starting state, without sending billions of messages.

## Exit

Run all SR-ACK gates and SR-C05. Supply per-transition expected counters and retained bytes. Final SR-I09 evidence requires real official clients on a resumed socket.
