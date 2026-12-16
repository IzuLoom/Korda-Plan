# Integrated Linux implementation-plan review

Earlier sections retain their actual historical review scope, including the
superseded module topology. The single-product review and subsequent evidence
amendment are recorded below; prior compilation or document checks are not
relabeled new evidence.

## Scope and evidence boundary

An independent reviewer examined the 29-node implementation graph, detailed
packets, exclusive file ownership, start/acceptance dependencies, proposed
product checks and the immutable Design-input validator. The reviewed direction
is Linux, Java 25, FFM, Native Image and Maven. Every product task remains
`planned_candidate`; `implementation_authorized` remains `false`.

The exact final Design input is the full commit in
[the graph](../implementation-graph.json), with the six-file fingerprint and
per-task mapping in `docs/mxc/design-inputs.json` once integrated. This review
does not authorize product implementation or publication and does not claim
that future product command drivers already exist.

## Checks actually performed

- Ran `python3 eng/ci/run.py --all` against the reviewed Plan worktree: 57 real
  temporary-Git self-tests and all four selected document checks passed. This
  review execution still had the explicit `foundation_only` Design pin; it was
  not a full real-catalog cross-repository check.
- Inspected `eng/ci/design_inputs.py`: immutable `git show FULL_SHA:path` reads,
  reachability from fetched `origin/mxc`, exact six input roles/hashes/counts,
  complete source-key membership without duplicates, reciprocal source/symbol
  origins, task/test-family membership and false implementation authorization.
- Reviewed the negative fixtures for dirty-worktree irrelevance, unmerged pins,
  missing/duplicate coverage, invented symbols/tasks, mismatched baselines and
  missing integrated bindings. Fixture success establishes these checker
  behaviors, not acceptance of an unpublished Design pin.
- Verified the union of start and acceptance dependencies is acyclic for all
  29 nodes. Shared Maven/JPMS and public declaration paths have one owner;
  generated ABI, Schema and runtime expectation paths are separate. The narrow
  release-review script ownership exception is explicit.
- Read the updated PTY bridge barrier, handleless Dev lifecycle protocol,
  counted client-query leases, exact equality semantics and tests against their
  candidate Design inputs. Reviewed the staged file responsibilities and
  `git diff --check`; no experiment source or raw evidence belongs to this batch.

## Material finding and resolution

**Finding:** FOUNDATION previously required Java 25 compilation of an empty
reactor while the final `module-info.java` exported packages not yet implemented
by API/SCHEMA/DEV. An independent real Java 25 fixture confirmed that
`package-info.java` alone does not satisfy javac's package-existence requirement.
The same isolated fixture compiled after a package-private anchor was added.
These negative/positive compiler observations validate the bootstrap mechanism,
not compilation of the future product.
Leaving that gate in place would block foundation acceptance before its
downstream tasks could start.

**Selected correction:** FOUNDATION validates the real Maven reactor and fixed
toolchain, then compiles the actual final descriptors in a disposable
`target/foundation-jpms/` fixture containing package-private anchors. Those
anchors never enter production source or published SDK artifacts. The fixture
checks exact module dependencies/exports and the qualified Dev SPI boundary;
it does not prove product implementation. Full SDK compilation and independent
API consumers require the real packages after API/SCHEMA/DEV materialize them.
The corrected task graph keeps foundation independently startable without
introducing a reverse dependency or a production placeholder.

The corresponding changes are in [FOUNDATION](../tasks/MXC-FOUNDATION.md),
[parallel execution](../parallel-work.md) and [product CI](../product-ci-plan.md).
The independent reviewer read the final task, graph, parallel-execution and CI
wording and confirmed the correction. This finding is closed for candidate-plan
integration; no production placeholder or unsupported API claim was introduced.

## Final integration checks

The Plan integrator subsequently pinned actual merged Design
`596c6b714375291d5b00dc246b9ceea7882488b4`, generated the six-input binding and
ran the deep `--design-root` comparison successfully. It checked the real 2,212
source rows, 763 public symbols and 29 task/test bindings. The independent
reviewer repeated that deep check and separately calculated the six immutable
Git-object hashes/counts; all agreed (763/2212/1339/785/88/7 by registered role).
Local document CI also passed all 57 tests and four checks with the integrated
pin. A later pin update must repeat the actual immutable-input comparison;
these results do not automatically validate a different Design commit.

