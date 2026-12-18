# Java SignalR server execution plan

The product checkout is [Korda](https://github.com/IzuLoom/Korda/tree/SignalR).
All paths in task write scopes are relative to its root. The
[Design index](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/index.json)
fixes the architecture. Test against the existing Microsoft protocol and
clients. No Java UI, device agent, alternate RPC protocol or C# production
server belongs to this batch.

Use **JDK 27 only**. [SR-B01](acceptance/build.md) fixes the current GA
feature release for every SignalR build, test, host and consumer.
The two Java host profiles are plain MVC and Boot on that same JDK.
On a new GA, replace the pin after reviewing Design and requalify the
entire release. Keep one Java target, with no early-access or legacy lane.

Start at the [handoff](../../ledger/evidence/batches/SignalR-Java-01/handoff.md).
Read the [acceptance matrix](acceptance/README.md) and one packet. The
[graph](implementation-graph.json) is the machine-readable source for both
dependency sets, owner paths, gates and immutable contract hashes.
The [execution review](reviews/executor.md) records the cross-check.

## Parallel dispatch

Every row below can start with test cases, negative fixtures and isolated
logic against the pinned contracts. No start edge authorizes implementation
during planning. No acceptance edge makes a producer wait for a downstream
consumer. The contract and case IDs in each packet identify its test obligations.
The first column is the independent starting set. Read rightward only for
the integration prerequisites of that row. An owner may deliver an early
interface or assembly for a dependent test while sign-off is still pending.

| Parallel packet | First output | Requires before component sign-off |
| --- | --- | --- |
| [BUILD](tasks/SR-BUILD.md) | Modules, catalog, wrapper and lab task interfaces | None |
| [CI](tasks/SR-CI.md) | Failing scope and final verdict tests | BUILD |
| [ORACLE](tasks/SR-ORACLE.md) | Pinned Microsoft cases and reference host | BUILD |
| [DRIVER](tasks/SR-DRIVER.md) | Two external drivers and fault barriers | ORACLE, BUILD |
| [API](tasks/SR-API.md) | Java surface, argument binding, host SPI | BUILD |
| [FRAME](tasks/SR-FRAME.md) | Handshake, model, incremental framing | API, BUILD |
| [JSON](tasks/SR-JSON.md) | Jackson streaming codec | FRAME, ORACLE |
| [PACK](tasks/SR-PACK.md) | MessagePack streaming codec | FRAME, ORACLE |
| [HTTP](tasks/SR-HTTP.md) | Reservation and all three transports | API, BUILD |
| [ACK](tasks/SR-ACK.md) | Two-direction recovery model and replay pump | FRAME |
| [HUB](tasks/SR-HUB.md) | Session, routing, callbacks and stream demand | API, FRAME, ACK |
| [MVC](tasks/SR-MVC.md) | Spring adapter and container tests | API, HTTP |
| [HOST](tasks/SR-HOST.md) | Boot and plain MVC acceptance applications | MVC, HUB, JSON, PACK, DRIVER, PACKAGE |
| [PACKAGE](tasks/SR-PACKAGE.md) | Isolated publication, consumers and tamper tests | BUILD, API, MVC, HUB, JSON, PACK, DRIVER, HTTP |

Once BUILD supplies the lab selectors, start [ACCEPT](tasks/SR-ACCEPT.md)
and the optional [NATIVE](tasks/SR-NATIVE.md) concurrently. ACCEPT integrates
CI, PACKAGE, HOST, DRIVER, HTTP, HUB, ACK, JSON, PACK and MVC, including
their predecessors. NATIVE uses PACKAGE and HOST. Its result does not
delay JVM qualification. No unrelated OS or protocol cell must finish
before another can start. Bound local concurrency by free CPU and memory
as specified in [SR-G02](acceptance/qualification.md).

## How to integrate without circular waits

1. Branch from the current `origin/SignalR` only. Keep the task ID in the
   branch and commit messages. The write scopes identify the sole editor.
   Other owners send a minimal interface or build-input request to that
   editor. A new shared file requires assigning ownership in the graph first.
2. Commit tests with their expected initial failure. Execute each package's
   focused checks as soon as declarations compile. For mutually referring
   units, share declaration commits among task branches or use temporary test
   doubles outside production sources. One integration branch assembles the
   tested commits. Never merge uncompilable intermediate code to SignalR.
   BUILD owns common Gradle files and locks. API owns the facade. HUB supplies
   ServerAssembly. HTTP declares the session port. FRAME owns shared message
   types. The codec owners supply the two implementations. The build owner
   binds the lab tasks to the delivered drivers.
3. Distinguish a working seam from final behavior. Component sign-off checks
   the packet's local assertions and upstream input availability. Linked
   external cases are authored by their owners at this point and executed
   against the assembled candidate in ACCEPT. A fixture or a stub cannot
   supply a final client or consumer verdict. If components cannot compile in
   isolation, combine their ready commits before the first integrated build.
4. Use one reviewed aggregate PR for coupled changes, or independently green
   PRs for separable batches. A branch push records a recoverable unit. Open a
   PR only after self-review and local checks of the full proposed diff.
   Use English titles, descriptions and Javadoc. Keep test infrastructure,
   module and release permissions separate. Never target `main`.
5. A failed gate goes back to the scope owner with the first failed assertion,
   candidate and reproduction. Other independent work continues. Preserve
   regression inputs and update the single handoff at each verifiable step.
   Change the Design contract first if resolution changes external behavior.

## Design binding

```sh
git -C ../Korda-Design fetch origin SignalR
python3 eng/ci/signalr.py --design ../Korda-Design
python3 eng/ci/signalr.py --design ../Korda-Design --require-integrated
```

For a candidate fetch the PR head as well if its object is missing. The first
check matches exact Git blobs regardless of a dirty Design checkout. The
second must reject a pin outside the fetched SignalR history. Keep this plan
in candidate state while Design is under review. After integration, refresh
the pin against the integrated commit, re-read the index and SHA-256 of each
contract, update packet links and the handoff in the same revision, and set
the binding to integrated only after the ancestry check succeeds. Squash
and rebase require an integrated replacement SHA. Do not infer authority
from branch names, a green CI run or this planning document.
