# Build and qualify the job executor and GitLab driver

[Design input ab22f5b1561eff6258f1a837853404c411f12eb9](https://github.com/IzuLoom/Korda-Design/blob/ab22f5b1561eff6258f1a837853404c411f12eb9/docs/libraries/ci.md) · H1 candidate · No implementation or publication.

API input · [ci-executor declarations](https://github.com/IzuLoom/Korda-Design/blob/ab22f5b1561eff6258f1a837853404c411f12eb9/docs/api/ci-executor.md) · [ci-gitlab declarations](https://github.com/IzuLoom/Korda-Design/blob/ab22f5b1561eff6258f1a837853404c411f12eb9/docs/api/ci-gitlab.md)

**Packet CI-1 · candidate.** Use the pinned Design input, CI-1 sections and shared engineering contract. All paths and commands below refer to future product work. Qualification concerns the new layers over the existing three-platform MXC release. Keep the actual production Runner, credentials, signing infrastructure and public publication endpoints out of test scope.

## ci-executor

**Inputs and start.** Prepare literal job, policy, script, ledger and crash vectors in parallel with upstream work. Compile only after the four direct Korda GAVs in CI-1.1 are available from Maven Central, locked and independently resolved. Use public sandbox-mxc only in the external acceptance host. A missing prerequisite leaves that lane BLOCKED_PUBLIC. No source substitution, helper JAR copied from another module or unpublished test fixture. Keep this product independent of the GitLab driver.

**Ownership.** Work exclusively under `modules/ci-executor/`. The shared build owner registers the scope. One surface owner implements the exact public records, SPI, factory and exceptions in `src/main/java/io/github/izuloom/korda/ci/`, documents every method, defines the numeric caps and commits compile-only consumer tests before internals start. All internal files below are under its `internal/` directory. Mirror each path under `src/test/java/`. These branches can proceed together after the declarations are fixed.

| Work | Files and ordered actions | Exit tests |
| --- | --- | --- |
| CJ-A | `policy/Admission.java`, `ToolLock.java`, `CacheKey.java`. Recompute the environment and target fingerprint, validate all mandatory terms, then acquire a private root. | C01–C03 |
| CJ-B | `state/Journal.java`, `Digests.java`, `Recovery.java`. Validate JobHost transaction results, serialize stable tuples, fence by generation and revision, reconcile unfinished intents and replay only outbox messages. Implement an actual durable test host under `consumers/host/`. | C04–C06 |
| CJ-C | `stage/Dispatcher.java`, `ReceiptMapper.java`, `Cancellation.java`. Check order, bind scripted launch, persist intent, plan, approve, submit, observe final receipt, classify signal/error and cleanup. | C07–C09 |
| CJ-D | `finish/Collector.java`, `Reaper.java`, `Terminal.java`. Quiesce writers, seal allowlisted output, revoke, confirm descendants, discard only the generation held, persist signed terminal facts. | C10–C12 |

The surface owner joins the branches, constructs the execution runtime, registers cleanup on close and proves API-only consumers can run without GitLab. Test invocation order and all control-store mutations, including failure paths. Use an external fault recorder, synthetic secret references and controlled process groups. The test driver must fail if mandatory fixtures do not execute.

### Base fixture and acceptance

Use project scope `p17`, job `j101`, attempt 1, generation 31, target `host1/ci/node1`, a fixture Git commit recorded in full, PROTECTED trust and tool lock extracted from read-only binaries. Give the job 10 min, a 60 s cleanup reserve, mandatory isolation and an initially denied network. The permitted sequence is environment → build → collect → cleanup. The build writes bytes `abc` without a newline to ARTIFACTS/result.bin. Retain only that file. Compare digest `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`, size 3 and a fresh verified CLEAN receipt. Count host process starts through the trusted observer, independently of script logs.

| Case | Injection | Required observation |
| --- | --- | --- |
| C01 | Start valid fixture, then run two independent jobs with disjoint roots. | Baseline successful. Each step uses a separate sandbox, later steps see intended shared files only. Distinct jobs overlap and have distinct HOME, TEMP, caches and roots. |
| C02 | Switch one enforced proof to UNKNOWN, OBSERVE_ONLY or expired, alter executable digest or source revision. | Refused before any child launch. Explicit gap or mismatch. No plain-process fallback. |
| C03 | Vary trust class, project, OS, architecture, JDK, wrapper, dependency lock, tools and policy one at a time. | Every cache key changes. A corrupt cache entry is never mounted. No shared write or release credential. |
| C04 | Submit identical prepares concurrently, repeat with different exports, then invoke stale generation 30. | One reservation, one acquisition and stable handle. Changed request conflicts, stale lease denied. |
| C05 | Crash after RESERVED, after workspace acquisition, after durable stage intent, during spawn and after terminal commit before acknowledgement. | Reopen store at every point. At most one launch per tuple. Unknown external effect stays fenced. Terminal outbox replays identical signed bytes. |
| C06 | Corrupt the last journal frame, fail fsync, skip a revision and inject a stale owner CAS. | No new work on a suspect slot. Unverified state quarantined. No deletion by PID or path alone. |
| C07 | Execute identical sequence twice, change one script byte under the original ID, skip a sequence, then start two different concurrent steps on one job. | Same receipt, no duplicate child, conflict on changed input, STAGE_ORDER or BUSY for invalid sequencing. |
| C08 | Exit 23 and separately terminate by signal. Execute terminal diagnostics successfully. | First receipt retains exit 23. Signal has no invented normal exit. Neither diagnostic success nor collection overwrites the failure. |
| C09 | Cancel at queue, active, natural completion and after receipt. Delay termination past grace and lose the driver. | No queued launch, verified group cleanup or PENDING on timeout, completed outcome preserved, bounded cancellation and reaper progress. |
| C10 | Replace output by a link or alias, exceed byte cap by one and mutate an exported file after snapshot. | Reject invalid exports and changed hashes. No unauthorized read, no candidate promotion. |
| C11 | Leave an owned descendant, lock a file or lose revocation proof after exit 0. Release the lock and run recovery twice. | Preserve independent success and cleanup status. No reuse while pending. One monotonic terminal update only on verified clearance. |
| C12 | Advance clock beyond lease expiry with service stopped. Restart with a missing receipt acknowledgement and an unrelated sibling directory. | Expired work reconciled before admission. Sibling unchanged. One unique sink record per revision, no credential leak. |

Execute `./gradlew :ci-executor:check`, `./gradlew :ci-executor:jobAcceptance` and `./gradlew :ci-executor:nativeTest` in isolated lanes. Define jobAcceptance as the external JVM host running the positive and negative vectors over the staged artifact. nativeTest repeats with a compiled consumer and the same public provider. Run all three host families independently. Store source and candidate hashes, JVM and native process identity, actual enforcement proofs, observed sequence, exits, revisions, cleanup results and normalized digest comparison. Missing controls fail the requested profile. Never silently skip a required positive run.

## ci-gitlab

**Start.** Capture the exact Custom driver fixture contract and expected invocation order while CJ branches run. Compile against the published ci-executor and other Central dependencies of CI-1.3 only. Use Runner v19.7.0 commit `9436a8e29771a01adc66d3c73ce1d4781aa3e036` for manager and helper. Record signed distribution verification, SHA-256, platform, exact chosen interpreter, tool paths, Git, Git LFS, JDK, Wrapper checksum, GitLab server version and flag set before any enabled test. Unknown version or unsupported feature is a failed prerequisite.

**Ownership.** Use `modules/ci-gitlab/src/main/java/io/github/izuloom/korda/ci/gitlab/`. One owner fixes GitLabDriver, GitLabSupervisor, DriverHost and Assignment. Split work on internal packages and mirrored tests in parallel once callback types are fixed.

1. **GL-A** implements `input/ConfigReader.java`, `ResponseReader.java`, `ScriptSource.java`, `ExitWriter.java`. Parse strict bounded input, protect temp-root identity, isolate script bytes, reject unapproved features, write exact stdout or exit file. Own G01–G03.
2. **GL-B** implements `control/Frames.java`, `LocalChannel.java`, `SessionIndex.java`, `Outbox.java`. Bind loopback mutual TLS, replay-protected frames, durable session/invocation keys, disconnect expiry and terminal acknowledgements. Own G04–G06.
3. **GL-C** implements `stages/Mapping.java`, `Lifecycle.java`, `RunnerReceipts.java`. Translate observed phases under policy, separate script and infrastructure outcomes, track known retries and seal exports before upload. Own G07–G10.
4. **GL-D** owns `consumers/runner/`, including trusted composition, standalone launcher, isolated synthetic project, supervisor and process observer. Construct the public Workspace service, MxcSandboxes with matching HostControls, SandboxBindings, Execution host services and CiExecutors. Verify all code loads from the staged driver and public Maven graph. Own G11–G14 and independent verification of GL-A/B/C.

### Reproduction procedure

Use a dedicated disposable self-managed integration project and project-restricted test Runner. An operator provisions its scoped test credential outside the build. Never register or modify live infrastructure as part of document CI. Prepare a test project with one source commit and a pinned dependency lock. The Java fixture compiles one class, runs a real passing assertion and a deliberate failing variant, generates JUnit XML, a JAR and the `abc` output. Use a second pipeline job to download the first job's accepted artifact. Test cache restore with a second clean assignment. No Docker API or socket is available. Pre-provision a verified offline dependency cache or explicitly require the approved repository network profile. Missing enforcement blocks the run.

Configure `executor = "custom"`, explicit builds_dir, cache_dir and approved shell. Under runners.custom set all four `*_exec` fields to the same absolute driver executable. Set each matching `*_args` to the three ordered tokens `--config`, protected config path and verb. The manager appends the script path and stage for run. Use config and prepare timeouts 120 s, cleanup 90 s, graceful kill 10 s and forced kill 10 s. Give the job at least the cleanup reserve, monitor actual timeout behavior and record install identity without secrets. Run the private host supervisor independently before starting the manager. For JVM mode use a fixed administrative launcher that forwards arguments without reinterpretation. Repeat with the compiled native binary and native supervisor composition, no ambient JDK for the driver. The workload's own JDK remains an explicitly permitted tool.

| Case | Inject or observe | Required result |
| --- | --- | --- |
| G01 | Invoke config in a fresh process. Then invoke prepare from another process. | One valid JSON document, no diagnostics on stdout, one durable reservation, same session and six-area mapping. |
| G02 | Mismatch job ID and untrusted variable, substitute a response file, submit a symlink script or oversize input. | Identity comes from trusted policy and manager response. Conflicting claims or unsafe files fail closed before launch. No secret echoed. |
| G03 | Fixture script exits 23 with build code variable 7 and system code variable 9, then simulate store failure. | Build path writes exactly decimal 23 and exits 7. System path exits 9 without a spurious build code. Real Runner test uses actual manager values. |
| G04 | Wrong client certificate, stale request, repeated ID with modified bytes, partial frame and oversized frame. | No admission, no partial transfer, bounded allocation and no sensitive data in errors. |
| G05 | Kill client just after launch and reconnect to same invocation. Then restart supervisor with ambiguous process ownership. | At most one launch. Recover receipt or report UNKNOWN, deny reuse and await cleanup. |
| G06 | Drop receipt ACK and restart. Present a prior attempt's valid signed cleanup record. | Same outbox item retried and deduplicated. Old record rejected. No promotion on mismatch. |
| G07 | Verify full ordinary lifecycle, optional omissions, actual build_script translation and forbidden unknown stage. | All actual scripts run under the declared interpreter inside the sandbox. Unknown stages refuse execution and suspend that profile. |
| G08 | Controlled fetch failure followed by clear_worktree and fresh get_sources. Repeat after a lost result. | Clear touches managed copy only. Known retry advances sequence and try. Unknown prior effect cannot trigger a new launch. |
| G09 | Script fails, after_script succeeds, cache and artifact failure stages execute. Reverse by failing after_script only. | First failure retained. Required after-script failure blocks local approval even if Runner ignores it. |
| G10 | Cleanup fails after successful build. Disable protected receipt delivery in another run. | Runner success may persist. External verifier blocks both jobs. No attempt to add artifacts to an ended job. |
| G11 | Dedicated Linux x64, macOS arm64 and Windows x64 paired jobs with no Docker. Test actual Git/LFS, dependency restore, Java compilation, test, package, transfer and cleanup. | Each host has verified backend, immutable helpers, identical expected output, clean process survey and complete authenticated facts. |
| G12 | Use synthetic manager-only canary, unrelated project, forbidden network fixture, author-supplied variable and undisclosed helper. | Control data and other roots inaccessible. No network outside the approved profile. An unenforceable hard rule denies admission. No canary in reports. |
| G13 | Terminate manager during script, exceed stage time, reboot a disposable worker with a pending lease and lock Windows output. | Supervisor enforces deadlines independently. Recover before new work. No false CLEAN, no unrelated deletion, no reused slot until proof. |
| G14 | Repeat with native driver and supervisor, then exchange certificates and policy after image creation. | Real native invocations for all four verbs. Equivalent observed transitions, receipts and blocked cases. Changed runtime identities honored. No build-time credential in image. |

Run `./gradlew :ci-gitlab:check` for deterministic contract and process fixtures. Define `./gradlew :ci-gitlab:runnerAcceptance` for real JVM Runner integration and `./gradlew :ci-gitlab:nativeTest` for its real compiled counterpart. Each matching host runs independently with its own assignment IDs and private working directory. Retain only approved, redacted facts. Reconcile actual stage list against the pinned source map, helper identities, job ID, attempts, script digests, signed receipt revisions, artifact hashes and cleanup. If any mandatory phase is absent, identify the exact missing prerequisite, disable only that affected target and preserve unrelated results. A source audit, CLI mock or successful script alone cannot establish integration acceptance.