After a later Design amendment actually merges, the Plan integrator must advance every packet and
the graph to that full SHA, generate the formal six-input binding from immutable
Git objects, run the deep `--design-root` comparison and the same local document
entrypoint, then observe the real mxc-targeted PR and merge-push CI. Record those
actual results in [the sole handoff](../../../ledger/evidence/batches/Korda-Mxc-01/handoff.md).
They must not be inferred from this earlier fixture-based review execution.

The independent verdict is **approved for candidate-plan integration after the
actual pin, deep binding check and local/remote CI pass**. The current pin's local
and deep-input conditions are satisfied; its actual remote Plan checks remain
the integrator's responsibility before/after merge. The genuine default-isolation, LXC,
release-floor, AArch64 and product performance gates remain explicit. Passing
document checks or the reviewed plan does not close any of those execution gates.

## Continuation audit: executable prerequisites and packet input consistency

The continuation audit inspected the actual 29 packets and found their existing
Design pins and dependency declarations mutually consistent, but identified two
maintenance gaps before final integration:

1. Component acceptance commands required the common runner even though MXC-CI
   was not an explicit acceptance dependency for most component tasks. All 27
   non-bootstrap tasks now name that dependency. FOUNDATION retains direct
   bootstrap acceptance; CI directly runs its own tests and then proves its
   newly implemented runner route. The combined dependency graph remains acyclic.
2. The existing packet check validated file membership and headings, but did not
   reject a stale packet pin, wrong contract revision/link or dependency text
   after a graph update. The maintained immutable binding now carries exact
   contract revision/path inputs. Integrated packet checks compare those inputs,
   all Design URLs, authority and both dependency declarations with the graph.
   Binding changes select their packet consumers; a packet-only edit still uses
   the lightweight links check without a cross-repository fetch.

The corrective document-CI tests used real temporary Git repositories. All 68
tests passed, including new negative cases for stale/moving pins, contract
revision/path/membership drift, omitted/duplicate dependencies, unauthorized
packet claims, missing CI acceptance edges and binding-change propagation.
Separate real Design Git fixtures establish that contract metadata comes from
the pinned committed index, ignoring uncommitted working-file changes. None of
these fixtures establishes native product behavior.

The actual merged Design input is still the full SHA in the graph. A subsequent
Design amendment must advance every packet and regenerate the six-file binding
and contract metadata together, followed by the deep immutable-input check and
local/remote document CI. The integrator records the resulting actual PR/CI
events in the handoff; this audit does not invent future integration results.

The continuation subsequently integrated Design PR #5 into `mxc` at
`8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`. This Plan now binds that full commit
through all 29 packets, 106 contract references and six immutable input-file
hashes. C04 is revision 2; the other six revisions are unchanged. The real deep
input comparison and final `python3 eng/ci/run.py --all` both passed: 68
self-tests and four document checks. A separate follow-up reviewer inspected the
new validator changes and independently ran the 11 added tests successfully.
The Plan amendment's actual remote-head and merge-push checks still belong to
the integrator; no prior green run accepts an unpublished edit.

## Single-product distribution and existing pipeline review

An independent read-only reviewer examined the amended 29 packets, graph,
parallel ownership, product CI and acceptance plan against the single-product
Design candidate. The review checked one parent-free modules/mxc POM, one JPMS
module, Stable/Dev packages with unexported internal SPI, the runtimeId accessor,
two private native staging trees, manifest-before-trust-before-Java ordering,
all-resource AOT inclusion and both CPU lanes' same-main-JAR requirement.
It also read the actual Hello product migration requirements and existing release
helper/workflow paths supplied by the read-only publication audit.

The reviewer independently calculated 29 planned_candidate nodes, false
implementation authority, 29 exact task handlers, 27 explicit CI acceptance
edges and 106 packet contract references. Packet dependency declarations matched
the graph; the union was acyclic. Every task handler fell within its declared
write scope. No changed production source, temporary experiment material or
AGENTS rewrite belongs to this amendment.

The review found and closed these concrete defects before candidate integration:

- The former stable-only classpath assertion incorrectly hid Dev classes after
  merging their package into the same JAR. Both surfaces now resolve, while
  execution remains explicit. JPMS rejects the unexported SPI; classpath access
  to Java-public internal helpers is unsupported rather than falsely prohibited.
- LOADER's resource table did not explicitly own copying both complete final
  native/notice/manifest trees after hashing. The task now owns that generation,
  and PACKAGING consumes the exact bytes without a second copy implementation.
