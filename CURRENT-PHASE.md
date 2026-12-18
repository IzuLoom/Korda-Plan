# SignalR-Java-01

The current deliverable is a candidate [Java server plan](docs/signalr/README.md)
for ASP.NET Core SignalR interoperability, including ordinary Spring MVC
integration and a Boot adapter. Target **`SignalR`** for this batch. The
[handoff](ledger/evidence/batches/SignalR-Java-01/handoff.md)
owns execution status. Product implementation and release are outside this
documentation change. Qualify only on JDK 27, the latest GA Java release.
Spring AOT on the JVM and Native Image are optional, independent results.

All material below preserves the earlier MXC decisions, targets and evidence.
Its branch instructions and approvals apply only to that historical batch.

## MXC historical phase record

Compare the pinned upstream MXC, the original Korda `mxc` revision and the
Windows x64 candidate on native Windows. Install the candidate Maven package
locally and run independent consumers on the JVM and with GraalVM Native Image.
The [acceptance plan](docs/mxc/test-and-acceptance-plan.md#windows-x64-qualification)
defines the required local evidence. Linux x86_64 and macOS arm64 remain
regression targets. Retire Linux arm64 from the active SDK runtime set and CI
matrix and retain its completed qualification in the historical handoff.
[Integrated Windows Design contracts](https://github.com/IzuLoom/Korda-Design/blob/331cb5f3c0d903fb076170c47f9c83fe7cf1cddc/docs/mxc/contracts/index.json)

Submit one PR per repository targeting `mxc` after the applicable local
checks. Merge after review and successful required PR checks and verify the
merge-commit CI. Keep test checkouts, caches, logs and binaries under the
current workspace outside the three repositories.

## Linux implementation authority and history

The earlier Linux MXC Java binding task authorized implementation of the
remaining 27 MXC nodes after FOUNDATION and CI, using their exact write scopes,
acceptance dependencies and real tests. Components, consumers and test drivers
may be developed in parallel. Completion requires integrated dependencies,
independent review, every planned PR check and `CI / Verification`, followed by
merge-commit CI. PR bases and integration targets remain `mxc` in all repositories.

The user clarified on 2026-12-04 that Ubuntu is an example and Linux is the
acceptance platform. Design C06 revision 4/C07 revision 3 remove the distribution-
name and additional minimum-image gates. Record actual distribution, kernel, CPU,
libc, dynamic dependencies and backend capabilities. The original Linux
qualification required matching AArch64 execution, real backend behavior and
the same two-runtime main JAR.

All remote repository reads, writes, PR and CI work uses the GitHub connector;
browser features and browser handoff are prohibited. Maven work covers builds,
installation, independent consumption and the specified local publication
rehearsal only. Preserve existing credentials/configuration. Publication, tags,
`main` PRs and promotion await separate authorization.

The graph and packet `planned_candidate` / `implementation_authorized: false`
fields preserve the historical specification, not the current execution status.
The [canonical handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md) records
actual implementation, tests, PRs, merge SHAs, blockers and resumption conditions.
Its earlier Task-01 checkpoint remains historical accepted evidence.

## Linux milestone direction

- Java 25 LTS with the finalized Foreign Function and Memory API.
- Direct reuse of Microsoft's MXC Rust engine and C ABI.
- Ordinary JVM and GraalVM Native Image as first-class targets.
- One Maven product coordinate `io.github.izuloom.korda:mxc`, with automatic embedded native-runtime selection.
- Linux-only research, implementation and acceptance.
- Java public APIs consumable by Kotlin; no QML, ORM or other product work.

The fixed upstream baseline is Microsoft MXC `v1.1.0`, full commit
`c66201839d63cae2239db5e92f1f1d6076cf5181`. Design's pinned source manifest is the
authority for scope and version details. A newer upstream release requires an
impact review; it does not automatically invalidate this baseline.

## Historical Task-01 research checkpoint

The user narrowed all three repositories' rulesets to `mxc` and `main`, and API
readback confirmed that scope. Task source branches can now carry PR changes;
the Task-01 integration target remains `mxc`, with `CI / Verification` required
before merge. The [handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md#documentation-ci-merge-gate)
links the historical rollout and current scope. [Korda PR #8](https://github.com/IzuLoom/Korda/pull/8)
merged into `mxc` as `166ed55a0afb0ce1420f70c300a159bd4936feaa` after independent
review, all seven active planned jobs and `CI / Verification` passed. The merge
commit's CI passed on its failed-jobs retry, including real cold-cache F01–F08
and branch verification. The first quiet Maven download failure's cause was
not captured; an HTTP/download/checksum investigation and the successful retry
are recorded in the handoff without inventing a cause.

The independently reviewed first-stage CI suite passed 69 tests. The corrected
cache-poisoning finding is closed, and the exact metadata-only Java configuration
is classified as retired after an actual no-source extraction result. Java
analysis is not recorded as passed; all active security checks remain required.
The remaining B migration was independently reviewed and merged through
[Korda PR #9](https://github.com/IzuLoom/Korda/pull/9) as
`acbfd182715784b21981238c736f035de30fbe55`, based on that verified first merge.
Its canonical direct/common-runner suites each passed 103
tests, and all 54 legacy-adapter tests passed. Actual committed PR/push routing
selects only the foundation and CI lanes while explicitly retaining unavailable
component checks as `not_run`. All seven planned second-PR jobs and
`CI / Verification` passed, including real F01–F08 and the 103-test common suite.
The second merge's six required jobs and branch verification passed on the first
attempt. Bounded Task-01 product integration completed on `mxc`. At that point
full SDK, matching AArch64, backend, JVM/AOT, artifact-cohort and signing
acceptance still awaited execution evidence from their component owners.
The handoff owns the exact candidate, routing and merged-commit evidence;
Plan PR #10 owns this documentation amendment's integration record.

The graph and all 29 implementation packets then pinned merged Design `mxc`
`302002758edd3a49a0dff7180820f0382f74d96f` with state `integrated`. That revision
contains all seven candidate contracts: C01/C07 revision 2, C03 revision 1,
C02/C04/C06 revision 3, and C05 revision 4. The public catalog contains 86 Java types and 763 symbols;
all 2,212 source API/Schema/ABI rows have exact dispositions and task/test links.
The six-input binding and seven exact contract revision/path entries have been
generated and checked against immutable Git objects at that merged SHA,
including reachability from fetched Design `mxc`. All 106 packet contract
references and both dependency declarations agree with those maintained inputs.

That distribution decision kept the existing `modules/mxc` parent-free POM
and one JPMS module, with Stable and Dev packages plus both Linux resource
families in the same main JAR. The root aggregator stays unpublished. RuntimeInfo
uses runtimeId(); AOT includes all bundled resources and extracts only the selected
family at execution. Both Linux CPU lanes had to accept the same main-JAR digest
and report its resource and AOT size cost.

The published 0.1.0 Hello bootstrap is immutable; the proposed first complete
SDK is 0.2.0 and removes Hello and the library Main-Class while retaining Java 25.
Development versions remain 0-SNAPSHOT. Candidate stamping precedes both native
manifests and compiled trust generation. The actual products/workflow/release
scripts were inspected read-only; the packets specify their canonical eng/ci
migration, independent-consumer smoke replacement and exact legacy replay boundary.
No product source or release was modified by that research.

Historical full Java 25/Kotlin declaration compilation and four-artifact Maven/AOT
probes retain their original scope. They do not establish the new runtimeId
catalog or single-JAR acceptance. E-SINGLE-01 remains the bounded JDK 21
classpath/JPMS, RuntimeInfo and marker-resource probe whose fresh-cache Maven
plugin lookup failed JVM DNS.

The later [E-SINGLE-02 Java 25 retry](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/research/single-artifact-jvm-aot.md)
used standard Maven proxy settings and the environment's existing Java CA store,
with certificate validation enabled. Separate empty Maven caches successfully
packaged a real-MXC producer and independent consumer of the sole product GAV
`io.github.izuloom.korda:mxc:0.2.0-probe`. Both JVM classpath and JPMS executions
passed with the same single JAR: 48 native handles, 15 descriptor shapes,
v1.1.0 JSON/telemetry paths, 64 error cleanups and a static upcall stub with zero
Linux presenter calls. Only the x86_64 SO was extracted; the AArch64 resource
was a retained marker. The initial JPMS Native Image compiled but failed at
execution because unqualified resource metadata omitted the named module's
manifest. The corrected single JAR pairs each resource path with unqualified
and module-qualified entries. It passed fresh-cache producer/consumer packaging,
both JVM modes, and actual Maven-plugin classpath plus CLI JPMS Native Image
builds and executable runs. The JAR supplies FFM, resource and initialization
metadata; no consumer tracing configuration or hosted Feature was added.
These bounded results do not establish the full 763-symbol Java/Kotlin catalog,
AArch64 execution, complete loader hardening or successful Linux isolation.

The Task-01 merged-pin deep comparison and all four local document checks
passed, including 68 real temporary-Git tests. The earlier Design PR #8 mechanism
amendment passed actual PR/push checks 47304531098/47304646670; Design PR #9
established the Task-01 pin above. Design PR #7 remains a historical
checkpoint. Plan's containing task PR establishes its own remote integration
state. The handoff preserves those actual results separately from earlier
compilation, product-release and documentation evidence.

The research-completion gate was open at the Task-01 checkpoint. The host refused
NETLINK_ROUTE during unchanged default Bubblewrap setup, so genuine successful
isolation, paired security tests and isolated IO/PTY acceptance were still
pending. Positive LXC and matching AArch64 execution, real sandbox performance
and complete product acceptance also awaited further evidence.
The reviewed local VM alternative was blocked before boot by unavailable setup
prerequisites; it does not replace these results. No limitation is converted into
an accepted product capability or permission to weaken the requested isolation.

The five environment restrictions are recorded as E01-E05 in the pinned Design
`docs/mxc/research/environment-gates.md`. Under the user's continuation instruction,
they do not prevent coherent candidate design/plan integration and are not retried
until their actual authorized prerequisites change. Future product acceptance
still requires the applicable execution evidence.

The [handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md) records the merged
SHAs, PRs, CI states and experimental results for Task-01 and later milestones.
The graph's `integrated` state indicates that its candidate inputs exist at the
pinned Design commit.
