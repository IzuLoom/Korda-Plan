# Build and continuous verification

## SR-B01 · Checkout, dependencies and publication wiring

The reference is [Korda at the branch point](https://github.com/IzuLoom/Korda/tree/4f124b9ea4c0015abdfe4a4ec412b696699fccd1).
Use the checked-in Gradle 9.8.1 wrapper and verify its distribution checksum.
Set `signalrJava = "27"` in the existing version catalog. Use this value
for the three new Gradle projects as specified in SR-ARCH. Keep the existing
MXC version keys unchanged. Set `JAVA_HOME` to one patched GA JDK 27 and use
its `bin` first on `PATH`. Confirm `./gradlew --version`, `javac -version`
and the actual compiler, Javadoc, test worker and consumer JVM identities.
Compare the vendor and full runtime version to the producer record.

Compile all SignalR Java with UTF-8 and `--release 27`. Reject preview flags
and early-access builds. Inspect the eight-byte header of every project class
in both JARs, including nested classes. Require `ca fe ba be 00 00 00 47`
(71.0) and `org.gradle.jvm.version=27` on both API and runtime variants.
Test wrong Java feature, preview minor version and altered metadata in
disposable fixtures. Each must fail even if the sample program would run.

1. Record the original output of `./gradlew projects :mxc:tasks --all`. After
   registration run it again with `:signalr:tasks --all :signalr-spring:tasks
   --all :signalr-lab:tasks --all`. Diff task names and active MXC module
   paths. Require three additions and zero missing existing tasks. Run the
   root assemble and checkAll dry runs. No task may target a release URL.
2. Pin tools and scopes to SR-ARCH and SR-SPRING. For each library run
   `./gradlew :<project>:dependencies --configuration runtimeClasspath`
   and the equivalent compile classpath. Core exposes only JDK types. No
   Spring, Kotlin runtime, agent library, MXC, native-image driver or client
   test dependency can appear in the core runtime. The adapter must expose
   core plus spring-webmvc. Boot, container and test APIs are host-only.
   Compare dependencyInsight for jackson-core in the MVC and Boot hosts.
3. Run the two module tests, Javadoc and JAR tasks in parallel. Run
   `./gradlew :signalr:test :signalr-spring:test :signalr:javadoc
   :signalr-spring:javadoc --parallel --continue --no-build-cache --rerun-tasks`.
   Require discovered tests, zero skipped required tests, Javadoc with
   `-Xdoclint:all -Werror`, no unreviewed signature change or absolute build
   path. Independently reconfigure from a clean cache and verify the same
   locks. Do not publish a second candidate during reproducibility checks.
4. Confirm missing JDK, checksum mismatch, absent library, a dependency
   version drift and a missing Gradle task each give a nonzero status in
   private broken copies. Scripts and CI must report the actual cause. Never
   regenerate a lock, trust a mirror or install a repository-wide version
   override to hide a mismatch.

## SR-B02 · Exact task interface

Implement these tasks in the lab subproject. Use typed Gradle inputs and
outputs, explicit provider edges and disjoint run directories under SR-LAB.
Only prepareRun may run publication actions. Reader tasks load the existing
absolute `-PsrRun` file and fail on missing or changed inputs. Their test
classes are in `tests/signalr/src/test/java/lab/` and map to non-overlapping
JUnit tags named after each selector. Never silently pass a zero-test filter.

| Selector | Behavior when explicitly invoked |
| --- | --- |
| `warmInputs` | Resolve all producer inputs without creating the candidate directory, compiling a product or publishing anything. Only this preparatory task may retry external downloads for the producer. |
| `prepareRun` | Validate clean HEAD, UPSTREAM, tools, fixtures and locks. Bind both MavenPublication versions in the same invocation. Order core and adapter publication after both actual JARs are ready. Stage to the new repository, validate and atomically seal. |
| `verifyVectors` | Check all source keys and calibration outcomes in SR-P01. No live host or Java product execution is needed to audit the source table. |
| `protocolTest` | Replay SR-P02–P12, including raw exchanges, independently of the official functional driver. |
| `hostTest` | Run the boot and mvc assembly and negative security matrices in SR-S01/02. |
| `interopTest` | Launch the Microsoft .NET driver, official server and both Java profiles. Exercise every applicable SR-I case except the TS-specific selector. |
| `tsInteropTest` | Repeat with locked Node clients under SR-I11, including SR-I12 verdict checks. |
| `packageTest` | Exercise all SR-G01 independent consumers and tamper controls. |
| `stressTest` | Run deterministic stress, timing and resource checks under SR-C06. |
| `nativeTest` | Explicit, independent SR-S03. Never required by a JVM lifecycle task. |
| `verifyRun` | Read every required result, compare expected inventory, tool, binary and attempt identities and recompute the final SR-G03 verdict. No producer trigger. |

The build owner supplies the bootstrap launcher under `src/main/java/lab/bootstrap/`
and the task registration. Under `src/test/java/lab/` the ORACLE owner
supplies `vectors/`, PACKAGE supplies `packagecheck/`, HOST supplies `host/`
and NATIVE supplies `nativecheck/`. ACCEPT owns `suite/`, the comparator and
the final reduction. The DRIVER owner retains both external client entry
points. Each test owner can run a focused selector through bootstrap
without waiting on the final comparison implementation. Restrict JUnit
discovery to the registered package and tag, fail zero tests and check the
expected method inventory. Only prepareRun and readers require a run path.
The warmup and SR-P01 source-only commands must never require a manifest.

Use standard Gradle lifecycle `check` for fast JVM unit and fixture tests.
Each project registers `checkAll` for its own checks. With a sealed input
the lab checkAll runs the required readers and final verification. Without
it the lab checkAll reports the missing prerequisite and exits nonzero.
Plain help, clean, assemble, a module check, and unrelated MXC checks must
work without a manifest or a .NET installation. Register a single named
`qualification` file repository in each Java project only for prepareRun.
Allow publication only to its owned staging root in this flow. A preflight
must fail before writes on an existing directory, malformed SHA or non-file
destination. Gradle's publication tasks must be disabled for reader-only runs.

Test tasks with a wrong digest, stale lock, busy run path, missing tool,
interrupted manifest rename and missing child result. Each must fail closed.
Run competing producers on a single fresh path. Exactly one may acquire the
exclusive directory. Reject a partially populated directory on retry.

## SR-B03 · Preserve title selection and final verification

The [current CI](https://github.com/IzuLoom/Korda/blob/4f124b9ea4c0015abdfe4a4ec412b696699fccd1/.github/workflows/ci.yml)
reads [registered scopes](https://github.com/IzuLoom/Korda/blob/4f124b9ea4c0015abdfe4a4ec412b696699fccd1/.github/ci/scopes.json)
from leading brackets on a PR title. The [selector](https://github.com/IzuLoom/Korda/blob/4f124b9ea4c0015abdfe4a4ec412b696699fccd1/.github/ci/title.mjs)
adds an MXC prefix to its host task arrays. Preserve that code path.

| Future title | Independent flags | Selected verification |
| --- | --- | --- |
| `[signalr]` | srCore | Core tests, ABI and Javadoc |
| `[signalr-spring]` | srCore, srSpring | Same core checks, adapter tests and Javadoc |
| `[signalr-lab]` | srLab | Sealed candidate, seven required reader tasks and final verdict |
| `[signalr-all]` | srCore, srSpring, srLab | Union, exactly once each. Use for every behavior or contract change once assembled. |
| `[ci][build][signalr-all]` | existing ci, build plus the union | Required for the completed build or workflow change. Extend `all` without losing existing members. |

These flags are future additions. Bootstrap the branch with the already
registered `[ci][build]` for build wiring. Do not submit an unknown title
before the selector exists. The PR which introduces a scope MUST exercise
it in the proposed merge tree. Introduce a runnable scope and its producer
together. Keep incomplete feature work on task branches until its selected
checks can pass without empty tests or fake services.

1. Combine independent flags by boolean OR. Extend the existing task-list
   verifier to check project-qualified names against separate module reports.
   Keep existing security checks and add all three flags to analysis. Keep
   existing performance, release and unrelated documentation behavior.
2. Add a single reusable SignalR workflow called from the existing title
   entry. Keep the pinned checkout and the retries in the existing
   [JDK setup action](https://github.com/IzuLoom/Korda/blob/4f124b9ea4c0015abdfe4a4ec412b696699fccd1/.github/actions/setup-jdk/action.yml).
   Give the action an opt-in `signalr` input defaulting to `false`. When
   true, read the catalog's `signalrJava` key into the existing `java`
   output for every Temurin attempt. Reject simultaneous `native-image`
   selection. Leave other callers unchanged. Use this input for SignalR
   task discovery and execution, including mixed titles. Keep MXC task
   discovery separate. Resolve the checked revision like adjacent jobs.
   Run Linux JVM lanes in
   parallel with each other and unrelated jobs. Set the lab job timeout to 240 minutes to allow both 65-minute sustained trials even on a serial host, cold builds and cleanup. The lab runs one producer
   inside one runner and uses local immutable outputs for all readers.
   Use the existing Gradle launcher for the SR-G02 warmup and its Maven Central then Google mirror
   fallback. Never downgrade TLS, add credentials or change MXC runner policy.
3. Extend the unconditional final job's needs and expected-result predicate.
   Require actual success on a selected lane and skipped only on an
   unselected lane. A selected failure, timeout, cancellation, empty suite or
   absent evidence fails verification. The security result stays mandatory.
   An optional native experiment outside the required path may report its
   own failure. No implicit permission to publish or upload run trees.
4. Regression tests run `node --test .github/ci/*.test.mjs`, existing pinned
   actionlint 1.7.12, the task-name check and representative title events.
   Assert exact flags on each table row, duplicates, reversed order, mixed
   MXC scope, `all`, existing non-SignalR titles and invalid names. Verify
   the selected JDK key on every attempt, missing or malformed values,
   conflicting inputs and isolation of existing job defaults. Exercise
   PR open, synchronize, base edit, title edit, description-only reuse with
   same verified revision, close unmerged, merge group and closed merged.
   Invalidate prior verification on a different tested SHA or selection.
   Check real merge-commit reruns after an authorized merge. Never confuse
   a push or a description-only reuse with a new execution.

The two documentation repositories use path-based classification. Their CI
is independent of these proposed product title scopes.
