# Maven product CI plan

## Boundary

This document specifies Maven product CI in Korda. The Design and Plan
repositories run their documentation validation separately.

The product uses the same engineering principle: Python owns classification,
dependency impact, Git event bounds, prerequisite setup and check execution.
YAML supplies event entry, checkout and one Python invocation on the declared
runner. Test entrypoints are local-first and identical in CI.

## Product entrypoints

```bash
python3 eng/ci/run.py --check mxc-api
python3 eng/ci/run.py --check mxc-aot
python3 eng/ci/run.py --all
python3 eng/ci/run.py --event pull_request --base TARGET_REF --head HEAD --list
python3 eng/ci/run.py --event push --base BEFORE_SHA --head HEAD
```

`--check` and the product checks below are to be implemented by MXC-CI; they are
not options or gates provided by this Plan repository's document runner. The
event adapter must validate the actual authorized product integration ref rather
than infer it from a default branch. Design/Plan integration remains `mxc` only.

## Task-owned check map

Every script listed below is created by the corresponding future implementation
task. It runs real builds/tests and returns nonzero on failure or a blocked
required prerequisite. Each script resolves repository paths from the product
root, uses pinned Maven/toolchain inputs and never reports a skipped required
case as passed. MXC-CI owns registration; the component owner owns the script.

All common-runner component gates have MXC-CI as an explicit acceptance
dependency in the implementation graph. Their drivers can be written in
parallel, but cannot be accepted before registration and real execution through
the integrated runner. FOUNDATION is accepted through its direct bootstrap
driver; CI runs its own self-tests directly before verifying its runner route.
These two bootstrap tasks have no circular dependency on CI acceptance.

| Check | Exact task entrypoint | Main acceptance surface |
| --- | --- | --- |
| `mxc-foundation` | `python3 eng/build/check.py` | Private reactor and parent-free sole product POM validate, Java 25 toolchain and one target-only JPMS descriptor fixture |
| `mxc-ci` | `python3 -m unittest discover -s eng/ci/tests -v` | Real-Git product selection and gate scheduling |
| `mxc-abi-generator` | `python3 tests/abi/check.py` | Regeneration, native layout/export proof and complete signature inventory |
| `mxc-native-build` | `python3 eng/native/check.py` | Fixed upstream native builds and matching-host execution |
| `mxc-loader` | `python3 tests/loader/check.py` | Integrity, extraction, symbol/version/platform and load concurrency |
| `mxc-schema` | `python3 tests/schema/check.py` | Complete stable Schema model/codec corpus |
| `mxc-api` | `python3 tests/api/check.py` | Exact public declarations and Javadoc |
| `mxc-errors` | `python3 tests/errors/check.py` | Native errors, buffer freeing and redaction |
| `mxc-ownership` | `python3 tests/lifetime/check.py` | Lease/close/use races and native lifetime |
| `mxc-platform` | `python3 tests/platform/check.py` | Actual backend prerequisite/capability semantics |
| `mxc-container` | `python3 tests/container/check.py` | One-shot LXC ownership and exact unsupported local phase outcomes |
| `mxc-process` | `python3 tests/process/check.py` | Real launch, wait, termination and exit |
| `mxc-streams` | `python3 tests/io/check.py` | Full-duplex IO, backpressure and bounded capture |
| `mxc-async` | `python3 tests/async/check.py` | Native cancellation, deadlines and close races |
| `mxc-pty` | `python3 tests/pty/check.py` | Real terminal IO, resize and shutdown |
| `mxc-policy` | `python3 tests/policy/check.py` | Typed policy mapping and actual enforcement |
| `mxc-telemetry` | `python3 tests/diagnostics/check.py` | Linux telemetry outcomes and separately labeled callback mechanism fixtures |
| `mxc-dev` | `python3 tests/dev/check.py` | Same-module Dev API/Schema, explicit experimental execution and stable signature separation |
| `mxc-aot` | `python3 tests/native-image/check.py` | Build and execute independent real MXC native consumers |
| `mxc-consumers` | `python3 tests/consumer/check.py` | Independent Java/Kotlin classpath/JPMS compilation |
| `mxc-jvm-tests` | `python3 tests/integration/jvm/check.py` | Full ordinary JVM real engine suite |
| `mxc-linux-tests` | `python3 tests/integration/linux/check.py` | All applicable Linux backend/CPU lanes and reference parity |
| `mxc-security-tests` | `python3 tests/security/check.py` | Real denials, no-fallback sentinels and loading/lifetime security |
| `mxc-performance` | `python3 tests/performance/check.py` | Reproducible latency/resource bounds, complete JAR/per-runtime size and all-resource AOT cost |
| `mxc-packaging` | `python3 eng/package/check.py` | One parent-free product POM/main JAR, both embedded runtime families, licenses, standard attachments and fresh consumers |
| `mxc-compatibility` | `python3 tests/compatibility/check.py` | ABI/Schema/API/native cohort drift guards |
| `mxc-consumer-docs` | `python3 tests/consumer/documentation/check.py` | Guide example compilation and applicable real execution |
| `mxc-review` | `python3 eng/release/check-review.py` | Complete required review dispositions and evidence references |
| `mxc-release-acceptance` | `python3 eng/release/check.py` | Full clean local candidate, with publication disabled |

