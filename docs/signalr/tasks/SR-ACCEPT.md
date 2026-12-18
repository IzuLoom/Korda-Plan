# SR-ACCEPT · Compare the sealed server with the reference and close all JVM gates

Design commit `07c7798234b10a14c1d8bace16970843af16d057`

Start dependencies `SR-BUILD`

Acceptance dependencies `SR-CI, SR-PACKAGE, SR-HOST, SR-DRIVER, SR-HTTP, SR-HUB, SR-ACK, SR-JSON, SR-PACK, SR-MVC`

Write scopes `tests/signalr/src/main/java/lab/runner/**, tests/signalr/src/test/java/lab/suite/**, tests/signalr/src/testFixtures/**`

Validation `SR-P01, SR-P02, SR-P03, SR-P04, SR-P05, SR-P06, SR-P07, SR-P08, SR-P09, SR-P10, SR-P11, SR-P12, SR-I01, SR-I02, SR-I03, SR-I04, SR-I05, SR-I06, SR-I07, SR-I08, SR-I09, SR-I10, SR-I11, SR-I12, SR-C01, SR-C02, SR-C03, SR-C04, SR-C05, SR-C06, SR-S01, SR-S02, SR-B01, SR-B02, SR-B03, SR-G01, SR-G02, SR-G03`

## Inputs

- [SR-ARCH revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/architecture.md)
- [SR-LAB revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/lab.md)
- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/api/java.md)
- [SR-SPRING revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/spring.md)
- [SR-HTTP revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/transports.md)
- [SR-RUN revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/runtime.md)
- [SR-ACK revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/reconnect.md)
- [SR-WIRE revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/wire.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-P01](../acceptance/protocol.md) · [SR-P02](../acceptance/protocol.md) · [SR-P03](../acceptance/protocol.md) · [SR-P04](../acceptance/protocol.md) · [SR-P05](../acceptance/protocol.md) · [SR-P06](../acceptance/protocol.md) · [SR-P07](../acceptance/protocol.md) · [SR-P08](../acceptance/protocol.md) · [SR-P09](../acceptance/protocol.md) · [SR-P10](../acceptance/protocol.md) · [SR-P11](../acceptance/protocol.md) · [SR-P12](../acceptance/protocol.md) · [SR-I01](../acceptance/interop.md) · [SR-I02](../acceptance/interop.md) · [SR-I03](../acceptance/interop.md) · [SR-I04](../acceptance/interop.md) · [SR-I05](../acceptance/interop.md) · [SR-I06](../acceptance/interop.md) · [SR-I07](../acceptance/interop.md) · [SR-I08](../acceptance/interop.md) · [SR-I09](../acceptance/interop.md) · [SR-I10](../acceptance/interop.md) · [SR-I11](../acceptance/interop.md) · [SR-I12](../acceptance/interop.md) · [SR-C01](../acceptance/runtime.md) · [SR-C02](../acceptance/runtime.md) · [SR-C03](../acceptance/runtime.md) · [SR-C04](../acceptance/runtime.md) · [SR-C05](../acceptance/runtime.md) · [SR-C06](../acceptance/runtime.md) · [SR-S01](../acceptance/spring.md) · [SR-S02](../acceptance/spring.md) · [SR-B01](../acceptance/build.md) · [SR-B02](../acceptance/build.md) · [SR-B03](../acceptance/build.md) · [SR-G01](../acceptance/qualification.md) · [SR-G02](../acceptance/qualification.md) · [SR-G03](../acceptance/qualification.md)

## Implementation sequence

1. Create the run coordinator, case inventory check and independent comparator before Java integration. Prove each SR-P12 and SR-I12 mutation fails. Derive case applicability only from the reviewed matrix.
2. Reconcile the candidate checkout. Resolve the graph prerequisites and verify local PR scopes. Run the acceptance commands in the order and concurrency described by SR-G02. Publish no new bytes from any reader.
3. Collect every reference observation before interpreting its corresponding Java case. Compare the five transport pairs, client profiles, auth refresh and both reconnect modes. Verify JDK 27 on every mandatory Java process against the manifest. Repeat the fault and lifecycle runs under contention.
4. Investigate each difference at the first divergent event. Add a regression before fixing a defect. Rebuild a fresh candidate when the product changes and rerun every consumer of those bytes. Verify cleanup at the process and session level.

## Exit

Apply SR-G03. Require complete evidence, review of the cumulative diff and a successful verification for the tested revision. Any failed or absent mandatory row leaves the claim open. Record Native Image outcomes separately.
