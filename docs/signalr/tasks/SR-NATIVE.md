# SR-NATIVE · Measure optional Spring AOT and Native Image reachability

Design commit `79422d6408f6243f452c543d0160d9062a5ade42`

Start dependencies `SR-BUILD`

Acceptance dependencies `SR-PACKAGE, SR-HOST`

Write scopes `tests/signalr/native/**, tests/signalr/src/test/java/lab/nativecheck/**`

Validation `SR-S03`

## Inputs

- [SR-ARCH revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/architecture.md)
- [SR-SPRING revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/spring.md)
- [SR-API revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/api/java.md)
- [SR-LAB revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/lab.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-S03](../acceptance/spring.md)

## Implementation sequence

1. Use the JVM Boot host's public contract with the exact staged candidate. Start with the AOT-generated application on the JVM and run the prescribed smoke tests.
2. Build the isolated native consumer following SR-S03. Keep reflection and resource hints tightly scoped in the native test host until a reproducer proves that a general library fix is warranted.
3. Record the toolchain, OS, native build command, actual executed binary, workloads, image size and any first unsupported operation. Compare with the ordinary JVM run on the identical fixtures.

## Exit

Report passed, failed or `not_run` with a reason for each distinct stage. Never mark a compilation-only result as native execution and never turn AOT availability into a dependency of SR-ACCEPT.