These are stable command contracts, not empty scripts to satisfy CI. Each packet
defines what its command must observe. The review checker validates a maintained
review record; an actual independent human/agent review remains required.

FOUNDATION can run before public packages exist: it validates the actual Maven
reactor and sole product POM and compiles the final single-module descriptor in a target-only
fixture containing package-private anchors. It does not compile or publish a
fictional empty SDK. Full product compilation and API consumer checks require
the real API/SCHEMA/DEV package sources; fixture classes never satisfy those
checks and never enter production artifacts.

## Existing pipeline migration and final verification

This plan extends the actual one-product bootstrap pipeline. MXC-CI owns
`products.json` (`packages: [mxc]`), canonical `eng/ci` implementations, existing
same-named `scripts/ci` compatibility adapters and all five current workflows
(`ci.yml`, `build.yml`, `release.yml`, `release-tag.yml`, `security.yml`). Preserve
the existing CLI/environment arguments for product lookup, plan, verification,
version stamping, release inventory/bundle/readback, tag/notes and product-choice
synchronization. Move their release-safety and real-Git tests into the one canonical
`eng/ci/tests/` suite. No wrapper or workflow carries a second registry/planner.

The bootstrap currently derives JVM/AOT execution from a Hello smoke entry and
runs `java -jar`/`native-image -jar` on the SDK. FOUNDATION removes Hello and the
library Main-Class; CI removes that smoke expectation while the canonical registry
continues to select real independent consumer JVM/AOT gates. Empty smoke metadata
must never imply no SDK testing. Consumer mains own executable entrypoints, with
JVM/AOT execution accepted by their corresponding component tasks.

Retain the external `CI / Verification` check identity and derive its required
jobs from the new lane plan rather than stale Build/Rehearse/CodeQL assumptions.
A required missing, cancelled, failed or skipped job fails final verification.
Sparse release-control checkout includes canonical eng/ci and uses trusted
triggering-revision controls. The stage rules below distinguish a future component
with no committed inputs from an actual component whose required driver is missing.
Neither disposition is product acceptance. A successful scheduler fixture does
not pass a product gate. No final-product gate is added to the documentation runner.

Public readback compares the expected POM/main/source/Javadoc files and launches
an independent consumer against the downloaded SDK. The sole legacy Hello path
is read-only replay of audited published 0.1.0 at
`26191a0c92f611b55055d427abee7ccc61aa5a7e` with matching publication fingerprints.
Arbitrary tagged smoke metadata, unknown downgrade versions or failed SDK gates
cannot select it. Keep development POMs at 0-SNAPSHOT and stamp any chosen local
candidate once before native manifests and compiled trust; effective product POM
version supplies every runtime sdkVersion. The proposed 0.2.0 and declaration
0.2.0-design do not become hard-coded runtime identities.

## Dependency impact

