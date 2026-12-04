# Korda-Mxc-01 canonical handoff

## Scope and authority

Linux-only complete research/design/implementation planning for Korda.Mxc:
Java 25, direct MXC Rust/C ABI reuse through FFM, ordinary JVM and GraalVM Native
Image, Maven distribution. QML, ORM and other products/OSes are outside scope.
Production implementation and Maven publication are not authorized.

All product tasks remain `planned_candidate`; `implementation_authorized` is
`false`. Every Design/Plan task PR targets `mxc` and may be self-merged after
checks/review. `main` must never be modified. No temporary experiments, raw logs,
generated bindings, binaries or Actions artifacts belong in either repository
or any remote storage service.

## Fixed source and reference versions

The active documentation-CI rollout below does not change these technical inputs.

| Input | Full commit and interpretation |
| --- | --- |
| Microsoft MXC | `c66201839d63cae2239db5e92f1f1d6076cf5181`, release tag `v1.1.0` |
| Stable wire Schema | `1.0.0`; distinct from the upstream SDK release version |
| Dev wire Schema | `1.1.0-alpha`; separate opt-in API surface |
| Exact compatibility Schema | `0.9.0-alpha`; Dev exact-JSON structural authoring only |
| Legacy Design engineering reference | `ca66e1150122377a893d44b0c6456cabaa2e4233` in IzuSharp/Korda-Design, read only |
| Legacy Plan engineering reference | `ab712769a54d1870a73c07f2b8f356aa4821d545` in IzuSharp/Plan, read only |

## Integration checkpoint

### Active documentation CI merge-gate rollout

[Design PR #9](https://github.com/IzuLoom/Korda-Design/pull/9) and
[Plan PR #9](https://github.com/IzuLoom/Korda-Plan/pull/9) are ready, non-draft
task PRs with actual base `mxc`. They add the final `CI / Verification` job,
strict Python validation of the unconditional document job, and the reviewable
`eng/ci/merge-ruleset.json` request. Push verification has a distinct
`Branch verification` name. Ordinary prose may select zero content checks but
still executes the selector and final verification. AGENTS additions describe
only the reusable mechanism.

The reviewed CI-only candidate identities and actual initial PR results are:

| Repository | Reviewed published head | Reviewed tree | Actual PR run |
| --- | --- | --- | --- |
| Design | `8f291f63a1530dd07dd57cecc899fecbf76004f1` | `8d39729bb6a4828a796f29063cdec8a49df9e8cd` | [47315064212](https://github.com/IzuLoom/Korda-Design/actions/runs/47315064212), passed |
| Plan | `a4ff9d3f2fdd40c1eb2c758b3a9f5db3faa1dd97` | `661a93734f6bfc730014b24b33760ec40ea4c0d7` | [47315071970](https://github.com/IzuLoom/Korda-Plan/actions/runs/47315071970), passed |

Both runs actually completed `Document checks` and `CI / Verification`
successfully. Checks API readback confirmed the exact head SHA, check name and
GitHub Actions app ID `15368`. Full local document CI passed eight checks and
53 tests in Design, and four checks and 73 tests in Plan. Independent review
also ran all five new gate tests in both repositories. These include CLI
rejection of failure/cancellation/skips/missing or malformed results, actual
temporary-Git zero-check/failed-runner propagation, and required-rule constraints.
This handoff amendment follows the CI-only Plan head in the same PR; its own
latest head and run must be inspected before merging.

**Remote enforcement is still pending at this checkpoint.** The connector can
read rules and publish PRs but exposes no ruleset-administration mutation.
Branch-protection reads returned `Resource not accessible by integration`, and
the available GitHub settings browser is signed out. The existing Design rule
`28227715` and Plan rule `28227741` protect only the default branch; neither
establishes the requested `mxc` required-check gate. No rule was modified and
neither PR was merged. A checked-in configuration or a green workflow is not
evidence that GitHub blocks merging.

The canonical request in each PR requires an active rule for only
`refs/heads/mxc`, a pull request, the exact `CI / Verification` context from
GitHub Actions `15368`, and an empty bypass list. It follows Korda's inspected
[rule 28680676](https://github.com/IzuLoom/Korda/rules/28680676) while narrowing
its all-branches scope. Its mechanism source is Korda commit
`e2887051fd9aa4bf1f2c2ae31f67d41ce84a9150`. `eng/ci/README.md` gives the
inspect/create-once/readback commands and explains the failure behavior.

Next, complete authorized administrator access, apply each exact request without
changing other branch rules, and read back enforcement, branch scope, required
provider and bypass state. Verify that a missing or unsuccessful required check
blocks the PR and that the latest head passes before normal merging. Integrate
Design first; only then advance this Plan's full Design pin, immutable binding,
29 packets and current links to that actual merged commit. Verify Plan's new
head, merge through `mxc`, and record both post-merge push results. Until then,
the integrated technical pins below remain accurate; no candidate head is
represented as merged. Product tasks and implementation authority are unchanged.

### Integrated technical inputs

The graph and all 29 packets now pin the actual merged Design `mxc` commit
[`be8171fd0d93b615cf684a3532bef6d15ba5afb8`](https://github.com/IzuLoom/Korda-Design/tree/be8171fd0d93b615cf684a3532bef6d15ba5afb8)
with integration state `integrated`. Its tree is
`1a446d7ca90fef8d52707246ea31343de4fa4209`. The integrated pin contains all seven
contracts, exact API/source coverage, consumer guide, mechanism research and
independent reviews; it is no longer a foundation-only contract placeholder.

The current technical Plan was integrated through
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
not retried. All 29 product tasks remain planned candidates and unauthorized.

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
Design's [single-artifact publication research](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/research/single-artifact-distribution.md), not in copied product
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
| MXC-R12 engineering/planning | Both document systems, 29 concrete packets, ownership and six-input immutable binding | Product implementation and publication remain unauthorized |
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
  which are future unauthorized tasks rather than results of this research.

The complete candidate design/packet set is pinned and locally validated at the
graph's actual merged Design input; the verification above records those checks.
The research-completion gate remains open for required environment-specific
execution; no missing host result is relabeled passed. Source-reviewed ancillary
release tools are not claimed as an executed SBOM/signing/publication rehearsal.
No product node may leave `planned_candidate` or change implementation authority.

The user's continuation instruction treats sandbox permissions and unavailable
host capabilities as recorded evidence restrictions. Keep the exact blocked
cases and required prerequisites here, continue all unaffected design/planning
work, and retry an environment gate only after its prerequisites materially
change. Do not repeat permission requests or weaken isolation to remove a block.

The authoritative environment cases are [E01-E05 in the pinned Design record](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/research/environment-gates.md):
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

## Next independent work

1. Continuation integrator: inspect the two actual remote `mxc` tips, associated
   task PRs and current document checks. The technical Design/Plan integration
   above and the containing single-product task PR are the recovery authority.
   Resume only a newly discovered document/design defect or an environment lane
   whose authorized prerequisites have actually changed;
   do not repeat the completed experiments, prior denied setup or PR #2
   publication. Product implementation remains unauthorized.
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
prerequisites exist. Product implementation still needs separate authorization;
none of the 29 candidate packets is started by this handoff.

If interrupted, restore only from the remote `mxc` branches, task PRs, this handoff
and fixed source versions. First verify formal work was pushed; then delete only
obsolete project-owned local worktrees/research/build caches. Do not delete active
work or another project and do not rerun still-valid completed experiments.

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
