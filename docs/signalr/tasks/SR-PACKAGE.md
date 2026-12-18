# SR-PACKAGE · Seal the publications and check unrelated consumers

Design commit `79422d6408f6243f452c543d0160d9062a5ade42`

Start dependencies `none`

Acceptance dependencies `SR-BUILD, SR-API, SR-MVC, SR-HUB, SR-JSON, SR-PACK, SR-DRIVER, SR-HTTP`

Write scopes `tests/signalr/consumers/**, tests/signalr/src/main/java/lab/stage/**, tests/signalr/src/test/java/lab/packagecheck/**`

Validation `SR-B02, SR-G01`

## Inputs

- [SR-ARCH revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/architecture.md)
- [SR-SPRING revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/spring.md)
- [SR-API revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/api/java.md)
- [SR-LAB revision 1](https://github.com/IzuLoom/Korda-Design/blob/79422d6408f6243f452c543d0160d9062a5ade42/docs/signalr/contracts/lab.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-B02](../acceptance/build.md) · [SR-G01](../acceptance/qualification.md)

## Implementation sequence

1. Add an input and output test for every SR-LAB manifest field. Write tests for a reused output tree, dirty worktree, altered descriptor, stale source, missing hash and mismatched classifier.
2. Implement the stage verifier and immutable manifest writer invoked by the build owner. Check exactly two artifact families and consistent metadata. Stage once. Make every consumer independently verify the same manifest and actual runtime class origin.
3. Build the external Maven, Gradle and Kotlin consumer probes of SR-G01 with private caches. Test the isolated core and transitive adapter independently. Do not add sibling coordinates or rescue an incomplete POM with hand-written runtime dependencies.
4. In disposable copies mutate one byte, remove a runtime dependency and remove the core API dependency in metadata. Check that the appropriate integrity or consumer probe rejects each mutation.

## Exit

Run packageTest and retain the two artifact hashes, descriptor hashes, dependency evidence and negative verdicts. Reject publication tasks targeting a nonlocal destination. A release action is outside this packet.
