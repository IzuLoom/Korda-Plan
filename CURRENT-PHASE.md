# Current phase: Korda-Mxc-01 Linux Task-01 accepted on mxc

## Authority

The user's 2026-12-04 Task-01 instruction authorizes production work in Korda for
MXC-FOUNDATION and the staged MXC-CI migration. This supersedes the earlier
research-only authorization for that bounded package. Java 25 FFM, the existing
`modules/mxc` layout and sole `io.github.izuloom.korda:mxc` product remain fixed.

Complete FOUNDATION's direct local `python3 eng/build/check.py` acceptance before
starting CI implementation. The first product PR combines the accepted local
foundation with removal of Hello smoke/executable-JAR steps and selection of
real Maven validate, JPMS and required safety checks. Independent review, every
planned PR check and `CI / Verification` must pass before merging into `mxc`.
Verify the merge commit's CI and record its SHA before completing the remaining
MXC-CI migration. Full SDK builds, package rehearsals and real JVM/AOT consumer
acceptance wait for their actual component inputs.

Work and PR bases remain `mxc` in all three repositories. Maven work is limited
to local builds, installation and consumption tests. Preserve release settings
and credentials; do not create release tags, publish packages, target `main` or
perform promotion. Other implementation packets are not started by Task-01.

The user selected the existing pinned graph and packets as the implementation
specification. Their `implementation_authorized: false` and `planned_candidate`
fields, associated schemas and immutable Design bindings retain the historical
research baseline. They continue to validate exact dependencies, ownership and
contract inputs; they are not the current execution-status ledger. This phase
record owns current authority and the
[Task-01 handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md#task-01-execution-checkpoint)
owns actual implementation, acceptance and integration status. Research success
does not supply missing product acceptance.

## Direction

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

## Readiness of the pinned research baseline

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
attempt. Bounded Task-01 product integration is complete on `mxc`. Full SDK,
matching AArch64, backend, JVM/AOT, artifact-cohort and signing acceptance remain
pending their actual component owners and execution evidence. No runtime-platform
capability or next-task authorization follows from this completed control work.
The handoff owns the exact candidate, routing and merged-commit evidence;
Plan PR #10 owns this documentation amendment's integration record.

The graph and all 29 implementation packets pin actual merged Design `mxc`
`302002758edd3a49a0dff7180820f0382f74d96f` with state `integrated`. That revision
contains all seven candidate contracts: C01/C07 revision 2, C03 revision 1,
C02/C04/C06 revision 3, and C05 revision 4. The public catalog contains 86 Java types and 763 symbols;
all 2,212 source API/Schema/ABI rows have exact dispositions and task/test links.
The six-input binding and seven exact contract revision/path entries have been
generated and checked against immutable Git objects at that merged SHA,
including reachability from fetched Design `mxc`. All 106 packet contract
references and both dependency declarations agree with those maintained inputs.

The new distribution decision keeps the existing `modules/mxc` parent-free POM
and one JPMS module, with Stable and Dev packages plus both Linux resource
families in the same main JAR. The root aggregator stays unpublished. RuntimeInfo
uses runtimeId(); AOT includes all bundled resources and extracts only the selected
family at execution. Both CPU lanes must accept the same main-JAR digest and
report its resource/AOT size cost.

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

The current merged-pin deep comparison and all four local document checks
passed, including 68 real temporary-Git tests. The earlier Design PR #8 mechanism
amendment passed actual PR/push checks 47304531098/47304646670; Design PR #9
established the current full pin above. Design PR #7 remains a historical
checkpoint. Plan's containing task PR establishes its own remote integration
state. The handoff preserves those actual results separately from earlier
compilation, product-release and documentation evidence.

The research-completion gate remains open. The current host refuses NETLINK_ROUTE
during unchanged default Bubblewrap setup, so genuine successful isolation,
paired security tests and isolated IO/PTY acceptance were not established here.
Positive LXC, Ubuntu 24.04/glibc 2.39 release-floor and matching AArch64 execution,
real sandbox performance, and complete future product acceptance are also open.
The reviewed local VM alternative was blocked before boot by unavailable setup
prerequisites; it does not replace these results. No limitation is converted into
an accepted product capability or permission to weaken the requested isolation.

The five environment restrictions are recorded as E01-E05 in the pinned Design
`docs/mxc/research/environment-gates.md`. Under the user's continuation instruction,
they do not prevent coherent candidate design/plan integration and are not retried
until their actual authorized prerequisites change. Future product acceptance
still requires the applicable execution evidence.

Use [the handoff](ledger/evidence/batches/Korda-Mxc-01/handoff.md) for actual merged
SHAs, PRs, CI states, experimental results and current Task-01 continuation.
`integrated` means the candidate inputs actually exist at the pinned Design
commit; it does not mean research acceptance, product implementation or Maven
publication is complete. The historical graph remains unchanged; the current
Task-01 authorization above does not accept unfinished product components or
authorize publication.
