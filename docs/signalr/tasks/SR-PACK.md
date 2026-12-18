# SR-PACK · Implement the MessagePack body codec

Design commit `07c7798234b10a14c1d8bace16970843af16d057`

Start dependencies `none`

Acceptance dependencies `SR-FRAME, SR-ORACLE`

Write scopes `modules/signalr/src/main/java/io/github/izuloom/korda/signalr/internal/wire/pack/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/internal/wire/pack/**`

Validation `SR-P05, SR-P06, SR-P11, SR-C02`

## Inputs

- [SR-WIRE revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/wire.md)
- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/api/java.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-P05](../acceptance/protocol.md) · [SR-P06](../acceptance/protocol.md) · [SR-P11](../acceptance/protocol.md) · [SR-C02](../acceptance/runtime.md)

## Implementation sequence

1. Start with independent official MessagePack inputs and expected outbound bodies. Write W07–W12 under the assigned package. Verify array arity, legacy shorter arrays, signed sequence values, opaque binary data, extra elements and reserved tags.
2. Use msgpack-core bounded token and length handling with no native requirement. Emit all nine Hub types, preserve ordered arguments, handle unknown items as specified and distinguish structural from method binding failures.
3. Run all three Completion variants, both stream directions, ID preservation and zero-length collections. Enforce depth and token bounds even for skipped data. Fail invalid output before a partial write becomes visible.
4. Feed Java output through the official reader and its output through Java. Compare golden octets where prescribed and the typed values otherwise. Corrupt a valid body and show the independent assertion fails.

## Exit

Run the assigned format tests and source-keyed P05 interpreter. Supply the codec to the frame owner and pass the official fixtures in both directions. The integrated transport still requires SR-ACCEPT.
