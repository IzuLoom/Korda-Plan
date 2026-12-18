# Qualification of one candidate

## SR-G01 · Package, resolve and run the same bytes

Use the two sealed Gradle publications from SR-B02. The independent consumers
live under `tests/signalr/consumers/`. Each has its own settings, source set
and lock or verification inputs. Exclude them from the normal Gradle project
tree. Root settings, buildSrc, composite builds, flat file dependencies,
local substitution, `mavenLocal()`, system CLASSPATH and IDE outputs must be
absent from the reader. Resolve the Korda group exclusively from the sealed
file repository. External dependencies use the approved Central configuration.
A missing Korda artifact must fail even if the same coordinate exists elsewhere.

| Consumer | Inputs and assertions |
| --- | --- |
| `core-maven/` | Maven 3.10.2 with a private settings file, empty local repository and only core declared. Read the POM, compile the SR-API Java examples and execute against the runtime dependencies without Spring present. |
| `adapter-maven/` | Declare only the adapter from Korda plus host APIs. Run a real ordinary MVC echo and check the exact core GAV through the effective POM and class origin. |
| `core-gradle/` | Gradle 9.8.1 via the checked-in wrapper with an independent settings root. Select Gradle module metadata alone for the Korda group. Compile and execute the same API, negative, cancellation and close probes. |
| `adapter-gradle/` | Consume only the adapter from Korda and the Boot starter. Activate exactly one mapping, echo both encodings, test denial and close the context. Verify no separate direct core dependency. |
| `kotlin/` | Kotlin compiler 2.5.0 as an external caller with `-jvm-target 27`. Compile and run the SR-API Kotlin example and a SAM call against the sealed core. No Kotlin plugin or Kotlin runtime in either library. |

1. Verify Maven's distribution checksum against the [pinned catalog](https://github.com/IzuLoom/Korda/blob/4f124b9ea4c0015abdfe4a4ec412b696699fccd1/gradle/libs.versions.toml).
   Pin maven-compiler-plugin 3.16.0, maven-surefire-plugin 3.7.0,
   maven-dependency-plugin 3.11.0, `maven.compiler.release=27` and JUnit 6.1.3. Pin Gradle
   dependencies with locks and the wrapper with its recorded checksum. Generate a settings file with a run-private repository,
   no snapshots and release checksum policy fail. Route external Maven
   repositories through a run-private loopback mirror with an allowlisted
   Central upstream. Exclude the sealed file repository ID from that mirror.
   Deny the normalized prefix `/io/github/izuloom/korda/` before forwarding
   a request. Reject path escapes and redirects. Use Gradle exclusiveContent
   for the same group. Remove a Korda JAR in a disposable run and require
   resolution failure with zero Korda requests reaching any external server.
   Recheck the resolver's origin and all bytes independently.
2. Use the producer's JDK 27 for every consumer. Check `mvn -v`, Gradle
   launcher and daemon versions, and each application's reported runtime. Run
   `mvn -B -s <settings> -Dmaven.repo.local=<empty> -f <pom> verify` or
   `./gradlew --no-daemon --no-build-cache --rerun-tasks -g <empty> -p <copy> check`.
   Bind the sealed GAV and read-only URL from SR-LAB, compare cold resolution
   with a subsequent offline execution and record Java class origins.
3. Require both main JARs, POMs, Gradle metadata, source and Javadoc classifiers.
   Check ZIP paths, duplicate entries, 71.0 bytecode and JVM 27 metadata
   as specified in SR-B01, public generic ABI,
   generated documentation, imports resource, dependency scopes and hashes.
   Reject credentials, repository paths, bundled hosts, test classes, metadata
   pointing at a snapshot or machine-specific native assets.
4. Copy the repository privately and break one input at a time. Exercise
   checksum rejection first. In a separate negative run recalculate only the
   synthetic copy's checksums after deleting the transitive core dependency
   from each descriptor format. Require the correct reader to fail. Never
   allow the synthetic copy as a real acceptance input.

## SR-G02 · Reproduction and parallel work

Start with the clean, authorized Korda checkout, the JDK 27 selected in SR-B01,
tool versions in SR-LAB, checked input hashes and a new run directory. For a
local run use the following sequence from the Korda root. In CI substitute
the runner's private temp root for the local scratch directory. These are
future selectors to implement, not commands expected on today's MXC baseline.

```sh
set -eu
export PATH="${JAVA_HOME:?Set JAVA_HOME to the JDK 27 installation}/bin:$PATH"
java -version
javac -version
./gradlew --version
mkdir -p "$HOME/tmp"
ROOT=$(mktemp -d "$HOME/tmp/signalr.XXXXXXXX")
export UPSTREAM="$ROOT/aspnetcore"
export RUN="$ROOT/candidate/run.json"
git clone --depth 1 --branch v11.0.1 --filter=blob:none --sparse https://github.com/dotnet/aspnetcore.git "$UPSTREAM"
git -C "$UPSTREAM" sparse-checkout set src/SignalR
test "$(git -C "$UPSTREAM" rev-parse HEAD)" = eaa350d1b3433cb72cdc1c80529274914e73374e
test -z "$(git status --porcelain)"
./gradlew --parallel --continue --no-build-cache --rerun-tasks :signalr:test :signalr-spring:test :signalr:javadoc :signalr-spring:javadoc
./gradlew :signalr-lab:warmInputs
./gradlew --offline :signalr-lab:prepareRun "-PsrRun=$RUN" --no-build-cache --rerun-tasks
./gradlew :signalr-lab:checkAll "-PsrRun=$RUN" --parallel --continue --no-build-cache --rerun-tasks
```