| Changed input | Required affected consumers |
| --- | --- |
| Root aggregator, sole product POM, build/toolchain/plugin versions | Parent-free product validation, generators, Java/Kotlin/JVM/AOT and packaging |
| Upstream pin, C ABI/header or ABI generator | Native build, binding/layout, loader, lifetime, all native runtime consumers, AOT and packages |
| Stable Schema/generator/static codec | Typed API, policy, lifecycle, stable/dev boundary, consumers, JVM/AOT and packages |
| Dev-only Schema/API | Same-product Dev consumers, relevant JVM/AOT and packaging; do not rebuild unrelated native engine code |
| Loader/runtime manifest/embedded native resource | Both-family package integrity, selected-only extraction, capability, JVM/AOT, security and fresh consumers |
| Lifetime/async/IO/PTY | Affected process/stream/terminal composition, concurrency/security/resource and JVM/AOT gates |
| Public facade/Javadoc | Signature/consumer compilation, relevant behavior and documentation examples |
| Sole product POM/resource packaging and release inventory | Artifact inspection, clean single-dependency consumers, compatibility, public readback and release readiness |
| CI registry/checker | CI self-tests and current affected product checks |
| Ordinary prose | Zero product checks unless a registered executable snippet or genuine dependency is affected |

Rules are additive. One selected check runs once even when several inputs or
dependency paths reach it. Deletion and both sides of renames participate. A
registry change must not hide a surviving consumer of a removed path/rule.

## Integration selection and formal acceptance stages

The complete impact graph and the required jobs for an ordinary integration
event are separate outputs of the same canonical planner. Keep all 29 check
registrations, dependency edges and task-owned command contracts. First resolve
the real immutable before/base and after/head trees and compute additive impact
using both revisions' path rules and dependency graphs. Preserve every impacted
check and the reason it was reached in the emitted plan; stage selection must
not rewrite the impact graph or the task graph's acceptance dependencies.

An ordinary PR or branch push requires the directly changed component owners
and every impacted actual consumer. A component is actual when any owned
production input, executable test/fixture input or exact registered driver exists
in either compared committed tree. The registry owns the explicit path/type
evidence for that decision. A handler's absence, a local checkout, an untracked
file or a caller-provided status cannot prove that a component is future work.
Changing the registry cannot erase old ownership or a surviving consumer.
Emit the matched owned-input paths from each immutable tree and their registry
provenance alongside the required, absent-future or deferred-formal disposition.

Only a future component with no such inputs in either immutable tree may be
reported as `not_run` for ordinary integration. Record the component, compared
commit IDs, absent owned-input evidence and the reason that no current consumer
exists. This is an absence disposition, never a successful check, accepted task
or waiver of later acceptance. Adding that component's first source, fixture or
driver makes its affected gate required immediately. A deleted or renamed actual
component remains required through its old-tree evidence; a missing, deleted,
renamed or broken handler for any actual component fails closed. An unknown
non-document input must retain conservative affected checks; uncertain ownership
must not manufacture an absence proof. Ordinary prose remains subject to the
existing executable-snippet and genuine-dependency rules.

| Invocation or stage | Required execution and disposition |
| --- | --- |
| Ordinary PR/push integration | Changed component owners, all impacted consumers actual in either tree, and applicable CI/security checks. An absent future component remains visible as `not_run`. |
| Changed review/release controls | CI self-tests exercise the changed selectors, review records, version/signing/readback controls and failure paths without publication credentials. Their actual ordinary consumers still run. |
| Explicit `mxc-review` | Formal independent review after the task's acceptance dependencies are integrated and their exact-cohort evidence exists. Missing dispositions or evidence block acceptance. |
| Explicit `mxc-release-acceptance` | Formal local candidate acceptance after the reviewed integrated cohort and its dependencies exist; publication remains disabled and separate authorization is still required for any later promotion. |
| `--check ID` or `--all` | Execute the exact named full command or all 29 commands without the ordinary-event absence/stage filter. Missing drivers, prerequisites, required CPU/backend evidence or formal review/signing inputs remain nonzero blocked/failed results. |

