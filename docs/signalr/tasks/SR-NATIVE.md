# SR-NATIVE · Measure optional Spring AOT and Native Image reachability

Design commit `07c7798234b10a14c1d8bace16970843af16d057`

Start dependencies `SR-BUILD`

Acceptance dependencies `SR-PACKAGE, SR-HOST`

Write scopes `tests/signalr/native/**, tests/signalr/src/test/java/lab/nativecheck/**`

Validation `SR-S03`

## Inputs

- [SR-ARCH revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/architecture.md)
- [SR-SPRING revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/spring.md)
- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/api/java.md)
- [SR-LAB revision 2](https://github.com/IzuLoom/Korda-Design/blob/07c7798234b10a14c1d8bace16970843af16d057/docs/signalr/contracts/lab.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-S03](../acceptance/spring.md)

## Implementation sequence

1. Use the JVM Boot host's public contract with the exact staged candidate. Run the JVM AOT profile on stock JDK 27, even when Native Image is absent. Exercise the full prescribed network checks.
2. Build the isolated native consumer following SR-S03 only with a GraalVM for JDK 27. Record a missing toolchain as `not_run` without retargeting or repackaging the library. Keep reflection and resource hints tightly scoped in the native test host until a reproducer proves that a general library fix is warranted.
3. Record the toolchain, OS, native build command, actual executed binary, workloads, image size and any first unsupported operation. Compare with the ordinary JVM run on the identical fixtures.

## Exit

Report passed, failed or `not_run` with a reason for each distinct stage. Never mark a compilation-only result as native execution and never turn AOT availability into a dependency of SR-ACCEPT.
