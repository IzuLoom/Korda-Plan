# Executor review

Check the first proposed Plan revision against the immutable Design inputs.
Read each row as a new owner. Verify that the input exists, every claimed
dependency and write scope is real, and the first test, outcome, command,
negative control and final consumer are specified. Confirm the resulting
DAG admits independent work and that all mandatory acceptance IDs are
reachable from the JVM decision without requiring the optional AOT trial.
Keep actual status only in the [handoff](../../../ledger/evidence/batches/SignalR-Java-01/handoff.md).

## Review of PR 42

Examined [the proposed task graph](https://github.com/IzuLoom/Korda-Plan/commit/5bc7853a23d26a4a42e88342e83d7769c41679e8)
from the perspective of a new component owner. Checked the two paths from
ORACLE through codec acceptance and from BUILD through a clean consumer,
a real /chat interaction, a failed LP poll, a rate-limited preparation and
a release decision with no native toolchain. The following changes result
from that review.

| Finding | Resolution |
| --- | --- |
| The original calibration path depended on a driver that itself awaited calibration. | [SR-P01](../acceptance/protocol.md) starts from an independent Microsoft codec project before the first Java package. The later sealed pass is separate. |
| Host sign-off could precede sealing. The aggregate task also owned every reader's launcher. | [HOST](../tasks/SR-HOST.md) now has a PACKAGE acceptance edge. BUILD supplies bootstrap utilities. Each focused reader owns its test entry. Host and package readers can run concurrently after sealing. |
| The Java binding selector missed the internal package. The runtime selector could accidentally count replay alone. | [SR-C01 and SR-C04](../acceptance/runtime.md) now target the actual owned subpackages. Internal public types crossing packages are excluded from the consumer ABI. |
| A plain observer could not invoke two example helper methods, and anonymous trials were pointed at an authenticated route. | [SR-I01](../acceptance/interop.md) adds isolated Java example and anonymous endpoints and the exact callbacks. |
| A direct dependency could conceal missing adapter metadata. An external fallback could conceal a missing Korda artifact. | [SR-G01](../acceptance/qualification.md) requires adapter-only declarations, cold independent resolution, group filtering and a deliberate missing-artifact failure. |
| A download retry could re-enter the producer. | [SR-G02](../acceptance/qualification.md) separates retryable warmup from single-attempt offline publication. |
| The graph once allowed omissions in final coverage and a correct ID linked to the wrong procedure. | The validator requires full mandatory case coverage, transitive acceptance edges, isolated optional AOT and the exact defining file. Mutation tests exercise those failures. |

These checks concern the executability of the instructions and the correctness
of the document bindings. A working implementation and acceptance run are
still required to determine interoperability.

## Revision 2 · JDK selection

Traced task discovery, each setup retry, compile and test forks, the two
published variants, each cold consumer and both host profiles. The existing
setup action reads the MXC Java key. [SR-B03](../acceptance/build.md)
assigns a separate selection to SR-CI, including tests of that action.
[SR-G01](../acceptance/qualification.md) checks the same JDK 27 and bytecode
in the sealed run. [SR-S03](../acceptance/spring.md) separates Spring JVM
AOT from Native Image so a missing native tool never selects an older JDK.
All 38 required groups remain in the acceptance decision.
