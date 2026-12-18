# SR-HUB · Dispatch typed calls, flows and directed sends

Design commit `07c7798234b10a14c1d8bace16970843af16d057`

Start dependencies `none`

Acceptance dependencies `SR-API, SR-FRAME, SR-ACK`

Write scopes `modules/signalr/src/main/java/io/github/izuloom/korda/signalr/internal/runtime/session/**, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/internal/runtime/routing/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/internal/runtime/session/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/internal/runtime/routing/**`

Validation `SR-C04, SR-C05, SR-I03, SR-I04, SR-I05, SR-I06, SR-I07`

## Inputs

- [SR-RUN revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/runtime.md)
- [SR-ACK revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/reconnect.md)
- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/api/java.md)
- [SR-WIRE revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/wire.md)
- [SR-HTTP revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/transports.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-C04](../acceptance/runtime.md) · [SR-C05](../acceptance/runtime.md) · [SR-I03](../acceptance/interop.md) · [SR-I04](../acceptance/interop.md) · [SR-I05](../acceptance/interop.md) · [SR-I06](../acceptance/interop.md) · [SR-I07](../acceptance/interop.md)

## Implementation sequence

1. Enumerate the legal state and event pairs, including asynchronous handler failure, exception mapping, early cancel and shutdown. Test with a manually advanced clock, explicit executor queue and recording subscribers. Never wait under a session lock.
2. Implement HubSession and directory under the corresponding subpackages. Deliver immutable authorized contexts. Serialize only state transitions. Post completion and cancellation events from workers. Prioritize terminal paths without starving admitted ordinary calls.
3. Implement callback results and requests from both directions. Route by endpoint and stable user identity. Exercise exclusions, overlapping groups, revoked permissions and equal-looking IDs from different connections.
4. Wire upload and download demand, ordering and cancellation. Verify one terminal response per invocation and clean all pending result mappings. Couple the replay pump only to eligible sessions. Disconnect a live session during every stage.

## Exit

Run the sixteen RUN gates plus SR-C04. Return counters to baseline even when all workers reject work. The acceptance owner verifies real callback delivery, simultaneous streaming, cancellation and transport recovery.