- The migration initially described Java 25 as a newly raised baseline. The
  actual 0.1.0 product already uses Java 25; the packets now preserve that fact.
- The existing docs/releasing.md and Hello metadata were missing from migration
  ownership. RELEASE-ACCEPTANCE now owns the guide, FOUNDATION owns bootstrap
  source/test removal plus POM/package/module description updates, and CI alone
  owns products.json, canonical helpers and legacy thin command adapters.

The independent verdict is **approved for candidate-plan integration, subject
to the actual merged Design pin, regenerated immutable binding and applicable
local/remote document checks**. The old pin was deliberately retained while
Design was still under review, and was not treated as a final input. This review
did not run or claim new engine, Maven, Java 25, Kotlin or AOT product acceptance.
The bounded JDK 21 marker probe and DNS-blocked Maven attempt retain their exact
limits. The integrator records actual new-pin/deep/document results and PR/push
states in the sole handoff after observing them; no future SHA or CI success is
inferred from this review.

After that review, the integrator bound actual merged Design
`a9bc752ae6461ff6bde5a46846f5fab0504c1e4b`, regenerated the six-file binding and
passed the separate immutable-object/deep comparison. The final local shared
runner passed four checks, including 68 real-Git self-tests. The actual Design
PR and merge-push document checks passed as recorded in the handoff. These
observed local/pin conditions satisfy that part of the review verdict; the
containing Plan PR's checks and integration remain distinct observed events.

## Single-artifact Java 25 evidence amendment

This amendment records the later [E-SINGLE-02 retry](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/research/single-artifact-jvm-aot.md)
separately from the preceding independent review. E-SINGLE-01's JDK 21 marker
scope and failed JVM DNS lookup remain historical facts. The new attempt changed
the connection setup through standard Maven proxy settings and the environment's
existing Java CA store, retaining TLS certificate validation. It did not change
product scope, task states, implementation authority or the fixed native baseline.

The new local evidence establishes successful Java 25 cold-cache producer and
independent-consumer packaging for the sole product GAV
`io.github.izuloom.korda:mxc:0.2.0-probe`, followed by classpath and JPMS JVM runs
against one real-MXC JAR. Each run resolved 48 handles across 15 descriptor shapes,
observed v1.1.0, parsed native JSON, exercised Linux telemetry behavior and
completed 64 error cleanup iterations. The static upcall stub was created but
the Linux engine invoked the presenter zero times. Only the x86_64 SO was
extracted; the AArch64 resource remained a marker. These observations support
the selected packaging mechanism without claiming every native operation passed.

The initial Maven-plugin classpath Native Image built and executed successfully.
The initial CLI JPMS image built but failed at execution because unqualified
resource metadata did not retain the manifest for the named module. The
corrected JAR pairs every path with unqualified and module-qualified entries.
It passed new empty-cache producer/consumer packaging, both JVM modes, and
actual Maven-plugin classpath plus CLI JPMS AOT builds and executable runs.
The same corrected JAR was used in all four modes; its packaged metadata
configured both AOT builds. No hosted Feature, extra product artifact or consumer
tracing configuration was added. Initial and corrected artifact identities
remain distinct.

This amendment cannot substitute for the full 763-symbol current catalog and Kotlin
compilation, hardened loader failures, matching AArch64/floor execution, or real
backend/security acceptance. The containing integration must record its actual
independent review, immutable Design pin, document checks and PR/push results in
the handoff after those events occur; none is inferred from these local probes.

### Actual retry integration review

After Design PR #8 actually merged as
`be8171fd0d93b615cf684a3532bef6d15ba5afb8`, the Plan integrator regenerated the
six-input binding and passed the deep immutable-Git comparison. Local document
CI passed all four checks and 68 real temporary-Git self-tests. A separate
read-only reviewer independently recomputed all six input hashes and checked
the 29 planned/unauthorized packets, 106 contract references, 16 consumers of
C05 revision 4 and unchanged dependency graph. The AOT negative case explicitly
uses dynamic resource lookup so constant-resource inference cannot hide absent
named-module metadata; packaging still requires both executable modes from one
candidate JAR. The reviewer found no blocking issue. Its historical-checkpoint
wording clarification was corrected before submission. The actual remote Plan
PR/head and merge-push checks are recorded in the canonical handoff after they
occur; these local results do not invent a remote CI outcome.
