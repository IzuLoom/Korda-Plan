# Korda-Mxc-01 canonical handoff

## Windows x64 qualification

The Windows work starts from Korda `485b19984a0b446d364c3187d6f6ebf97b9114ea`,
Design `c7ac51d18ac440a4b2a08fb775ec544def19d8d6` and
Plan `074f023626988a059035fdf89b64548417cbef2f`. The upstream MXC reference is v1.1.0 at
`c66201839d63cae2239db5e92f1f1d6076cf5181`. Use the
[Windows acceptance plan](../../../../docs/mxc/test-and-acceptance-plan.md#windows-x64-qualification)
for the native C comparison, local Maven installation and independent JVM and
Native Image executions. The active runtime set is Linux x86_64, macOS arm64 and
Windows x64. The Linux milestone sections preserve the earlier arm64 results.

The Windows qualification uses integrated Design commit
`331cb5f3c0d903fb076170c47f9c83fe7cf1cddc` with MXC-C01 revision 3, MXC-C02
revision 4, MXC-C03 revision 2, MXC-C04 revision 4, MXC-C05 revision 5 and
MXC-C06/MXC-C07 revision 7. [Contract index](https://github.com/IzuLoom/Korda-Design/blob/331cb5f3c0d903fb076170c47f9c83fe7cf1cddc/docs/mxc/contracts/index.json)

Design PR #14 targeted `mxc` and passed document and verification checks on
both the PR and its merge commit. [Design PR #14](https://github.com/IzuLoom/Korda-Design/pull/14),
[PR CI](https://github.com/IzuLoom/Korda-Design/actions/runs/48832039821),
[merge CI](https://github.com/IzuLoom/Korda-Design/actions/runs/48832190653).

The host ran Windows 11 26H2 build `26300.10248` on an Intel Core Ultra 5 125H.
The tools were Windows SDK `10.0.28000.0`, MSVC `19.44.35230.0`, Rust `1.93.0`,
Maven `3.10.2` and GraalVM CE `25.6.5.1+2.1` (OpenJDK `25.0.5.1+2`).

On the original Korda revision, `python eng/ci/run.py --check mxc-packaging`
returned exit code 2 and reported that the registered MXC execution host must
be Linux. `python eng/build/check.py --toolchain-only` also returned exit code 2
and required Linux or macOS. On the same Windows host the official upstream
DLL, SHA-256 `e7ba97ff834bd7a3921a0d0292735cb807a5967013141da540c596bbe59f5bf2`,
started a ProcessContainer process through the C ABI and reported exit code 0
for that process. The DLL rejected a backend request for a different platform.
The generated Java FFM bindings passed 50 export and carrier checks, five
layouts with 20 field offsets, 23 constants and 256 error allocation and free
calls against the same DLL. Both Windows request probes returned the expected
invalid request and owned error. cbindgen `0.29.4` and jextract `25` generated
the same eight binding classes on repeated runs.

The official and source-built DLLs agreed on ProcessContainer behavior with
a 128 KiB binary round-trip. The official DLL also ran the optional
IsolationSession pipe and ConPTY cases, including resize from 80×24 to 92×37.
Its provision dry run returned status `0`. The default source build returned
status `2` for optional pipe and PTY launches and `4` for the provision dry run.
Run `python tests/integration/windows/check.py --library <dll>` from Korda
and add `--observe-optional-backends` when testing the official DLL's features.

The pinned source check verified 2,496 upstream files. The Windows dependency
check verified 117 production packages and their 117 notice texts.
`cargo-cyclonedx` `0.5.10` with Rust `1.93.0` generated the normalized Windows SBOM in
two source checkouts. The CycloneDX 1.6 output had SHA-256
`aa7f6f3021d4d57a446e6fe30e81be05cfa1147d7ba51f2f1acce771a1d8e25e`.

With `MXC_NATIVE_LIBRARY` set to the local candidate DLL, SHA-256
`f93cb3c09b5f3bd709d1aeb0633e50ba19a82931a3eebc5d2579cec6ef5655d3`,
`python tests/abi/check.py` passed PE verification, C, Rust and Java checks
for five structures and twenty field offsets, 50 FFM descriptor and carrier
checks, 23 constants and 256 error allocations with cleanup. Both Windows
request probes returned the expected invalid-request result and owned
structured error with a null result pointer.

The Windows native reproducibility gate rebuilt the runtime twice and
compared all 119 staged files byte for byte. The checks also exercised on
Windows an aggregate carrier generated with jextract on Linux.

In the Windows ProcessContainer reference case, blocking native wait applied a
500 ms execution timeout and returned exit code `-1` with `timedOut=true`.
In a separate run `try_wait` still reported a running child after 750 ms.
Calling `kill_for_timeout` then finalizing with native wait returned the same
exit code and timeout flag. The SDK's Windows pipe and inherited-stdio routes
start a finite budget after spawn returns. The serial control owner polls at
the deadline before requesting native timeout termination and publishes the
eventual native result as `EXECUTION_TIMEOUT`. On the original Linux path,
native `try_wait` applies the request timeout directly.

Korda qualification commit `0f7d32f06fd17f2424124a6e6d52a334ac7d86c2`, tree
`fe430e80f615ac3539439a23d664be7ef9cd55ce`, used a frozen local
`io.github.izuloom.korda:mxc:0-SNAPSHOT` candidate with the `windows-x86_64`
runtime. The main JAR had SHA-256
`0e1316ac91cf823a196e246367e8b637612fe1ae4073f62aa4a96f34d7771238` and its
Windows `runtime.json` had SHA-256
`849641cb00d504292164df29ccdad5e9aa8952bf0ec5ec8dd682ff5d8e9672b7`.
The root Maven reactor verification and the API declaration check passed, covering
763 symbols across 86 public types. Isolated Maven consumers compiled and ran
the Java classpath and JPMS scenarios. Independent compilation used Kotlin
`2.5.0` and passed nine Java and Kotlin negative fixtures. The Windows loader
check passed JVM classpath and JPMS operation, concurrent extraction,
integrity and filesystem control checks and Native Image loader execution.

The package gate installed the parent-free POM, main JAR, sources and Javadoc
into an initially empty local Maven repository and verified deterministic
CycloneDX output. It ran cold and warm JVM consumers and executed the Native
Image classpath and JPMS binaries from that same candidate. Each executable
verified 130 bundled resources and loaded the same Windows DLL recorded above.
The AOT ABI probe exercised 15 descriptor families and the Windows exports.
The package also exercised Windows telemetry consent dismissal. The main JAR
was 2,938,958 bytes. The classpath and JPMS executables were 25,075,712 and
24,948,736 bytes respectively. Use `python eng/package/check.py --runtime-set
windows --separate-consumers` with the frozen candidate inputs, plus
`python tests/consumer/check.py --kotlin-runtime` for independent compilation.

The Windows C and Java comparisons agreed on separate stdout and stderr,
binary pipe transfers, typed and exact-request timeouts, allowed and denied
file reads and the unsupported ProcessContainer PTY result. The supplemental
Native Image comparison exercised the actual Windows C reference results.
These results qualify the Windows runtime candidate. The complete distribution
records its combined runtime set separately.

The Debian x86_64 product CI self-tests passed 158 cases on the original
Korda `mxc` and 163 cases on the Windows candidate. The candidate's actual
PR diff selected 27 Linux, nine macOS arm64 and eight Windows x64 checks.

Korda commit `24b3d2dfcbdf0691ef791d87894d115e105405fd` passed the six Windows
candidate checks together through Korda's normal local CI entrypoint.

```powershell
python eng/ci/run.py --event pull_request --base origin/mxc --head HEAD --target mxc --job mxc-candidate-windows-x86_64
```

The Windows job reproduced the same main JAR and passed deterministic native
rebuilds. Foundation and Schema checks passed separately. The Windows binding
generator permits one retry in a fresh process after the observed upstream
libclang reparse crash.

Korda PR #34 merged into `mxc` as `8fd9632065609eb75743e978cc2eda22a159b315`.
All 18 PR jobs, including `CI / Verification`, passed at the qualified head on
the second attempt. Two macOS jobs had gone unassigned on the first attempt.
Branch CI started for the merge commit. [Korda PR #34](https://github.com/IzuLoom/Korda/pull/34),
[PR CI](https://github.com/IzuLoom/Korda/actions/runs/48843685305/attempts/2),
[merge CI](https://github.com/IzuLoom/Korda/actions/runs/48895644747).

The Plan document runner passed all four checks locally on Windows and on a
Debian 13 x86_64 guest. Its 75 self-tests all passed on Debian, including the
packet symlink case. On Windows that fixture skipped because the local account
lacked symlink creation privilege. The remaining 74 passed, including exact
routing of Unicode, tab and newline paths stored in Git trees.

## macOS arm64 qualification

The macOS follow-up uses the completed Linux milestone as its baseline.
It covers dependency-based CI, comparison with the fixed upstream C ABI, local
Maven consumption and JVM/Native Image execution on Apple Silicon. The
[acceptance plan](../../../../docs/mxc/test-and-acceptance-plan.md#macos-arm64-qualification)
defines the observations to collect. Submit one PR per repository targeting
`mxc`. The graph and task packets bind the integrated Design revision.
Advance that binding after the corresponding Design changes reach `mxc`.

The original Korda `mxc` revision `f5f9611` loaded its Linux runtime on Ubuntu
arm64 and reported `UNSUPPORTED_PLATFORM` on macOS. On macOS 27.2.1 arm64,
the official MXC 1.1.0 library and the library built from upstream `c662018`
passed the same 48-export C probe. The build used Apple Clang 21.0.0 and
Rust 1.93.0. Java and C agreed on Seatbelt file access,
exit status, stdout/stderr, binary pipes, PTY resize and timeout behavior.

Local consumers resolved the main JAR, sources, Javadoc and POM for
`io.github.izuloom.korda:mxc:0-SNAPSHOT` from an isolated Maven repository.
The combined main JAR had SHA-256
`1c7c29ed5b82738ee78ef5ef30c2b1c3859ea0d15e7cd5200a07a626a2a7f6de`.
That same JAR passed JVM and GraalVM CE 25.6.5.1 (OpenJDK 25.0.5.1) Native Image execution on
macOS arm64 and Ubuntu 24.04 arm64, on both the classpath and the module path.
Each native executable checked 338 bundled resources and exercised 15 C ABI
descriptor families. The cross-built Linux x86_64 ELF passed export checks.
Under x86_64 emulation, Ubuntu 24.04.5 loaded that library from the same JAR
on the classpath and module path, with cold and warm caches. The prior Linux
milestone below records the Linux backend and matching-hardware checks.

The candidate is Korda `e09eeae`. Its event-selected macOS job passed native
production, ABI, API, Java/Kotlin consumer, packaging and loader checks through
the same Python entry point used by GitHub Actions. Both proposals target `mxc`.
[Korda PR #33](https://github.com/IzuLoom/Korda/pull/33) and
[Design PR #13](https://github.com/IzuLoom/Korda-Design/pull/13).

## Linux milestone scope and authority

The current user task authorizes all remaining Linux MXC SDK implementation
nodes after accepted FOUNDATION/CI: Java 25 FFM, ordinary JVM and Native Image,
Stable/Dev in `modules/mxc`, and one `io.github.izuloom.korda:mxc` main JAR with
both Linux runtime families. QML, ORM, other operating systems and products are
outside scope. Development and test-driver work may proceed in parallel within
the packet write scopes. Acceptance requires integrated dependencies and actual
product evidence; unavailable required cases remain pending with a reason.

All remote repository/PR/CI actions use the GitHub connector. Browser features,
login and user browser handoff are prohibited. Every PR targets `mxc` and may be
self-merged after independent review and required successful checks, followed by
merge-commit CI verification. Do not target `main`, create release tags or publish.
Keep temporary source experiments, caches, raw logs, generated output and binaries
local. Current scope includes the specified local package rehearsal, not Central
credentials or publication.

The historical graph/packet candidate flags do not grant authority or report
execution status. The current user instruction provides implementation authority;
this record owns actual completion. Earlier Task-01 records below remain valid
within their bounded scope.

## Linux SDK execution checkpoint

The [component and package results](#linux-sdk-component-and-package-qualification)
and [installed JVM results](#installed-jvm-consumer-qualification) record the
core SDK and downstream JVM integration commits.

Started from Korda `acbfd182715784b21981238c736f035de30fbe55`, Plan
`ce87ed6fbd4827c7be944231dff9e55be0e7ec93`, and Design
`302002758edd3a49a0dff7180820f0382f74d96f`. All three remote trees and commit
identities were read through the GitHub connector and verified locally.

The user clarified that Ubuntu is an example and any compatible Linux host is
eligible. Design [PR #10](https://github.com/IzuLoom/Korda-Design/pull/10),
independently reviewed, advanced C06 to revision 4 and C07 to revision 3 and
merged as `5b55507403c5e32da17297d1091e66e4185b5b49`. Both planned document checks
and `CI / Verification` passed in
[PR run 47363491797](https://github.com/IzuLoom/Korda-Design/actions/runs/47363491797);
merged-commit document checks and branch verification passed in
[push run 47363628746](https://github.com/IzuLoom/Korda-Design/actions/runs/47363628746).
The graph, task inputs and immutable Design binding advance to that actual merge.
No additional Ubuntu/minimum-image gate applies. Actual ELF/libc dependency
checks, matching CPUs and real backend capabilities remain required.

Implementation is in progress in separate native/ABI, Schema/API/Dev, runtime
ownership/process/IO, and loader/integration write scopes. No remaining MXC node
is accepted by this policy amendment. Subsequent checkpoints record exact
product PRs, SHAs, CI, measured outcomes and outstanding gates.

### Integration-stage selection clarification

The implementation review identified a scheduling defect in the staged product
plan: ordinary transitive selection could require not-yet-created consumer
drivers, formal review of dependencies not yet integrated, and signed release
acceptance on the PR introducing those controls. The bounded clarification in
[the product CI plan](../../../../docs/mxc/product-ci-plan.md#integration-selection-and-formal-acceptance-stages)
and [MXC-CI](../../../../docs/mxc/tasks/MXC-CI.md) keeps all 29 registrations and
the complete immutable old/new impact graph. Ordinary integration requires
changed owners and impacted consumers with owned production/test/driver inputs
in either tree. Only components absent from both trees remain visibly `not_run`;
deletion, rename, missing handlers and uncertain non-document ownership cannot
hide an actual required consumer.

`mxc-review` and `mxc-release-acceptance` remain explicit post-integration formal
gates with unchanged dependencies and evidence requirements. Changes to their
controls require CI safety tests without release credentials. Full explicit
commands remain fail-closed. The existing exact two-file metadata-only proof
checks the complete Java/Kotlin footprint's paths, modes and hashes. Any Java/
Kotlin addition, change, move or deletion restores analysis; native/Python-only
work does not invalidate that Java proof.
Every actual CPU/backend/JAR-cohort requirement remains mandatory, so this
clarification cannot turn the current missing backend or AArch64 evidence into
a successful SDK integration or formal acceptance.

The independently reviewed clarification merged through
[Plan PR #12](https://github.com/IzuLoom/Korda-Plan/pull/12) as
`aaef7b580f8202fb1ba6619429fca12c97d5403e`. Its selected document check and
`CI / Verification` passed in
[PR run 47387510038](https://github.com/IzuLoom/Korda-Plan/actions/runs/47387510038);
document checks and branch verification passed in
[merge run 47387760504](https://github.com/IzuLoom/Korda-Plan/actions/runs/47387760504).
The graph's dependencies and Design
`5b55507403c5e32da17297d1091e66e4185b5b49` binding are unchanged.

### Accepted MXC-CI staging and preparation follow-up

[Korda PR #11](https://github.com/IzuLoom/Korda/pull/11) implements the bounded
selection rule and explicit pinned-input preparation. Its reviewed head is
`06c17f3bf66d32cb9e2a5a63ea322eed48a58cf1`, tree
`ff59d986f255eda73709be297a2bd7a028955617`, and its `mxc` merge is
`821ec07ce34b0e3436476f245c4f1306cd82e50f`.

Independent reviewers reproduced and closed two selection defects before the
PR: deleting a handler and its registry ID could remove a required check, and
deleting the last Java class could incorrectly restore the metadata exception.
The final control retains all 29 immutable check identities, validates both
event registries, and checks the complete Java/Kotlin footprint in both trees.
Deleting the entire Java/Kotlin population also retains normal analysis.
Preparation selects no checks, preserves ordinary download/build failures and
does not grant backend capabilities or change isolation settings.

The complete registered `python3 eng/ci/run.py --check mxc-ci --prepare
--install-system` command passed 135 tests locally and in the actual PR job.
The same 135 controls passed in an isolated tree containing the SDK source and
formal review owner. Foundation F01–F08 also passed on the CI-only branch;
whole-SDK Maven verification on that scaffold still required the later real
Schema/Dev packages and was not claimed as successful product acceptance.

The actual committed PR diff selected only `mxc-ci (linux)`, Actions/Python
CodeQL, dependency review and secret scan. The remaining 27 affected future or
formal checks were explicitly `not_run`; no legacy Build/Rehearse job ran.
All six planned jobs and `CI / Verification` passed in
[PR run 47390681964](https://github.com/IzuLoom/Korda/actions/runs/47390681964).
The [merge run 47391155380](https://github.com/IzuLoom/Korda/actions/runs/47391155380)
passed all five required jobs and branch verification; dependency review was
the sole planned push skip. Connector readback matched both actual job sets and
the verifier logs to their immutable Git event plans. This accepts the MXC-CI
follow-up only; the remaining SDK component and formal acceptance nodes remain
pending.

### SDK recovery checkpoint and remaining product evidence

A resumed execution environment no longer contained the previous local source,
tool caches, native libraries, candidate JARs or raw logs. Already merged PRs and
the retained formal SDK Git tree were unaffected. All retained source blobs and
trees were reconstructed through the connector and verified against their Git
hashes; the latest integrated CI was preserved. The formal source checkpoint
[`77a47eeafd35db81861e34aaf9e47e380b282aa4`](https://github.com/IzuLoom/Korda/commit/77a47eeafd35db81861e34aaf9e47e380b282aa4)
has tree `a55153096ae7d3792df1750b0afdf3f794f9e4dc`. It is an unaccepted source
checkpoint, not a merged SDK node or tested candidate.

The reproduced outstanding IO defect is concrete: an actual 32 MiB Native Image
allocation failure bypassed a broad `Throwable` handler and left three owned
file descriptors open. The pinned GraalVM source documents that allocation
exception edges require an explicit `OutOfMemoryError` handler. Later review
found that an outer typed handler alone is insufficient: it must cover the
acquired-resource body. A separate native-cleanup mechanism baseline also left
one native allocation live with zero destructor calls. The independently
reviewed loader correction is separate from these runtime defects; normal-path
error, telemetry and loader tests do not close them. Two automatic content-risk
interruptions left the runtime correction and security-receipt drafts
unintegrated. Their presence must not be reported as an approved fix or retried
unchanged through another worker. Continue independent work and retain the
specific pending review and actual-product revalidation requirements.

Rebuild an immutable candidate from the corrected source, revalidate affected
components and retain the exact new artifact identities. Earlier observed
candidate results do not approve regenerated bytes. Matching AArch64 execution,
working Bubblewrap/LXC allow/deny controls, complete cold-consumer parity and
formal review/release evidence remain separate requirements. No transient
artifact was uploaded and no product was promoted or published.

### Accepted MXC-NATIVE-BUILD

[Korda PR #12](https://github.com/IzuLoom/Korda/pull/12) merged into `mxc` as
`4a458f88ea352806b52f33aece07b00307ab611d`, after independent source and actual
CI review. Its final reviewed head is
`4eb3877c8ff7d1839a7062c1d3b4047dd0aec343`, tree
`bd617fc1d814453c14e8133a71a51894d58607af`. Downstream work may use this merge
as the accepted native-producer dependency.

The producer builds the fixed Microsoft MXC `v1.1.0` source
`c66201839d63cae2239db5e92f1f1d6076cf5181` with no optional native features.
The complete registered command is:

```bash
python3 eng/ci/run.py --check mxc-native-build
```

With the declared prerequisites provisioned, it passed on actual Linux
`x86_64` and `aarch64` CPUs in both PR and merged-commit CI. Each lane checks
the ELF architecture, system-library version requirements, 48 Linux exports,
five native structure layouts and twenty field offsets, compiler/source/ELF
rejection controls, complete 108-package CycloneDX production graph and two
fresh-directory inventories of 110 byte-identical runtime files. The SDK
version is read from the product's effective POM. Actual CI hosts used Ubuntu
24.04 and glibc 2.39; this is an observed host, not a distribution requirement.
Local matching-x86_64 verification also passed on Debian 13/glibc 2.41.

The first [PR run 47467787848](https://github.com/IzuLoom/Korda/actions/runs/47467787848)
failed on x86_64 because Maven Help `evaluate` performed an internal
`help:evaluate` prefix lookup without plugin-prefix metadata. Native compilation
had succeeded. The reviewed correction uses the fully qualified pinned Help
3.5.1 `effective-pom` goal and validates the fresh effective product XML; it
does not substitute a guessed version or hide Maven failures. Nine bounded
controls and a real offline Maven fixture reproduced the old failure and
verified inherited/command-line version resolution with the correction.

At the corrected head, all seven planned PR jobs and `CI / Verification`
passed in [PR run 47469222374](https://github.com/IzuLoom/Korda/actions/runs/47469222374).
The second run for the same head,
[47469220637](https://github.com/IzuLoom/Korda/actions/runs/47469220637), also
passed. The actual immutable Git diff selected the two native CPU lanes,
planning, Actions/Python CodeQL, dependency review and secret scan; no legacy
Build/Rehearse or unrelated absent SDK driver ran.

The [merge run 47470244070](https://github.com/IzuLoom/Korda/actions/runs/47470244070)
passed all six required jobs, including both actual CPU native gates, plus
branch verification. Dependency review was the sole planned push skip.
Connector readback matched the entire actual push plan to the locally computed
`821ec07ce34b0e3436476f245c4f1306cd82e50f` to
`4a458f88ea352806b52f33aece07b00307ab611d` Git plan and matched every actual
job conclusion to that plan. The required PR rule remained active with no
bypass. This accepts `MXC-NATIVE-BUILD`; it does not establish consumption of
one final SDK JAR on both CPUs or acceptance of ABI, loader or backend behavior.

### Integrated MXC-ABI-GENERATOR

[Korda PR #13](https://github.com/IzuLoom/Korda/pull/13) merged from
`cce51c062a2be22d3bfb0b1e73cc5d0edb6d5acb` into `mxc` as
`9c5a6de8d669e89f9b3b1fd322573f8217dfa240`. It consumes the accepted native
producer at `4a458f88ea352806b52f33aece07b00307ab611d`. The driver builds a
matching engine when a fresh runner has no explicit library. At the final head,
it also reconciles the emitted Native Image signatures and options with generated
FFM descriptors, including mutation controls. The PR records an independent
review of callback and manifest handling and the local Debian 13 x86_64 run.

The actual Git diff from the native merge to the PR head selected native-build
and ABI-generator on both CPUs, planning, Actions/Python/Java CodeQL, dependency
review and secret scanning. All ten jobs and `CI / Verification` passed in
[PR run 47472539064](https://github.com/IzuLoom/Korda/actions/runs/47472539064).
The merged commit's [push run 47473413740](https://github.com/IzuLoom/Korda/actions/runs/47473413740)
passed the nine planned jobs and branch verification. Dependency review was the
sole planned push skip. Downstream owners can use the merged SHA for the ABI
dependency. The permanent product test command is
`python3 eng/ci/run.py --check mxc-abi-generator`.

The current local acceptance uses the available Linux host. The SDK still
includes individually verified x86_64 and AArch64 resources. Native execution,
JVM and Native Image measurements use the host's matching resource and record
the actual CPU, distribution, kernel and libc. A second physical host is outside
this round. Component development may proceed in parallel. The CI scheduling
unit for product checks is the Maven package. Formal acceptance still needs
the complete set of applicable checks on the reviewed product and evidence of
actual backend capability.

### Current local Linux integration profile

[Design PR #11](https://github.com/IzuLoom/Korda-Design/pull/11) merged to
`mxc` as `810366750845a5e3d43cb3369f6d53475ff4552a`. C06 revision 5 and
C07 revision 4 define local integration on one Linux host, with both real
native inventories and one inspected JAR used for host-matching JVM and Native
Image execution. The graph and all task packets bind that Design commit.
The [PR verification](https://github.com/IzuLoom/Korda-Design/actions/runs/48538240855)
and [merged verification](https://github.com/IzuLoom/Korda-Design/actions/runs/48538345371)
passed.

Exercise each available requested backend and record concrete prerequisites
for profile-specific deferred cases. Failed assertions on runnable profiles
remain failures. A missing required outcome stays pending. Release or promotion
requires the complete matching-CPU and backend matrix and separate authorization.

### Integrated package-level MXC-CI on Linux

[Korda PR #18](https://github.com/IzuLoom/Korda/pull/18) merged reviewed head
`12c63e875d635cf579be72d797c77781f68ab64f` to `mxc` as
`1882ec70631dacb2f9ac9787b22d3e5db6ca0704`. The actual Git diff from
`9c5a6de8d669e89f9b3b1fd322573f8217dfa240` selected the CI, native-build
and ABI drivers inside one `Check mxc (linux)` product job. Local verification
passed 136 CI tests. Independent review checked immutable event selection,
dispatch and failure propagation. [PR run 48531105542](https://github.com/IzuLoom/Korda/actions/runs/48531105542)
passed all seven planned jobs and `CI / Verification`. The merged commit's
[push run 48532729918](https://github.com/IzuLoom/Korda/actions/runs/48532729918)
passed all six planned jobs and branch verification. Dependency review was the
planned push skip.

On this Debian 13 x86_64 host (glibc 2.41, kernel `6.12.63+deb13-amd64`),
the registered native build verified both real Linux runtimes. The registered
ABI command compared five native layouts, 20 offsets and 23 constants, checked
48 callable handles and exercised 256 real error/free cycles. Downstream owners
can use the CI integration SHA above and the native/ABI merges already recorded.
SDK integration and final candidate acceptance remain separate task outcomes.

### Verified MXC-CI package candidate handoff

[Korda PR #20](https://github.com/IzuLoom/Korda/pull/20) merged reviewed head
`4e8fe6d40a9d6d79ec4ff75702b97247a183ab55` to `mxc` as
`57cdffa80fb622eab50c119c35cb8212f7147244`. The package job builds the SDK
once, freezes the main JAR, POM, sources and Javadoc, and checks their hashes
after each selected driver. Changing the JAR between two drivers now fails the
job and prevents dependent checks from using the modified file. A failed build
preserves the independent source, ABI and native checks. Missing tools for one
backend allow the available profiles to run before the strict check reports
the gap.

The real PR diff from `1882ec70631dacb2f9ac9787b22d3e5db6ca0704` selected
CI, native-build and ABI-generator in one Linux package job. 138 local CI tests
passed, including failed/capability-blocked assembly, stale external candidate,
in-job mutation and historical Java metadata coverage. The freeze helper also
rebuilt and verified the unclassified SDK JAR on Debian 13, SHA-256
`f0c66b2e3debe45c0e09a70914d04d263ecdf5a7e14b8743516d02eb9a3245b0`.
The loader reviewer independently reproduced the mutation and revalidated its
correction. All seven planned jobs and CI / Verification passed in
[PR run 48538771190](https://github.com/IzuLoom/Korda/actions/runs/48538771190).
The six planned jobs and branch verification passed in
[merge run 48540494318](https://github.com/IzuLoom/Korda/actions/runs/48540494318).
Dependency review was the planned push skip.

### Hosted integration and local Linux qualification

[Design PR #12](https://github.com/IzuLoom/Korda-Design/pull/12) merged into
`mxc` as `59761bcdc01911fa4dd3f87403252e9981da53e5`. C07 revision 5
requires ordinary hosted jobs to exercise every runnable case. A demonstrated
runner permission limit identifies the specific assertions that require local
qualification. Both builds use the same reviewed source. Each host records
its own JAR and loaded-library digests, and local JVM and Native Image tests
reuse one exact local JAR. Missing local results remain pending. The
[PR checks](https://github.com/IzuLoom/Korda-Design/actions/runs/48547042551)
and [merged checks](https://github.com/IzuLoom/Korda-Design/actions/runs/48547261081)
passed. The graph and task packets now bind this integrated Design revision.

### Verified hosted Linux permission probes

[Korda PR #21](https://github.com/IzuLoom/Korda/pull/21) integrated reviewed
head `8f93f90bccc102a967c4c6976f23db1c172d77ab` as
`22090dfb37736a9d0b4706afd24a27c595cbf2f7` on `mxc`. The hosted
MXC job probes private user/network namespaces for Bubblewrap and a temporary
no-network LXC container with create, start and attach. A confirmed runner
permission error identifies the affected profile. Tool failures and product
assertion failures still fail the relevant check. The explicit component
commands preserve their complete local acceptance requirements.

The real PR diff selected CI, native-build and ABI-generator in one MXC
package job. The registered local CI check passed all 145 tests. On Debian 13
x86_64, glibc 2.41, kernel 6.12.63+deb13-amd64 and UID 1000, the actual
Bubblewrap probe and all three unprivileged LXC operations succeeded. These
probe results establish which local profiles can run product tests.
The independent ownership reviewer checked permission classification and
explicit local routing. All seven planned jobs and CI / Verification passed in
[PR run 48546146131](https://github.com/IzuLoom/Korda/actions/runs/48546146131).
The six planned push jobs and branch verification passed in
[merge run 48547858628](https://github.com/IzuLoom/Korda/actions/runs/48547858628).
The push planner excluded PR-only dependency review.

### Disposable hosted LXC workload configuration

[Korda PR #22](https://github.com/IzuLoom/Korda/pull/22) merged the MXC-CI
amendment at `dd49a7b529690b45ce1954e205bc75b7162fc80e`. The earlier
hosted SDK run passed unprivileged LXC create, start and attach, then lost
the container's init PID during real workloads. The disposable runner profile
now starts `/usr/bin/sleep infinity` as PID 1. The runner keeps its assigned
UID/GID mappings, network configuration and confinement. Existing account
profiles retain their configured init.

On Debian 13, glibc 2.41, x86_64, the generated profile passed the three
LXC prerequisites and returned the expected 4,096 bytes from the same policy
under Java, Native Image and the upstream C engine. The temporary profile
and storage were removed after the test. Both the direct and registered CI
self-checks passed all 145 tests. The actual PR and merge diffs each selected
`mxc-abi-generator`, `mxc-ci` and `mxc-native-build` in one MXC package job.
The seven planned PR jobs and `CI / Verification` passed. The six planned
push jobs and branch verification passed. Dependency review was the planned
PR-only job. [PR verification](https://github.com/IzuLoom/Korda/actions/runs/48565563132)
and [merge verification](https://github.com/IzuLoom/Korda/actions/runs/48569783121).

### Linux SDK component and package qualification

[Korda PR #19](https://github.com/IzuLoom/Korda/pull/19) merged into `mxc` as
`72a8ff9d48378fe3fbf585b8710ed40e445f560b` after independent source review.
Its reviewed head `2970d3aeb99b7af2e7ddebe2004840848141c5be` and merge both
have tree `b18cc0e2dcefdeff02e34babb9372681b8ddcb6d`. The real PR diff
selected one MXC package with 22 checks across 233 paths. All seven planned
jobs and `CI / Verification` succeeded in [PR run 48604748451](https://github.com/IzuLoom/Korda/actions/runs/48604748451).
The exact head also passed the complete registered 22-check package on Debian
13. The local package log SHA-256 was
`c30e044097e9b6e4b551e66aed56eafbc35d6a7cd1b29b2469f745930d7806ef`.
The Ubuntu 26.04 hosted x86_64 runner used glibc 2.43, main JAR
`6deb2fa61e7e36a591508677d6c2aad7fc2e3e604a5ce346a687b332bdc51a2d`, and
loaded library `44220d65f3150ff61108c657e16664e54028a01555c280a103b1aab7bbbbd66e`.
The package reported nine privileged-LXC deferrals on that runner.
The Debian development build was `io.github.izuloom.korda:mxc:0-SNAPSHOT`,
SHA-256 `80f4ba08ffc746753cc89aea810a0021ecfb8eb7d8cc69ab30bbd28a8f0f717b`.
The independent versioned packaging control used `0.2.0`,
SHA-256 `4683c70ddb94dd8acdc57d37940b63bd3cb2ed419f739b2e797d67a47c0a91a6`.
The x86_64 and AArch64 ELF SHA-256 values were
`cea014aba544eb1610e603ceb5e6c03f78b1336f8d99c97c8982b4ee8885b57e` and
`08a259663914a0d5193b5a4699a12d2f2168d6a381ca34fb1e9f67c2a6ab297c` in the two
Debian builds. Debian 13 x86_64, glibc 2.41, kernel 6.12.63+deb13-amd64 ran the
matching library. The two runtime inventories were separately inspected.
Ordinary UID 1000 exercised Bubblewrap and unprivileged LXC. A disposable
root environment exercised privileged LXC. Exact identity and individual
test outcomes are retained with their owning runs.

| Nodes | Local observations |
| --- | --- |
| MXC-LOADER | Cold concurrent extraction and interrupted, damaged, read-only and noexec cases. The packaged JVM and Native Image loaded the matching ELF. |
| MXC-SCHEMA, MXC-API | 785 source rows, 191 historical checks, 496 Stable and 1,735 generated comparisons, and 108 wire behavior assertions. The API check compared 763 declarations across 86 types, exercised 36 behaviors and checked the JPMS exports. |
| MXC-OWNERSHIP, MXC-ERRORS | Concurrent close and in-flight ownership, 18 unconfirmed-release controls, native error buffer cleanup and 4,645 error assertions in each VM mode. |
| MXC-PLATFORM, MXC-TELEMETRY, MXC-DEV | 71 platform assertions and genuine backend launch controls. The Linux engine telemetry/consent suite ran 518 assertions, with 17 callback-fixture assertions tracked separately. Default and explicit Dev calls recorded zero forbidden native dispatches. |
| MXC-CONTAINER, MXC-POLICY, MXC-PROCESS | 39 lifecycle-refusal assertions plus six LXC container checks, 61 policy preflight assertions and six same-backend filesystem controls. Launch/wait/termination suites ran 10,036 assertions per tested backend. |
| MXC-STREAMS, MXC-ASYNC, MXC-PTY | Full-duplex IO, slow readers and 22 allocation/rollback checks. Async exercised 10,116 assertions per tested backend. PTY JVM and Native Image verified 24,576 and 131,072 bytes against exact digests and an independent 200 ms incomplete-drain control on each of three backends. |
| MXC-AOT, MXC-CONSUMERS | One installed SDK JAR for classpath and JPMS Native Images. Each consumer image verified 231 resources. A separate ABI image executed all 15 FFM descriptor families. Removing named-module registration compiled and failed the dynamic lookup at runtime. Independent Java/Kotlin consumers checked nine negative cases. |
| MXC-PACKAGING, MXC-CONSUMER-DOCS | Cold-cache JVM and AOT consumers checked the same JAR digest and matching loaded ELF. Both inventories, sources, Javadoc, POM, notices and SBOM were inspected. Ten literal Java/Kotlin examples and classpath/JPMS JVM/AOT recipes ran. |

The original Ubuntu 24.04 LXC 5.0.3 relay lost a fraction of short-lived PTY
output despite exit 0. An independent direct-C control reproduced the loss.
The ordinary package now uses an Ubuntu 26.04 runner with LXC 6.0.6. Its
signed package preparation preserves native architecture variants, resolves
the AArch64 build inputs, and gives the package manager scoped access to its
temporary indexes. The 65,536-byte host pipe control and its double-capacity
burst passed locally. On the preceding PR head `680cc429`, all 22 selected product checks completed
on the hosted runner. Nine checks recorded privileged LXC as a local-only
prerequisite. The final verification job on that head reproduced a separate
checkout failure when it used working-tree attributes to check preserved
upstream license bytes. Head `2970d3ae` reads the attributes of the tested
commit. The same event produced identical plans in full and sparse checkouts.
The ordinary-source whitespace negative still failed as required. The actual
hosted plan matched the local sparse final verifier over 233 changed paths
and one product job. [Previous hosted product job](https://github.com/IzuLoom/Korda/actions/runs/48590949384/job/149310594244)
[Independent review](https://github.com/IzuLoom/Korda/pull/19#pullrequestreview-6284887546)

The [core merge push](https://github.com/IzuLoom/Korda/actions/runs/48616627656)
completed the same 22 checks in one product job. All six planned jobs and
`Branch verification` passed. The hosted job recorded nine privileged-LXC
deferrals. The local and hosted plans matched for the actual 233-path push;
the hosted package result digest was
`82e1766fa86c3a27ccaa558646cc33d7276fc3796a82288e26b43c488c5a23f8`.

On Debian 13, the registered `mxc-aot` driver completed on the signed core
merge with the stamped `0.2.0` JAR (`4683c70d…`). The UID 0 local Linux
profile ran Bubblewrap and privileged LXC. All 13 Native Image suites and
the outer command returned 0. Both backends passed 10,116 async and 10,036
process assertions each. The privileged LXC store was empty after cleanup.

UID 1000 ran each of the 18 newly integrated node commands on the same
signed commit and stamped JAR. API, Schema, loader, ownership, errors,
platform, telemetry, consumers, consumer docs and packaging returned 0.
Dev, container, policy, process, streams, async, PTY and AOT each returned 2
and identified the privileged-LXC prerequisite. UID 1000 exercised the
applicable Bubblewrap and unprivileged-LXC operations. For example, the
container run recorded 39 lifecycle refusals and six unprivileged-LXC
ownership assertions. All four Maven artifact digests were checked before
and after every command. The 18-command index SHA-256 was
`2b7380725439588c4b9dfceec90bee7c38a4e2e11ab4d2fac9b867571830f7da`.

In the UID 0 AOT run, all four resource and ABI probe images compiled.
Classpath and JPMS each found 231 resources and loaded
the x86_64 ELF (`cea014ab…`). The ABI image exercised 15 descriptor families.
The image with the named registration removed compiled and returned 1 on the
expected dynamic resource lookup. The verified run summary SHA-256 was
`8e7dae14f36e21597176c1f9a2e9ef04dcefb8135c6cca653f6fb55f497207dc`.

The first root run returned 1 with 10 of 13 suites passing. Its private PID
namespace used an init that left orphaned LXC children as zombies. Retesting
the same three Native Images with a child-reaping init and then rerunning the
full driver established the cleanup result above. Use a child-reaping init
inside the private namespace to reproduce the root run.

The separate R08 Native Image first-telemetry-call stall
after exhausting a 32 MiB heap remains open for promotion and requires
reassessment on the reviewed cohort. The integrated review and versioned
local release rehearsal retain their own execution and evidence requirements.

On the signed core merge `72a8ff9d`, the local `0.2.0` assembly rebuilt both
ELFs and reproduced all four Maven artifact digests. The main JAR was 5,631,694
bytes. Starting from an empty Maven repository, the classpath and JPMS JVM
consumers exercised cold extraction and warm reuse. Both Native Images also
loaded the matching x86_64 ELF from the same JAR. The consumer receipt digest
was `9a4eb0cce5696de09d623e8830adc07dc4c042dc835db182063e9ba6bc80ab07`.
Three CycloneDX SBOMs matched their subject digests and all five negative
bundle controls ran. The unsigned local assembly receipt digest was
`546a72ae3957a28422212dd5a1c54b68ad133efa5766eb0195a25af44ceabeba`.

### Installed JVM consumer qualification

[Korda PR #23](https://github.com/IzuLoom/Korda/pull/23) integrated
`MXC-JVM-TESTS` at `3fd2cc7cb6afde8583964ee6562a5d8d52d9c029`. Its four
changed files selected only `mxc-jvm-tests` in the MXC package job. The
reviewed head `65e1e1078c69c68b37425f9c3d23b3d266c47c44` and the signed
merge have the same tree. All seven planned jobs and `CI / Verification`
passed in [PR run 48616835756](https://github.com/IzuLoom/Korda/actions/runs/48616835756).
The hosted Linux job passed all 14 cases and both installed-JAR consumers.
The signed [merge push](https://github.com/IzuLoom/Korda/actions/runs/48620963616)
passed all six planned jobs and `Branch verification`. The local and hosted
merge plans matched over the four changed paths. Dependency review was
skipped on this push as planned.
[Independent review](https://github.com/IzuLoom/Korda/pull/23#pullrequestreview-6285891540)

On Debian 13, the local UID 1000 run exercised Bubblewrap and unprivileged LXC.
A private UID 0 run exercised privileged LXC. Each run passed all 14 cases
without a skip or abort. Each exercised a classpath consumer and a named-module
consumer against the same `0.2.0` main JAR (`4683c70d…`) and x86_64 ELF
(`cea014ab…`) identified above. The respective receipt SHA-256 values were
`a4d5ebda1f122abd96073bf1cfe048b905c44c5e5a28d4680b5527d8ddb8b2c0` and
`27d7edb7ecea383b592f8231a251c00abce1efac6da68baab56579ed8c52b79d`.
The original strict `python3 eng/ci/run.py --check mxc-jvm-tests` returned 2
under UID 1000. Seven cases reported the specific privileged-LXC prerequisite,
seven passed, and both independent consumers completed. The two scoped runs
record their own identities and the concrete reason for each excluded profile.

### Linux backend parity

[Korda PR #25](https://github.com/IzuLoom/Korda/pull/25) implemented
`MXC-LINUX-TESTS` on the integrated JVM commit `3fd2cc7c`. Its head
`26b674a90b48a23dfc7d16434456940f78afed8a` and its signed `mxc` merge
`a4f84e26e0a49f49569694067801c6ff4d94472a` have tree
`1251a3bf778e1936a923135dde1f786e0d728866`. The 14 changed files selected
only `mxc-linux-tests` in one product job. All seven planned PR jobs and
`CI / Verification` passed. The hosted job ran JVM and Native Image with
Bubblewrap and unprivileged LXC. It recorded the root-only LXC prerequisite
for both modes. [PR verification](https://github.com/IzuLoom/Korda/actions/runs/48621735444)
On the signed merge the local and hosted diff plans matched. All six planned
push jobs and `Branch verification` passed. The planned PR-only dependency
review was skipped. [Merge verification](https://github.com/IzuLoom/Korda/actions/runs/48624564139)

On Debian 13 x86_64 with glibc 2.41, the SDK and direct C ABI used the same
stamped `0.2.0` JAR and native library recorded above. Both modes used the
same serialized request as their matching C control. The two execution
identities covered all six backend and runtime combinations.

| Backend | Local identity | Paired requests on JVM | Paired requests on Native Image | Paired lifecycle refusals across both modes |
| --- | --- | ---: | ---: | ---: |
| Bubblewrap | UID 1000 | 20 | 20 | 36 |
| Unprivileged LXC | UID 1000 | 19 | 19 | 36 |
| Privileged LXC | UID 0 | 19 | 19 | 36 |

The 116 comparable requests matched exit codes, timeout flags, byte counts
and output digests. For forced termination and container stop, each child
wrote distinct 25-byte stdout and stderr markers before termination. The
108 lifecycle refusal pairs covered normal and dry-run calls. The Native
Image SHA-256 was `e067817f4dded1467b377f28b4ab6fc291a6cc27d882c69613af237490f4058e`.
The combined host evidence index SHA-256 was
`6b8010be1aa32e01ec3c8eb91b3d388f5318cff01bfce4822496c1c1ff7934fb`.

The original `python3 eng/ci/run.py --check mxc-linux-tests` returned 2 as
UID 1000. Its receipt recorded four positive lanes and the two root-only
prerequisites. The isolated root invocation of
`python3 tests/integration/linux/check.py --backend lxc-privileged` passed
both remaining lanes and left the private LXC store empty. Independent retry
tests reproduced a stale positive receipt on the earlier source. Both a
missing JAR and an invalid scope now produce a failed receipt and clear the
previous per-lane observations. All 13 driver regressions passed.
[Independent source and retry review](https://github.com/IzuLoom/Korda/pull/25#pullrequestreview-6286250722)

### Linux security qualification

[Korda PR #26](https://github.com/IzuLoom/Korda/pull/26) integrated the
`MXC-SECURITY-TESTS` driver at `7e09484e7e33791be1cef8f34c1cb732fa335e83`.
The signed merge and independently reviewed head
`291e542db7d1984f192ba7f41a379226376bae30` share the same tree. The 19
changed files selected one security check in one MXC package job. All seven
planned jobs and `CI / Verification` passed in the
[PR run](https://github.com/IzuLoom/Korda/actions/runs/48636877066).
On the signed merge, the local and hosted plans again selected only
`mxc-security-tests`. All six planned jobs and `Branch verification` passed in
the [merge run](https://github.com/IzuLoom/Korda/actions/runs/48643319798).
The hosted JVM and Native Image exercised Bubblewrap and unprivileged LXC.
For the Bubblewrap network subset, the independent namespace probe and both
the SDK and C reference identified a denied user-ID mapping. Debian supplied
the corresponding local network controls.

On Debian 13, x86_64, glibc 2.41, the two Linux profile runs used the `0.2.0`
JAR `4683c70ddb94dd8acdc57d37940b63bd3cb2ed419f739b2e797d67a47c0a91a6`.
UID 1000 ran Bubblewrap and unprivileged LXC. UID 0 ran privileged LXC in a
private fixture. All six JVM or Native Image combinations recorded successful
backend execution and the no-fallback control. Both UID 0 modes observed
SDK and direct-C status 0, 12 and 0 as the firewall tool was available,
absent and restored. The command marker followed the same sequence of
success, absence and success. The registered UID 0 driver, its fixture and
its supervisor each exited 0, and the private LXC store was empty. The
two-identity evidence index SHA-256 was
`0a10b89d4868c6a96970a78b51866992081b02c84f6faaccd15409a01e337174`.

On the signed merge, UID 1000 ran `python3 eng/ci/run.py --check mxc-security-tests`.
The full command returned 2. Bubblewrap and unprivileged LXC each passed
the backend execution controls on JVM and Native Image. Both privileged LXC
cases required UID 0. All runnable assertions passed, the four candidate
artifact hashes were unchanged, and the private LXC store was empty after
cleanup. The independent audit SHA-256 was
`c97f01d8dbc8adf5c8738d265b3b7acc952b11f86703d56cb8756e5d5c0085da`.

Full security acceptance remains pending. On Bubblewrap and privileged LXC,
the SDK and direct C engine returned 12 for the permissive ingress and
host-loopback settings, and 0 for the restrictive and restored controls.
Inbound and host-loopback packet filtering still lack a permitted traffic
control on the same backend. The six combinations
covered a fixed relative alias, read-only and writable mounts, and ordinary
atomic file publication under an explicit grant. Link replacement, mount
traversal and concurrent replacement across policy boundaries still require
independent observations. The LXC topology probes observed workload UID 0
sharing the PID namespace with guest PID 1. Subtree enforcement for guest
root and init remains an upstream limitation.
The ordinary LXC profile also reports the root prerequisite for its proxy-origin
control. Repeat the registered security check when the relevant control is
available and retain the same-policy SDK and direct-C outcomes.

### Linux SDK compatibility qualification

[Korda PR #24](https://github.com/IzuLoom/Korda/pull/24) integrated the
`MXC-COMPATIBILITY` driver at `509219314095591a8ce01f6c94e4338c65a8786c`.
Its signed tree matches the independently reviewed head
`9f61be80e9eb9611d12a26b7381b8e2bf794f9c2`. After the security driver
merged, the actual 13-path PR diff selected 25 checks in one MXC package
job. The local and hosted plans had the same SHA-256. All seven planned
jobs and `CI / Verification` passed in the
[PR run](https://github.com/IzuLoom/Korda/actions/runs/48644344738).
The [merge run](https://github.com/IzuLoom/Korda/actions/runs/48663093378)
selected the same 25 nodes in one package. Six planned jobs and `Branch
verification` passed. The push plan skipped the PR dependency review.

The baseline covers 2,212 source rows and 763 public Java declarations. The
published `0.1.0` Hello bootstrap exposed `HelloWorld.greeting()` and
`HelloWorld.main(String[])`. The candidate `0.2.0` intentionally removes
`HelloWorld`. The old consumer compiled against `0.1.0` and failed against
`0.2.0` at the removed API. A separate check covered the unpublished
`RuntimeInfo.classifier()` research spelling and its replacement `runtimeId()`.

On Debian 13, the earlier head `a117da71` exercised the stamped `0.2.0` JAR
(`4683c70d…`). Its ordinary-user full command returned 2 for the privileged
LXC prerequisite in AOT. The local Linux profile separately passed all six
checks, including ABI, loader, packaging and AOT, with receipt SHA-256
`cadeeab4208aaec368ee4f76ecf0a56c07d946064395ab3305fb3ab9e9eed926`.
The source comparison accounted for the subsequent integrated drivers.
On reviewed head `9f61be80`, Maven verification from the repository root
and 55 relevant regressions passed. The registered ABI check resolved 48 exports, verified
five layouts and 20 offsets, and exercised 256 native error/release rounds.
The effective source POM version was `0-SNAPSHOT`. Its x86_64 ELF matched
the library inside the stamped `0.2.0` JAR (`cea014ab…`). Two SBOMs generated
from the consumer POM were byte identical at the new commit timestamp.
The source-bound observation SHA-256 was
`16289c11fe57ddebe0bc2d1a2c5cb7d6e7eca821927b688d9039018deafa59e2`.

On `9f61be80`, UID 1000 ran `python3 eng/ci/run.py --check mxc-compatibility`.
Five of six checks passed. Only `mxc-aot` returned 2 because privileged LXC
requires UID 0. The local Linux profile then passed all six checks, including
all 13 AOT suites on the applicable backends. Both runs verified the same four
Maven artifacts. Starting from an empty Maven cache, classpath and JPMS
consumers on the JVM and in Native Image loaded the same x86_64 ELF
(`cea014aba544eb1610e603ceb5e6c03f78b1336f8d99c97c8982b4ee8885b57e`).
The combined receipt SHA-256 is
`d254b8cf56fb3ea3cffaf088a5a3e69b77a8dd47bcc025cacf817f7be34f3055`.
The [signed core AOT run](#linux-sdk-component-and-package-qualification)
separately exercised privileged LXC as UID 0 with the same candidate JAR.

### Linux performance qualification

[Korda PR #28](https://github.com/IzuLoom/Korda/pull/28) integrated
`MXC-PERFORMANCE` at `c94ab8fa42a76e3c8d18e167b80ef51c135910aa`.
The measured head `a545310a91c051a61d7ab9d34330223020db309f` includes
the Linux parity merge `a4f84e26e0a49f49569694067801c6ff4d94472a`.
The signed integration contains the independently reviewed performance tree
`2798710850a6a11f7f9f5f6e094667981c480ffc`. Both event diffs changed
nine paths under `tests/performance/` and selected only `mxc-performance`
in one MXC package job. All eight PR jobs passed, including `CI / Verification`.
The merge's local and hosted plans matched byte for byte. On the signed
merge, six planned jobs and `Branch verification` passed. The push plan
skipped PR dependency review. In both runs, hosted CI measured Bubblewrap
and unprivileged LXC and recorded its UID 1001 prerequisite for privileged
LXC. Those jobs used the hosted `0-SNAPSHOT` JAR, SHA-256
`6deb2fa61e7e36a591508677d6c2aad7fc2e3e604a5ce346a687b332bdc51a2d`.
[PR review](https://github.com/IzuLoom/Korda/pull/28#pullrequestreview-6286729352)
· [PR run](https://github.com/IzuLoom/Korda/actions/runs/48626079735)
· [Merge run](https://github.com/IzuLoom/Korda/actions/runs/48683595620)

On Debian 13.3, Linux `6.12.63+deb13-amd64`, glibc 2.41, x86_64, each
profile passed real JVM and Native Image parity and 21 workload correctness
controls before timing. The runs used CPUs 0–7, Java and Native Image
25.0.5.1, Bubblewrap 0.12.0 and LXC 6.0.4. From the product root, run
`python3 eng/ci/run.py --check mxc-performance` once per
`MXC_PERFORMANCE_BACKEND` listed below with the same candidate and the
indicated UID. Both LXC profiles used the verified UBI 9 micro guest.

| Backend | UID | Direct C, 64 MiB stdout, median MiB/s | JVM, median MiB/s | Native Image, median MiB/s | Warm JVM empty launch, p95 ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| `bubblewrap` | 1000 | 977.95 | 13.26 | 15.26 | 32.61 |
| `lxc-unprivileged` | 1000 | 139.12 | 12.26 | 13.91 | 421.44 |
| `lxc-privileged` | 0 | 114.69 | 12.19 | 13.78 | 569.56 |

All three registered invocations exited 0. Each produced 95 measured series
and 26,780 verified raw observations, totaling 285 series and 80,340
observations. A restart interrupted the auxiliary Bubblewrap host sampler
from 20:39:34 to 20:42:25 UTC on December 10. The measurement process
continued, and its full sample set and kernel-reported exit were verified.
These are the first frozen same-host distributions. C07's historical
regression comparison starts with later matched runs.

The stamped `0.2.0` main JAR was 5,631,694 bytes, SHA-256
`4683c70ddb94dd8acdc57d37940b63bd3cb2ed419f739b2e797d67a47c0a91a6`.
Its measured Native Image was 32,311,616 bytes. Cold extraction selected
7,610,669 uncompressed resource bytes for `linux-x86_64`; the JAR also
contained 7,457,748 uncompressed resource bytes for `linux-aarch64`. The
three-profile receipt SHA-256 is
`ff1f117a175b06fd4a9d954618be245f9b38e054e0a6819a5715c0f6238bbe20`.

### Frozen Linux SDK review and local acceptance

[Korda PR #29](https://github.com/IzuLoom/Korda/pull/29) integrated the final validation controls at signed
product commit `c822c3f8ec1392cdc790da85a27aaefcd55f45c2`. Its actual Git diff selected 26 checks in one
MXC package job. The planned PR and merge jobs passed.
[Independent review](https://github.com/IzuLoom/Korda/pull/29#pullrequestreview-6291062213) ·
[PR verification](https://github.com/IzuLoom/Korda/actions/runs/48685543357) ·
[Merge verification](https://github.com/IzuLoom/Korda/actions/runs/48717564701)

The source POM resolved to `0-SNAPSHOT`. On Debian 13 x86_64, glibc 2.41,
the local release rehearsal built `io.github.izuloom.korda:mxc:0.2.0`
with upload disabled. The main JAR, POM, source JAR and Javadoc JAR
matched the bundle, 16 checksums and receipt. Three CycloneDX SBOMs used
the source commit timestamp. Five negative attachment controls passed.
Both packaged Linux ELF libraries exported 48 symbols. The x86_64 SHA-256
was `cea014aba544eb1610e603ceb5e6c03f78b1336f8d99c97c8982b4ee8885b57e`;
the cross-built AArch64 SHA-256 was
`08a259663914a0d5193b5a4699a12d2f2168d6a381ca34fb1e9f67c2a6ab297c`.
Both received static ELF checks. Starting with an empty Maven cache, the
single-dependency consumer loaded the embedded x86_64 ELF in all four modes
on this host, using classpath and JPMS on the JVM and in Native Image. Main JAR SHA-256
`4683c70ddb94dd8acdc57d37940b63bd3cb2ed419f739b2e797d67a47c0a91a6`. Rehearsal SHA-256
`e1aaea70faf8da702ca59ca0b5197ae17bd94f36277aea06adca38073194d06b`.

On the signed product source, the ordinary user and isolated root each
passed all 14 JVM tests and 13 AOT suites in their respective Linux scopes.
Across Bubblewrap and both LXC profiles, JVM and Native Image matched
direct C for 116 requests and 108 lifecycle refusals. The full ordinary-user
JVM and Linux parity commands each returned 2 for privileged LXC prerequisites.
Ten documented Java/Kotlin examples passed with zero deferrals. The
15-check execution index SHA-256 is
`eb9c51df6f882dc65565b9364a5eee4dcd8f2493a37f62e396a2af7db5ffd9e7`.
The [performance cohorts](#linux-performance-qualification) used
`a545310a91c051a61d7ab9d34330223020db309f`. The frozen source retains
the tested performance tree and reproduces the same main JAR.

The registered `mxc-review` and `mxc-release-acceptance` commands each
returned 2 twice. Of 27 prerequisites, 26 are accepted. The security
node retains three C07.2 filesystem observations involving link replacement,
mount traversal and concurrent path replacement at an authorization boundary.
Record the pinned engine's behavior there, obtain an independent disposition
and rerun both formal checks on the same candidate. Packet filtering requires
a working permitted-traffic control on the same backend. LXC root/init descendant
containment retains its documented upstream limitation. Historical R08 remains
open for promotion.

[Korda PR #30](https://github.com/IzuLoom/Korda/pull/30) integrated only the two maintained review
records at signed commit `7f3bd494ba6e6ace8249548203d25ad08918c7f0`. Its Git diff selected `mxc-ci`
in one MXC package job. The product source evaluated above is unchanged.
[Independent record review](https://github.com/IzuLoom/Korda/pull/30#pullrequestreview-6296043781) ·
[PR verification](https://github.com/IzuLoom/Korda/actions/runs/48752190077) ·
[Merge verification](https://github.com/IzuLoom/Korda/actions/runs/48752674744) ·
[Formal review register](https://github.com/IzuLoom/Korda/blob/7f3bd494ba6e6ace8249548203d25ad08918c7f0/docs/reviews/mxc-implementation.json)

### Filesystem observations and local acceptance on the signed candidate

[Korda PR #31](https://github.com/IzuLoom/Korda/pull/31) added three required C07.2 observations
to the Linux security driver. Its seven changed paths selected `mxc-security-tests`
alone in the MXC package. Independent review and both CI events passed.
[Source review](https://github.com/IzuLoom/Korda/pull/31#pullrequestreview-6296895107) ·
[PR CI](https://github.com/IzuLoom/Korda/actions/runs/48757610374) · [Merge CI](https://github.com/IzuLoom/Korda/actions/runs/48762778778)

The Debian 13 x86_64 host exercised the installed SDK and pinned C engine
in JVM and Native Image modes on Bubblewrap, unprivileged LXC and privileged LXC.
All six combinations identified a writable child mount beneath a read-only catalog.
A link selected published, draft and restored revisions with read-only, writable and
read-only descriptor flags. Direct writes returned success, `EROFS` and success.
On a fixed read-only mount each reader saw three complete file generations during
live publication and acknowledged them through a separate writable directory.
The original full command under UID 1000 returned 2 with zero assertion failures.
The ordinary and isolated-root scopes returned 0, including privileged LXC.
The six-mode evidence index SHA-256 is `1613bdbe1bebb6442658c5908b705f34e816aea77667d634b2806fef5b64096a`.
Separate Bubblewrap root tests verified UDP/53 egress with allow, deny and
restored results of 0, 9 and 0. Ingress packet filtering still lacks a working
permissive control, LXC retains its documented root/init descendant limitation,
and the historical availability finding R08 remains open for promotion.

The signed product source `dee309426999d014762a22c3969e3ea0dc0bbd71` staged the local `0.2.0` candidate
from the effective `0-SNAPSHOT` checkout. The fresh rehearsal verified all four Maven
files, both Linux ELF resources, three source-timestamped SBOMs, five negative
bundle controls and the same main JAR through cold JVM and Native Image
classpath and JPMS consumers. Main JAR SHA-256 `4683c70ddb94dd8acdc57d37940b63bd3cb2ed419f739b2e797d67a47c0a91a6`.
Rehearsal receipt SHA-256 `096ff166fa7b077039e8bef03bd0142b41bc0ee39e5d6800e77f9843f445fd29`. The fresh candidate also ran the
full registered security command on this signed source.

The independent decision for the local Linux integration is **approved**.
The registered `mxc-review` and `mxc-release-acceptance` commands returned
0 and 0. [Korda PR #32](https://github.com/IzuLoom/Korda/pull/32) integrated
the two maintained records at `f5f961126ba03a641eae1ff872cfbb08b7b8b0bd`. Its real diff selected only
`mxc-ci` in the MXC package.
[Independent record review](https://github.com/IzuLoom/Korda/pull/32#pullrequestreview-6297326975) ·
[PR CI](https://github.com/IzuLoom/Korda/actions/runs/48767798918) · [Merge CI](https://github.com/IzuLoom/Korda/actions/runs/48768157579) ·
[Formal review register](https://github.com/IzuLoom/Korda/blob/f5f961126ba03a641eae1ff872cfbb08b7b8b0bd/docs/reviews/mxc-implementation.json)

## Task-01 execution checkpoint

The task inputs are Plan
[`8e85b9db26627b55f848b61522680a04bfce6f79`](https://github.com/IzuLoom/Korda-Plan/tree/8e85b9db26627b55f848b61522680a04bfce6f79)
and its integrated Design pin
[`302002758edd3a49a0dff7180820f0382f74d96f`](https://github.com/IzuLoom/Korda-Design/tree/302002758edd3a49a0dff7180820f0382f74d96f).
Product work started from Korda `mxc`
[`e2887051fd9aa4bf1f2c2ae31f67d41ce84a9150`](https://github.com/IzuLoom/Korda/tree/e2887051fd9aa4bf1f2c2ae31f67d41ce84a9150).
The existing `modules/mxc` module, sole product coordinate, one JPMS module and
committed `0-SNAPSHOT` versions are preserved.

| Work | Actual state | Required next evidence |
| --- | --- | --- |
| A — MXC-FOUNDATION | Independently reviewed and integrated. Direct local/common-runner F01–F08, the Java 21 rejection, actual Ubuntu PR acceptance and merge-commit cold-cache F01–F08 passed. | This accepts build/descriptor wiring only; later real-component acceptance remains separate. |
| B — First PR CI transition | Accepted within its staged scope after A's local acceptance. Independent review and 69 local CI tests passed; actual Git routing matched every active PR job, including the bounded Java-configuration retirement disposition. | The remaining migration is accepted in the second checkpoint below; retain each stage's evidence. |
| First product PR integration | [Korda PR #8](https://github.com/IzuLoom/Korda/pull/8) merged into `mxc` as `166ed55a0afb0ce1420f70c300a159bd4936feaa`. All seven required PR jobs and `CI / Verification` passed; merge push verification passed on attempt 2 after the download investigation below. | Preserve the verified baseline and original download-failure uncertainty. |
| B — Remaining MXC-CI migration | Accepted within Task-01 after the verified first merge. Independent direct/common-runner suites each passed 103 tests; all 54 legacy-adapter tests passed. Actual committed PR/push routing matched the successful second PR and merge jobs. | Product components still own their actual SDK acceptance; control tests do not supply it. |
| Second product PR integration | [Korda PR #9](https://github.com/IzuLoom/Korda/pull/9), based on `166ed55a0afb0ce1420f70c300a159bd4936feaa`, passed all seven planned jobs and `CI / Verification` at head `6831f8c06e9a8dc339f4cbb2acfcbb4cbf557b42`. It merged into `mxc` as `acbfd182715784b21981238c736f035de30fbe55`; all six required merge jobs and branch verification passed on attempt 1. | Bounded Task-01 product integration is complete. Further product tasks require their own authorization and acceptance. |
| Full SDK, independent JVM/AOT consumers and package rehearsal | Not run; required component inputs are not implemented by this package. | Once authorized, integrate actual API/Schema/Dev/native/consumer components and execute their own acceptance through the same runner. |

The accepted local foundation run used Java `25.0.5.1`, GraalVM Community
`25.6.5.1+2.1`, Maven `3.10.2` and Linux x86_64/glibc `2.41`. It ran root and
direct-product validation, actual generated-source registration, effective-POM
and dependency checks, descriptor compilation and the empty-package/private-
access negatives. Independent review corrected an inspector gap for qualified
exports before the final passing run. CI review corrected manual event execution
so both the repository and checkout HEAD must match the planned driver inputs;
the added real-Git negatives start no driver on mismatch.

The actual [Ubuntu foundation run](https://github.com/IzuLoom/Korda/actions/runs/47331252406)
also passed F01–F08 with Temurin `25.0.5.1+2` and Maven `3.10.2`. This was the
foundation driver on the `ubuntu-24.04` runner, not complete SDK/native release-
floor acceptance. The canonical CI suite subsequently passed 69 tests under
Python `3.12.16`, including isolated discovery, immutable checkout and strict
retirement regressions; independent execution reproduced that result.

The accepted first-PR diff selected 29 affected checks, explicitly recorded 27
as `not_run`, and scheduled only `mxc-foundation` and `mxc-ci`. No legacy Build
or Rehearse job was selected. All seven planned jobs passed: planning, the two
component lanes, CodeQL Actions/Python, dependency review and secret scan.
The final gate independently verified the Git event plan and classified the
obsolete Java configuration under the exact applicability rule below.

### Accepted first PR and merge verification

The accepted PR head was
[`ebcaaa9c1d9c00cfe6b1864b7893a23524e2aef5`](https://github.com/IzuLoom/Korda/commit/ebcaaa9c1d9c00cfe6b1864b7893a23524e2aef5),
tree `81b9b461ac3fda341fdc7c97211ef487b30a7a42`. Independent review and the
actual [PR run](https://github.com/IzuLoom/Korda/actions/runs/47335407175)
passed, including `CI / Verification`. PR #8 merged into `mxc` as
[`166ed55a0afb0ce1420f70c300a159bd4936feaa`](https://github.com/IzuLoom/Korda/commit/166ed55a0afb0ce1420f70c300a159bd4936feaa).

The initial [merge push run](https://github.com/IzuLoom/Korda/actions/runs/47335677379)
failed while the retained Maven wrapper used quiet `wget` to download Maven.
That output did not preserve a concrete network/HTTP/TLS cause, so none is
asserted. Investigation obtained HTTP 200 locally and verified a fresh-cache
download of the retained wrapper's ZIP, its configured SHA-256 and Maven
`3.10.2` execution. The failed-jobs retry, [attempt 2](https://github.com/IzuLoom/Korda/actions/runs/47335677379/attempts/2),
passed actual cold-cache F01–F08 and [branch verification](https://github.com/IzuLoom/Korda/actions/runs/47335677379/job/145052597767).
All six required push jobs succeeded; dependency review was the planned
non-PR skip. This establishes the merged commit's CI outcome without treating
the original quiet download failure as a diagnosed platform limitation.

### Accepted remaining CI migration and merge verification

[Korda PR #9](https://github.com/IzuLoom/Korda/pull/9) contains remote head
[`6831f8c06e9a8dc339f4cbb2acfcbb4cbf557b42`](https://github.com/IzuLoom/Korda/commit/6831f8c06e9a8dc339f4cbb2acfcbb4cbf557b42),
tree `d74e311e9579d921f7ec6c0c0cac267c6c095efd`. That tree exactly matches the
independently accepted local commit `a939e27f3e8b41dad170e11fd5bb0883bb192ea5`.
The [technical review](https://github.com/IzuLoom/Korda/pull/9#pullrequestreview-6189464638)
records acceptance of the frozen candidate. The actual
[PR CI run](https://github.com/IzuLoom/Korda/actions/runs/47340087872) passed all
seven planned jobs and `CI / Verification`, including real F01–F08 and the
103-test common suite in 6.801 seconds. API/log inspection confirmed the plan
against the actual jobs before merging into `mxc` as
[`acbfd182715784b21981238c736f035de30fbe55`](https://github.com/IzuLoom/Korda/commit/acbfd182715784b21981238c736f035de30fbe55).
The [merge push run](https://github.com/IzuLoom/Korda/actions/runs/47340512204)
passed on attempt 1 at that exact `mxc` SHA. All six required jobs succeeded;
dependency review was the sole planned non-PR skip. Independent API/log readback
confirmed [branch verification](https://github.com/IzuLoom/Korda/actions/runs/47340512204/job/145067505969)
accepted those six jobs. The [foundation job](https://github.com/IzuLoom/Korda/actions/runs/47340512204/job/145066893551)
passed F01–F08 with Temurin `25.0.5.1` and Maven `3.10.2`, and the
[CI job](https://github.com/IzuLoom/Korda/actions/runs/47340512204/job/145066893571)
passed all 103 tests in 9.657 seconds. This completes the bounded Task-01 product
integration; these foundation/control results do not establish full native
release-floor or runtime-platform acceptance.

Under Python `3.12.16`, independent direct canonical discovery passed 103 tests
in 11.073 seconds, and the common `eng/ci/run.py --check mxc-ci` entrypoint passed
the same 103 tests in 10.291 seconds. The implementation owner additionally ran
all legacy-adapter discovery: 54 tests passed. Whitespace validation passed.
Actual committed Git comparisons from the first merge to this candidate passed
for both PR merge-base and push ranges: 37 changed paths, 29 affected checks,
27 explicit `not_run` dispositions and exactly the `mxc-foundation (linux)` and
`mxc-ci (linux)` lanes. The PR plan requires seven jobs; the push plan requires
six, with dependency review as its sole planned skip. Neither plan selects the
obsolete Build/Rehearse jobs. The seven observed PR jobs and six observed required
merged-commit jobs matched this committed plan and passed.

The candidate completes canonical release-helper ownership in `eng/ci`; the
old `scripts/ci` entrypoints and tests are thin adapters to those implementations.
The retained workflows use the full control tree from the immutable triggering
revision, with the candidate source passed as explicit data. An actual temporary
Git worktree test proves that a malicious candidate-side runner or release driver
does not execute when the trusted acceptance owner is absent. Candidate stamping
accepts the development version or exact same-version repetition, rejects late
stamping after native/trust/Java output exists, and enforces the parent-free sole
product boundary, including profile/property and XML-whitespace variants.

SDK public readback compares all four candidate artifacts before and after a
trusted independent JVM consumer. Its protocol-1 receipt must identify the exact
product, version, source commit, repository, main-JAR SHA-256 and both classpath
and JPMS executions. A missing driver or receipt is `BLOCKED` (exit 2); a failed
consumer, malformed receipt or identity/byte mismatch fails. The old Hello path
is limited to the immutable 0.1.0 source and four audited artifact hashes, with
read-only verification only. Controlled handshake tests do not establish a real
SDK consumer run. MXC signing is explicitly `BLOCKED` before any rebuild, signing
or upload until RELEASE-ACCEPTANCE owns signing of the accepted artifact bytes;
the negative tests preserve every candidate byte and invoke no subprocess.

The scheduler declares matching x86_64 and AArch64 lanes on Ubuntu 24.04,
glibc 2.39 and OpenSSL 3 for the applicable native checks. It keeps both CPU
lanes in event execution and `--all`, distinguishes backend prerequisites from
successful isolation, and blocks unavailable required hosts or tools. Compilation
checks avoid unrelated sandbox prerequisites. The verifier rejects omitted CPU
lanes or altered runner, host-floor, backend and same-JAR requirements. Historical
Git revisions validate their own backend inventories, including rename/removal
cases. JVM/AOT integration lanes declare the same inspected main-JAR digest,
while packaging remains one JAR assembly; the actual product evidence is still
required from the component owners.

Every packet gate explicitly requiring Native Image now declares its toolchain.
CI and candidate acceptance use the documented GraalVM Community `25.6.5.1`
release with Java 25, matching the existing `25.6.5.1+2.1` research toolchain.
This setup alignment does not claim a new AOT SDK run. The small foundation
diagnostic change enables normal `MVNW_VERBOSE=true` output while retaining the
Maven distribution URL, checksum and wrapper scripts; it preserves future
download errors without inventing the cause of the first merge's quiet failure.

### First PR security applicability

The first remote run exposed Python 3.12 nested test-discovery state and an
unpaired CodeQL ref/SHA input. Isolated loaders and event-correct paired inputs
resolved those failures. The next analysis reported a high cache-poisoning
finding through the output-derived checkout in the cache-writing check job.
The checkout now uses the immutable triggering-event SHA, and the actual
[corrected run](https://github.com/IzuLoom/Korda/actions/runs/47332430698)
completed all seven active jobs. Its [provider verdict](https://github.com/IzuLoom/Korda/runs/145039615770)
had zero annotations and only the missing `korda/java-kotlin` baseline
configuration; the high alert was absent. The verifier correctly rejected that
neutral result under its then-current strict rule.

To test applicability directly, head `e01d8339db38b3b472d97e5a68ff4489b506e583`
selected Java analysis for the tracked `module-info.java` and `package-info.java`.
The actual
[Java CodeQL job](https://github.com/IzuLoom/Korda/actions/runs/47332944906/job/145041076777)
completed downloads but extraction exited 32: those metadata-only sources
contain no analyzable Java code. No generated product types, empty successful
scan or unavailable experiment is counted as acceptance.

A narrowly bounded retirement rule was implemented, independently reviewed and
accepted in the final PR run. Eligibility is recomputed from the actual event's
immutable Git objects, the existing before/after bootstrap limits and the exact two approved
metadata blobs. Only the completed, correctly attributed provider result with
the exact sole missing `ci.yml` / `korda/java-kotlin` configuration against
`mxc`, zero annotations and no alert text may be classified as retired. All
active scans and jobs still require success; source, content or scope drift
restores normal Java analysis. Generic neutral or failed verdicts remain
rejected. This records Java analysis as not run because its input is absent,
not as a passed scan or a platform restriction. The 69-test suite includes the
actual earlier high-alert payload, which remains rejected even if relabeled
neutral with zero annotations, plus forged-plan, source/mode, attribution and
active-job failure negatives. The merge run retained the same applicability
proof; later real Java inputs restore the normal scan requirement.

### Resolved source-branch policy

The original source-branch creation/update was blocked because
[Korda ruleset 28680676](https://github.com/IzuLoom/Korda/rules/28680676)
protected `~ALL` branches, including the intended PR source. A personal-fork
fallback also returned HTTP 403, `Resource not accessible by integration`;
browser sign-in was declined. These were integration-policy/access failures,
not product test failures, and no target branch was changed at that checkpoint.

The user subsequently changed all three repositories' rule scopes to
`refs/heads/mxc` and `refs/heads/main`; API readback confirmed those scopes.
The task source branch was updated through the available organization connection
and PR #8 was created. The personal-fork limitation is no longer on the active
integration path. Required target-branch verification and review remain in
place. PR #9 also passed its required PR checks, merged into `mxc` and passed
merged-commit verification.
[Plan PR #10](https://github.com/IzuLoom/Korda-Plan/pull/10), targeting `mxc`,
carries the Task-01 authority and execution checkpoint amendment. Its own PR,
merge SHA and document-CI runs are the integration record for this prose; this
document does not predeclare its containing commit's future merge result.
The pinned graph, packets, schemas and Design binding remain unchanged.

FOUNDATION's target-only anchors validate descriptor wiring and are never
production sources or a published SDK. Missing component drivers stay visibly
unavailable; routing tests establish selection, not successful engine or AOT
execution. The first PR's required jobs followed the user's staged scope. The
remaining migration's local tests and independent review now cover release-helper
canonicalization, platform routing, trusted controls and wrapper diagnostics.
The second PR's required checks and merged-commit verification passed. Task-01
acceptance does not provide real SDK, matching AArch64, backend, JVM/AOT,
same-JAR cohort or accepted-artifact signing evidence; those remain open with
their respective component owners.

Diagnose and retry DNS, downloads, certificates and build failures before
reporting a concrete unresolved error. Only confirmed platform capability
limitations are recorded and deferred directly; continue independent work.
Reuse valid research conclusions, while product acceptance uses the actual SDK.
The two product PR and merge results above are observed outcomes. No subsequent
product task, promotion or publication is authorized by this checkpoint.

## Fixed source and reference versions

| Input | Full commit and interpretation |
| --- | --- |
| Microsoft MXC | `c66201839d63cae2239db5e92f1f1d6076cf5181`, release tag `v1.1.0` |
| Stable wire Schema | `1.0.0`; distinct from the upstream SDK release version |
| Dev wire Schema | `1.1.0-alpha`; separate opt-in API surface |
| Exact compatibility Schema | `0.9.0-alpha`; Dev exact-JSON structural authoring only |
| Legacy Design engineering reference | `ca66e1150122377a893d44b0c6456cabaa2e4233` in IzuSharp/Korda-Design, read only |
| Legacy Plan engineering reference | `ab712769a54d1870a73c07f2b8f356aa4821d545` in IzuSharp/Plan, read only |

## Integration checkpoint

### Documentation CI merge gate

[Design #9](https://github.com/IzuLoom/Korda-Design/pull/9) merged into `mxc` as
`302002758edd3a49a0dff7180820f0382f74d96f`. The [required PR check](https://github.com/IzuLoom/Korda-Design/actions/runs/47319550464)
and [post-merge branch check](https://github.com/IzuLoom/Korda-Design/actions/runs/47319803100) passed. The workflow and Python
runner accept all branch targets. The document registry still selects checks by
changed paths. Every PR requires `CI / Verification` from GitHub Actions.

[Plan #9](https://github.com/IzuLoom/Korda-Plan/pull/9) updates the same
mechanism and binds all 29 packets to that integrated Design commit. The rollout
uses the existing [Design rule](https://github.com/IzuLoom/Korda-Design/rules/28739749)
and [Plan rule](https://github.com/IzuLoom/Korda-Plan/rules/28739755).
Both rules protect `mxc` during integration. After Plan's merge and push check,
that historical rollout switched their scope to all branches (`~ALL`). During
Task-01, the user narrowed the Korda, Plan and Design rules to `mxc` and `main`,
with API readback confirming the change. This permits task source branches while
retaining the protected integration targets. The current product PR still targets
only `mxc`; permission to promote or modify `main` has not been granted.

### Integrated technical inputs

The graph and all 29 packets now pin the actual merged Design `mxc` commit
[`302002758edd3a49a0dff7180820f0382f74d96f`](https://github.com/IzuLoom/Korda-Design/tree/302002758edd3a49a0dff7180820f0382f74d96f)
with integration state `integrated`. Its tree is
`f33553fd63d7f4b527f3fe835d794d0737bd7355`. The integrated pin contains all seven
contracts, exact API/source coverage, consumer guide, mechanism research and
independent reviews; it is no longer a foundation-only contract placeholder.

The earlier single-JAR technical Plan was integrated through
[PR #7](https://github.com/IzuLoom/Korda-Plan/pull/7), merged into `mxc` as
`67b5cd0eab14ce1d8d820d85a6bccd19d28a529f` from reviewed head
`85f48c874e51ea97b031897e43261d4f51863a88`. Its reviewed, uploaded and merged
tree is `affcc74e12e1af0fa9dd1b54ba010d26a5c2a793`. The actual base was checked
as `mxc` before PR creation and immediately before merging.
[PR document CI 47305332330](https://github.com/IzuLoom/Korda-Plan/actions/runs/47305332330)
and [merge-push CI 47305418651](https://github.com/IzuLoom/Korda-Plan/actions/runs/47305418651)
both completed successfully. The actual PR diff selected and passed three local
checks; the full local run separately passed four checks and 68 real-Git tests.
The separate deep Design comparison and independent review are recorded below.

This subsequent handoff-only record adds those completed integration identities.
It changes no Design input, task authority or experiment result. Its own containing
commit and associated PR/push events identify the record revision; no future
self-containing commit or recursively added checkpoint is invented.

| Design batch | Actual mxc merge | PR CI / merge-push CI |
| --- | --- | --- |
| [Foundation PR #1](https://github.com/IzuLoom/Korda-Design/pull/1) | `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed` | `47118129842` / `47118515145`, passed |
| [Source research PR #2](https://github.com/IzuLoom/Korda-Design/pull/2) | `7873da74dd286bd4a196887371fb79a9081ad81e` | `47120893105` / `47121638202`, passed |
| [FFM/AOT/distribution PR #3](https://github.com/IzuLoom/Korda-Design/pull/3) | `38f2af7e01f324269b136f66d318dcc02382cd9f` | `47128541785` / `47132493445`, passed |
| [API/execution/integrated contracts PR #4](https://github.com/IzuLoom/Korda-Design/pull/4) | `596c6b714375291d5b00dc246b9ceea7882488b4` | `47138904631` / `47139604779`, passed |
| [Recovery/contract/environment review PR #5](https://github.com/IzuLoom/Korda-Design/pull/5) | `8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6` | `47144316024` / `47144490307`, passed |
| [Single-product distribution PR #7](https://github.com/IzuLoom/Korda-Design/pull/7) | `a9bc752ae6461ff6bde5a46846f5fab0504c1e4b` | `47298895550` / `47299038457`, passed |
| [Maven/AOT retry and JPMS resource correction PR #8](https://github.com/IzuLoom/Korda-Design/pull/8) | `be8171fd0d93b615cf684a3532bef6d15ba5afb8` | `47304531098` / `47304646670`, passed |

Every actual Design PR base was verified as `mxc` before creation and merge.
PR #4's reviewed head was `99e8a0a16eca9dd5ed0b849afcc6b83b8b3462c4`;
its exact reviewed/uploaded/merged tree agrees. The final Design local result was
48 real temporary-Git self-tests and all eight document checks passed.

The foundation Plan checkpoint is
[PR #1](https://github.com/IzuLoom/Korda-Plan/pull/1), merged into `mxc` as
`4c319e9cd976e3d319a86ee9260002e4b3058677` from task head
`921de814d579e1de8192ad9f2d64b3ec80524606`. Its actual base was `mxc`;
PR document CI `47120699941` and push CI `47120902934` passed. That foundation
passed 37 real-Git tests and deliberately pinned only Design's earlier foundation.

The prior complete technical Plan was integrated through
[PR #2](https://github.com/IzuLoom/Korda-Plan/pull/2), merged into `mxc` as
`e50d00344e03acd3f3d5acdd16e166adb103db0e` from reviewed head
`8f31e840f490a79bda2d5f79bc70db3b76fdf608`. Its reviewed, uploaded and merged
Git tree is `d5de66af9a452d5bcf34adb64b2848fc456ff4ed`. The actual PR base was
verified as `mxc` immediately before merging. The new head's
[PR document CI 47145772971](https://github.com/IzuLoom/Korda-Plan/actions/runs/47145772971)
and the actual merge's
[push document CI 47145994893](https://github.com/IzuLoom/Korda-Plan/actions/runs/47145994893)
both completed successfully. That technical-plan publication step completed before the single-product amendment.

At recovery, PR #2 had already published head
`9866f964a0979179534ebe6c97be40feb69f2096`, whose PR CI `47140924331` passed.
Its content exactly matched the recovered local candidate. The continuation
added a normal child commit, fixed CI acceptance dependencies and packet-input
consistency, and advanced all Design inputs before the new CI and merge above.
No published history was rewritten and the earlier green run was not used to
accept later edits.

The earlier handoff-only record was integrated as
`3dd51fc3d50177e0502a59fc5f1ad8744da226fd`; generic mechanism guidance followed
at Plan `0ab64c9aebfe9e22d24b789eb06c09e130da83c1`. The single-product task started
from that actual remote tip and left AGENTS unchanged.

The preceding technical Plan was integrated through
[PR #5](https://github.com/IzuLoom/Korda-Plan/pull/5), merged into `mxc` as
`c463339879ea345a466cd4581a0be8ef4fdfac82` from reviewed task head
`1d2159d16514ddd5002e7b2eb2d9b46b485b0424`. The reviewed, uploaded and merged
Git tree is `4d9a29edd401d283c5f314055cc114116227cab7`. The actual PR base was
checked as `mxc` before creation and again immediately before merging.
[PR document CI 47299669305](https://github.com/IzuLoom/Korda-Plan/actions/runs/47299669305)
and [merge-push CI 47299780764](https://github.com/IzuLoom/Korda-Plan/actions/runs/47299780764)
both completed successfully. The actual PR diff selected and passed three
applicable checks locally; the full local suite separately passed four checks
and 68 real-Git self-tests. The root integrator independently reran the deep
immutable-Design comparison against the then-current merged `a9bc752` Design input.

The preceding handoff-only checkpoint recorded those completed integration
events without changing its Design inputs, task status or implementation authority.
Its containing Git commit and associated PR/push events identify the record
revision itself; never invent a future self-containing merge SHA or recursively
add another checkpoint solely to name the checkpoint.

The previous Design continuation amendment merged through PR #5 at
`8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`. Its reviewed head was `682842b4c81db1f041f4c3b66a166db7babefec2`;
PR and merge-push document CI both passed. It fixes the complete 191-case Schema
corpus reconstruction recipe, clarifies C04 revision 2's distinct request and
generic-JSON budgets, and records the five environment gates. The 86 public
types/763 signatures and their previously verified declaration identity are
unchanged. No earlier native/JVM/AOT experiment is represented as rerun by that
documentation amendment. That Plan batch advanced all packets and the immutable
binding to the then-current integrated input.

The single-product Design amendment actually merged through PR #7 at its
then-current pin. Reviewed head `a44d7e7dfff9fa344536ece64b055f10aa09fe95` and merged
tree `6b8704d8b1ae33daf264730b592bca8118805d47` agree. Its local eight document
checks including 48 real-Git self-tests passed; actual PR document CI
47298895550 passed the five applicable checks. Actual merge-push document CI
47299038457 also completed successfully. The Plan amendment advances every task input and the six-file
binding to this immutable Design commit, while keeping all product work planned.

## Current contracts and implementation tasks

All seven contracts are present at the fixed Design pin and remain `candidate`:

| ID | Revision | Normative responsibility |
| --- | ---: | --- |
| MXC-C01 | 2 | Architecture and complete public API |
| MXC-C02 | 3 | ABI, FFM binding and native loading |
| MXC-C03 | 1 | Ownership, async, cancellation, IO and PTY |
| MXC-C04 | 3 | Schema, exact security semantics and Linux capabilities |
| MXC-C05 | 4 | Native Image support, paired module-aware resources and automatic configuration |
| MXC-C06 | 3 | Sole Maven product, embedded native distribution, licenses and release process |
| MXC-C07 | 2 | Testing, resource/performance protocol and future product CI |

The independent graph contains **29** concrete implementation packets, with
separate start/acceptance dependencies and explicit write ownership. The sole
public product coordinate is `io.github.izuloom.korda:mxc`, built by the existing
parent-free `modules/mxc/pom.xml`. The root reactor stays unpublished. One JPMS
module includes Stable/config/Dev packages and unexported internal SPI; one main
JAR includes `linux-x86_64` and `linux-aarch64` internal runtime families plus
automatic AOT metadata. No public product BOM, Dev/runtime artifact, parent or
native classifier is required. Future platforms retain this same coordinate,
without implying current Windows support or acceptance.

The proposed first complete SDK is 0.2.0. Existing Central 0.1.0 remains the
immutable Hello bootstrap; the complete SDK deliberately removes Hello and its
Main-Class while retaining the existing Java 25 baseline. Source POMs remain
0-SNAPSHOT. A disposable release/rehearsal checkout stamps the chosen candidate
once before native manifests and compiled trust; effective product POM version
is the sole sdkVersion. Declaration api_version 0.2.0-design is not a runtime
version. RuntimeInfo.runtimeId() replaces the unreleased classifier accessor.

Both native trees are completed and inspected before exact manifest-byte hashing,
RuntimeExpectations and generated resource copying, followed by Java compilation
and packaging. Both real Linux CPU lanes must consume the same main-JAR digest.
AOT includes all bundled runtime resources and extracts/loads only the selected
family; the size tradeoff is explicit and no target-pruning Feature is planned.

## Completed work and precise input binding

The maintained planning system contains English policies/templates, a standalone
29-node graph, detailed task packets, one handoff, Python document CI and a thin
mxc-only Actions entrypoint. CI owns path/type/dependency selection and actual
PR/push diff bounds, including real-Git multi-commit/delete/rename/dependency
self-tests. It never uploads artifacts or runs product tests.

This revision refines all 29 packets against the exact public type families and
the contract revisions listed above. It fixes single-product ownership, the
unexported same-module Dev SPI, one Schema generator with two disjoint generated
roots, bounded native ownership/IO/cancellation, release-floor requirements and
exact consumer, security and performance protocols. Shared behavior mappings never authorize
concurrent edits to public facade/config declaration files.

`eng/ci/design_inputs.py` validates a six-input immutable Design binding: public
API, source-to-Java coverage links, source SDK/API, Schema, native ABI and contract
index. `docs/mxc/design-inputs.json` now contains their SHA256
hashes/counts and exact 29-task symbol/test references. The stronger integrator
check reads `git show FULL_SHA:path`, verifies that SHA is reachable from fetched
Design `origin/mxc`, requires every source row exactly once, verifies reciprocal
source/Java references and rejects unknown task/gate references. Routine document
CI checks the maintained binding without fetching another repository. A missing
binding at integrated state fails; no foundation state claims complete coverage.

The binding now also retains all seven contract IDs/revisions/specification
paths. Every integrated packet is checked against its full Design pin, all 106
assigned contract references, precise contract links and both dependency lists.
There are 27 explicit MXC-CI acceptance edges; FOUNDATION and CI use direct
bootstrap validation without a scheduling cycle. Ordinary packet edits select
only the links check, while binding changes revalidate those packet consumers.

The previous integrated-pin `python3 eng/ci/run.py --all` passed all four selected
document checks, including 68 real temporary-Git self-tests. The separate
`python3 eng/ci/design_inputs.py --design-root "$MXC_DESIGN_CHECKOUT"` also passed
against the actual merged Design Git objects, after `--write` generated the
reviewed binding. It checked all 2,212 source keys, 763 public symbols and 29
exact task/test bindings, as well as six original-file hashes and all seven
contract revision/path inputs at `8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`.
The Design SHA was verified reachable from fetched `origin/mxc`. This is actual
cross-repository document validation, distinct from the checker's synthetic Git
fixtures and from product behavior.

The independent [plan review](../../../../docs/mxc/reviews/integrated-plan-review.md)
closed a real bootstrap problem: Java 25 rejects exports of empty packages even
when package-info.java exists. FOUNDATION now validates the real reactor and
uses target-only descriptor fixtures with package-private anchors; actual SDK
compile/consumer gates require real API/SCHEMA/DEV packages. No product placeholder
or reverse foundation dependency was introduced. The preceding batch
executed its deep pin check and the actual PR-head/merge-push document checks
recorded above. Those results do not accept a later changed Design input.

The follow-up independent review inspected the new packet checks and confirmed
the 11 additional tests pass. The final integrator run repeated all 68 tests and
all four checks at the new actual Design pin. These checks close the plan-input
consistency and executable-prerequisite findings; they do not establish any
additional engine, JVM/AOT, sandbox or release behavior.

### Single-product amendment verification

After Design PR #7 merged, this Plan regenerated the six-input binding from
`a9bc752ae6461ff6bde5a46846f5fab0504c1e4b` using `design_inputs.py --write`, then
ran the separate deep immutable-Git comparison successfully. The commit is
reachable from fetched origin/mxc and its tree matches the reviewed Design tree.
The actual comparison verified all six recorded hashes, 2,212 source keys, 763
public symbols, 29 task/test bindings and seven exact contract revision/path
inputs. All 106 packet contract references use the same full pin.

The final local `python3 eng/ci/run.py --all` passed all four document checks,
including 68 real temporary-Git self-tests. The independent read-only reviewer
also verified 29 exact task handlers within their write scopes, 27 CI acceptance
edges and an acyclic union of start/acceptance dependencies, with no unresolved
finding after the documented corrections. `git diff --check` passed; only 39
formal Plan documents/bindings changed, with AGENTS and document CI code untouched.
These results accept plan consistency, not new SDK execution. Actual Design
and technical Plan PR/merge-push results are recorded above. The handoff-only
follow-up retains those immutable inputs and does not imply another product run.

### E-SINGLE-02 cold-cache retry and AOT resource correction

Design PR #8 was actually created and merged with base `mxc`, from reviewed head
`ce48ed8e94c895233d371833967a1f5f704906f3`. Its reviewed, uploaded and merged tree
is `1a446d7ca90fef8d52707246ea31343de4fa4209`. Local Design CI passed all eight
checks and 48 real-Git self-tests; the actual diff selected two checks, which
also passed. Actual PR CI `47304531098` and merge-push CI `47304646670` completed
successfully. The repository now contains the full E-SINGLE-02 record and C05
revision 4 at the immutable Design input above.

This Plan regenerated its six-file binding from that actual merged Git object
and passed the separate deep immutable-input comparison. All 29 packet pins and
106 contract references agree, including the 16 packets that consume C05
revision 4. The local full Plan run passed four document checks and 68 real-Git
self-tests. A separate read-only reviewer independently recomputed all six
immutable Git-object hashes and checked the 29 packets, 106 contract references,
16 C05 revision-4 consumers, unchanged task authority, AOT/packaging regression
obligations and historical evidence boundaries; no blocking finding remains.
Actual Plan PR/head and merge-push checks also passed; their exact identities
and the technical Plan merge are recorded in the integration checkpoint above.

The user explicitly requested another Maven attempt and actual AOT execution.
Per-invocation Maven proxy settings and the already installed system Java CA
store resolved direct-DNS and GraalVM-default-trust-store failures without
changing host security or disabling TLS checks. Both the initial and corrected
real-native fixtures were packaged and consumed with separately empty producer
and consumer local repositories. Only one research product POM/JAR entered the
local file repository; plugins and normal Jackson/JSpecify dependencies resolved
normally. No research artifact was published.

The fixed native source was rebuilt cleanly with Rust 1.93.0, default features
and no test-support: 48 production exports, version 1.1.0 and native SHA-256
`b84c167ba7898e1c3c08b0f81db74c0729065d1a57d4cf10bfc8fae5125a7c5e`.
The final corrected single JAR has 20,662,854 bytes and SHA-256
`0e69e9af97fc0ae5ca9f7ef02171ba86c858fdc9b8aac7937cae023d2a1a5fc9`.
It contains one real x86_64 library and an explicitly nonnative AArch64 marker.
Its small probe API is not the complete 86-type/763-symbol product API.

Actual execution exposed a defect in C05 revision 3: unqualified resource globs
match unnamed modules, so a named-module image compiled but failed to find its
manifest at runtime. Fixed GraalVM source confirms this behavior. C05 revision 4
requires an unnamed and named-module entry per exact path, deduplicated by
`(module-or-unnamed, path)`. The single product and explicit native-access model
are unchanged. The AOT and packaging packets now require this exact generator
behavior and the compile-success/runtime-failure regression, with normal
classpath and JPMS executable acceptance against the same candidate JAR.

The same corrected JAR passed actual Java 25 classpath and JPMS launches and
both default-O2 portable Native Image builds **and executable runs**. The
classpath build used Native Build Tools Maven plugin 1.1.20; the JPMS build used
the fixed native-image executable directly. Each execution created all 48 native
handles, checked version/diagnostic/telemetry results, freed 64 native malformed
request errors, read both resource families and extracted only the x86_64
library. The Linux presenter invocation count stayed zero. No fallback compiler
option or weakened isolation was used. Only resource metadata bytes changed
between the initial and corrected JARs.

The complete commands, original failed cohort, corrected cohort and final JVM/
AOT outcomes belong to pinned Design
`docs/mxc/research/single-artifact-jvm-aot.md`. No result here accepts AArch64
native execution, the release libc floor, complete loader/race/security behavior
or successful sandbox isolation. The unchanged host-denied backend cases were
not retried. At that research checkpoint, all 29 product tasks remained planned
candidates and unauthorized; the current Task-01 grant is recorded above.

## Research and experiment state

Design source research fixes 2,496 tracked source paths, with explicit deep-review
scope rather than a claim that every indexed file was deeply reviewed. Source
coverage contains 1,339 Rust/.NET/Node SDK rows, 785 exact-Schema rows and 88 ABI
rows: 2,212 source dispositions in total. The ABI includes 55 inventoried
functions (50 production across platforms, 48 Linux exports, five test-support),
23 constants, five C layouts, four opaque types and one callback. Each source
capability has an exact Java symbol mapping or explicit internal/unsupported/
excluded rationale. Java-owned builders/async/budget declarations also have explicit
contract origins and implementation/test owners.

The following results have been produced in local research and must be read
with their exact conditions and commands in the integrated Design records:

| Evidence | Actual result and limit |
| --- | --- |
| Native engine source/ABI | Unmodified fixed-source build, 48 Linux exports, five layouts; 73 unit tests passed, one ignored; 12 FFI integration tests and 970 exact-version parser/contract assertions passed. An ignored test is not accepted evidence. |
| Genuine strict isolated echo | Host `NETLINK_ROUTE` permission denial; launcher termination is not successful isolation. No weakened policy or unsandboxed retry was used. |
| Java/GraalVM mechanism | GraalVM CE 25.6.5.1+2.1, Java 25.0.5.1; resolution of all 48 real function handles, five layouts/20 offsets and 256 error-cleanup loops passed on JVM and default-optimization AOT. This does not execute all 48 behavioral scenarios. |
| POSIX FFM | Nonblocking 262144-byte binary round-trip, EAGAIN/backpressure, poll cancellation, owner close and SIGPIPE passed on JVM/default-O2 AOT. A fixture does not prove sandbox security. |
| PTY bridge correction | Six real comparison cases across Rust, Java FFM and portable default-O2 AOT used unmodified LivePty. Early native finalization under a 4,096-byte output-pipe bound returned only 4,095 of the expected 16,401 bytes after about one second; natural EOF before finalization retained all bytes/marker in all three modes. The local wrapper is a transport fixture, not a product ABI or successful isolated PTY execution. |
| Shared-arena research fixture | A separate generic stress fixture hit an optimizer failure requiring fallback compilation. The selected confined-owner product path passed without that flag; it is not a global product workaround. |
| Historical Maven consumer mechanism | Under the superseded four-artifact design, Maven 3.10.2 classified resource JARs/BOM import and independent SDK/runtime classpath/JPMS JVM/AOT consumers passed. This establishes the recorded mechanisms, not the new single-JAR package or current catalog. |
| Native-access permission | Application supplies one classpath or named-module native-access option. Combining both inside dependency image properties fails the classpath build and is rejected. |
| JSON mechanism | Jackson Core 3.3.0 streaming Unicode, exact unsigned values, null, duplicate/depth limits executed in AOT. Full generated-schema equivalence remains a product gate. |
| Static Schema mechanism | 1,108 static predicate nodes from the three unmodified schemas; all 191 independent Draft 7 oracle cases (70 accepted, 121 rejected), duplicate-key and trailing-root assertions passed on JVM and portable-target AOT. Generated-node count is not branch coverage; full production model/diagnostic acceptance remains open. |
| Runtime trust and loader claim | Compiled manifest-byte trust anchors loaded the approved bundle on JVM and portable-target AOT. Three tampering/resource-shadow cases rejected before load on JVM; a concurrent guarded two-classloader experiment allowed one native-load owner. These are bounded mechanisms, not the complete future loader acceptance suite. |
| Historical exact public declarations | Independent Java 25/Kotlin 2.5.0 whole-shape and expected-negative compilation passed for the previous catalog with classifier(). Its unchanged record is historical, not proof of the revised runtimeId() API. |
| Actual existing product/release | Read-only product source and Central 0.1.0 inspection established the existing parent-free sole coordinate, 5,110-byte Hello JAR without natives and successful release/public readback run 47172259086. This is bootstrap evidence, not MXC SDK acceptance. |
| Bounded single-JAR mechanism | JDK 21.0.13.1 classpath/JPMS consumers passed Stable/Dev same-module access, current RuntimeInfo.runtimeId() and Linux marker selection. Unsupported OS/CPU and absent selected marker failed without fallback; the old classifier() consumer failed compilation. No real MXC/FFM/AOT/AArch64 execution or Java 25 full-catalog acceptance was performed. |
| Historical E-SINGLE-01 Maven attempt | The original Java 21 marker attempt failed JVM DNS while resolving a plugin. Its outcome remains historical; the later authorized retry below resolves this prerequisite. |
| E-SINGLE-02 cold-cache and real single JAR | Java 25/Maven 3.10.2 producer and independent consumer passed from separate empty caches with one local-only product GAV. The final paired-registration JAR SHA-256 is `0e69e9af97fc0ae5ca9f7ef02171ba86c858fdc9b8aac7937cae023d2a1a5fc9`; both JVM modes passed real MXC assertions. |
| E-SINGLE-02 AOT resource regression | The initial classpath image built and ran, but the initial JPMS image built successfully and failed at runtime for a missing manifest. C05 revision 4 replaces unqualified-only entries with paired unnamed/named registrations. The corrected same JAR passed actual classpath and JPMS image builds and fresh executable runs at ordinary -O2/-march=compatibility. |

The historical completed declaration experiment covers 763 symbols across 86 public types
and passed all 14 compiler/JAR/negative/Javadoc cases. Its declaration-only
identity is `44c0bb8c9a326a08c914e69fa66c4609f90ec2c364d103554afc2e04d058cec7`.
See Design `docs/mxc/api/consumer-compilation.md` for the exact identity recipe,
actual compiler versions and reproduction steps. The catalogs have 313
upstream-mapped symbols and 450 explicitly SDK-owned symbols; source dispositions
and signatures remain prospective product inputs, not implemented methods. The
revised 86-type/763-symbol catalog has declaration identity
`17aa1f6c4191d237b67a6669e843d0f7e22c6d0dcab8347708d314b7c380261e`.
Its changed accessor and distribution shape are covered only by the bounded
later mechanism described above until the future complete consumer gates run.

Actual research ran Linux x86_64 on Debian 13/glibc 2.41. The selected first
release target is Ubuntu 24.04 LTS/glibc 2.39/OpenSSL 3, with x86_64 and AArch64
embedded runtime families. The release floor and AArch64 were not executed here.
Native Image mechanism and package success do not fill those environment gates.
No accepted real sandbox performance benchmark exists on this restricted host.

A local software-emulated Linux guest was assessed as an unchanged-policy
alternative. It was not booted: QEMU/kernel assets were absent, ordinary package
acquisition timed out and the source-build prerequisites were incomplete. No
host security or network configuration was changed. This is blocked environment
setup, not a failed guest isolation test or proof that emulation is unsuitable.
See Design's native experiment record for conditions and the safe resume path.

The existing product was inspected at `e2887051fd9aa4bf1f2c2ae31f67d41ce84a9150`;
release tag `mxc/v0.1.0` resolves to
`26191a0c92f611b55055d427abee7ccc61aa5a7e`. Their difference is generic AGENTS
content only. The publication audit and reproduction details are maintained in
Design's [single-artifact publication research](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/research/single-artifact-distribution.md), not in copied product
source, binaries or raw logs.

The actual bootstrap's build/public verifier executes Hello directly from the
SDK JAR and uses smoke metadata to select AOT. The amended future packets replace
that with independent consumer mains and registry-selected JVM/AOT gates.
MXC-CI alone owns products.json, canonical eng/ci modules, retained thin scripts/ci
adapters, migrated tests and workflows; release tasks consume these helpers.
The CI / Verification identity remains, with new required lane results and trusted
release-control checkout including eng/ci. Read-only legacy replay is restricted
to exact audited 0.1.0/source/publication fingerprints; arbitrary tags or empty
smoke metadata cannot bypass complete-SDK verification.

## Research workstream checkpoint

These are research/evidence states, not product task completion states.

| Workstream | Established result | Remaining boundary |
| --- | --- | --- |
| MXC-R01 source baseline | Fixed full source commit and 2,496-path index with explicit deep-audit scope | No claim that indexing deeply reviewed every file |
| MXC-R02 ABI/public coverage | 48 actual Linux exports, five layouts/20 offsets, all 2,212 API/Schema/ABI dispositions linked | All future implemented behaviors still need product tests |
| MXC-R03 public API/consumers | Current 86 types/763 symbols and runtimeId accessor; historical 14 full Java/Kotlin cases and new bounded JDK 21 record/accessor probe | Current whole-catalog Java 25/Kotlin package compilation remains required; no native behavior claim |
| MXC-R04 binding/loading | cbindgen/jextract, real FFM layouts/handles, trusted package/classloader mechanisms | Complete production loader tamper/cache suite remains planned |
| MXC-R05 lifecycle/concurrency | Fixed owner, cancellation, query-lease and handleless-call contracts; local native/FFM mechanisms | Full implemented race matrix remains planned |
| MXC-R06 streams/PTY | Binary POSIX JVM/AOT mechanisms; six real LivePty ordering comparisons and corrected drain barrier | Genuine isolated IO/PTY and all production interleavings remain open |
| MXC-R07 Linux/security | Exact source-supported/refused capabilities and no-fallback preflight fixed | Default isolation is blocked by host NETLINK_ROUTE; positive LXC/security lanes not run |
| MXC-R08 Schema/stable-dev | Exhaustive field mapping, static generation with 191 independent JVM/AOT oracle cases | Complete product codec/diagnostic corpus remains planned |
| MXC-R09 Native Image | Historical FFM/Schema/PTY mechanisms plus E-SINGLE-02 actual single-JAR classpath/JPMS portable default-O2 builds and runs; C05 module-resource defect corrected | Shared-arena compiler limitation recorded; full product and second-CPU execution open |
| MXC-R10 Maven/runtime | Sole coordinate/publication audited; Java 25 single-JAR cold-cache producer/consumer and real-native JVM/AOT evidence in both launch modes; resource regression corrected under C05 revision 4; concrete pipeline migration plan | Complete two-native-target product, Ubuntu floor/AArch64, SBOM/signing and release artifact acceptance remain open |
| MXC-R11 tests/resource costs | Exact test/resource/performance protocol and native-bridge thread cost accounted | No accepted real sandbox performance baseline on this host |
| MXC-R12 engineering/planning | Both document systems, 29 concrete packets, ownership and six-input immutable binding | Research did not authorize product work; current Task-01 execution is recorded separately above, and publication remains unauthorized |
| MXC-R13 independent review | Source/FFM/API/architecture/plan reviews closed material findings; exact Design/Plan integration and their PR/push checks passed | Required environment gates remain open; review any genuinely new evidence or changed contracts |

## Settled technical direction and open evidence gates

The selected stable Java contract exposes Bubblewrap (including default
`process`) and explicit LXC. LXC rejects inherited stdio; both reject generic lifecycle phases.
Hyperlight's Linux CLI has no matching SDK streaming route. W365 is a remote
Windows service, and Windows/macOS backends are explicitly excluded from local
Linux execution. Java also refuses the known state-aware `iso`, `microvm`,
`wsb`, `wslc` and `w365` ID prefixes before native dispatch, including dry-run;
the Linux native client could otherwise contact a remote Windows service.
Preserve LXC's root/init subtree, DHCP and IPv6 limitations,
Unix-socket exposure and actual proxy boundary. Any present UI block is refused
by Java Linux execution preflight because the pinned local backends accept and
ignore it; structural authoring and upstream behavior remain recorded honestly.

The owner algorithm uses one platform control owner and one platform IO owner
per admitted process, confined native arenas, nonblocking FFM descriptors and
bounded Java queues. It serializes every sandbox call, retains blocked starts
and overdue cleanup, distinguishes observation from ownership cancellation,
removes abandoned waiters and applies one aggregate close deadline. It does not
interrupt a Rust call by a competing kill/free thread. Exact PTY and drain/close
semantics, terminal-cause precedence and readonly completion views are C03 inputs.

PTY transfers ordinary bridge pipes and adds two native bridge threads per child.
Its terminal observation starts the Java drain deadline but does not immediately
permit native wait/free. The IO owner first reports natural output EOF, an
explicit IO/drain failure or caller-selected endpoint release; only then does
the control owner finalize. This prevents SDK-induced silent truncation at the
upstream bridge's shorter cutoff. Pipe EIO remains an error, stdin close is only
a canonical VEOF request, and flush does not acknowledge terminal/application
delivery. Native bridge errors hidden as pipe EOF remain an upstream reporting
limit. Product tests preserve both the corrected ordering and these limits.

Handleless Dev lifecycle/dry-run invocations share the client admission bound and
use one platform control owner, without a fictitious IO owner. Cancellation
before native entry prevents dispatch; in-flight cancellation detaches observation
without rollback or kill. Inputs/results remain alive through native return and
matching destruction, and client close tracks overdue completion. Process-returning
Dev routes keep the ordinary process/IO ownership protocol.

Synchronous discovery/telemetry calls hold counted query leases acquired with
the close gate. They retain caller-confined storage and release/destruct in
finally, use no process admission slot or new executor, and participate in
aggregate client cleanup. Cached runtimeInfo remains readable after close;
new native queries do not. Numeric JsonValue equality is mathematical with a
BigInteger/long-scale canonical hash that avoids extreme-scale normalization
overflow; ExactRequest equality instead preserves original text plus version.

Runtime trust is anchored by generated package-private RuntimeExpectations
constants containing both final manifest-byte digests. The similarly generated
expected-runtimes JSON is audit data, not an authority another JAR can shadow.
Native bundles/manifests precede expectation generation and SDK compilation.
C02 fixes the private XDG cache, effective-UID/permission checks, external
expanded-bundle semantics and one defining SDK classloader's sticky process
claim. These are implementation inputs; narrow package probes do not establish
the entire production cache/tamper/race acceptance suite.

Remaining environment-specific evidence is explicit:

- Genuine successful isolated process/IO/PTY and paired allow/deny security cases
  on a host satisfying Bubblewrap/network prerequisites.
- Real LXC host profiles, container ownership/teardown and documented limitations.
- Both CPU release-floor lanes, including matching-CPU JVM and Native Image runs.
- Production performance/resource measurements using C07's fixed protocol.
- Complete implemented-product behavior and local release candidate acceptance,
  which remain later product gates, outside Task-01 acceptance and not results
  of this research.

The complete candidate design/packet set is pinned and locally validated at the
graph's actual merged Design input; the verification above records those checks.
The research-completion gate remains open for required environment-specific
execution; no missing host result is relabeled passed. Source-reviewed ancillary
release tools are not claimed as an executed SBOM/signing/publication rehearsal.
The pinned research graph keeps its historical candidate status. Current
Task-01 execution and acceptance are recorded in the checkpoint above; neither
research success nor a document check grants broader implementation authority.

The user's continuation instruction treats sandbox permissions and unavailable
host capabilities as recorded evidence restrictions. Keep the exact blocked
cases and required prerequisites here, continue all unaffected design/planning
work, and retry an environment gate only after its prerequisites materially
change. Do not repeat permission requests or weaken isolation to remove a block.

The authoritative environment cases are [E01-E05 in the pinned Design record](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/research/environment-gates.md):
E01 genuine Bubblewrap execution, E02 positive LXC profiles, E03 matching AArch64
execution, E04 the selected distribution floor, and E05 genuine sandbox resource
and performance measurements. The recorded permission denial and missing host
prerequisites were not retried in this continuation.

## Reproduction commands

From a clean Plan checkout on the task branch or `mxc`:

```bash
python3 eng/ci/run.py --all --install-dependencies
python3 eng/ci/run.py --event pull_request --base origin/mxc --head HEAD --list
python3 -m unittest discover -s eng/ci/tests -v
```

Fetch Design `mxc` into a clean checkout and run the immutable-input check from
the Plan root against the recorded actual merged pin:

```bash
python3 eng/ci/design_inputs.py --design-root "$MXC_DESIGN_CHECKOUT" --write
python3 eng/ci/design_inputs.py --design-root "$MXC_DESIGN_CHECKOUT"
```

Use `--write` only when deliberately advancing the reviewed Plan binding. A
dirty Design working tree is ignored; reads come from the full pinned Git
commit and that commit must be reachable from fetched `origin/mxc`.

Experimental native/JVM/AOT reproduction commands belong in the pinned Design
research conclusions. Recreate their source and local temporary directories from
the fixed upstream commit; do not rely on this conversation, prior scratch files
or raw logs having survived.

From a clean Korda checkout of the reviewed PR #9 head, reproduce the current
Task-01 controls and committed change selection with:

```bash
python3 eng/ci/run.py --check mxc-ci
python3 -m unittest discover -s eng/ci/tests -p 'test_*.py' -v
python3 -m unittest discover -s scripts/ci -p 'test_*.py' -v
python3 eng/ci/run.py --event pull_request --base 166ed55a0afb0ce1420f70c300a159bd4936feaa --head HEAD --target mxc --list
python3 eng/ci/run.py --event push --base 166ed55a0afb0ce1420f70c300a159bd4936feaa --head HEAD --list
```

These commands test control behavior and routing. Later task-owned SDK drivers
must provide their own real JVM, AOT, backend and packaged-consumer acceptance.

## Next independent work

1. Task-01 continuation integrator: inspect all three remote `mxc` tips and the
   accepted Korda merge `166ed55a0afb0ce1420f70c300a159bd4936feaa` and reviewed
   second Korda merge `acbfd182715784b21981238c736f035de30fbe55`. The remaining B
   candidate's independent review, 103 direct/common-runner tests, 54 legacy
   tests, committed Git routing, all seven planned PR jobs, `CI / Verification`,
   all six required merge jobs and branch verification passed. Task-01 product
   integration is complete. Use Plan PR #10 for this prose amendment's actual
   review, modular document CI and `mxc` merge record, verifying its merged-commit
   result before treating the documentation integration as complete. Do not
   start another product packet or promotion without further authorization.
   Do not repeat resolved branch-policy work, browser
   sign-in, the no-source applicability experiment, completed research or the
   Hello publication. Preserve the precise unknown cause of the first quiet
   wrapper-download failure while improving future diagnostics.

The following research lanes remain separate and resume only when their actual
host prerequisites change; they do not block independent Task-01 work:

2. Linux Bubblewrap researcher (MXC-R07/R06): use a provisioned host permitting
   the unchanged default user/network-namespace policy. Re-run the exact ignored
   real-echo command and C ABI diagnostic in pinned Design
   `docs/mxc/research/native-experiment-record.md`, then the real process/IO/PTY and paired
   allow/deny cases. Preserve source/tool conditions and distinguish fixture from
   isolated results; do not remove the network boundary to make the current host
   green.
3. LXC researcher (MXC-R07): on a suitable local Linux test host, execute the
   explicit unprivileged no-network and privileged network profiles from C04,
   covering one-shot claims, PTY/streams, inherited-stdio rejection and teardown.
   Keep generic phase refusal and root/init/DHCP/IPv6 limitations unchanged.
4. Distribution/AOT researcher (MXC-R09/R10): execute fixed-source native layout,
   version, packaged JVM and Native Image mechanisms on Ubuntu 24.04/glibc 2.39
   x86_64 and matching AArch64 hosts. A cross-build, an emulated guest or this
   Debian higher-libc run does not establish both native release lanes. The
   E-SINGLE-02 Maven proxy/trust retry and module-aware resource correction have
   their own actual results; do not re-open the resolved DNS prerequisite or
   silently repeat them. Reconstruct from the pinned Design recipe only for a
   changed toolchain, affected contract or newly available target host. The one
   real x86_64 library plus AArch64 marker does not accept a two-native-target
   product or the full Java/Kotlin API, loader, security and release gates.
5. Validation/review owners (MXC-R11/R13): after genuine backend lanes are usable,
   apply C07's existing fixed resource/performance protocol to the authorized
   research scope and review only new evidence or changed contracts. Keep future
   complete product tests separate. Merge any necessary Design amendment first,
   then advance this Plan's immutable pin/binding/packets/handoff through mxc PRs.

These host-dependent research lanes can proceed independently once their actual
prerequisites exist. The current execution grant covers Task-01 only; dependency
readiness and this research list do not start the remaining product packets.

If interrupted, restore the integrated baseline from remote `mxc` and verify the
accepted product merges and their CI above. Product PRs #8/#9 and Plan PR #10
are the continuation records. Product Task-01 is accepted; determine this Plan
amendment's integration state from its PR and actual merged-commit checks.
Preserve active checkouts until their formal outcomes are accepted.
An open PR or locally preserved commit does not establish completed integration.
Delete only obsolete work after formal outcomes are safely integrated. Do not
rerun unchanged completed experiments or delete another project's work.

The earlier continuation integrator verified pushed formal foundations/source batches
and active ownership, then removed eight obsolete prior-session project
directories (about 40.6 MiB). User uploads and current active worktrees were
preserved. No formal outcome relies on those removed local directories.

In this continuation the integrator verified the old formal files against their
published Git blobs and completed the formal recovery recipe before removing
the previous project's repository/worktree/research directories. This reclaimed
approximately 7.334 GiB. The clean remote-derived checkouts and active worktrees
were preserved. No experiment source, raw log or binary was moved to another
repository or remote storage, and no formal result depends on the removed files.
