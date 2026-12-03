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

| Input | Full commit and interpretation |
| --- | --- |
| Microsoft MXC | `c66201839d63cae2239db5e92f1f1d6076cf5181`, release tag `v1.1.0` |
| Stable wire Schema | `1.0.0`; distinct from the upstream SDK release version |
| Dev wire Schema | `1.1.0-alpha`; separate opt-in API surface |
| Exact compatibility Schema | `0.9.0-alpha`; Dev exact-JSON structural authoring only |
| Legacy Design engineering reference | `ca66e1150122377a893d44b0c6456cabaa2e4233` in IzuSharp/Korda-Design, read only |
| Legacy Plan engineering reference | `ab712769a54d1870a73c07f2b8f356aa4821d545` in IzuSharp/Plan, read only |

## Integration checkpoint

The graph and all 29 packets now pin the actual merged Design `mxc` commit
[`8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`](https://github.com/IzuLoom/Korda-Design/tree/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6)
with integration state `integrated`. Its tree is
`173d6f360b0cf837669a395556ebb6184a0db36e`. The integrated pin contains all seven
contracts, exact API/source coverage, consumer guide, mechanism research and
independent reviews; it is no longer a foundation-only contract placeholder.

| Design batch | Actual mxc merge | PR CI / merge-push CI |
| --- | --- | --- |
| [Foundation PR #1](https://github.com/IzuLoom/Korda-Design/pull/1) | `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed` | `47118129842` / `47118515145`, passed |
| [Source research PR #2](https://github.com/IzuLoom/Korda-Design/pull/2) | `7873da74dd286bd4a196887371fb79a9081ad81e` | `47120893105` / `47121638202`, passed |
| [FFM/AOT/distribution PR #3](https://github.com/IzuLoom/Korda-Design/pull/3) | `38f2af7e01f324269b136f66d318dcc02382cd9f` | `47128541785` / `47132493445`, passed |
| [API/execution/integrated contracts PR #4](https://github.com/IzuLoom/Korda-Design/pull/4) | `596c6b714375291d5b00dc246b9ceea7882488b4` | `47138904631` / `47139604779`, passed |
| [Recovery/contract/environment review PR #5](https://github.com/IzuLoom/Korda-Design/pull/5) | `8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6` | `47144316024` / `47144490307`, passed |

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

The complete technical Plan is now integrated through
[PR #2](https://github.com/IzuLoom/Korda-Plan/pull/2), merged into `mxc` as
`e50d00344e03acd3f3d5acdd16e166adb103db0e` from reviewed head
`8f31e840f490a79bda2d5f79bc70db3b76fdf608`. Its reviewed, uploaded and merged
Git tree is `d5de66af9a452d5bcf34adb64b2848fc456ff4ed`. The actual PR base was
verified as `mxc` immediately before merging. The new head's
[PR document CI 47145772971](https://github.com/IzuLoom/Korda-Plan/actions/runs/47145772971)
and the actual merge's
[push document CI 47145994893](https://github.com/IzuLoom/Korda-Plan/actions/runs/47145994893)
both completed successfully. The technical plan's publication step is complete.

At recovery, PR #2 had already published head
`9866f964a0979179534ebe6c97be40feb69f2096`, whose PR CI `47140924331` passed.
Its content exactly matched the recovered local candidate. The continuation
added a normal child commit, fixed CI acceptance dependencies and packet-input
consistency, and advanced all Design inputs before the new CI and merge above.
No published history was rewritten and the earlier green run was not used to
accept later edits.

This handoff-only follow-up records those observed events and changes no
contract, task, immutable input binding or implementation authority. Its
containing remote commit and associated PR/push checks identify the record
revision. Do not invent its own future merge SHA or create an endless chain of
follow-ups merely to make a file name its own containing commit.

The Design continuation amendment is now actually merged through PR #5 at the
current pin above. Its reviewed head was `682842b4c81db1f041f4c3b66a166db7babefec2`;
PR and merge-push document CI both passed. It fixes the complete 191-case Schema
corpus reconstruction recipe, clarifies C04 revision 2's distinct request and
generic-JSON budgets, and records the five environment gates. The 86 public
types/763 signatures and their previously verified declaration identity are
unchanged. No earlier native/JVM/AOT experiment is represented as rerun by that
documentation amendment. This Plan batch advances all packets and the immutable
binding to that real integrated input.

## Current contracts and implementation tasks

All seven contracts are present at the fixed Design pin and remain `candidate`:

| ID | Revision | Normative responsibility |
| --- | ---: | --- |
| MXC-C01 | 1 | Architecture and complete public API |
| MXC-C02 | 2 | ABI, FFM binding and native loading |
| MXC-C03 | 1 | Ownership, async, cancellation, IO and PTY |
| MXC-C04 | 2 | Schema, exact security semantics and Linux capabilities |
| MXC-C05 | 2 | Native Image support and automatic configuration |
| MXC-C06 | 2 | Maven modules/runtime distribution/licenses/release process |
| MXC-C07 | 1 | Testing, resource/performance protocol and future product CI |

The independent graph contains **29** concrete implementation packets. It records
separate start/acceptance dependencies and explicit write ownership. The four
planned published modules are `korda-mxc`, `korda-mxc-dev`, `korda-mxc-runtime` and
`korda-mxc-bom` under group `io.github.izuloom`. Runtime classifier identities are
`linux-x86_64` and `linux-aarch64`; execution evidence remains architecture-specific.

## Completed work and precise input binding

The maintained planning system contains English policies/templates, a standalone
29-node graph, detailed task packets, one handoff, Python document CI and a thin
mxc-only Actions entrypoint. CI owns path/type/dependency selection and actual
PR/push diff bounds, including real-Git multi-commit/delete/rename/dependency
self-tests. It never uploads artifacts or runs product tests.

This revision refines all 29 packets against the exact public type families and
the contract revisions listed above. It fixes four-module ownership, the qualified
Dev SPI, one Schema generator with separate main/Dev target outputs, bounded
native ownership/IO/cancellation, release-floor requirements and exact consumer,
security and performance protocols. Shared behavior mappings never authorize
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

The final integrated-pin `python3 eng/ci/run.py --all` passed all four selected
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
or reverse foundation dependency was introduced. The final input pin/deep check
has now been executed, and the actual Plan PR-head and merge-push document
checks passed as recorded in the integration checkpoint above.

The follow-up independent review inspected the new packet checks and confirmed
the 11 additional tests pass. The final integrator run repeated all 68 tests and
all four checks at the new actual Design pin. These checks close the plan-input
consistency and executable-prerequisite findings; they do not establish any
additional engine, JVM/AOT, sandbox or release behavior.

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
| Maven consumer mechanism | Maven 3.10.2 reactor/classified resource JARs/BOM import; independent SDK/runtime dependencies without explicit versions; classpath and JPMS JVM/Native Image packaged consumers passed. Embedded foreign/resource/runtime-init metadata worked. |
| Native-access permission | Application supplies one classpath or named-module native-access option. Combining both inside dependency image properties fails the classpath build and is rejected. |
| JSON mechanism | Jackson Core 3.3.0 streaming Unicode, exact unsigned values, null, duplicate/depth limits executed in AOT. Full generated-schema equivalence remains a product gate. |
| Static Schema mechanism | 1,108 static predicate nodes from the three unmodified schemas; all 191 independent Draft 7 oracle cases (70 accepted, 121 rejected), duplicate-key and trailing-root assertions passed on JVM and portable-target AOT. Generated-node count is not branch coverage; full production model/diagnostic acceptance remains open. |
| Runtime trust and loader claim | Compiled manifest-byte trust anchors loaded the approved bundle on JVM and portable-target AOT. Three tampering/resource-shadow cases rejected before load on JVM; a concurrent guarded two-classloader experiment allowed one native-load owner. These are bounded mechanisms, not the complete future loader acceptance suite. |
| Exact public declarations | Independent Java 25/Kotlin 2.5.0 whole-shape and expected-negative compilation is maintained in Design's consumer record. Declaration compilation is not production behavior. |

The completed declaration experiment covers 763 symbols across 86 public types
and passed all 14 compiler/JAR/negative/Javadoc cases. Its declaration-only
identity is `44c0bb8c9a326a08c914e69fa66c4609f90ec2c364d103554afc2e04d058cec7`.
See Design `docs/mxc/api/consumer-compilation.md` for the exact identity recipe,
actual compiler versions and reproduction steps. The catalogs have 313
upstream-mapped symbols and 450 explicitly SDK-owned symbols; source dispositions
and signatures remain prospective product inputs, not implemented methods.

Actual research ran Linux x86_64 on Debian 13/glibc 2.41. The selected first
release target is Ubuntu 24.04 LTS/glibc 2.39/OpenSSL 3, with x86_64 and AArch64
runtime classifiers. The release floor and AArch64 were not executed here.
Native Image mechanism and package success do not fill those environment gates.
No accepted real sandbox performance benchmark exists on this restricted host.

A local software-emulated Linux guest was assessed as an unchanged-policy
alternative. It was not booted: QEMU/kernel assets were absent, ordinary package
acquisition timed out and the source-build prerequisites were incomplete. No
host security or network configuration was changed. This is blocked environment
setup, not a failed guest isolation test or proof that emulation is unsuitable.
See Design's native experiment record for conditions and the safe resume path.

## Research workstream checkpoint

These are research/evidence states, not product task completion states.

| Workstream | Established result | Remaining boundary |
| --- | --- | --- |
| MXC-R01 source baseline | Fixed full source commit and 2,496-path index with explicit deep-audit scope | No claim that indexing deeply reviewed every file |
| MXC-R02 ABI/public coverage | 48 actual Linux exports, five layouts/20 offsets, all 2,212 API/Schema/ABI dispositions linked | All future implemented behaviors still need product tests |
| MXC-R03 public API/consumers | 86 types/763 symbols, exact Javadoc/defaults/ownership, 14 Java/Kotlin/compiler cases and consumer guide | Declaration/guide compilation is not native behavior |
| MXC-R04 binding/loading | cbindgen/jextract, real FFM layouts/handles, trusted package/classloader mechanisms | Complete production loader tamper/cache suite remains planned |
| MXC-R05 lifecycle/concurrency | Fixed owner, cancellation, query-lease and handleless-call contracts; local native/FFM mechanisms | Full implemented race matrix remains planned |
| MXC-R06 streams/PTY | Binary POSIX JVM/AOT mechanisms; six real LivePty ordering comparisons and corrected drain barrier | Genuine isolated IO/PTY and all production interleavings remain open |
| MXC-R07 Linux/security | Exact source-supported/refused capabilities and no-fallback preflight fixed | Default isolation is blocked by host NETLINK_ROUTE; positive LXC/security lanes not run |
| MXC-R08 Schema/stable-dev | Exhaustive field mapping, static generation with 191 independent JVM/AOT oracle cases | Complete product codec/diagnostic corpus remains planned |
| MXC-R09 Native Image | Actual default-O2 and portable-target FFM/package/Schema/PTY executables | Shared-arena compiler limitation recorded; full product and second-CPU execution open |
| MXC-R10 Maven/runtime | Four-module/classifier/BOM packaged consumers; trust, license and fixed release tooling design | Ubuntu floor/AArch64, complete release SBOM/signing tools and artifact acceptance not executed |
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

The complete candidate design/packet set is now pinned and locally validated.
The research-completion gate remains open for required environment-specific
execution; no missing host result is relabeled passed. Source-reviewed ancillary
release tools are not claimed as an executed SBOM/signing/publication rehearsal.
No product node may leave `planned_candidate` or change implementation authority.

The user's continuation instruction treats sandbox permissions and unavailable
host capabilities as recorded evidence restrictions. Keep the exact blocked
cases and required prerequisites here, continue all unaffected design/planning
work, and retry an environment gate only after its prerequisites materially
change. Do not repeat permission requests or weaken isolation to remove a block.

The authoritative environment cases are [E01-E05 in the pinned Design record](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/research/environment-gates.md):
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
   above is complete. Resume only a newly discovered document/design defect or
   an environment lane whose authorized prerequisites have actually changed;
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
   Debian higher-libc run does not establish both native release lanes.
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
