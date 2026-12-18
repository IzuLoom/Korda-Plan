# Acceptance matrix

A **case group** expands to all specified variants. One successful assertion
cannot stand in for the remaining variants. Record a separate result per
target, connection mode, input, fault and expected rejection. All mandatory
Java work uses JDK 27 with `--release 27` and class-file version 71.0.

| Group | Count | Evidence and owner |
| --- | ---: | --- |
| [SR-B01–B03](build.md) | 3 | Build graph, task interfaces, title-selection and verification checks. BUILD and CI. |
| [SR-C01–C06](runtime.md) | 6 | API/ABI, codecs, simulated exchanges, timer interleavings, replay, contention and teardown. Component owners and ACCEPT. |
| [SR-P01–P12](protocol.md) | 12 | Pinned data sets, bytes, negotiation, malformed inputs and mutations. ORACLE, FRAME, JSON, PACK, HTTP, ACK and DRIVER. |
| [SR-I01–I12](interop.md) | 12 | Independent .NET and TypeScript clients, roles, transfer combinations, callbacks, recovery and differential verdict. DRIVER and HOST. |
| [SR-S01–S03](spring.md) | 3 | Servlet, MVC, Boot and security gates. MVC and HOST. Only SR-S03 belongs to optional NATIVE. |
| [SR-G01–G03](qualification.md) | 3 | Package once, verify consumers, schedule isolated work, reconcile evidence. PACKAGE and ACCEPT. |

38 required groups and one optional group. Start with SR-B01 and SR-P01.
The exact implementation commands are in SR-B02 and SR-G02. Tool installation
or healthy readiness alone does not count as a test. Qualify the five valid
encoding and transport pairs, negative binary SSE, default and direct connection,
ordinary reconnect and opt-in stateful recovery under their stated conditions.
Use the same artifact identity on both Java hosts. A skipped required row
blocks the verdict even if all executed rows passed.
