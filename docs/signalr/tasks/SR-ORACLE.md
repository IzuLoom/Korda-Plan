# SR-ORACLE · Freeze the upstream inputs and build the independent peers

Design commit `79422d6408f6243f452c543d0160d9062a5ade42`

Start dependencies `none`

Acceptance dependencies `SR-BUILD`

Write scopes `tests/signalr/vectors/**, tests/signalr/dotnet/ReferenceHost/**, tests/signalr/dotnet/Codec/**, tests/signalr/src/test/java/lab/vectors/**, tests/signalr/dotnet/global.json, tests/signalr/dotnet/NuGet.Config`

Validation `SR-P01, SR-P02, SR-P03, SR-P04, SR-P05, SR-P06, SR-I01`

## Inputs

- [SR-LAB revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/lab.md)
- [SR-WIRE revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/wire.md)
- [SR-HTTP revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/transports.md)
- [SR-ACK revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/reconnect.md)
- [SR-RUN revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/runtime.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-P01](../acceptance/protocol.md) · [SR-P02](../acceptance/protocol.md) · [SR-P03](../acceptance/protocol.md) · [SR-P04](../acceptance/protocol.md) · [SR-P05](../acceptance/protocol.md) · [SR-P06](../acceptance/protocol.md) · [SR-I01](../acceptance/interop.md)

## Implementation sequence

1. Verify the immutable Microsoft tree. Enumerate the data providers in SR-P01 before writing parsers. Add a roster test that rejects one missing row, a duplicated source key and a changed blob. Include source locations, case options and binders.
2. Run the independent SR-P01 source-stage command in dotnet/Codec to calibrate framed and unframed fixtures. This small project is linked into Driver at build time and can execute without the functional driver, a Java build or a sealed product. Start with F01–F16 and add all applicable upstream, invalid, incomplete and extension cases. Preserve required byte and semantic expectations separately.
3. Build the independent ASP.NET reference server using the SR-I01 endpoint table. Register deterministic host barriers, challenge, event observation and ephemeral authentication. Force an incorrect protocol, dropped call and expired identity to prove that observation fails closed.
4. Freeze the source-keyed corpus, Microsoft packages and expected digest before allowing the Java results into the comparator. Publish the inventory to the driver and wire owners as read-only test data.

## Exit

Run the reference build in locked mode, verify its self-observations and the entire roster. The first release of the roster can be checked against the source without a Java product. Reserve the bidirectional Java verdict for SR-ACCEPT.