On CI use `node .github/ci/gradle.mjs :signalr-lab:warmInputs` for the
retryable download step and the launcher for ordinary module checks. Resolve
producer plugins, artifacts, Javadoc inputs and tools before any candidate
path exists. Preserve the official Central and Google fallback logic.
Use the wrapper directly exactly once for the offline producer and each
qualification invocation. A retry of either creates a fresh run and records
the failed attempt. The launcher detects publish-prefixed tasks, so a nested
publication behind prepareRun must never be transparently retried. Consumer
caches are independent and deliberately cold. Do not invoke a nested
build against a shared writable project. Keep a separate scheduler task for
the lab inside a single project. Gradle's project-level parallelism alone
does not establish concurrent execution of same-project tasks. Use its
Worker API with isolated work parameters and child processes. Declare
private output folders by selector, client, peer and attempt. Hold one
shared read-only manifest. Parallel readers must never depend on a
publication task. Provision the private test CA per attempt.

| Ready inputs | Work released immediately |
| --- | --- |
| Clean source and locks | Build and unit-test each module, review the upstream roster, build the independent reference and clients, check CI and run negative fixtures. |
| Both publication components built | One prepareRun stages both and seals their identities. A failed module still blocks the overall verdict. |
| Sealed repository | packageTest, hostTest and verifyVectors. Reference sessions can run while the Java hosts prepare. |
| Verified vector roster | protocolTest. Each raw case obtains its own ready fixture when required. |
| Sealed repository, matching reference and ready profile | Start each .NET and TS cell independently as its own dependencies finish. Use separate fresh peers for stressTest. No Java comparison until that cell's reference is valid. |
| All mandatory rows and completed teardown | verifyRun reduces identities, completeness, observations, mutations and resource deltas. Optional nativeTest consumes the same bytes independently. |

Use a bounded shared BuildService for CPU and memory budgeting. Reserve at
least one processor when more than one is available and keep 25% host memory
free. Count the daemon, test workers and server/client processes together.
Start at most one worker per available CPU and at most one live host pair per
2 GiB free after the reserve, taking the lower bound. Reduce active work on
memory pressure. A missing prerequisite is a recorded block, never permission
to drop a cell. Use bounded deadlines and report all independent failures.

## SR-G03 · Acceptance decision and recovery

1. From the graph collect all validation IDs except SR-S03 into one required
   set. Expand each ID into the applicable scenarios, roles, protocols,
   transports, case variants, host profiles, deliberate errors and teardown
   observations before the run. Require every SR-API, SR-WIRE, SR-HTTP,
   SR-RUN, SR-ACK and mandatory SR-SPRING gate to have an owner and a test.
   Bind a single fixture and lock digest. Compare scheduled, discovered and
   finished identities by set equality and uniqueness, not aggregate counts.
2. SR-B01–B03 and component unit tests have their own receipts from the
   same Git revision. verifyRun checks the seven lab reader receipts and
   reports its own pass or failure. The outer acceptance decision joins that
   result with component tests, documentation, build, CI and reviewer records.
   Never make the verifier require its own output as an input.
3. The required verdict fails on any hidden retry, filter, empty workload,
   ignored assertion, unclassified upstream difference, missing denial,
   stale candidate, resource leak or unknown delivery. A missing host or
   tooling is blocked. A failure is failed. Both keep acceptance open.
   Preserve each attempt. A retry cannot overwrite a failure. Require a
   diagnosis, a targeted regression and a fresh clean run after a fix.
4. Record a concise handoff for each completed unit with owner, branch,
   tested SHA, command, blockers, client and reference identities, totals
   by matrix cell, both artifact hashes, first divergence and next runnable
   task. Keep raw outputs out of Git and Actions artifacts. Push completed
   work to task branches. Before opening an implementation PR, review the
   complete diff, rerun relevant local tests, then use an English title and
   body targeting `SignalR`. Update the handoff through a Plan PR.
5. Check the latest PR revision's actual checks including `CI / Verification`.
   Diagnose and fix failures. Confirm no unresolved execution finding before
   integration. Following an authorized merge, verify the actual merged SHA
   and repeat the same tests if its bytes changed. Fix a regression with a
   new reviewed PR. No package upload, tag, deployment or production key is
   needed to make this decision.

The long load test belongs to full candidate qualification. A targeted local
rerun can shorten it for diagnosis, with its result explicitly marked partial.
The required lab lane must allow the full duration. Record peak load, latency
percentiles and resources without extrapolating an SLA from one machine.
