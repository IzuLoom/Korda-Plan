# SR-HOST · Build Boot and plain MVC acceptance applications

Design commit `79422d6408f6243f452c543d0160d9062a5ade42`

Start dependencies `none`

Acceptance dependencies `SR-MVC, SR-HUB, SR-JSON, SR-PACK, SR-DRIVER, SR-PACKAGE`

Write scopes `tests/signalr/spring-host/**, tests/signalr/src/test/java/lab/host/**`

Validation `SR-S01, SR-S02, SR-I01, SR-I02, SR-I04, SR-I10`

## Inputs

- [SR-API revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/api/java.md)
- [SR-SPRING revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/spring.md)
- [SR-HTTP revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/transports.md)
- [SR-RUN revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/runtime.md)
- [SR-LAB revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/lab.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-S01](../acceptance/spring.md) · [SR-S02](../acceptance/spring.md) · [SR-I01](../acceptance/interop.md) · [SR-I02](../acceptance/interop.md) · [SR-I04](../acceptance/interop.md) · [SR-I10](../acceptance/interop.md)

## Implementation sequence

1. Create independent boot and mvc Gradle builds under the assigned directory. Resolve only the staged adapter plus host dependencies. Keep Boot out of the MVC classpath and verify provenance at startup.
2. Implement identical fixture behavior for the SR-I01 routes, real issuer validation and run-specific test identities. Make the observer count handler entries independently of client result delivery. Use private control channels for barriers and cancellation evidence.
3. Test ready challenge, wrong credential, swapped endpoint, failed activation, context shutdown and startup with duplicate configuration. Drive the Java 17 subset and 25 full profiles through the adapter, with no protocol logic duplicated in the hosts.
4. Start hosts from the exact candidate under isolated ports. The successful seal releases hostTest and packageTest in parallel. PACKAGE completion gates final HOST sign-off only. Run the role substitution test and both security paths. Confirm that closing the application terminates all owned work.

## Exit

Pass both assembly matrices and independent HTTP checks. Provide the independent /chat and /anonymous fixtures in SR-I01 for Java-specific gates. Deliver the launch arguments and protocol observation hooks to SR-ACCEPT. Neither a mock Servlet test nor a reference-only result completes this task.
