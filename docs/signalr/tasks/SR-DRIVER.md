# SR-DRIVER · Drive reference clients and fault injection

Design commit `07c7798234b10a14c1d8bace16970843af16d057`

Start dependencies `none`

Acceptance dependencies `SR-ORACLE, SR-BUILD`

Write scopes `tests/signalr/dotnet/Driver/**, tests/signalr/ts/**, tests/signalr/raw/**`

Validation `SR-I01, SR-I02, SR-I03, SR-I04, SR-I05, SR-I06, SR-I07, SR-I08, SR-I09, SR-I10, SR-I11, SR-I12, SR-P10, SR-P12`

## Inputs

- [SR-LAB revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/lab.md)
- [SR-WIRE revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/wire.md)
- [SR-RUN revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/runtime.md)
- [SR-HTTP revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/transports.md)
- [SR-ACK revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/reconnect.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-I01](../acceptance/interop.md) · [SR-I02](../acceptance/interop.md) · [SR-I03](../acceptance/interop.md) · [SR-I04](../acceptance/interop.md) · [SR-I05](../acceptance/interop.md) · [SR-I06](../acceptance/interop.md) · [SR-I07](../acceptance/interop.md) · [SR-I08](../acceptance/interop.md) · [SR-I09](../acceptance/interop.md) · [SR-I10](../acceptance/interop.md) · [SR-I11](../acceptance/interop.md) · [SR-I12](../acceptance/interop.md) · [SR-P10](../acceptance/protocol.md) · [SR-P12](../acceptance/protocol.md)

## Implementation sequence

1. Create one driver per official client with an external URL, allowlisted transport, protocol, case key and private lab control pipe. Load no Java project files. Implement the case matrix and inventory integrity checks before opening a connection. Delegate the codec command to the source-stage Codec project supplied by ORACLE.
2. Build the raw peer and loopback relay for fragmentation, injected protocol faults, observation barriers, ordered half-close and ungraceful transport cuts. Keep the two directions and physical connection epochs distinct.
3. Exercise every applicable official-client behavior against the Microsoft host. Run the injection controls against that host, including a missed barrier, a corrupt response and wrong endpoint. Record the detected failures separately from passing baselines.
4. Run the TS driver independently with npm ci. Check the actual negotiated encoding and exact fixture member names. Deliver normalized observations and untouched input hashes to the comparison owner.

## Exit

Every reference row must reach its expected outcome with no unexplained difference. Reproduce a first divergence from the seed, case and fault boundary. Java verdicts remain the acceptance owner's responsibility.
