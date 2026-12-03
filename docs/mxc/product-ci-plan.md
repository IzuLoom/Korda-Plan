# Future Maven product CI

## Boundary

This document specifies future product infrastructure. The current Design/Plan
CI runs only documentation validation. It does not compile Java, run Rust native
builds, execute isolation tests, build Native Image executables or publish jars.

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
| `mxc-foundation` | `python3 eng/build/check.py` | Real reactor validate, Java 25 toolchain and target-only JPMS descriptor fixture |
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
| `mxc-dev` | `python3 tests/dev/check.py` | Dev API/Schema and stable separation |
| `mxc-aot` | `python3 tests/native-image/check.py` | Build and execute independent real MXC native consumers |
| `mxc-consumers` | `python3 tests/consumer/check.py` | Independent Java/Kotlin classpath/JPMS compilation |
| `mxc-jvm-tests` | `python3 tests/integration/jvm/check.py` | Full ordinary JVM real engine suite |
| `mxc-linux-tests` | `python3 tests/integration/linux/check.py` | All applicable Linux backend/CPU lanes and reference parity |
| `mxc-security-tests` | `python3 tests/security/check.py` | Real denials, no-fallback sentinels and loading/lifetime security |
| `mxc-performance` | `python3 tests/performance/check.py` | Reproducible distributions and bounded resource behavior |
| `mxc-packaging` | `python3 eng/package/check.py` | Actual jars/classifiers/BOM/licenses and fresh consumers |
| `mxc-compatibility` | `python3 tests/compatibility/check.py` | ABI/Schema/API/native cohort drift guards |
| `mxc-consumer-docs` | `python3 tests/consumer/documentation/check.py` | Guide example compilation and applicable real execution |
| `mxc-review` | `python3 eng/release/check-review.py` | Complete required review dispositions and evidence references |
| `mxc-release-acceptance` | `python3 eng/release/check.py` | Full clean local candidate, with publication disabled |

These are stable command contracts, not empty scripts to satisfy CI. Each packet
defines what its command must observe. The review checker validates a maintained
review record; an actual independent human/agent review remains required.

FOUNDATION can run before public packages exist: it validates the actual Maven
reactor and compiles the final main/Dev module descriptors in a target-only
fixture containing package-private anchors. It does not compile or publish a
fictional empty SDK. Full product compilation and API consumer checks require
the real API/SCHEMA/DEV package sources; fixture classes never satisfy those
checks and never enter production artifacts.

## Dependency impact

| Changed input | Required affected consumers |
| --- | --- |
| Root build/toolchain/plugin versions | Reactor, generators, Java/Kotlin/JVM/AOT and packaging |
| Upstream pin, C ABI/header or ABI generator | Native build, binding/layout, loader, lifetime, all native runtime consumers, AOT and packages |
| Stable Schema/generator/static codec | Typed API, policy, lifecycle, stable/dev boundary, consumers, JVM/AOT and packages |
| Dev-only Schema/API | Dev consumers, relevant JVM/AOT and package cohort; do not rebuild unrelated stable-only native code |
| Loader/runtime manifest/native resource | Integrity, capability, JVM/AOT, security and fresh package consumers |
| Lifetime/async/IO/PTY | Affected process/stream/terminal composition, concurrency/security/resource and JVM/AOT gates |
| Public facade/Javadoc | Signature/consumer compilation, relevant behavior and documentation examples |
| Maven runtime/BOM/POM packaging | Artifact inspection, clean package consumers, compatibility and release readiness |
| CI registry/checker | CI self-tests and current affected product checks |
| Ordinary prose | Zero product checks unless a registered executable snippet or genuine dependency is affected |

Rules are additive. One selected check runs once even when several inputs or
dependency paths reach it. Deletion and both sides of renames participate. A
registry change must not hide a surviving consumer of a removed path/rule.

## Linux jobs and cost control

Use JUnit BOM 6.1.3, Jupiter/Platform launcher and Surefire/Failsafe 3.5.4 for
ordinary JVM suites. Native Image gates use deterministic executable consumer
mains and exit assertions, without requiring reflection-based JUnit discovery.
Java 25 and Kotlin 2.5.0 independent compilation are their own gates. The native
release lanes target Ubuntu 24.04 LTS/glibc 2.39/OpenSSL 3 on x86_64 and AArch64;
both lanes execute JVM and Native Image against the same inspected artifacts.
Main/Dev/runtime/BOM identities and Schema/ABI fingerprints must match.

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

Current research executed Debian 13/glibc 2.41 x86_64 mechanisms and packaged
consumers. It did not establish the release-floor, AArch64 or genuine isolated
process/security positive lanes. Keep those acceptance states separate from
the existing JVM/AOT mechanism evidence.

## Publication boundary

Normal PR/push CI produces and verifies local candidates. Release credentials
must never be required for document checks, ordinary product tests or research
experiments. The future publication workflow requires separate authorization,
an exact reviewed commit and verified artifact cohort. This research does not
enable that workflow or publish any Maven artifact.