Only `mxc-review` and `mxc-release-acceptance` are post-integration formal stages.
They remain impacted and visibly deferred in ordinary event plans, including
PRs changing their own controls; their completed acceptance cannot be a
precondition for integrating those controls. This changes scheduling, not their
acceptance criteria or independent-review requirement. No ordinary component
gate can be relabeled as a formal stage to avoid execution. After its required
checks pass, an integration PR may merge within current authorization, but its
merge alone never certifies the later formal review or release acceptance.

Apply the [current local Linux integration profile](test-and-acceptance-plan.md#current-local-linux-integration)
to ordinary `mxc` product checks in this milestone. Select the affected checks
from the real change and the integrated task inputs. The Maven package identifies
ownership. Schedule independent work inside it, including tests on different
operating systems, as soon as its inputs are ready. A test consuming a native
build waits for that build. JVM and AOT consumers can run in parallel after
the same inspected JAR is installed, using separate writable directories.
Run every available requested backend profile and retain each assertion's
outcome. Collect concrete capability deferrals independently from failures in
tests that ran. Missing evidence for a required outcome keeps the component
pending. A successful generic component on this host may coexist with a
deferred profile-specific case, which needs its own replay conditions and
release evidence.

For ordinary `mxc` PRs, merge queues and pushes on GitHub-hosted runners,
run every applicable case in its selected host job. Probe the
specific backend permission independently before deferring a case. Record
the runner observation and the unexecuted assertions. All independent compile,
JVM, Native Image, packaging and consumer checks still run when a runner has
no usable isolation backend. A runnable test failure or missing build input
keeps its failed or blocked result. Match each hosted permission deferral to
actual local Linux evidence from the same immutable reviewed product source.
Record each host's own JAR and loaded-library digests. Local qualification
uses one exact JAR for its JVM and Native Image runs. Keep untested outcomes pending.
Explicit checks, full runs and later release requirements retain their existing scope.

`CI / Verification` independently recomputes this plan from the immutable event
inputs and requires every scheduled job to succeed. It must reject forged
absence/stage dispositions and missing, failed, cancelled or skipped required
jobs; unselected future/formal work is never counted as passed evidence.

Preserve the narrowly reviewed metadata-only Java analysis applicability proof.
It examines the complete tracked Java/Kotlin footprint (`.java`, `.kt`, `.kts`),
not the repository's unrelated native or Python source. The only eligible
footprint is the exact two original paths below, both regular Git blobs with mode
`100644`, at the approved SHA-256 values recorded in the
[accepted bootstrap registry](https://github.com/IzuLoom/Korda/blob/acbfd182715784b21981238c736f035de30fbe55/eng/ci/registry.py).

| Exact Java input path | Approved SHA-256 |
| --- | --- |
| `modules/mxc/src/main/java/module-info.java` | `46296687f41c7047f5ac1d13ce87cf6966eb2b5dc9a789ac097451a8c95d342f` |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/package-info.java` | `ef6d0a475ec0ea1d187ab2a6508eb9de5d0aba9e9cd0fc977c55236c3d2eb05f` |

Adding, changing, moving or deleting any Java/Kotlin input, including a metadata
path, mode or byte change, restores normal Java analysis. A native/Python-only
component does not by itself invalidate this exact Java-footprint proof. Keep
the independently verified event attribution and narrow provider-result checks;
staged implementation is not a broader exemption. Neither an empty successful
scan nor a generic neutral/failed security verdict is accepted. All other active
security jobs remain required.

Real temporary-Git self-tests must cover both trees, a first component beside
absent future consumers, first source/fixture/driver introduction, deletion and
both rename paths, removed ownership/dependency rules, unknown non-document
inputs, forged absence evidence, and direct/full invocation of absent handlers.
They must also prove that changed formal-stage controls select their safety
tests without requesting signing credentials; explicit formal commands still
reject incomplete evidence; added Java restores analysis; and the final verifier
matches the actual PR/push job inventory. The observed PR and merge jobs must
be checked against the committed event plan before integration is recorded.

## Windows qualification and runtime jobs

The Windows qualification uses three active runtime targets. Native producers
run on appropriate hosts for `linux-x86_64`, `macos-aarch64` and
`windows-x86_64`. Windows binary inspection, C ABI calls, loader behavior and
Windows Native Image execution run on native Windows x64. The retired Linux
arm64 lane is recorded in the historical handoff.

The Git diff selects affected checks and dependent consumers. Schedule
independent native producers and platform-neutral checks in parallel. Each
parallel check has its own writable output. A packaging check waits for its
declared producer outputs. Independent JVM and Native Image consumers then use
the same frozen Maven candidate for that runtime set from separate writable
workspaces. Record the selected plan and run the same check
entrypoints locally and in CI. A backend-specific check records its runtime
prerequisites and requires execution evidence on an eligible host.

## Linux milestone jobs and cost control

Use JUnit BOM 6.1.3, Jupiter/Platform launcher and Surefire/Failsafe 3.5.4 for
ordinary JVM suites. Native Image gates use deterministic executable consumer
mains and exit assertions, without requiring reflection-based JUnit discovery.
Java 25 and Kotlin 2.5.0 independent compilation are their own gates. The
original Linux milestone defined promotion and release lanes for compatible
Linux x86_64 and AArch64 hosts, recording actual
distribution/kernel/libc/OpenSSL and ELF requirements; Ubuntu is an example;
both lanes execute JVM and Native Image against the exact same inspected main-JAR
SHA-256, whose POM has the sole product GAV. Java/Dev/embedded native identities
and Schema/ABI fingerprints must match. Do not rebuild a CPU-specific replacement
main JAR between lanes; native executables themselves remain target-specific.

Fast pure Java/API/Schema checks can run without privileged backend prerequisites.
Real MXC JVM, Native Image, Linux isolation/security and matching-CPU native
runtime execution are separate named lanes with explicit requirements. AOT and
native caches are keyed by toolchain, upstream source/lockfile, ABI signatures,
Schema, flags, target CPU/libc and product source inputs; stale cache reuse must
not bypass the changed-input dependency graph.

Use parallel jobs for independent lanes, but keep each lane's requirements and
acceptance state explicit. A successful unprivileged lane does not replace a
blocked backend lane. Do not broaden routine checks to every expensive gate
without a real dependency, and do not suppress a required gate to save time.

Record total main-JAR bytes, compressed/uncompressed per-runtime resource totals,
selected-family extraction/cache bytes and AOT executable bytes. AOT deliberately
includes every bundled native resource family; no target-pruning Feature is part
of the contract. Verify only the selected family is extracted/loaded and record
the download/AOT size cost of the unselected family. These are performance and
package obligations, not a claim of minimum size or zero extra cost.

Earlier research executed Debian 13/glibc 2.41 x86_64 mechanisms and consumers
under the superseded four-artifact design. Those observations remain historical;
they do not prove this single-product Maven/AOT package. The later JDK 21.0.13.1
single-JAR marker probe established bounded classpath/JPMS, stable/Dev visibility,
new runtimeId accessor and resource-selection behavior only. Its cold-cache
Maven plugin resolution failed JVM DNS at that historical stage. E-SINGLE-02
subsequently resolved the environment prerequisite with normal per-invocation
Maven proxy settings and the existing system Java trust store, then performed
fresh-cache Java 25 producer/consumer builds and real-MXC single-JAR experiments.
Its initial JPMS image compiled but failed to read its manifest; C05 revision 4
requires paired unnamed/named resource entries and actual executable runs in
both modes. Preserve that regression in the AOT/packaging drivers, not a green
image-compilation-only gate. The exact retry outcomes and boundaries are in the
pinned Design `docs/mxc/research/single-artifact-jvm-aot.md`. No release-floor,
matching AArch64 or genuine isolation/security positive lane is established by
these bounded probes.

## Publication boundary

Normal PR/push CI produces and verifies local candidates. Release credentials
must never be required for document checks, ordinary product tests or research
experiments. Ordinary source integration tests release controls through their
deterministic safety/self-tests; it does not invoke the post-integration signed
release-acceptance stage merely because a dependency edge reaches that node.
An explicitly requested formal local rehearsal retains all of its own artifact,
signing and evidence requirements and cannot be accepted from those self-tests.
The future publication workflow requires separate authorization,
an exact reviewed commit and verified artifact cohort. This research does not
enable that workflow or publish any Maven artifact.
