# SR-MVC · Bridge Servlet and Spring Boot without leaking Boot into MVC

Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea`

Start dependencies `none`

Acceptance dependencies `SR-API, SR-HTTP`

Write scopes `modules/signalr-spring/src/**`

Validation `SR-S01, SR-S02, SR-P08, SR-P09`

## Inputs

- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md)
- [SR-SPRING revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/spring.md)
- [SR-HTTP revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/transports.md)
- [SR-RUN revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/runtime.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-S01](../acceptance/spring.md) · [SR-S02](../acceptance/spring.md) · [SR-P08](../acceptance/protocol.md) · [SR-P09](../acceptance/protocol.md)

## Implementation sequence

1. Write startup tests with missing, single and duplicate beans. Start bare Spring MVC with no Boot classes before adding the Boot auto-configuration path. Verify exactly one mapping and worker lifecycle per application.
2. Implement the four exported adapter types, internal mapping and identity bridge, native WebSocket handler and Servlet async response writer. Add the exact auto-configuration imports resource. Never register a second protocol dispatcher.
3. Run the security filter chain before untrusted data reaches the SPI. Exercise origin and credential checks, explicit anonymous permission and rejected upgrade on the original thread. Test container callbacks, disconnect and shutdown.
4. Exercise real Tomcat sockets for asynchronous HTTP, fragmentation, denied upgrades, deadlines and write races. Assert cleanup independently of the HTTP status and prevent shared resources from being shut down twice.

## Exit

Pass the in-module checks of SPR-01, SPR-02, SPR-03 and SPR-05. Require the remaining real consumer checks in SR-HOST and SR-ACCEPT. SPR-04 is tracked separately under SR-NATIVE.
