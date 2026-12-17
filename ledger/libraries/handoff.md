# H1 continuation

[Design PR 16](https://github.com/IzuLoom/Korda-Design/pull/16) · [Plan PR 36](https://github.com/IzuLoom/Korda-Plan/pull/36) · both target `next`. Scope is documentation and its verification only. No product implementation, merge or publication is authorized. Read the current snapshot first. The checkpoint links below preserve how work arrived, not the inputs for a new assignment.

## Revision and recovery

Design snapshot `9d2a1b92b415cd1d33a79e8ff5425f1958321374`. API inventory `91feaec65ce4d1b7f1deda24de252742565cfbecaa3d4b56782509bd1d8c6061`.

[Behavior index](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/libraries/README.md) · [Java surface](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/api/README.md) · [Implementation packets](../../docs/libraries/README.md) · [Execution graph](../../docs/libraries/graph.json)

**Delivered** · 17 packet pairs, 35 planned artifacts including 9 conditional, 34 Java catalogs with 597 public top-level types. The BOM has no Java API. The existing MXC 0.2.0 is solely a public input, with all three platforms previously tested by the maintainer. The API review added typed preparation, immutable dispatch bindings and recovery of the same sandbox operation after loss of an approval response. ADK owns the agent loop. No model or release credential was used.

**Verified scope** · Linux x64, OpenJDK 27.0.1.1, per-artifact target 17/21/25, 34 independent declaration compilations, 635 class files including nested types, 4,395 descriptors verified with javap. Compiler inputs and reproduction appear in the API index. These are documentation checks. No product JAR, runtime scenario, cloud call, Native Image, marketplace upload or OS qualification was performed for the new modules. See each PR's latest CI / Verification for the current Actions result.

**Implementation rehearsal** · 17/17 paired addenda on this snapshot. Reviewed packets include engineering, workspace, release, sandbox, execution, ci, device, execution-device, mcp, mcp-bridges, harness, usage, adk, harness-tools, documents, search, qualification. Reproduce the simulated work orders and negative controls below. All product gates remain pending.

**Next action** · Review the immutable design and graph together. In Plan run `python3 eng/ci/libraries.py --design ../Korda-Design`. Before an authorized implementation fetch the integrated Design history and add `--integrated`. A nonzero result while Design is pending is expected. If the merged SHA differs, compare trees and rebind the snapshot, manifest, all packet links and graph before dispatch. No mutable branch or superseded checkpoint can substitute.

After approval E1 and E2 can run concurrently with E3 vectors. The independent initial set is workspace, device-contracts, mcp-core, skills, harness-api and release-verification. Add documents-api only under its activation rule. Run `python3 eng/ci/libraries.py --task workspace --public mxc` to retrieve the exact assignment. Read back each authorized Central publication before unlocking its own consumers. The real target-host, provider and credential gates stay pending until their own implementations exist.

Fetch both PR heads, inspect their base and head with gh, and compare the Design input to the recorded commit. Check out clean worktrees, run Python 3 with eng/ci/requirements.txt and run **python3 eng/ci/run.py --all** in each. Check the latest PR-specific CI / Verification separately. Do not trust the branch push check as a substitute. Read the last completed row before assigning unfinished work. Reconcile Design-only checkpoints by reviewing the new immutable input and attaching its Plan packet. Never force-push.

On 2026-12-16 the effective rules for next returned no required checks. Rulesets 28739749 (Design) and 28739755 (Plan) target main and mxc only. The workflow runs on PRs to next. Passing CI and remote enforcement are distinct. No rule settings were changed.

## Reproduce the implementation rehearsal

1. Run both full checks as above. In Plan run `python3 eng/ci/libraries.py --design ../Korda-Design --rehearse` and again with `--optional`. For the full compiled replay add `--members ../fresh-abi` to the expanded command after generating the immutable listings. Check 34 member rosters, 4,395 members and 11,132 member-to-scenario links. For an assigned artifact follow [the member extraction instructions](../../docs/libraries/README.md#resolve-every-member) and [the phase-specific suite](../../docs/libraries/qualification.md#rehearsal-cases). Start with the task sheet and source lines from the pinned revision. Never select just the type rows.
2. The standard run covers 26 artifacts and 447 distinct artifact and candidate scenario pairs. The expanded run covers all 35 and 593 such pairs, including platform alignment, plus eight downstream consumer sets. Both require six rounds. Check 62/74 omitted-coordinate controls and 396/516 synthetic evidence controls respectively. A second identical result cannot replace a missing key. Neither fake publication nor a passing plan validator is a release decision.
3. Regression witnesses include the S-A3 batch digest, hidden HTML roots, stale gateway epochs, duplicate terminal deliveries, ADK confirmation versus approval identity, public-only peer gates and pre-stage TestKit versus sealed plugin acceptance. Recheck the INT-01 reverse-arrival byte trace and the uncertain-launch model before trusting the consumer reports. Use isolated hosts for all real claims. Do not infer product readiness, provider authority, mobile compatibility or Native Image support from this rehearsal.

## Detailed review record

The seven acceptance layers are in [IQ-01 through IQ-11](../../docs/libraries/qualification.md#execution-and-verification). The current binding has 267 case rows and 426 distinct artifact and scenario pairs. A scenario can exercise multiple types. These numbers count planned obligations, not test passes. Follow the [member extraction steps](../../docs/libraries/README.md#resolve-every-member) for exact JVM descriptors and line references. No generated listings belong in Git.

| Review area | Decisions now bound | Recovery check |
| --- | --- | --- |
| Workspaces and execution | Leases, durable reservation, transfer and output watermarks, recovery pagination, explicit writer loss | Interrupt before/after launch, block the oldest delivery, reverse cursor ordering and reopen twice |
| Device and tools | Authenticated relay, attenuated grants, typed progress/cancel, protocol and intent correlation | Lose route ownership, deliver obsolete progress or ACK, never send a second effect |
| Sessions and usage | Encrypted slots, append with writer lease, original state per event, confirmed projection, key rotation, ancestor-aware usage | Reopen after lost ACK, deny scope drift, replay a partial provider stream and correct the same fact |
| Documents and indexes | Byte and scalar positions, deterministic Unicode inputs, isolation, per-backend ranking and migration | Change version during citation, revoke grant before return and interrupt index swap |
| Delivery | Resolver parity, candidate identity, Runner status independent of cleanup, complete matrix and mutation controls | Withhold a mandatory case, mutate evidence, restart verification and refuse an unconfirmed release |

Mechanism probes use controlled fixtures. They do not establish product behavior. Recheck the 54-state one-effect abstraction in Design and its negative self-tests. Then run the full documentation suites in both checkouts and the immutable cross-repository check. For each work order use the same listing fingerprint and bind every member to actual tests before considering runtime evidence. Retain independent host blockers for PostgreSQL, physical OS families, trusted external services, real provider and native consumers. An incomplete or unavailable host is never a passing result.

## Previous PR checkpoints

| Checkpoint | Design input | Result | Next work |
| --- | --- | --- | --- |
| Architecture | [754c56f69f59fd096ea16ad07100af2ede2f4a6e](https://github.com/IzuLoom/Korda-Design/blob/754c56f69f59fd096ea16ad07100af2ede2f4a6e/docs/libraries/README.md) | Candidate scope and [dispatch order](../../docs/libraries/README.md) | Superseded by the active snapshot |
| [workspace](../../docs/libraries/workspace.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/workspace.md) | Reviewed packet | Use current snapshot above |
| [harness](../../docs/libraries/harness.md) | [a565c15d2c55](https://github.com/IzuLoom/Korda-Design/blob/a565c15d2c55a95d65d5f26aa21a5c415496eede/docs/libraries/harness.md) | Candidate packet pushed | Use current snapshot above |
| [release](../../docs/libraries/release.md) | [18637eb4c20b](https://github.com/IzuLoom/Korda-Design/blob/18637eb4c20b6e90c7b3eb3886f233025ae99199/docs/libraries/release.md) | Candidate packet pushed | Use current snapshot above |
| [documents](../../docs/libraries/documents.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/documents.md) | Reviewed packet | Use current snapshot above |
| [sandbox](../../docs/libraries/sandbox.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/sandbox.md) | Reviewed packet | Use current snapshot above |
| [engineering](../../docs/libraries/engineering.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/engineering.md) | Reviewed packet | Use current snapshot above |
| [usage](../../docs/libraries/usage.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/usage.md) | Reviewed packet | Use current snapshot above |
| [mcp](../../docs/libraries/mcp.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/mcp.md) | Reviewed packet | Use current snapshot above |
| [adk](../../docs/libraries/adk.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/adk.md) | Reviewed packet | Use current snapshot above |
| [search](../../docs/libraries/search.md) | [6a97c9289a32](https://github.com/IzuLoom/Korda-Design/blob/6a97c9289a326db2edd87b15c5d76604336d81b8/docs/libraries/search.md) | Candidate packet pushed | Use current snapshot above |
| [execution](../../docs/libraries/execution.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/execution.md) | Reviewed packet | Use current snapshot above |
| [ci](../../docs/libraries/ci.md) | [d33425e35753](https://github.com/IzuLoom/Korda-Design/blob/d33425e3575348e140b8f14b40fefaaef0d07c73/docs/libraries/ci.md) | Candidate packet pushed | Use current snapshot above |
| [mcp-bridges](../../docs/libraries/mcp-bridges.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/mcp-bridges.md) | Reviewed packet | Use current snapshot above |
| [device](../../docs/libraries/device.md) | [64f89cb96b5f](https://github.com/IzuLoom/Korda-Design/blob/64f89cb96b5f6692daeb541738bf0241fa0aa21a/docs/libraries/device.md) | Candidate packet pushed | Use current snapshot above |
| [execution-device](../../docs/libraries/execution-device.md) | [caa669f0c14d](https://github.com/IzuLoom/Korda-Design/blob/caa669f0c14d2bb4fae0558e332471e62dabc9cd/docs/libraries/execution-device.md) | Candidate packet pushed | Use current snapshot above |
| [harness-tools](../../docs/libraries/harness-tools.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/harness-tools.md) | Reviewed packet | Use current snapshot above |
| [qualification](../../docs/libraries/qualification.md) | [49d6720f878e](https://github.com/IzuLoom/Korda-Design/blob/49d6720f878e7b7af14d032be8dd4d138b51521b/docs/libraries/qualification.md) | Candidate packet pushed | Use current snapshot above |

## Task-01 · Shared build, parallel CI and local packaging

- **Tasks completed**: `E1` (shared headless library build conventions and local packaging), `E2` (parallel CI workflows and Kotlin scope/matrix verifiers), `E3` (bootstrap fixture contract vectors), and `E4` (joint verification suite) per [engineering.md](../../docs/libraries/engineering.md).
- **Korda repository & commits**:
  - Task branch: `task/shared-build-ci` (base `next` `4f124b9ea4c0015abdfe4a4ec412b696699fccd1`)
  - Phased commits: `bd06fec` (E1 shared build), `9f701f3` (E2 parallel CI), `89725df` (E3 vectors & E4 joint verification; head `89725df1fbf08c897261e831d1b6cb95cb23d3eb`)
  - Pull request: [Korda PR 50](https://github.com/IzuLoom/Korda/pull/50) (`base: next`, merged `2026-12-16T17:22:15Z`)
  - Merge commit on `IzuLoom/Korda` `next`: `438fd06d21c144bc93bf620cb2aab5983d967a29`
  - PR CI verdict (`CI / Verification` PASS): [Run 49851924143](https://github.com/IzuLoom/Korda/actions/runs/49851924143) (`Read PR scopes` 51s, `Check CI` 2m0s, `Check shared Gradle build logic` 26m33s, `Secret scan` 10s, `Dependency review` 11s, `CodeQL (actions)` 41s, `CodeQL (java-kotlin)` 2m13s, `CI / Verification` 2s)
  - Post-merge CI verdict (`CI / Verification` PASS): [Run 49858215795](https://github.com/IzuLoom/Korda/actions/runs/49858215795) (`Read PR scopes` 1m0s, `Check CI` 2m1s, `Check shared Gradle build logic` 24m34s, `Secret scan` 11s, `Dependency review` 11s, `CodeQL (actions)` 43s, `CodeQL (java-kotlin)` 1m46s, `CI / Verification` 4s)
- **Bootstrap registry state**: `gradle/korda-libraries.json` remains `{"schema": 1, "enabled": []}` at bootstrap with zero placeholder modules under `modules/`; `:mxc` behavior and wrapper files remain unchanged.
- **Tested host & verified toolchains**:
  - Host: `Linux x86_64` (local workstation + GitHub Actions `ubuntu-24.04`)
  - Toolchains: Temurin JDK `27.0.1.1+4`, GraalVM CE `25.6.5.1` (JDK 25 + `native-image`), Temurin JDK `21.0.13.1+2`, Temurin JDK `17.0.21.1+2`, Gradle `9.8.1` (`gradle-wrapper.jar` SHA-256 `dce76f55f8e251a3a1f130eb120f30b3d271de2b76c9b0729d316b5a1b6dc01f`), Maven `3.10.2`, Kotlin `2.5.0`, `actionlint` `1.7.12`, `gitleaks` `8.30.1`.
- **Verified public baseline (`io.github.izuloom.korda:mxc:0.2.0` from Maven Central)**:
  - Recorded in `gradle/korda-public-inventory.json`; JDK 27 `javap` ABI SHA-256 across 86 public classes: `bdc5b270a5c99b39ce6d1f698627fd31b0bc7dcde055558b5a9e549a0271daea`.
  - `mxc-0.2.0.pom` (`1543` bytes): `b756fda38ecba81c429c6818a9489036c684256368b4e6fedfb55afba14dda3e`
  - `mxc-0.2.0.jar` (`7705087` bytes): `f49b639cda41d3bf7cc335a08733bd819bb72e0c8c37274c084b3aec7d34d6e7`
  - `mxc-0.2.0-sources.jar` (`266980` bytes): `c6d63ffce80306a9e9c806d0c6b7c23cef541d8422d3c392362e3fe9c80780b4`
  - `mxc-0.2.0-javadoc.jar` (`4553944` bytes): `2415a702c98d1b7852bf2027cfea88a272e4a512be0bcb4f2dff6969dcd8a3d8`
  - Independently resolved from Maven Central in an isolated external Gradle consumer and executed on JVM 25, JDK 27, and GraalVM 25.6.5.1 Native Image (`Mxc.create()` + `runtimeInfo()` + `ContainerRequest`).
- **Bootstrap fixture packaging, digests & readback verification**:
  - REL-1 canonical manifest test vector digests (`CandidateReadersTest`): 5-payload library digest `3863eda233f4aa6bc8e0619c7b7e53a5d29110369bc365445c908557d423ab5f`; 2-payload BOM digest `12c900694f158e1cc41b66c61c63c9e95f3c8db325fb09b29be3920b56d2a493`.
  - Isolated E4 bootstrap fixtures (`io.github.izuloom.korda:workspace:0.1.0`, `io.github.izuloom.korda:sandbox:0.1.0`, `io.github.izuloom.korda:bom:0.1.0`): staged once outside `build/`, verified by 4 concurrent sealed readers (`checkConsumers`, `checkCompatibility`, `checkExamples`, `integrationTest`) without rebuilding (with EB-10 live Gradle task-graph guard rejecting producer tasks in sealed mode), signed with a disposable `rsa3072` GPG key, verified across `.asc` + `.md5`/`.sha1`/`.sha256`/`.sha512`, unpacked into a clean readback Maven repository, and consumed by fresh cold-cache Maven, Gradle-module, Gradle-POM, and Kotlin 2.5.0 consumers.
  - Transitive local upstream chain (`workspace:0.1.0` -> `sandbox:0.1.0` -> source-free external consumer with producer source trees deleted) verified with resolver parity, fault controls (deleted upstream JAR, 1-byte tampered JAR, wrong cache/inventory digest all failed as required), and clean cold-cache + warm-cache recovery.
  - E9 Native Image verified with spaces/non-ASCII paths, runtime-only config reload after moving the binary without an ambient JDK, and negative stripped-resource failure preserving the original candidate digest.
  - BOM (`io.github.izuloom.korda:bom:0.1.0`) verified to stage only `.pom` and `.module` (2 payloads, zero JARs) and pass sealed `alignmentTest`.
- **Verification commands & results**:
  - `node --test .github/ci/*.test.mjs`: PASS (24/24)
  - `node .github/ci/docs.mjs`: PASS (3 Markdown files, zero new `.md` files in Korda)
  - `actionlint` (1.7.12): PASS (0 errors)
  - `gitleaks git . --redact --no-banner --log-opts="origin/next..HEAD --diff-merges=first-parent"`: PASS (3 commits scanned, 0 leaks)
  - `./gradlew --no-daemon -p .github/ci check`: PASS (4/4 Kotlin CI tests covering E7, EB-04, EB-06, rename/delete/retirement/missing-base)
  - `./gradlew --no-daemon -Dorg.gradle.java.installations.paths=... -p build-logic check --rerun-tasks`: PASS (53 tests: 52 passed, 0 failed, 1 Windows-only `NativeCleanupTest` skipped; covers E5–E10, EB-01–03, EB-07, EB-10, parallel readers, E9 Native Image, GPG readback, transitive fault controls, `mxc:0.2.0` Central integration, and BOM staging)
  - `./gradlew --no-daemon help projects :mxc:tasks --all` + `node .github/ci/title.mjs --check-tasks`: PASS
  - Clean local clone verification with isolated empty Gradle user home: PASS
- **Remaining items for downstream tasks**:
  - Downstream module owners add their real Java implementation under `modules/<id>/`, register `<id>` in `gradle/korda-libraries.json`, and run module qualification with `[lib-<id>]` / `[lib-all]` across all three real OS hosts (`ubuntu-24.04`, `macos-15` arm64, `windows-2025` x64) in `.github/workflows/libraries.yml`.
  - No Maven Central publication, formal tag, or production signing credential was used; official releases and Central readback remain separate.

## Task-01 follow-up · E1–E4 review

The review of [Korda PR 50](https://github.com/IzuLoom/Korda/pull/50) found that the integration task could finish without launching a Java program. A receipt could also use a different module's digest. The fixes on `fix/task-01-verification` target `next` from `438fd06d21c144bc93bf620cb2aab5983d967a29`.

- **E1** · `0e1ba79` binds the requested GAV, profile, commit, descriptor contents and payload roster on each open. It activates strict Gradle locks, requires reviewed third-party pins, checks the runtime closure and both classpath scopes, and authenticates local resolver inputs before execution. Each mandatory Java probe needs an entry point and both required JVMs.
- **E2** · `146b523` partitions the enabled catalog by module, checks both paths of copies and moves, and rejects skipped selectors, stale candidates and cross-module receipts. `96fc010` adds separate checks of the E4 candidate on real runners under `[build]`. `4bb0390` checks the complete set of 15 post-cleanup receipts against the catalog. `7085050` verifies retirement against the base public inventory and the ABI at its source revision. `4713256` runs the Windows-only read-only Git pack cleanup test with the native reader. The activation registry stays empty. This fixture cannot qualify a product.
- **E3 / E4** · `0e1ba79` and `96fc010` keep the build and CI tests in Kotlin and the standalone applications in Java. The fixture checks the API listing, generated Javadoc, changed lock, Kotlin source rejection, failure propagation, binary linkage and behavior changes, and corruption of actual Maven and Gradle caches.

### Evidence corrections

The previous entry confused the Gradle 9.8.1 distribution digest (`dce76f55f8e251a3a1f130eb120f30b3d271de2b76c9b0729d316b5a1b6dc01f`) with the wrapper JAR digest (`3b8a25775a69158b5ad2b1d17a80a88dc7b40a352a73eb27d06c612a7ce68e98`). Both match the publisher's checksums. The two REL-1 golden cases in `CandidateReadersTest` each describe one synthetic entry. Their hashes do not identify a library or BOM. Use the run-specific fixture manifests below.

### Local verification

Linux x86_64, Temurin 27.0.1.1+4, GraalVM CE 25.6.5.1, Gradle 9.8.1 and Maven 3.10.2. The four public MXC 0.2.0 payloads fetched from Maven Central matched every length and SHA-256 in `gradle/korda-public-inventory.json`. Ten test dependencies matched independent Central downloads. Local fixture GAVs were kept out of the public inventory.

- In Design, run `python3 eng/ci/declarations.py --javac "$JAVA_HOME/bin/javac" --jobs 3 --listings ../fresh-abi` with the host paths from the API index. In Plan, run `python3 eng/ci/libraries.py --design ../Korda-Design --integrated --rehearse --optional --members ../fresh-abi`. Verified the Design ancestry, 34 rosters, 4,395 descriptors and 11,132 case links. These are declaration checks.
- Run `python3 eng/ci/run.py --all` in each documentation checkout. Plan passed 5 checks and Design passed 9 checks.
- Run `node --test .github/ci/*.test.mjs`, `node .github/ci/docs.mjs`, `actionlint`, `gitleaks git . --redact --no-banner --log-opts="origin/next..HEAD --diff-merges=first-parent"` and `./gradlew --no-daemon -p .github/ci check writeClasspath`. Passed 24 Node tests, 9 Kotlin CI tests, documentation links, workflow lint and secret scanning. The retirement test used a temporary Git history. It rejected an absent prior inventory, a mismatched ABI and an unknown public version. A real Gradle project passed the task execution gate and failed when its Javadoc selector was disabled.
- A clean checkout with a new Gradle home passed `./gradlew --no-daemon help projects :mxc:tasks --all` and `node .github/ci/title.mjs --check-tasks <report>`.
- In a separate checkout of `4bb0390a3226f4268a22b7ad76142b27e809ae5d`, run `./gradlew --no-daemon -p build-logic check --no-build-cache --continue` with JDK paths configured, an empty Gradle home, private Maven and temporary directories, and `KORDA_BOOTSTRAP_OUT` pointing to a fresh path. Passed in 21m15s with 58 successes and one Windows-only test excluded by its platform assumption. The two following commits changed only CI selection, its tests and the Windows workflow. The build and fixture sources matched the PR head.
- Set `KORDA_BOOTSTRAP_IN` to a separate copy, `KORDA_BOOTSTRAP_DIGEST` to the producer digest and `KORDA_BOOTSTRAP_TASK` to each selector. Run `./gradlew --no-daemon -p build-logic verifyBootstrapHost` for `checkConsumers`, `checkCompatibility`, `checkExamples`, `integrationTest` and `nativeTest`. All five Linux receipts matched the export, including after cleanup. The E4 suite also ran four separate Gradle readers concurrently.
- E9 ran the original and relocated binary with different trust files and rejected the stripped resource. E10 caught independent linkage and behavior mutations in the fixture. The external Java application exercised Central MXC 0.2.0 on JVM 25, JDK 27 and Native Image with runtime ID `linux-x86_64`. The initial JVM run correctly rejected a group-writable cache ancestor. The retest used private ancestors and restored their previous modes afterward.

### Isolated E4 publications

Each row gives the SHA-256 of the complete local candidate manifest at `4bb0390`. The source commit is part of that manifest. Other revisions produce their own digests.

| Fixture GAV | Files | Manifest SHA-256 | Verification |
| --- | ---: | --- | --- |
| `io.github.izuloom.korda:workspace:0.1.0` | 5 | `5af7f55013eb315ed721861246ca114a693719c9d04a264874feabd7dbb918cc` | Verified disposable signatures, checksums and bytes after extraction. Fresh Java consumers used Maven, Gradle metadata and Gradle POM-only resolution. |
| `io.github.izuloom.korda:sandbox:0.1.0` | 5 | `5156dc10506c34f3bd8cb3669c3ea9f876831a285c395a23b6fc850c913728ed` | Resolved the local workspace readback transitively without producer sources. Missing files, modified bytes, wrong inventory and corrupt caches failed. Cold and warm recovery passed. |
| `io.github.izuloom.korda:bom:0.1.0` | 2 | `101c6014da0c1d7ee2cf18917a8555c52561a9a138d53101dcc23c1c46f099a8` | Only the POM and module metadata were staged. The three bare platform imports added no runtime JARs. |

The sandbox and BOM checks cover fixture resolution and alignment. Only the workspace signing rehearsal is claimed here. Product qualification, live removal of a previously published library, E11, production signing and public release remain separate. No formal tag or upload to Maven Central occurred.

### Korda integration

[Korda PR 52](https://github.com/IzuLoom/Korda/pull/52) merged `471325652a7e2fb9b53d57ddf808153a0328f646` into `next` at `2e89870498224bfcc9b0aa9d45ce5b438d636871`. Both parents and tree identity were checked. The [Korda gate](https://github.com/IzuLoom/Korda/rules/28680676) and [Plan gate](https://github.com/IzuLoom/Korda-Plan/rules/28739755) now require a pull request and GitHub Actions `CI / Verification` on `main` and `next`. The `mxc` branch was removed from both inclusion lists. No bypass actors were added.

- [PR CI](https://github.com/IzuLoom/Korda/actions/runs/50009221571) verified the proposed merge `ad643b79244307dbfc77272f75e05180893068b8`. All 15 Linux x64, macOS arm64 and Windows x64 reader receipts matched the same manifest SHA-256 `b1110278699b2e4bcceef58e5485195aae1abea40b63619a5cbf56c2e2fb4eb5`. The Windows cleanup regression, aggregate result, security checks and required verification passed.
- [Merge CI](https://github.com/IzuLoom/Korda/actions/runs/50013850213) verified `2e89870498224bfcc9b0aa9d45ce5b438d636871`. [GitHub could not allocate a macOS runner](https://github.com/IzuLoom/Korda/actions/runs/50013850213/job/154182494303) for the integration test. The missing receipt blocked both the aggregate and final check. [The targeted job](https://github.com/IzuLoom/Korda/actions/runs/50013850213/job/154192222278) ran on macOS arm64 against the original candidate (artifact ID `17099250997`). The other 14 receipts were retained. [The aggregate](https://github.com/IzuLoom/Korda/actions/runs/50013850213/job/154198467259) confirmed all 15 against manifest SHA-256 `dfe99bbd5382ed10417fd60780fb2c5c4829825946cf5822268bf5893c21bcfd`. [CI / Verification](https://github.com/IzuLoom/Korda/actions/runs/50013850213/job/154199110685) passed. Both workflows completed all 24 selected jobs successfully.

## Task-01 follow-up · E2 and E7 hosted runner capacity

[Korda PR 53](https://github.com/IzuLoom/Korda/pull/53) merged `ci/hosted-runner-capacity` at `c107cb85f4209d85fe8b779aaea8f2c0d601fa0f` into `next` as `b7c64e9f197c02d3d78de59da79e43f4bb6c27c0`. Both parents and the merged tree were verified.

For Korda CI, use the required `CI / Verification` result on each revision. The E4 and headless library verifiers can defer an unstarted reader only with an explicit GitHub allocation failure, no assigned runner and no steps. The caller checks the affected workflows independently. No automatic rerun is scheduled. Deferred work earns no platform coverage. MXC, qualification and release checks are unchanged. This CI change introduced no product coordinates, signing or publication.

On Linux x64 with JDK 27 and Gradle 9.8.1, `./gradlew --no-daemon -p .github/ci check writeClasspath` passed 13 tests and `node --test .github/ci/*.test.mjs` passed 24 tests. Workflow lint, documentation links, title selection for both events and secret scanning passed. In Plan and Design, `python3 eng/ci/run.py --all` passed 5 and 9 checks respectively. Plan's integrated rehearsal with `--members` checked 34 rosters, 4,395 members and 11,132 case links.

- Replayed the first [PR 52 merge attempt](https://github.com/IzuLoom/Korda/actions/runs/50013850213/attempts/1) with its original 14 receipts, GitHub job evidence and `LibraryCiKt --verify-bootstrap` using `--readers abandoned`. Only the unassigned macOS integration reader qualified for deferral. The revised verifier rejected [PR 53's mixed failure](https://github.com/IzuLoom/Korda/actions/runs/50026662456). An assigned Linux reader received HTTP 429 from Maven Central on all three Gradle attempts while a macOS reader lacked a runner.
- [PR CI](https://github.com/IzuLoom/Korda/actions/runs/50033901464) checked `af05dc2e0419caaa2ba01978ab80ac123e7c1647`. [CI / Verification](https://github.com/IzuLoom/Korda/actions/runs/50033901464/job/154255359814) passed. The [E4 verifier](https://github.com/IzuLoom/Korda/actions/runs/50033901464/job/154254723651) matched 15 receipts to manifest SHA-256 `3559f8bdc9fa4d23ad025ae5d2120a06cddc08895a25f4a498915c6d4d64c7c8` for candidate artifact `17108090485`. Five readers ran on each of Linux x64, macOS arm64 and Windows x64.
- [Merge CI](https://github.com/IzuLoom/Korda/actions/runs/50038941426) checked `b7c64e9f197c02d3d78de59da79e43f4bb6c27c0`. [CI / Verification](https://github.com/IzuLoom/Korda/actions/runs/50038941426/job/154277255043) passed. The [E4 verifier](https://github.com/IzuLoom/Korda/actions/runs/50038941426/job/154276685062) matched 15 receipts to manifest SHA-256 `2992f82728b100902e498dc95ebcfda8a5d49f62f92139b0845a9760a9ab64a0` for candidate artifact `17110426725`. Five readers ran on each of Linux x64, macOS arm64 and Windows x64.
