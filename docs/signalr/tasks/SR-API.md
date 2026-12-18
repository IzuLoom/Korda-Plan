# SR-API · Define public declarations and explicit binding

Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea`

Start dependencies `none`

Acceptance dependencies `SR-BUILD`

Write scopes `modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubValue.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubCodec.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubCodecs.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/ServerOptions.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/SignalRServer.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubEndpoint.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubIdentity.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubAccess.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubLifecycle.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubConnection.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubCall.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/Arguments.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubArguments.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubMethod.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubStream.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/CancellationToken.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/CancellationSource.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubAudience.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubClients.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubGroups.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubException.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/HubFailure.java, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/spi/**, modules/signalr/src/main/java/io/github/izuloom/korda/signalr/internal/binding/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/internal/binding/**, modules/signalr/src/test/java/io/github/izuloom/korda/signalr/spi/**`

Validation `SR-C01, SR-P06`

## Inputs

- [SR-ARCH revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/architecture.md)
- [SR-API revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md)
- [SR-WIRE revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/wire.md)
- [SR-RUN revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/runtime.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-C01](../acceptance/runtime.md) · [SR-P06](../acceptance/protocol.md)

## Implementation sequence

1. Translate the SR-API examples and deliberate misuse cases to a consumer test before writing declarations. Check the full member list and package names. Keep exactly the public surface in SR-API.
2. Implement immutable values, typed codecs, snapshots and validation precedence. Exercise byte mutation and redaction. Build the descriptor registry with duplicate and path checks. Bind mixed scalar and upload positions without relying on Java reflection.
3. Supply identity, authorization, cancellation, lifecycle and SPI contracts. Implement the facade with a single public internal.runtime.session.ServerAssembly class supplied by the hub owner. Pass the validated EndpointDescriptor table and a root-owned failure factory to that class. Keep it outside the published API inventory and consumer Javadoc. Keep explicit products independent of Spring and Reactor.
4. Hand off the compiled public surface and descriptor reader to wire, sessions, HTTP and MVC. The API owner integrates final facade wiring and protects the declaration snapshot.

## Exit

Run the binding package, negative compilation and public surface checks. Compile signatures and examples only on JDK 27 with `--release 27`. Check bytecode version 71.0 and the external Kotlin caller at JVM target 27. No fake server may satisfy an integration check. Gate facade behavior in SR-ACCEPT with the real assembly.
