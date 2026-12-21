# SR-HOST · Build Boot and plain MVC acceptance applications

Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea`

Start dependencies `none`

Acceptance dependencies `SR-MVC, SR-HUB, SR-JSON, SR-PACK, SR-DRIVER, SR-PACKAGE`

Write scopes `tests/signalr/spring-host/**, tests/signalr/src/test/java/lab/host/**`

Validation `SR-S01, SR-S02, SR-I01, SR-I02, SR-I04, SR-I10`

## Inputs

- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md)
- [SR-SPRING revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/spring.md)
- [SR-HTTP revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/transports.md)
- [SR-RUN revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/runtime.md)
- [SR-LAB revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/lab.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-S01](../acceptance/spring.md) · [SR-S02](../acceptance/spring.md) · [SR-I01](../acceptance/interop.md) · [SR-I02](../acceptance/interop.md) · [SR-I04](../acceptance/interop.md) · [SR-I10](../acceptance/interop.md)

## Implementation sequence

1. Create independent boot and mvc Gradle builds under the assigned directory. Resolve only the staged adapter plus host dependencies. Keep Boot out of the MVC classpath and verify provenance at startup.
2. Implement identical fixture behavior for the SR-I01 routes, real issuer validation and run-specific test identities. Make the observer count handler entries independently of client result delivery. Use private control channels for barriers and cancellation evidence.
3. Test ready challenge, wrong credential, swapped endpoint, failed activation, context shutdown and startup with duplicate configuration. Run the complete Java 27 matrix on both hosts through the adapter, with no protocol logic duplicated in the hosts.
4. Start hosts from the exact candidate under isolated ports. The successful seal releases hostTest and packageTest in parallel. PACKAGE completion gates final HOST sign-off only. Run the role substitution test and both security paths. Confirm that closing the application terminates all owned work.

## Exit

Pass both assembly matrices and independent HTTP checks. Provide the independent /chat and /anonymous fixtures in SR-I01 for Java-specific gates. Deliver the launch arguments and protocol observation hooks to SR-ACCEPT. Neither a mock Servlet test nor a reference-only result completes this task.
