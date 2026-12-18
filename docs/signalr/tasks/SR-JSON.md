# SR-JSON · Implement the JSON body codec

Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea`

Start dependencies `none`

Acceptance dependencies `SR-FRAME, SR-ORACLE`

Write scopes `modules/signalr/src/main/java/io/github/izuloom/korda/signalr/internal/wire/json/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/internal/wire/json/**`

Validation `SR-P04, SR-P06, SR-P11, SR-C02`

## Inputs

- [SR-WIRE revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/wire.md)
- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-P04](../acceptance/protocol.md) · [SR-P06](../acceptance/protocol.md) · [SR-P11](../acceptance/protocol.md) · [SR-C02](../acceptance/runtime.md)

## Implementation sequence

1. Start with independent official JSON inputs and expected outbound bodies. Write W07–W12 under the assigned package. Verify RS boundaries, absent versus null, property order, header casing, nested arrays, numeric width and UTF-8 failure.
2. Use Jackson core streaming tokens, exact UTF-8 length and escaped-name duplicate checks. Emit all nine Hub types, preserve ordered arguments, handle unknown items as specified and distinguish structural from method binding failures.
3. Run all three Completion variants, both stream directions, ID preservation and zero-length collections. Enforce depth and token bounds even for skipped data. Fail invalid output before a partial write becomes visible.
4. Feed Java output through the official reader and its output through Java. Compare golden octets where prescribed and the typed values otherwise. Corrupt a valid body and show the independent assertion fails.

## Exit

Run the assigned format tests and source-keyed P04 interpreter. Supply the codec to the frame owner and pass the official fixtures in both directions. The integrated transport still requires SR-ACCEPT.
