# SignalR-Java-01 handoff

Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea`

## Current state

The [Java server plan](../../../../docs/signalr/README.md) is integrated on
`SignalR` via [Plan PR 42](https://github.com/IzuLoom/Korda-Plan/pull/42)
(`b5348d202f2decea0bfe2527f9995323560ae061`) and bound to the integrated
[Design PR 17](https://github.com/IzuLoom/Korda-Design/pull/17) merge commit
`d16fe4fe38708b95a9270cee854c8828fc9cceea` via
[Plan PR 43](https://github.com/IzuLoom/Korda-Plan/pull/43)
(`fb6e8d06b756641b90f4c4c9b66d1eafad84c230`).
The [graph](../../../../docs/signalr/implementation-graph.json)
pins revision 2 of all eight contracts with exact SHA-256 hashes (`state: "integrated"`,
`implementation_authorized: false`).
Task-01 (`SR-BUILD` and `SR-CI` build/CI wiring) landed on `IzuLoom/Korda:SignalR`
via [Korda PR 57](https://github.com/IzuLoom/Korda/pull/57) at merge commit
`770e9a94f9c03a2f392f407dd6fa89b3920460c2`.
The [Task-01 review](https://github.com/IzuLoom/Korda/pull/58) updated the Korda baseline
to [`a2752a91091bda24d29a937af8b1fe8e83931673`](https://github.com/IzuLoom/Korda/commit/a2752a91091bda24d29a937af8b1fe8e83931673).
Use JDK 27 only, with `--release 27` and class-file version 71.0.
The Korda baseline before Task-01 was `4f124b9ea4c0015abdfe4a4ec412b696699fccd1`.
The Plan base before PR 42 was `6fab7e339dd5f4cc46f0c93d3353109b5bbe6881`.
The Design base before PR 17 was `c6a797f9c6f91b7e78790d856831b00fc8565667`.
No product SignalR server source, library publication or deployment was performed.

## Evidence

The [baseline](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/research/baseline.md)
records five successful Microsoft-to-Microsoft smoke pairs. On macOS arm64,
Homebrew OpenJDK 27.0.1.1 ran the temporary Gradle packaging, declaration,
token and Servlet probes. Both Spring host modes passed the probe checks.
The 28 core and four adapter declarations produced 44 classes at 71.0.
The declaration JARs and Gradle fixtures contained no production server.
Every product acceptance case remains unexecuted, including optional JVM
AOT and Native Image. The [Design verification](https://github.com/IzuLoom/Korda-Design/actions/runs/50331434410)
covers the documentation head above.

On 2026-12-18 the three existing PR rulesets were extended to include
`refs/heads/SignalR` and read back. Korda 28680676, Design 28739749 and
Plan 28739755 require a PR and the GitHub Actions context
`CI / Verification` (integration 15368). Preserve the other targets.
Do not replace those live rulesets with repository examples.

## Resume

1. Fetch both SignalR refs and the Design PR head. Run
   `python3 eng/ci/run.py --all --install-dependencies` and
   `python3 eng/ci/signalr.py --design ../Korda-Design` in Plan.
2. Keep Plan pending while Design is a candidate. After an authorized Design
   integration, use the exact integrated pin and the ancestry check from
   the roadmap. Recheck CI at both latest PR heads and each actual merge.
3. Once product execution is authorized, dispatch the 14 initial test and
   component owners. Release ACCEPT and optional NATIVE when BUILD lands
   its task interfaces. The [matrix](../../../../docs/signalr/acceptance/README.md)
   owns the required cases.
4. On each independently verified unit append the branch, revision, tests,
   result, evidence limitation, blocker and next runnable unit here. Keep
   transient work, raw traces and credentials outside the repositories.

## Review checkpoint

[Design PR 17](https://github.com/IzuLoom/Korda-Design/pull/17) merged into
`IzuLoom/Korda-Design:SignalR` at `d16fe4fe38708b95a9270cee854c8828fc9cceea`
with push [Branch verification](https://github.com/IzuLoom/Korda-Design/actions/runs/50341648149)
passing. [Plan PR 42](https://github.com/IzuLoom/Korda-Plan/pull/42) merged into
`IzuLoom/Korda-Plan:SignalR` at `b5348d202f2decea0bfe2527f9995323560ae061`
with push [Branch verification](https://github.com/IzuLoom/Korda-Plan/actions/runs/50341657647)
passing. [Plan PR 43](https://github.com/IzuLoom/Korda-Plan/pull/43) merged into
`IzuLoom/Korda-Plan:SignalR` at `fb6e8d06b756641b90f4c4c9b66d1eafad84c230`
with push [Branch verification](https://github.com/IzuLoom/Korda-Plan/actions/runs/50342310010)
passing, binding the plan to the integrated Design commit and passing
`eng/ci/signalr.py --design ../Korda-Design --require-integrated`.
[Post-PR findings](../../../../docs/signalr/reviews/executor.md) are incorporated.

## Task-01 · SR-BUILD and SR-CI

- **Branches and revisions**:
  - `IzuLoom/Korda` `task/SR-BUILD`: `6cc48c96ff03a9e3f86ea4ba28e41780ac41b863` (19 files strictly inside `SR-BUILD` write scopes).
  - `IzuLoom/Korda` `task/SR-CI`: Commit 1 `d8f63b4a9c3bcaaae38a920ee24735db419976f5` (7 runnable CI files), Commit 2 `6ebed41781fda2c867d0158df911ad3f35b7350d` (staged `.github/ci/scopes.json` entries preserved on `task/SR-CI` for progressive producer activation per `SR-B03`).
  - Joint PR branch `task/signalr-task-01-build-ci`: `399d5fc7f91eeacb40b5b3a096baf5a1f4dda80e` (26 files combining `SR-BUILD` + `SR-CI` Commit 1).
  - Integrated via [Korda PR 57](https://github.com/IzuLoom/Korda/pull/57) (`[ci][build]`) onto `IzuLoom/Korda:SignalR` at merge commit `770e9a94f9c03a2f392f407dd6fa89b3920460c2`.
- **CI verification**:
  - PR run [50348411629](https://github.com/IzuLoom/Korda/actions/runs/50348411629): `Read PR scopes`, `Check CI`, `Check shared Gradle build logic`, `security / CodeQL (actions)`, `security / CodeQL (java-kotlin)`, `security / Secret scan`, `security / Dependency review`, and `CI / Verification` all succeeded.
  - Post-merge run [50349050094](https://github.com/IzuLoom/Korda/actions/runs/50349050094) on actual merge commit `770e9a94f9c03a2f392f407dd6fa89b3920460c2`: all selected checks and `CI / Verification` succeeded.
- **Verified toolchains and local tests**:
  - Linux x64 isolated toolchains: Temurin JDK 27 GA `27.0.1.1+4` (SHA-256 `005e57ee860978acfeeff1be2b30f770664fe2b941e9b803c61c76992086d107`), Temurin JDK 25 GA `25.0.5.1+2-LTS` (SHA-256 `760f91b22c3efc9bd1b64ff950598231be82928cc807e30691a0e7a2995a62c0`), Apache Maven `3.10.2` (`bin@zip` SHA-256 `7d69999d218e025cf1c14691ba748a09706e47999bd505009403cef9d757c2df`), Gradle Wrapper `9.8.1` (SHA-256 `dce76f55f8e251a3a1f130eb120f30b3d271de2b76c9b0729d316b5a1b6dc01f`), and sparse `dotnet/aspnetcore` `v11.0.1` @ `eaa350d1b3433cb72cdc1c80529274914e73374e`.
  - Cold `GRADLE_USER_HOME` verification passed for JDK 25 (`-p build-logic test`, `help :mxc:tasks --all` preserving 99/99 MXC tasks with 0 missing) and JDK 27 (`:signalr-lab:warmInputs :signalr-lab:check :signalr:assemble :signalr-spring:assemble`: 18 `lab.bootstrap` classes verified at 71.0, `DocumentedMethods` checked 111 methods/constructors with 0 gaps, `BootstrapSelfCheck` passed 39/39 positive/negative controls).
  - Generated POMs and Gradle `.module` descriptors verified (`org.gradle.jvm.version=27`, external `io.github.izuloom.korda:signalr` API dependency, `tools.jackson.core:jackson-core:3.1.8` in MVC and Boot `dependencyInsight`); 12/12 Gradle negative controls failed closed (`missing-jdk27`, `reader-no-manifest`, `verifyVectors-no-tests`, `checkall-no-manifest`, `verifyrun-no-manifest`, `preparerun-no-srrun`, `empty-signalr-verifyBytecode`, `empty-signalr-checkAll`, `empty-signalr-test`, `missing-task`, `lock-drift`, `checksum-mismatch`).
  - CI checks passed locally and in GitHub Actions: `node --test .github/ci/*.test.mjs` (29/29 PASS), `node .github/ci/docs.mjs`, pinned `actionlint 1.7.12` (0 errors), pinned `gitleaks 8.30.1` (0 leaks), and 4-module `title.mjs --check-tasks`.
- **Evidence limitations and blockers**:
  - `SR-BUILD` and `SR-CI` deliver build/lab bootstrap wiring and CI gating only; no product library Java sources, product unit tests, qualification suites, or artifact publications exist yet. Empty module JARs fail `verifyBytecode` and `checkAll` by design. `implementation_authorized` remains `false` and contract `status` remains `candidate`.
- **Next runnable units**:
  - Component and test owners (`SR-API`, `SR-FRAME`, `SR-JSON`, `SR-PACK`, `SR-HTTP`, `SR-HUB`, `SR-ACK`, `SR-MVC`, `SR-ORACLE`, `SR-DRIVER`, `SR-HOST`, `SR-PACKAGE`, plus `SR-ACCEPT` and optional `SR-NATIVE`) can now build against `IzuLoom/Korda:SignalR` @ `770e9a94f9c03a2f392f407dd6fa89b3920460c2`, activating the staged SignalR scopes from `task/SR-CI` Commit 2 (`6ebed41781fda2c867d0158df911ad3f35b7350d`) progressively alongside each runnable producer per `SR-B03`.

## Task-01 review · SR-BUILD and SR-CI

Codex reviewed Korda `770e9a94f9c03a2f392f407dd6fa89b3920460c2` on
Linux x64. [Korda PR 58](https://github.com/IzuLoom/Korda/pull/58) uses
`task/SR-BUILD-SR-CI-review` at `eb68c5f29017f3dfc948c81d22ae0b412927e94a`.
The Plan handoff uses the same branch name.
The [PR run](https://github.com/IzuLoom/Korda/actions/runs/50353814128) passed
all eight selected jobs, including `CI / Verification`. The integration
commit `a2752a91091bda24d29a937af8b1fe8e83931673` on `SignalR` has the
same tree as the tested merge. The [merged-commit run](https://github.com/IzuLoom/Korda/actions/runs/50354449163)
verified that exact revision and passed all eight selected jobs, including
`CI / Verification`.

### First differences and fixes

- **SR-BUILD**. A deliberately failing `@Tag("verifyVectors")` test under
  `lab.vectors` compiled, but `:signalr-lab:verifyVectors` returned success
  with `NO-SOURCE`. The ordinary test task also ran a native-only sentinel.
  Each selector now has the actual test classes, runtime classpath and
  exclusive tag. The fast suite excludes all eight selectors. A combined
  replay waits for the vector audit.
- **SR-BUILD**. A producer using .NET SDK 11.0.100 and Node 26.13.1 recorded
  the pinned versions without probing them. Readers accepted stale inputs
  and could count a worker's PASS after the suite failed. The producer now
  checks tools and owns the only staging path. Readers bind the checkout,
  reference, locks, fixtures, artifacts and original manifest digest to a
  private attempt. A successful suite finalizes its receipt exactly once.
- **SR-CI**. Reusing the core task report in the Spring position passed the
  old validator. The selector now checks report ownership. Tests exercise
  the real PowerShell version selection and independently activated scopes.

### Reproduction and results

- With Temurin 27.0.1.1+4, Gradle 9.8.1 and an empty Gradle home, run
  `node .github/ci/gradle.mjs --no-build-cache --rerun-tasks :signalr-lab:warmInputs :signalr-lab:check :signalr:assemble :signalr-spring:assemble`.
  All 76 bootstrap controls passed. All 19 bootstrap classes were 71.0 and
  all 125 methods and constructors had documentation. Private lab Javadoc
  passed `--release 27 -Xdoclint:all -Werror`. With Temurin 25.0.5.1+2-LTS,
  `./gradlew -p build-logic test` passed 39 tests with one Windows-only skip.
  All 99 MXC task names matched the original report.
- Run `node --test .github/ci/*.test.mjs` with PowerShell available, then
  `node .github/ci/docs.mjs`, `actionlint` 1.7.12, gitleaks 8.30.1 and
  `node .github/ci/title.mjs --check-tasks` with separate MXC, core, Spring
  and lab reports. All 30 Node tests and the remaining checks passed.
- In a disposable Java fixture, use the [SR-G02 commands](../../../../docs/signalr/acceptance/qualification.md)
  with the pinned ASP.NET Core checkout, .NET SDK 11.0.101, both 11.0.1
  frameworks and Node 24.23.0. One offline producer staged 60 files for
  two fixture publications. All seven tagged readers and the final verifier
  ran. Separate controls rejected excluded tasks, partial suites, stale or
  missing receipts, changed JARs and manifests, wrong SDK or revision,
  redirected output, checksum failures and missing or stale locks.
  The same checks rejected a missing JDK 27, library or task. In separate
  Java build probes each Jakarta API had a single Tomcat provider.
- The actual branch still has no product sources, qualification suites or
  publishable candidate. Empty product checks and missing inputs failed as
  required. There are no product coordinates or digests to accept. SR-ORACLE
  and component owners supply the real inputs. SR-PACKAGE owns independent
  consumption, and SR-ACCEPT owns scheduling, inventory and the final verdict.
  Activate each SR-B03 scope with its runnable producer and include it in
  `all`. No product interoperability or full qualification is claimed.
