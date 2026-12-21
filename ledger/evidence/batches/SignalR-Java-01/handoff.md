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

## Task-02 · SR-ORACLE and SR-DRIVER

- **Branches and revisions**:
  - Korda base before Task-02: `a2752a91091bda24d29a937af8b1fe8e83931673` on `IzuLoom/Korda:SignalR`.
  - `IzuLoom/Korda` `task/SR-ORACLE`: `32c8839ff7552e4079518a73bdb13302255a195f` (25 files strictly inside `tests/signalr/vectors/**`, `tests/signalr/dotnet/Codec/**`, `tests/signalr/dotnet/ReferenceHost/**`, `tests/signalr/src/test/java/lab/vectors/**`, `tests/signalr/dotnet/global.json`, and `tests/signalr/dotnet/NuGet.Config`).
  - `IzuLoom/Korda` `task/SR-DRIVER`: `bff7c0bb3e341554ce2c6c5f120bde36b19b0daa` (38 files combining official .NET/TS drivers `11eb88a2fe686d2bdf4b8b6bbac3ed263cbdf158` under `tests/signalr/dotnet/Driver/**` and `tests/signalr/ts/**` with standalone Java 27 raw peer and fault-injection relay `1bd946383c1d3306bcd442dfba113784c928cb06` under `tests/signalr/raw/**`).
  - Joint PR branch `task/signalr-task-02-oracle-driver`: `bf81c8e802871b9b830e707df1385b3665f8ab97` (63 files total, zero Markdown files added).
  - Integrated via [Korda PR 59](https://github.com/IzuLoom/Korda/pull/59) (`[ci][build]`) onto `IzuLoom/Korda:SignalR` at merge commit [`189ea50c9e65b22c27562c4796a26f94c51f7e66`](https://github.com/IzuLoom/Korda/commit/189ea50c9e65b22c27562c4796a26f94c51f7e66).
  - Bound to integrated Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea` ([wire cases](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/research/wire-cases.md), [lab contract](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/lab.md)).
- **CI verification**:
  - PR run [50365653651](https://github.com/IzuLoom/Korda/actions/runs/50365653651) on `bf81c8e802871b9b830e707df1385b3665f8ab97`: all 9 selected checks (`Read PR scopes`, `Check CI`, `Check shared Gradle build logic`, `CodeQL`, `security / CodeQL (actions)`, `security / CodeQL (java-kotlin)`, `security / Dependency review`, `security / Secret scan`, and `CI / Verification`) succeeded.
  - Post-merge run [50366318067](https://github.com/IzuLoom/Korda/actions/runs/50366318067) validating exact merge commit `189ea50c9e65b22c27562c4796a26f94c51f7e66`: all selected jobs and `CI / Verification` succeeded.
- **Environment and pinned toolchains (Linux x64, cold isolated caches)**:
  - Temurin JDK `27.0.1.1+4` (SHA-256 `005e57ee860978acfeeff1be2b30f770664fe2b941e9b803c61c76992086d107`) and Temurin JDK `25.0.5.1+2-LTS` (SHA-256 `760f91b22c3efc9bd1b64ff950598231be82928cc807e30691a0e7a2995a62c0`).
  - .NET SDK `11.0.101` (`Microsoft.AspNetCore.App 11.0.1`, `Microsoft.NETCore.App 11.0.1`, tarball SHA-256 `1cd08a89c9ec94222d3f2fdcc20afa744e1350c3d1f05f491eb294b3a6ccaef4`), Node `v24.23.0` (`npm 11.21.3`, tarball SHA-256 `2fc22187ff0f84142061112bb34fa8e1f5161172f0735b8aa98ba45917fa2369`), Gradle Wrapper `9.8.1`, `actionlint 1.7.12` (SHA-256 `8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8`), `gitleaks 8.30.1` (SHA-256 `551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`).
  - Pinned upstream `dotnet/aspnetcore` `v11.0.1` sparse checkout at `eaa350d1b3433cb72cdc1c80529274914e73374e` (`28` verified Git blobs).
- **Frozen vector counts and integrated SHA-256 digests**:
  - Inventory families (`tests/signalr/vectors/**`): `verifiedSourceBlobs=28`, `upstream_roster_total=579` (`formatters=36`, `handshake=31`, `json_protocol=146`, `messagepack_protocol=126`, `http_negotiate=29`, `http_dispatcher=175`, `http_transports=36`), `wire_f_vectors=32` (F01–F16 × JSON and MessagePack), `wire_f_json_proper_prefixes=666`, `wire_f_binary_proper_prefixes=141`, `wire_type99_probes=2`, `wire_handshake_probes=11`, `wire_edge_probes=14`, `sr_wire_gates=12` (W01–W12), `fixture_deviations=7`.
  - Integrated digests:
    - `vectors/manifest.json` `inventoryDigest`: `43b1e28fc03735590b68a3c7bc2c47b65f0436d83183de08180fed7567edc908`
    - `DigestSets.computeFixturesDigest`: `f751e61a6121d984b339b9ee65844a15c9fd5dd33b72d83f9249a91f8c7e46fd`
    - `DigestSets.computeLocksDigest`: `25d3d330020c8f31269ba40e7862504cfb65cb7cda3e80f117bb1c0caeaf1fd5`
    - Lock files: `Codec/packages.lock.json` `cc41d0b30d67cff953726ca73b6818f55c7b63a2cc490274cfbe03e3ffb402df`, `ReferenceHost/packages.lock.json` `44c7526b6cf3112037a87401b19055b278a2e7b6cbf4d056ed4b2e3bab504511`, `Driver/packages.lock.json` `028573bfb6ab5fc773854813727b40ababc3d8304f9d1df428c5042eb21c2185`, `ts/package-lock.json` `bca26bfc37fd2a0d6b5d3cfd3dc4e67d1e4c8d088fb1dd90ec4dd783c4c51dec`.
    - NuGet packages (`OriginalRepoCommitHash=eaa350d1b3433cb72cdc1c80529274914e73374e`): `Microsoft.AspNetCore.SignalR.Common 11.0.1` (`.nupkg` `305ef52d01badda66d8a9e53ef86e55d4b78cb431b84e5a0f37f892fe7da1f6f`, assembly `32f5dfaee01e976805f249b4d3e69e460c7199d20fa683787901fdeaf1ef9d55`), `Microsoft.AspNetCore.SignalR.Protocols.Json 11.0.1` (`.nupkg` `63d2f72122d4c069367ca7031dc4de0b1bafdf5a9f8212e316e6628367c2c66b`, assembly `5db1b0027913c52c1b68f4eb415be90d1d9139a5183f80335a91e5ed188664d2`), `Microsoft.AspNetCore.SignalR.Protocols.MessagePack 11.0.1` (`.nupkg` `80d4e928ca080f4556496b3f72ef84e940829635c0aeae6ed2bf1d2e360cf7bd`, assembly `c35ab624f25ad2e464845575f896eb66615020ff0315ffc74438637259784ed4`), `Microsoft.AspNetCore.SignalR.Client 11.0.1` (assembly `0c4358ea4d600490924e592a9a22933609874735cb82565d594ded41d8d87573`, lock `contentHash` `bLu97fW66E8IFmSliuOB8vxlkvP9J71gC1PohgITDJB9cu3BdFKA6vd7CAHisnAquHs9tja+6F2c6wLcZK4UxA==`).
    - npm packages: `@microsoft/signalr 11.0.0` (entry SHA-256 `905df2dd596c47641cb66f31474b22ce30a7b7c6518e27264e36c27b4ee48cf0`, integrity `sha512-NNYwAOYFaVH8HRt3YWUFJYETZ66G8P3K/g3Ch/6Od+Rrdpe/Uafe8iZp81UI7TIM7qRzjDe5DKUAuwsnt391zg==`), `@microsoft/signalr-protocol-msgpack 11.0.0` (entry SHA-256 `51e30398b4bafdbc0cd93f79f43ebbe280ff90ada7e47f678e591fc6290c4c10`, integrity `sha512-cTG9aHX5dcwayQZqCx1jF0fEd3IHGlNCQFU6aHBCs/QcrDvi8wHWM9rFbGJ3EETzTLNmDva/zClso+ma3uNinQ==`).
- **Independent reproduction commands and live/cold-cache results**:
  - SR-P01 oracle and host: `dotnet restore Codec/Codec.csproj --locked-mode && dotnet run --project Codec/Codec.csproj --no-restore -- verify --source "$UPSTREAM" --inventory ../vectors` (PASS); `dotnet restore ReferenceHost/ReferenceHost.csproj --locked-mode && dotnet build ReferenceHost/ReferenceHost.csproj --no-restore && dotnet run --project ReferenceHost/ReferenceHost.csproj --no-build -- --self-verify` (PASS).
  - Official `.NET Driver` (`Driver/Driver.csproj` locked restore/build + `Driver codec verify` + full `SR-I01..SR-I10` and `SR-I12` via `LoopbackRelay` -> `ReferenceHost`): **55/55 PASS** (`48/48` baseline + `7/7` negative controls, `56` JSONL observations).
  - Official `TypeScript Driver` (`(cd tests/signalr/ts && npm ci && npm run build)` + full `SR-I11` and `SR-I12` via `LoopbackRelay` -> `ReferenceHost`): **38/38 PASS** (`30/30` baseline + `8/8` negative controls, `139` JSONL observations).
  - Standalone Java 27 `tests/signalr/raw` (`javac --release 27 -parameters -Xlint:all -Werror` -> `42` `.class` files all `ca fe ba be 00 00 00 47` / 71.0; `DocumentedMethods`: `394` methods/constructors, `0` gaps; `javadoc --release 27 -Xdoclint:all -Werror -private`: 0 errors): `RawSelfTest` **10/10 PASS** (`SR-P10` 8/8, `SR-P12` 10/10); `RawPeerCli --mode live` **57/57 PASS** direct (`22` observations), **57/57 PASS** via cleartext `LoopbackRelay` (`88` TCP epochs, `19` WS epochs, `276` events, `activeEpochs: 0`), and **57/57 PASS** via TLS-terminating `LoopbackRelay` (`88` TCP epochs, `19` WS epochs, `276` events, `activeEpochs: 0`).
  - Private-CA HTTPS/WSS strict TLS (`--https-only` `ReferenceHost` with ephemeral test CA): `.NET Driver` (`5/5` forced pairs), `TS Driver` (`SERVER_URL="https://...;http://..."`, `5/5` pairs), and `RawPeerCli` (`57/57` via TLS-terminating `LoopbackRelay`) all **PASS** with `--ca-cert` and **FAIL CLOSED** when `--ca-cert` is omitted. All `363` emitted JSONL observation records across all three drivers matched the exact 26-key SR-LAB schema in order with zero leaked tokens or control secrets.
  - Cold-cache Gradle and CI checks:
    - `./gradlew --no-daemon :signalr-lab:verifyVectors --no-build-cache --rerun-tasks` on a clean checkout: **PASS** (`3/3`, including 5 tamper-clone rejections).
    - SR-B02 (`env -i` without `UPSTREAM` or `dotnet`): `node .github/ci/gradle.mjs --no-daemon --no-build-cache --rerun-tasks :signalr-lab:warmInputs :signalr-lab:check :signalr:assemble :signalr-spring:assemble`: **PASS** (`19` bootstrap classes at 71.0, `76/76` `BootstrapSelfCheck`, `175` `DocumentedMethods` with `0` gaps, `VectorInventoryTest` `7/7` including 6 mutation negative controls).
    - JDK 25 `./gradlew --no-daemon -p build-logic test`, 4-module `node .github/ci/title.mjs --check-tasks`, `node --test .github/ci/*.test.mjs` (`29` pass / `1` pwsh skip / `0` fail), `node .github/ci/docs.mjs`, pinned `actionlint 1.7.12` (`0` errors), and pinned `gitleaks 8.30.1` (`8 commits scanned, no leaks found`): **PASS**.
  - Verifier-caught pre-PR fixes incorporated before integration: made `VerifyVectorsAuditTest.dotnetCodecVerifyRejectsTamperedClones` restore `Codec.csproj` in `--locked-mode` so clean checkouts do not depend on JUnit test ordering, and rephrased a `RawProbes.java` line-227 Javadoc string that triggered a `gitleaks` `generic-api-key` false positive.
- **Evidence limitations, blockers and next runnable units**:
  - `SR-ORACLE` and `SR-DRIVER` deliver reference-host oracle, frozen vectors, official client drivers, and the loopback fault-injection relay only. Java server product modules (`SR-API`, `SR-FRAME`, `SR-JSON`, `SR-PACK`, `SR-HTTP`, `SR-HUB`, `SR-ACK`, `SR-MVC`, `SR-HOST`, `SR-PACKAGE`, `SR-ACCEPT`, and optional `SR-NATIVE`) remain unimplemented; no Java product server code, library publication, or product qualification is claimed.
  - `implementation_authorized` remains `false` and contract `status` remains `candidate`. Once product execution is authorized, component owners can build directly against `IzuLoom/Korda:SignalR` @ `189ea50c9e65b22c27562c4796a26f94c51f7e66` and verify against the frozen vectors, `ReferenceHost`, official `.NET`/`TS` drivers, and `LoopbackRelay`.


## Task-02 review · SR-ORACLE and SR-DRIVER

The Task-02 review started from Korda PR 59 at `189ea50c9e65b22c27562c4796a26f94c51f7e66` and Plan PR 46 at `b10b70a6b62aea3f44c82c52760ec41301e1553e`. The review owner `deku2026` used `task/SR-ORACLE-SR-DRIVER-review` in both repositories. The Design pin, test inventory, fixture digest and dependency locks above are unchanged.

### SR-ORACLE

- Korda `e05c6a0`, `5152dc5` and `ec6145d` add regression controls, isolate users and groups by tenant, enforce the host options and remove stale barrier waits. A second tenant with the same subject previously received a group push before its ordered Echo. The self-check now verifies isolation on both group endpoints and user routing on `/authRefreshHub`. An unarmed barrier wait cannot create a gate. Reset also releases more than 100 callers.
- Four two-argument MessagePack invocations returned a binding failure that the old verifier counted as success. Five JSON client result cases never reached the typed reader. Reclassifying a row and recomputing the manifest also passed. The two validators now pin the reviewed manifest separately. The Microsoft reader verifies the typed baselines and segmented handshakes.
- On Linux x64 with the pinned tools above, repeat the locked restore and build in [SR-P01](../../../../docs/signalr/acceptance/protocol.md), then run `dotnet run --project ReferenceHost --no-build -- --self-verify` from `tests/signalr/dotnet`. The host checks passed. Both Codec and `Driver codec verify --source "$UPSTREAM" --inventory ../vectors` verified 28 source blobs and the 579-row inventory, including 113 exact re-encodes, six out-of-order JSON comparisons and eight raw-to-typed result checks. Roster counts include provenance and HTTP entries and do not imply 579 live trials.

### SR-DRIVER

- Korda `bd7ef64` and `469d250` hold split records until a fault can apply, count completed actions, preserve half-close ordering and check replay bytes and invocation IDs. An extra space in the second replayed completion previously passed and now fails at frame 2. The post-handshake long-poll DELETE could race a Hub Close into an empty-poll test. A separate pre-handshake trial requires an empty 204 with no Content-Length. The replacement poll must deliver the correlated Echo. All 25 repetitions of the isolated SR-P08 probe passed after the change.
- Both clients previously reported clean negative controls against an unreachable endpoint. They now bind the selected endpoint to the spawned host and relay, check barrier acknowledgements and require the intended fault. An unrelated 401 cannot satisfy the binary SSE rejection. The .NET client previously reported its maximum protocol version for ordinary starts. The five forced pairs now report the observed v1 handshake. A stateful WebSocket resume preserves a single v2 handshake for each encoding.
- Compile `tests/signalr/raw/src` with `javac --release 27 -parameters -Xlint:all -Werror` and run `lab.raw.RawSelfTest` and `lab.raw.RawPeerCli --mode live`. All 13 test groups passed. Direct, cleartext relay and private-CA TLS relay trials each passed 58 checks with 23 observations. The 42 class files were 71.0. Strict private Javadoc passed and the audit found zero gaps in 403 methods and constructors.
- Build Driver after `dotnet restore Driver --locked-mode`. In `tests/signalr/ts`, run `npm ci && npm run build && npm test`, then `SR_DOTNET_DRIVER=../dotnet/Driver/bin/Debug/net11.0/Korda.SignalR.Driver.dll npm test`. Each CLI passed seven controls.

For each full run, start fresh loopback instances of ReferenceHost and `lab.raw.LoopbackRelayCli`. Use the PID and challenge of the process you started, the two private control files and the fixture digest above. From `tests/signalr`, select `driver=(dotnet dotnet/Driver/bin/Debug/net11.0/Korda.SignalR.Driver.dll)` or `driver=(node ts/dist/index.js)`, then run the same Bash command with a fresh output file.

```bash
"${driver[@]}" --suite all --seed 114514 --base-url "$RELAY" \
  --control-url "$HOST" --control-token-file "$HOST_FILE" \
  --relay-control-url "$CONTROL" --relay-control-token-file "$RELAY_FILE" \
  --expected-role reference-host --expected-profile kestrel --expected-pid "$PID" \
  --expected-challenge "$CHALLENGE" --expected-run-nonce "$NONCE" \
  --vectors-dir "$VECTORS" --expected-vectors-digest "$FIXTURES" --output "$OUTPUT"
```

| Kestrel run | Baseline | Negative | JSONL rows | Observation SHA-256 |
| --- | --- | --- | --- | --- |
| .NET `b5f7971e-3017-44c4-8a23-3bb64a4a9eba` | 48/48 | 8/8 | 57 | `14d10093debe163437d63c9d88e606ca0843aa1d727bcb19d8cd32a85569619e` |
| TypeScript `9dc45df7-f72b-472c-8617-f4a648d6803d` | 30/30 | 9/9 | 140 | `bcc567e16e06169893973292bda7124785543642089997add3d1e95fb20e267b` |

| Local build output | SHA-256 |
| --- | --- |
| Driver DLL | `6c0292672151bed1573f51dd6d276b84e4f3a7d997b0a3ad5cf8d6feaf3fcef0` |
| ReferenceHost DLL | `717090561f1ac1561e7c01a17023494afb04a3c8b070e2c03c70e34ab9b93828` |
| TypeScript entry point | `aa9d6d32e9af9372e6ee38ec12385703b41c20e2c51a6d9f7566b5032a15a658` |

Each client passed five private-CA pairs and rejected the missing CA. Use `--suite interop --case SR-I02-forced` for .NET and `--suite interop --case SR-I11-testhub-core` for TypeScript with `--ca-cert` on direct HTTPS. Direct TS WebSockets have no independent handshake reader and leave that field null. The complete run checks WS handshakes through the relay. All 368 rows across the seven live runs passed the 26-field and secret checks. The hosts and relays returned to zero active connections before shutdown.

### Verification and scope

- [Korda PR 60](https://github.com/IzuLoom/Korda/pull/60) merged `469d250f77d4a31573e4fc600bbaa546a4e7459b` into `SignalR` at [`4e1b45bf36df74a976e35b898f0f9911acaa338b`](https://github.com/IzuLoom/Korda/commit/4e1b45bf36df74a976e35b898f0f9911acaa338b). All nine [PR checks](https://github.com/IzuLoom/Korda/actions/runs/50447491592) passed. The [merge-event workflow](https://github.com/IzuLoom/Korda/actions/runs/50447799594) checked out that exact merge revision and passed `CI / Verification`.
- The local SR-B02 build and `./gradlew --offline :signalr-lab:verifyVectors --no-build-cache --rerun-tasks` passed eight inventory tests, three audits with nine specific tamper rejections and 76 bootstrap checks. All 30 Node CI tests passed with PowerShell available. The shared build logic tests, four Gradle task lists, docs, actionlint and gitleaks checks passed. On a second clean checkout of the merge with empty caches, `:signalr-lab:check`, `:signalr-lab:verifyVectors`, ReferenceHost self-verification, Driver codec verification and both seven-case CLI suites passed again.
- This review covers the non-shipping Microsoft reference lab. No Java server sources are present in either product module at this revision, so there are no product coordinates or package verdicts. SR-PACKAGE and SR-ACCEPT must still consume the two sealed publications, run both Spring hosts, reconcile all required case variants, test missing cases and surviving processes, and verify cleanup. Use [SR-G02](../../../../docs/signalr/acceptance/qualification.md) after the product and host owners supply those inputs.


## Task-03 · SR-API and SR-FRAME

- **Owner, branches, and revisions**:
  - Owner: `deku2026`. Korda base before Task-03: `4e1b45bf36df74a976e35b898f0f9911acaa338b` on `IzuLoom/Korda:SignalR`.
  - `IzuLoom/Korda` `task/SR-API`: red commit `56b10c751371dc43c6aec9abc8d4daf73b8df82f` (16 tests, 14 initial failures), green commit `06fc155f357145cba9e23cac20fa807fb09a2121` (49 files strictly within `SR-API` write scopes: all 28 public top-level types, 40 public `.class` entries across `io.github.izuloom.korda.signalr` and `spi`, `internal/binding/**`, and JUnit suites).
  - `IzuLoom/Korda` `task/SR-FRAME`: branched from `task/SR-API`, red commit `4c31012ff156943d56d9112c61d1ce08e0930b22` (15 tests, 13 initial failures), green commit `46fe4bb9de71a4b7cdc967cf18a659d4c2e2712e` (23 files strictly within `SR-FRAME` write scopes relative to `task/SR-API`: `internal/wire/frame/**` production and test suites).
  - Joint integration PR branch `task/signalr-task-03-api-frame`: `acbd3b6ce62b31e3c310f413fabf02c4af0e243d` (73 files total: merges `task/SR-API` and `task/SR-FRAME`, plus `.github/ci/scopes.json` activating `"signalr": { "srCore": true }` and adding `"signalr"` to `"all"` alongside the runnable `:signalr:checkAll` producer per `SR-B03`).
  - Integrated via [Korda PR 61](https://github.com/IzuLoom/Korda/pull/61) (`[ci][build][signalr]`) onto `IzuLoom/Korda:SignalR` at merge commit [`8d25ecee207dce7a64e9572fa89f05a555e68475`](https://github.com/IzuLoom/Korda/commit/8d25ecee207dce7a64e9572fa89f05a555e68475).
  - Bound to integrated Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea` ([SR-ARCH](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/architecture.md), [SR-API](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md), [SR-WIRE](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/wire.md), [SR-RUN](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/runtime.md), [SR-HTTP](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/transports.md)).
- **CI verification**:
  - PR run [50468388743](https://github.com/IzuLoom/Korda/actions/runs/50468388743) on `acbd3b6ce62b31e3c310f413fabf02c4af0e243d`: all 11 selected checks (`Read PR scopes`, `Check CI`, `Check shared Gradle build logic`, `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR gate`, `CodeQL`, `security / CodeQL (actions)`, `security / CodeQL (java-kotlin)`, `security / Dependency review`, `security / Secret scan`, and `CI / Verification`) succeeded.
  - Post-merge run [50468721945](https://github.com/IzuLoom/Korda/actions/runs/50468721945) validating exact merge commit `8d25ecee207dce7a64e9572fa89f05a555e68475`: all 11 selected checks including `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR gate`, and `CI / Verification` succeeded.
- **Environment and verified toolchains (Linux x64, isolated caches)**:
  - Temurin JDK `27.0.1.1+4` (SHA-256 `005e57ee860978acfeeff1be2b30f770664fe2b941e9b803c61c76992086d107`), Temurin JDK `25.0.5.1+2-LTS` (SHA-256 `760f91b22c3efc9bd1b64ff950598231be82928cc807e30691a0e7a2995a62c0`), standalone Kotlin `2.5.0` compiler (`kotlin-compiler-2.5.0.zip` SHA-256 `eed3e0c994d7588d27f74e80c5623a97118006d78ed2c5bb756af97903815a27`), Gradle Wrapper `9.8.1`, .NET SDK `11.0.101`, Node `v24.23.0`, `actionlint 1.7.12`, `gitleaks 8.30.1`, and pinned `dotnet/aspnetcore` `v11.0.1` @ `eaa350d1b3433cb72cdc1c80529274914e73374e`.
- **Reproduction commands and observed results**:
  - Cold-cache core checks: `node .github/ci/gradle.mjs --no-daemon --no-build-cache --rerun-tasks :signalr:checkAll` (**PASS**): 31/31 JUnit tests passed with 0 skipped, `checkMethodDocs` verified 594 methods and constructors with 0 gaps, `:signalr:javadoc` passed `-Xdoclint:all -Werror` with 0 errors/warnings, and `:signalr:verifyBytecode` verified all 138 `.class` files in `signalr-0-SNAPSHOT.jar` at class-file version `71.0` (`org.gradle.jvm.version=27`).
  - Focused `SR-C01` and `SR-C02` selectors:
    - `./gradlew --no-daemon :signalr:test --tests 'io.github.izuloom.korda.signalr.internal.binding.*' --tests 'io.github.izuloom.korda.signalr.spi.*' --rerun-tasks --no-build-cache` (**PASS**, 16/16).
    - `./gradlew --no-daemon :signalr:test --tests 'io.github.izuloom.korda.signalr.internal.wire.frame.*' --rerun-tasks --no-build-cache` (**PASS**, 15/15 covering W01–W06, W12, all 36 `formatters` + 31 `handshake` upstream roster rows, all 32 `F01–F16` framing boundaries, 666 JSON + 141 binary proper prefixes, both `type99Probes`, 11 `handshakeProbes`, and framing `edgeProbes`).
    - `./gradlew --no-daemon :signalr:javadoc --rerun-tasks --no-build-cache` (**PASS**).
  - Independent external ABI, consumer, and two-JVM verification against packaged `signalr-0-SNAPSHOT.jar`:
    - `javap -public -s -v` audit across all 40 public classes (28 top-level + 12 nested) and 98 internal classes: 0 ABI violations, 0 stray synthetic classes in public packages, 138/138 `.class` files at `71.0`.
    - External Java 27 (`javac -proc:none --release 27 -Werror`) compiled all 3 `SR-API` independent examples (3 `.class` files at `71.0`) and passed runtime execution (`JAVA_CONSUMER_OK: echo permitted=8 path=/chat`); all 5 negative Java misuse fixtures rejected non-zero.
    - External Kotlin 2.5.0 (`kotlinc -jvm-target 27 -Werror`) compiled `chatExample` (3 `.class` files at `71.0`) and passed JDK 27 runtime execution (`KOTLIN_CONSUMER_OK: echo permitted=8 path=/chat`); negative return-type mismatch fixture rejected non-zero.
    - Two-JVM `SR-C02` probe (default JVM vs `--sun-misc-unsafe-memory-access=deny -Dmsgpack.universal-buffer=true`) with SHA-256-verified `jackson-core-3.1.8.jar` and `msgpack-core-0.9.12.jar`: 100% byte-identical output digests and rejection categories (`TOTAL_SHA256=84BE8116965052B587C21C834E8A1E5BDB94D5F5E9578A8A34C3021B6D97EB6A`), Process 1 `msgpack.universal-buffer` remained `null` (stderr 551 bytes captured separately), Process 2 stderr empty.
  - Regression and CI checks: `:signalr-lab:warmInputs :signalr-lab:check :signalr-lab:verifyVectors :signalr:assemble :signalr-spring:assemble` (**PASS**), JDK 25 `./gradlew --no-daemon -p build-logic test` (**PASS**), 4-module `node .github/ci/title.mjs --check-tasks` (**PASS**), `node --test .github/ci/*.test.mjs` (29 pass / 0 fail / 1 pwsh-only skip locally; all 30 passed on GitHub Actions), `node .github/ci/docs.mjs` (**PASS**), `actionlint 1.7.12` (0 errors), and `gitleaks 8.30.1` (127 commits scanned, 0 leaks).
- **Evidence limitations, missing prerequisites, and next runnable units**:
  - `SR-API` and `SR-FRAME` deliver the public Java API, explicit reflection-free binding, host SPI, `ServerBackend` seam, `WireMessage`/`WireValue`/`BodyCodec` seam, handshake codec, and incremental text/binary framing only. `SignalRServer.handle(Exchange)` fails closed asynchronously with `HubFailure(INTERNAL)` until `SR-HUB` delivers `internal.runtime.session.ServerAssembly`.
  - No sealed Maven candidate coordinates or digests exist yet (`SR-PACKAGE` requires `SR-MVC`, `SR-HUB`, `SR-JSON`, `SR-PACK`, and `SR-HTTP`). `signalr-spring`, `signalr-lab`, and `signalr-all` remain dormant in `.github/ci/scopes.json` until their producers land. `implementation_authorized` remains `false` and contract `status` remains `candidate`.
  - Next runnable units against `IzuLoom/Korda:SignalR` @ `8d25ecee207dce7a64e9572fa89f05a555e68475`: `SR-JSON`, `SR-PACK`, `SR-HTTP`, `SR-ACK`, `SR-HUB`, and `SR-MVC`, followed by `SR-HOST`, `SR-PACKAGE`, `SR-ACCEPT`, and optional `SR-NATIVE`.

## Task-03 review · SR-API and SR-FRAME

The review by `deku2026` started from Korda [PR 61](https://github.com/IzuLoom/Korda/pull/61) at `8d25ecee207dce7a64e9572fa89f05a555e68475` and Plan [PR 48](https://github.com/IzuLoom/Korda-Plan/pull/48) at `21883c3016dab525d109bee9acc5bf43c0ba7bf5`. Both task branches use `task/SR-API-SR-FRAME-review`. [Korda PR 62](https://github.com/IzuLoom/Korda/pull/62) used review head `a201d5b84c4268a48bb6c1facf7a2ef679e89a6e`. The integrated Design pin and both packet scopes are unchanged.

### SR-API

- `0c9528c` and `e1ddbac` cover identity, value and request snapshots. Equal string keys in an identity map previously overwrote a field or claim. Valid deep endpoint paths could exhaust the Java stack. Owner fields and opaque connection IDs now follow the scalar string rules, with separate limits for user and group routing keys. Malformed Base64 no longer exposes the offending input byte through a nested exception.
- `2d98222` and `7f6beb0` cover invalid upgrade requests and header values. A marked upgrade must be an HTTP/1.1 GET regardless of container availability. Each reserved query parameter has one value. Ordered multi-value headers remain supported.
- `7f08d86` and `c3e372b` cover binding and upload lifetime. A caught decoder exception could previously turn into successful binding. A cancelled upload could still deliver an item after its codec returned. The tests hold the codec at a barrier, cancel, resume and require zero signals and one release. A late codec failure cannot replace an earlier abort. The accepted subscriber's failure can now be reported to the owner without forwarding private exception details.
- The binding and SPI selectors in [SR-C01](../../../../docs/signalr/acceptance/runtime.md) passed 38 tests. The 40 public class files matched the declaration inventory. Prior Java and Kotlin callers compiled against the original core JAR ran against the new JAR. Recompiled callers passed with `javac -proc:none --release 27 -Werror` and `kotlinc -jvm-target 27 -Werror`. The five Java and one Kotlin negative cases failed compilation as expected.

### SR-FRAME

- `206dc29` exposed 12 failing frame tests out of 25 against the original frame implementation. In particular, UTF-16 without a BOM could pass handshake parsing, a Ping could serve as a handshake reply, and a Close left the decoder able to consume another message.
- `3cc7ad6` enforces UTF-8, envelope string and header checks, serialized decoder operations and termination on Close. A partial frame releases its storage on detach. A valid 80,000-byte field fits a configured 128 KiB inbound budget. Escaped error replies are bounded while encoding, including the record separator. Peer tokens and error text remain available for protocol handling and are omitted from diagnostics.
- All 25 tests passed with the frame selector in [SR-C02](../../../../docs/signalr/acceptance/runtime.md). The default and `--sun-misc-unsafe-memory-access=deny -Dmsgpack.universal-buffer=true` JVMs returned identical framing bytes and rejection categories with digest `84be8116965052b587c21c834e8a1e5bdb94d5f5e9578a8a34c3021b6d97eb6a`. This probe uses a test body codec.

### Local verification

On Linux x64 with Temurin `27.0.1.1+4`, Gradle 9.8.1, Kotlin 2.5.0 and the pinned Microsoft checkout above, run the following in Korda.

```sh
node .github/ci/gradle.mjs --no-daemon :signalr-lab:warmInputs
./gradlew --offline --max-workers=3 --no-build-cache --rerun-tasks \
  :signalr:checkAll :signalr:assemble :signalr-lab:verifyVectors :signalr-lab:check --parallel --continue
```

After the Javadoc update in `a201d5b`, 63 distinct core tests, eight inventory tests, three vector audits and 76 bootstrap controls passed. No JUnit case was skipped. All 139 core classes were 71.0. Javadoc passed and the method audit covered 647 declarations with zero gaps. The audit tool itself emits an existing JDK removal warning at `DocumentedMethods.java` line 49. The local `signalr-0-SNAPSHOT.jar` SHA-256 was `e5c7db9985cfb434c962b5e9745451dc552000a75a4197d07396b9ed34b93c97`. All 30 Node CI tests, docs checks, actionlint and gitleaks passed.

A second clean checkout with an empty Gradle home ran `node .github/ci/gradle.mjs --no-daemon --max-workers=2 --no-build-cache --rerun-tasks :signalr:checkAll`. All 63 core tests passed again and the resulting JAR matched byte for byte.

### Integration and remaining work

[Korda PR 62](https://github.com/IzuLoom/Korda/pull/62) passed [PR verification](https://github.com/IzuLoom/Korda/actions/runs/50471221400) and merged into `SignalR` at [`45a6c13b8d9b01951c5eb2095efa4c8a1881ca15`](https://github.com/IzuLoom/Korda/commit/45a6c13b8d9b01951c5eb2095efa4c8a1881ca15). The [merge-event workflow](https://github.com/IzuLoom/Korda/actions/runs/50471480915) checked out that revision in both scope selection and the core build. The core job, SignalR gate, security checks and `CI / Verification` passed.

SR-HUB must supply `ServerAssembly` and connect the upload subscriber failure callback to the owning invocation. Until assembly, `SignalRServer.handle` fails with `INTERNAL` while open. SR-JSON, SR-PACK and SR-HTTP still own the real body readers and transport paths. Repeat [SR-C01 and SR-C02](../../../../docs/signalr/acceptance/runtime.md) with those components. SR-MVC and SR-HOST supply the two Spring profiles. No two-package candidate has been sealed. SR-PACKAGE and SR-ACCEPT must run [SR-G02](../../../../docs/signalr/acceptance/qualification.md) with those inputs and reconcile the full matrix.

## Task-04 · SR-JSON and SR-PACK

- **Owner, branches, and revisions**:
  - Owner: `deku2026`. Korda base before Task-04: `45a6c13b8d9b01951c5eb2095efa4c8a1881ca15` on `IzuLoom/Korda:SignalR`.
  - `IzuLoom/Korda` `task/SR-JSON`: red commit `6c626075d5ffc0e6d57ad4276263b192d8da65b6` (9/9 JSON tests failing against stub), green commit `554a27e5c9a31a026935361e6c40f875bd9bf5ce` (9 files strictly within `SR-JSON` write scopes: `JsonBodyCodec`, `JsonTextValidator`, W07–W12 JUnit suites, two-JVM token test, and live `.NET` cross-check CLI).
  - `IzuLoom/Korda` `task/SR-PACK`: red commit `46c9b32215c8870547707724e5a595841001a8db` (10/10 MessagePack tests failing against stub), green commit `35ca6591d9ff801942a1e25d67e27df59f269291` (8 files strictly within `SR-PACK` write scopes: `MessagePackBodyCodec`, W07–W12 JUnit suites, two-JVM probe CLI, and live `.NET` cross-check CLI).
  - Joint integration PR branch `task/signalr-task-04-json-pack`: `02a79b85d3006f34f72c31c84c937b0b46385aee` (17 files total strictly inside `internal/wire/json/**` and `internal/wire/pack/**`).
  - Integrated via [Korda PR 63](https://github.com/IzuLoom/Korda/pull/63) (`[signalr] Implement JSON and MessagePack Hub body codecs`) onto `IzuLoom/Korda:SignalR` at merge commit [`aefcc228917cac1d61fec4c62e0f7816231d3291`](https://github.com/IzuLoom/Korda/commit/aefcc228917cac1d61fec4c62e0f7816231d3291).
  - Bound to integrated Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea` ([SR-WIRE](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/wire.md), [SR-API](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md), [wire cases](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/research/wire-cases.md)).
- **CI verification**:
  - PR run [50475271806](https://github.com/IzuLoom/Korda/actions/runs/50475271806) on `02a79b85d3006f34f72c31c84c937b0b46385aee`: all 9 active checks (`Read PR scopes`, `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR gate`, `CodeQL`, `security / CodeQL (actions)`, `security / CodeQL (java-kotlin)`, `security / Dependency review`, `security / Secret scan`, and `CI / Verification`) succeeded.
  - Post-merge run [50475552420](https://github.com/IzuLoom/Korda/actions/runs/50475552420) validating exact merge commit `aefcc228917cac1d61fec4c62e0f7816231d3291`: `Read PR scopes`, `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR gate`, security checks, and `CI / Verification` all succeeded.
- **Environment and verified toolchains (Linux x64, isolated caches)**:
  - Temurin JDK `27.0.1.1+4`, Temurin JDK `25.0.5.1+2-LTS`, .NET SDK `11.0.101` (`Microsoft.AspNetCore.App 11.0.1`, `Microsoft.NETCore.App 11.0.1`), Node `v24.23.0`, Gradle Wrapper `9.8.1`, `actionlint 1.7.12`, `gitleaks 8.30.1`, and pinned upstream `dotnet/aspnetcore` `v11.0.1` @ `eaa350d1b3433cb72cdc1c80529274914e73374e`.
  - Verified runtime dependency JARs: `jackson-core-3.1.8.jar` SHA-256 `762caa009970e8c35527fcc2cfbde50afed0d6a195ee4a7fac22d80fea72c471`, `msgpack-core-0.9.12.jar` SHA-256 `261e78e32227d298f25c328aecd532a789d487d8073f97ba9b6aa6dbe41a2be3`.
- **Reproduction commands and observed results**:
  - `SR-P01` source stage verification: `(cd tests/signalr/dotnet && dotnet restore Codec/Codec.csproj --locked-mode && dotnet run --project Codec/Codec.csproj --no-restore -- verify --source "$UPSTREAM" --inventory ../vectors)` (**PASS**: `verifiedSourceBlobs=28`, `upstream_roster_total=579`, `inventoryDigest=43b1e28fc03735590b68a3c7bc2c47b65f0436d83183de08180fed7567edc908`).
  - Focused [SR-C02](../../../../docs/signalr/acceptance/runtime.md) wire selector:
    - `./gradlew --offline --no-daemon --max-workers=2 :signalr:test --tests 'io.github.izuloom.korda.signalr.internal.wire.frame.*' --tests 'io.github.izuloom.korda.signalr.internal.wire.json.*' --tests 'io.github.izuloom.korda.signalr.internal.wire.pack.*' --rerun-tasks --no-build-cache` (**PASS**: `44/44`, `0` skipped — 25 frame, 9 JSON, 10 MessagePack).
  - Full offline Gradle suite:
    - `./gradlew --offline --no-daemon --max-workers=2 --no-build-cache --rerun-tasks :signalr:checkAll :signalr:assemble :signalr-spring:assemble :signalr-lab:verifyVectors :signalr-lab:check` (**PASS**): `modules/signalr` `82/82` JUnit tests (`0` skipped), `tests/signalr` `11/11` JUnit tests (`0` skipped; 3 vector audits + 8 inventory tests), `BootstrapSelfCheck` `76/76`, `19` bootstrap classes at `71.0`, `checkMethodDocs` `857` core and `177` lab methods/constructors with `0` gaps, `:signalr:javadoc` `0` errors/warnings, `:signalr:verifyBytecode` `149` classes in `signalr-0-SNAPSHOT.jar` at `71.0` (`org.gradle.jvm.version=27`).
    - Vectors covered: `146/146` `json_protocol` rows, `126/126` `messagepack_protocol` rows (including 100,000-nested `SkipResult_WithDeeplyNestedStructure` bounded test returning `DEPTH_EXCEEDED` at codec boundary and `FRAME_TOO_LARGE` at default 32 KiB cap), `32/32` `F01–F16` golden round-trips, `666/666` JSON and `141/141` binary proper prefixes, `2/2` `type99Probes`, `14/14` `edgeProbes`, `W07–W12`, `SR-P04`, `SR-P05`, `SR-P06`, `SR-P11`, and `SR-P12`.
  - Cold-cache `SR-B02` clean checkout (`env -i` with empty `GRADLE_USER_HOME`, JDK 27 + Node only, no `UPSTREAM` or `dotnet`):
    - `node .github/ci/gradle.mjs --no-daemon --max-workers=2 --no-build-cache --rerun-tasks :signalr:checkAll` (**PASS**, `82/82`, `0` skipped).
    - Byte-identical `signalr-0-SNAPSHOT.jar` SHA-256 across warm and cold builds: `5b94e922c30a59e63d7d7012a54c182999879d05170a3892ecc444d0709fd31c`.
  - Two-JVM `SR-C02` verification against packaged `signalr-0-SNAPSHOT.jar` (default JDK 27 vs `--sun-misc-unsafe-memory-access=deny -Dmsgpack.universal-buffer=true`):
    - Combined JSON + MessagePack packaged-JAR probe: identical output digest `65c76b4f9c951fdbf0d3684c609d007014c6668d66a6e9655f0b696290288447`, identical rejection categories, `PROP_MUTATED=false`, default stderr `548` bytes, deny-unsafe universal-buffer stderr `0` bytes.
    - Package two-JVM probes: `JsonTwoJvmTokenTest` digest `78d71e33706950edc2aec373b4148eb3968f45b78b1b4de7ce60ab41031c7c2e`, `PackTwoJvmProbeMain` digest `b8ea535335f8c4115f92eecd2bb8ffc49188b93ec48116b401d5ab12eb647c22`.
  - Live `.NET 11.0.1` cross-reader and corruption negative controls (`tests/signalr/dotnet/Codec/bin/Debug/net11.0/Korda.SignalR.Codec.dll`):
    - `JsonDotnetCrossCheckMain`: `JSON_DOTNET_CROSS_CHECK=PASS javaToDotnet=20 dotnetToJava=17 corruptedControlsRejected=2`.
    - `PackDotnetCrossCheckMain`: `SR-PACK DOTNET_CROSS_CHECK=PASS bidirectionalCases=16 corruptionControls=3`.
  - Build logic and CI checks: JDK 25 `./gradlew --offline --no-daemon --max-workers=2 -p build-logic test` (**PASS**), `node --test .github/ci/*.test.mjs` (29 pass / 0 fail / 1 pwsh-only skip locally), `node .github/ci/docs.mjs` (**PASS**), 4-module `node .github/ci/title.mjs --check-tasks` (**PASS**), `actionlint 1.7.12` (0 errors), `gitleaks 8.30.1` (137 commits scanned, 0 leaks).
- **Evidence limitations, blockers, and next runnable units**:
  - `SR-JSON` and `SR-PACK` deliver standalone JSON and MessagePack `BodyCodec` implementations and unit/cross-reader proofs only. `SignalRServer.handle(Exchange)` still fails closed with `HubFailure(INTERNAL)` until `SR-HUB` delivers `ServerAssembly`.
  - Transport delivery (`SR-HTTP`), stateful reconnect replay (`SR-ACK`), hub runtime dispatch (`SR-HUB`), Spring MVC/Boot adapters and hosts (`SR-MVC`, `SR-HOST`), sealed two-package Maven publication (`SR-PACKAGE`), live official-client acceptance (`SR-ACCEPT`), and optional Native Image (`SR-NATIVE`) remain unexecuted; no product release or full qualification is claimed.
  - `implementation_authorized` remains `false` and contract `status` remains `candidate`.
  - Next runnable units against `IzuLoom/Korda:SignalR` @ `aefcc228917cac1d61fec4c62e0f7816231d3291`: `SR-HTTP`, `SR-ACK`, `SR-HUB`, and `SR-MVC`, followed by `SR-HOST`, `SR-PACKAGE`, `SR-ACCEPT`, and optional `SR-NATIVE`.

## Task-04 review · SR-JSON and SR-PACK

`deku2026` reviewed [Korda PR 63](https://github.com/IzuLoom/Korda/pull/63) on `SignalR` at `aefcc228917cac1d61fec4c62e0f7816231d3291`. [Korda PR 64](https://github.com/IzuLoom/Korda/pull/64) contains the fixes and regression tests. The review branch in both repositories is `task/SR-JSON-SR-PACK-review`. The integrated Design pin remains `d16fe4fe38708b95a9270cee854c8828fc9cceea`.

### Findings and regression coverage

* Both writers walked the expanded payload before applying the frame budget. With each level referring twice to the same child, the work grew exponentially. They now validate during bounded private encoding. A 64-byte budget stops traversal before a later unbindable argument, including an exact fill. An empty peer Completion error stays readable and an empty outbound error fails locally.
* SR-JSON could read 998 nines followed by `e1` but returned `VALUE_LIMIT_EXCEEDED` on writing that Decimal. The compact exponent form preserves the value and kind. Peer property names no longer accumulate across frames. A separate 128 MiB JVM completed 8,001 long-key round trips.
* The original .NET checks missed an F08 result changed from `a` to `b`. Both now verify the reader's exposed fields and consumed bytes. Each runner detected the same-type substitution. Tests also exercise UTC, Local, Unspecified and offset +10h timestamp frames captured with .NET 11.0.1 in Asia/Shanghai, ASCII and multi-byte Echo frames of 32,767–32,769 bytes, and terminal outcomes for mutations using the manifest seed.

### Checks on the reviewed head

Linux x64, Temurin `27.0.1.1+4`, Gradle Wrapper `9.8.1`, .NET SDK `11.0.101`, ASP.NET Core `11.0.1` at `eaa350d1b3433cb72cdc1c80529274914e73374e`. Reviewed Korda [head](https://github.com/IzuLoom/Korda/commit/443245625a2f2b24578d64cca88b2b485737f90e) `443245625a2f2b24578d64cca88b2b485737f90e`.

* Repeated the [SR-C02](../../../../docs/signalr/acceptance/runtime.md) wire selector with 54 passes. The offline `:signalr:checkAll :signalr:assemble :signalr-spring:assemble :signalr-lab:verifyVectors :signalr-lab:check` run with `--rerun-tasks --no-build-cache` passed 92 core tests, 3 vector audits and 8 lab unit tests with zero skips. Method documentation, Javadoc and class-file 71.0 checks passed. The clean-cache `:signalr:checkAll` run without dotnet or UPSTREAM produced the identical `signalr-0-SNAPSHOT.jar` SHA-256 `9471ab3616d3a56be9cbdd81d684debb671966e7d9a89878a327b16bc57c1d59`.
* Repeated the [SR-P01](../../../../docs/signalr/acceptance/protocol.md) source command with 28 checked blobs and 579 rows. With the packaged JAR, runtime dependencies and compiled test classes on the classpath, run `json.JsonDotnetCrossCheckMain --codec-dll "$DLL"` and `pack.PackDotnetCrossCheckMain "$DLL"` under `io.github.izuloom.korda.signalr.internal.wire` against the locked Codec assembly. JSON passed 20 Java-to-.NET and 17 reverse cases plus 3 negative controls. MessagePack passed 16 bidirectional cases plus 4 negative controls. The two SR-C02 JVM modes gave the same bytes and rejections with combined digest `65c76b4f9c951fdbf0d3684c609d007014c6668d66a6e9655f0b696290288447`. The deny-unsafe process emitted no diagnostics.
* The [SR-G02](../../../../docs/signalr/acceptance/qualification.md) warmup succeeded. One offline `:signalr-lab:prepareRun` attempt per revision (`c69de0f`, then `4432456`) stopped at `:signalr-spring:verifyBytecode` with zero adapter classes. Neither attempt created a candidate directory or published either package. After SR-MVC supplies the adapter and the runtime is assembled, SR-PACKAGE must repeat SR-G02 from a new clean revision and private run path. SR-ACCEPT still owns protocol replay against the sealed packages, live hosts and the 38 required groups. The Task-04 counts cover codec behavior only.

### Integration and next work

[Korda PR 64](https://github.com/IzuLoom/Korda/pull/64) passed [PR verification](https://github.com/IzuLoom/Korda/actions/runs/50477330844) and merged into `SignalR` at [`e635e937b846855a9020dc671686841173d6fcf9`](https://github.com/IzuLoom/Korda/commit/e635e937b846855a9020dc671686841173d6fcf9). The [merge-event run](https://github.com/IzuLoom/Korda/actions/runs/50477612935) checked out that commit for scope selection and the SignalR core job. The core build, SignalR gate, security jobs and `CI / Verification` passed. A local repeat of `:signalr:checkAll`, the two JVM modes and both .NET checks on the merged revision produced the same core JAR and results.

Continue from this merge with SR-HTTP, SR-ACK, SR-HUB and SR-MVC. Both codecs still need one defensive copy from `HubValue.Binary.value()` before they can measure a binary payload. Any change to that API belongs to SR-API and requires contract review.

## Task-05 · SR-HTTP, SR-ACK and SR-HUB

- **Owner, branches, and revisions**:
  - Owner: `deku2026`. Korda base before Task-05: `e635e937b846855a9020dc671686841173d6fcf9` on `IzuLoom/Korda:SignalR`.
  - `IzuLoom/Korda` `task/SR-ACK`: initial delivery `f7cac15638ac03c4adb63b80895dc89bf9531bbd`, Phase 1 independent audit fix `d9c93a0ba3909d8f9b0b170be48d788c9e87a301` (7 files strictly inside `modules/signalr/src/{main,test}/java/io/github/izuloom/korda/signalr/internal/runtime/replay/**`: `ReplayWindow`, `ReplayPump`, `ReplayException`, reference model, harness, and contract tests; audit fixed lock-free receipt/waiter settlement via `DeferredEffects`, `RejectedExecutionException` handling in `scheduleTimer` without `activeTimerCount` leak, and detached pending write drainage).
  - `IzuLoom/Korda` `task/SR-HTTP`: initial delivery `1e2ccc41b25c3e822f8a07f602fada60d230e08b`, Phase 1 audit fix `06624e6d77c931dc6cf0313f1326e8f621692815` (21 files strictly inside `modules/signalr/src/{main,test}/java/io/github/izuloom/korda/signalr/internal/transport/**`: `TransportEngine`, `ConnectionSlot`, `NegotiationCodec`, `SseMessageFormatter`, `EngineTimer`, transport seams, and HTTP-01..11 tests; audit fixed lock-free `writePlainResponse`/writable listeners/timer rejection callbacks, FIFO `WsEpoch.setIntakePaused` drain, `WsEpoch.onOpen` replacement `onFragment` gate, peer-close Hub Close suppression, and HTTP-11 promoted `queuedSuccessor` disconnect watcher + decoupled `immediateWinner` handoff).
  - `IzuLoom/Korda` `task/SR-HUB`: initial delivery `411e62aef08df6862f8a07f602fada60d230e08b`, Phase 1 audit fix `4736f486e8b87be5b70b4ae8d45bed1f4e1763d9` (18 files strictly inside `modules/signalr/src/{main,test}/java/io/github/izuloom/korda/signalr/internal/runtime/{routing,session}/**`: `HubDirectory`, `HubSession`, `ServerAssembly`, `UploadChannel`, `ServerStreamSubscriber`, `SessionReplayAdapter`, and RUN-01..16 + SR-C06 tests; audit fixed cached observation-only `ServerAssembly.shutdown()` stage identity, redacted `SessionHubCall.toString()` & `HubConnection.toString()`, provisional upload disposal on `BINDING` failure via `prevPhase`, and actor-deferred error close handoff on cross-thread ingress overflow and replay failure).
  - Joint integration PR branch `task/signalr-task-05-http-ack-hub`: head [`ba6e918d418cbbfd6b5cca2149939c46aa42bd7c`](https://github.com/IzuLoom/Korda/commit/ba6e918d418cbbfd6b5cca2149939c46aa42bd7c) (51 files changed vs `origin/SignalR`: merges `task/SR-ACK`, `task/SR-HTTP`, and `task/SR-HUB`, plus final `SR-API` facade wiring commit `ba6e918d418cbbfd6b5cca2149939c46aa42bd7c` wiring `ServerBackendBridge.DEFAULT_FACTORY` to `ServerAssembly::new`, retiring `DefaultServerBackend`, updating `SignalRServer.handle(Exchange)` Javadoc and `OptionsIdentityAudienceServerTest`, and adding `SignalRServerFacadeEndToEndTest` for `API-02` and `API-04`).
  - Integrated via [Korda PR 65](https://github.com/IzuLoom/Korda/pull/65) (`[signalr] Implement HTTP transports, stateful reconnect replay and Hub session runtime`) onto `IzuLoom/Korda:SignalR` at merge commit [`e640a5e09d1520dfd9993ffd8788e5b459f2b372`](https://github.com/IzuLoom/Korda/commit/e640a5e09d1520dfd9993ffd8788e5b459f2b372).
  - Bound to integrated Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea` ([SR-ARCH](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/architecture.md), [SR-API](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md), [SR-WIRE](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/wire.md), [SR-HTTP](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/transports.md), [SR-ACK](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/reconnect.md), [SR-RUN](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/runtime.md)).
- **CI verification**:
  - PR run [50484800019](https://github.com/IzuLoom/Korda/actions/runs/50484800019) on `ba6e918d418cbbfd6b5cca2149939c46aa42bd7c`: all 9 active checks (`Read PR scopes`, `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR gate`, `CodeQL`, `security / CodeQL (actions)`, `security / CodeQL (java-kotlin)`, `security / Dependency review`, `security / Secret scan`, and `CI / Verification`) succeeded.
  - Post-merge run [50485100941](https://github.com/IzuLoom/Korda/actions/runs/50485100941) checking out exact merge commit `e640a5e09d1520dfd9993ffd8788e5b459f2b372`: `Read PR scopes`, `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR gate`, security jobs, and `CI / Verification` all succeeded.
- **Environment and verified toolchains (Linux x64, isolated caches)**:
  - Temurin JDK `27.0.1.1+4`, Temurin JDK `25.0.5.1+2-LTS`, standalone Kotlin `2.5.0`, Gradle Wrapper `9.8.1`, .NET SDK `11.0.101` (`Microsoft.AspNetCore.App 11.0.1`, `Microsoft.NETCore.App 11.0.1`), Node `v24.23.0`, `actionlint 1.7.12`, `gitleaks 8.30.1`, and pinned upstream `dotnet/aspnetcore` `v11.0.1` @ `eaa350d1b3433cb72cdc1c80529274914e73374e`.
  - Gradle budget (`SR-G02`): `--no-daemon --max-workers=2 -Dorg.gradle.jvmargs="-Xmx1536m -XX:MaxMetaspaceSize=512m"`.
- **Reproduction commands and observed results**:
  - Focused [SR-C01 through SR-C05](../../../../docs/signalr/acceptance/runtime.md) selectors (`--offline --no-daemon --max-workers=2 --rerun-tasks --no-build-cache`, 0 skipped):
    - `SR-C01`: `./gradlew :signalr:test --tests 'io.github.izuloom.korda.signalr.internal.binding.*' --tests 'io.github.izuloom.korda.signalr.spi.*' :signalr:javadoc` (**PASS**: `41/41` across 9 test suites + `-Xdoclint:all -Werror` Javadoc).
    - `SR-C02`: `./gradlew :signalr:test --tests 'io.github.izuloom.korda.signalr.internal.wire.frame.*' --tests 'io.github.izuloom.korda.signalr.internal.wire.json.*' --tests 'io.github.izuloom.korda.signalr.internal.wire.pack.*'` (**PASS**: `54/54` across 13 test suites).
    - `SR-C03`: `./gradlew :signalr:test --tests 'io.github.izuloom.korda.signalr.internal.transport.*'` (**PASS**: `46/46` across 6 test suites).
    - `SR-C04`: `./gradlew :signalr:test --tests 'io.github.izuloom.korda.signalr.internal.runtime.session.*' --tests 'io.github.izuloom.korda.signalr.internal.runtime.routing.*'` (**PASS**: `36/36` across 6 test suites).
    - `SR-C05`: `./gradlew :signalr:test --tests 'io.github.izuloom.korda.signalr.internal.runtime.replay.*'` (**PASS**: `21/21` across 2 test suites).
  - Full offline Gradle suite:
    - `./gradlew --offline --no-daemon --max-workers=2 --no-build-cache --rerun-tasks :signalr:checkAll :signalr:assemble :signalr-spring:assemble :signalr-lab:verifyVectors :signalr-lab:check` (**PASS**): `modules/signalr` `198/198` JUnit tests (`0` skipped across 36 test suites), `tests/signalr` `8/8` inventory tests + `3` vector audits (`0` skipped), `BootstrapSelfCheck` `76/76`, `19` bootstrap classes at `71.0`, `checkMethodDocs` `2,068` core and `177` lab methods/constructors with `0` gaps, `:signalr:javadoc` `0` errors/warnings, `:signalr:verifyBytecode` `272` classes in `signalr-0-SNAPSHOT.jar` at `71.0` (`org.gradle.jvm.version=27`).
  - Cold-cache `SR-B02` clean checkout (`env -i` with empty `GRADLE_USER_HOME`, JDK 27 + Node only, no `UPSTREAM` or `dotnet`):
    - `node .github/ci/gradle.mjs --no-daemon --max-workers=2 --no-build-cache --rerun-tasks :signalr:checkAll` (**PASS**, `198/198`, `0` skipped).
    - Byte-identical `signalr-0-SNAPSHOT.jar` SHA-256 across warm and cold builds: `35ba747d87bea1bc03a50b5da57a4e587033cc4c0d2b1d85a231c6d34972019b`.
  - External packaged-JAR ABI, consumer, two-JVM, and `.NET 11.0.1` cross-checks against `signalr-0-SNAPSHOT.jar`:
    - `javap -public -s -v` audit: exact `40` public classes in `io.github.izuloom.korda.signalr` and `spi`, all version `71.0`, zero stray synthetic public classes.
    - External Java 27 (`javac -proc:none --release 27 -Werror`): compiled and executed `SR-API` `chat`/`requestName`/`announce` examples against real `SignalRServer.create(...)` (`JAVA_CONSUMER_OK: echo permitted=8 path=/chat`, all consumer classes `71.0`); all 5 negative Java misuse fixtures rejected non-zero.
    - External Kotlin 2.5.0 (`kotlinc -jvm-target 27 -Werror`): compiled and executed `chatExample` against real `SignalRServer.create(...)` on JDK 27 (`KOTLIN_CONSUMER_OK: echo permitted=8 path=/chat`, all consumer classes `71.0`); negative return-type mismatch fixture rejected non-zero.
    - Two-JVM `SR-C02` parity (default JDK 27 vs `--sun-misc-unsafe-memory-access=deny -Dmsgpack.universal-buffer=true`): `JsonTwoJvmTokenTest` identical digest `78d71e33706950edc2aec373b4148eb3968f45b78b1b4de7ce60ab41031c7c2e`; `PackTwoJvmProbeMain` byte-identical across all 16 `F01–F16` + complex + 8 rejection controls with `PROP_MUTATED=false`, default stderr `545` bytes, deny-unsafe universal-buffer stderr `0` bytes.
    - `SR-P01` source stage verify (`dotnet run --project Codec/Codec.csproj --no-restore -- verify --source "$UPSTREAM" --inventory ../vectors`): **PASS** (`verifiedSourceBlobs=28`, `upstream_roster_total=579`, `inventoryDigest=43b1e28fc03735590b68a3c7bc2c47b65f0436d83183de08180fed7567edc908`).
    - Live `.NET 11.0.1` cross-reader checks: `JsonDotnetCrossCheckMain` (`PASS javaToDotnet=20 dotnetToJava=17 corruptedControlsRejected=3`), `PackDotnetCrossCheckMain` (`PASS bidirectionalCases=16 corruptionControls=4`).
  - Disposable loopback live wire interop probe (compiled outside `Korda` against packaged `signalr-0-SNAPSHOT.jar` hosting `SR-I01` routes via `SignalRServer.create(...)` over real loopback TCP HTTP/1.1 + RFC 6455 WebSocket):
    - `lab.raw.RawPeerCli --mode live`: **PASS** (`58/58` checks across all 8 suites — `SR-P02/SR-P03` 13, `SR-P07` 12, `SR-P08` 9, `SR-P09` 11, `SR-I04-raw` 3, `SR-I06-raw` 4, `SR-I07-raw` 2, `SR-P10-live` 4 live WS stateful reconnect replacement replay; `23` observations, stream SHA-256 `197a7067a1e72300a55117c2e9a57dac8a2ef9a725af2da4669b2c0dbe35b178`).
    - Official Microsoft `.NET 11.0.1` `Driver` smoke (`Microsoft.AspNetCore.SignalR.Client 11.0.1`): **PASS** (`8/8` — `SR-I02-forced` `5/5` across `WebSockets-json`, `WebSockets-messagepack`, `ServerSentEvents-json`, `LongPolling-json`, `LongPolling-messagepack`; `SR-I02-direct-ws` `2/2`; `SR-I02-negative-sse-msgpack` `1/1`).
  - Build logic and CI checks: JDK 25 `./gradlew --offline --no-daemon --max-workers=2 -p build-logic test` (**PASS**), `node --test .github/ci/*.test.mjs` (`29` pass / `0` fail / `1` pwsh-only skip locally), `node .github/ci/docs.mjs` (**PASS**), 4-module `node .github/ci/title.mjs --check-tasks` (**PASS**), `actionlint 1.7.12` (`0` errors), `gitleaks 8.30.1` (`156` commits scanned, `0` leaks).
- **Evidence limitations, remaining work, and next runnable units**:
  - `SR-HTTP`, `SR-ACK`, `SR-HUB`, and `SR-API` final facade wiring complete the standalone `:signalr` core runtime (`SignalRServer` now runs end-to-end over `ServerAssembly`). The loopback probe above is a disposable non-shipping test harness and does not substitute for the Spring hosts or sealed two-package qualification.
  - Spring MVC/Boot adapters and runnable hosts (`SR-MVC`, `SR-HOST`), sealed two-package Maven publication (`SR-PACKAGE`), full official `.NET` + TypeScript multi-host acceptance (`SR-ACCEPT`, including `SR-C06` sustained workload and `SR-I01..SR-I11` full matrix), and optional Native Image (`SR-NATIVE`) remain unexecuted; no product release or full qualification is claimed.
  - `implementation_authorized` remains `false` and contract `status` remains `candidate`.
  - Next runnable units against `IzuLoom/Korda:SignalR` @ `e640a5e09d1520dfd9993ffd8788e5b459f2b372`: `SR-MVC`, followed by `SR-HOST`, `SR-PACKAGE`, `SR-ACCEPT`, and optional `SR-NATIVE`.

## Task-05 review · SR-HTTP, SR-ACK and SR-HUB

`deku2026` reviewed [Korda PR 65](https://github.com/IzuLoom/Korda/pull/65) at `e640a5e09d1520dfd9993ffd8788e5b459f2b372` on `SignalR`. The follow-up [Korda PR 66](https://github.com/IzuLoom/Korda/pull/66) and this handoff use `task/SR-HTTP-SR-ACK-SR-HUB-review` in both repositories. Design remains pinned to `d16fe4fe38708b95a9270cee854c8828fc9cceea`.

### Reproduced differences

* SR-HTTP (`ca7f7ce`). Shutdown could finish during identifier generation or wait forever for a pending WebSocket upgrade. A delayed open could revive a detached connection at 15 seconds. The engine now tracks admissions through retirement, aborts pending upgrades and rechecks the deadline when the socket opens. A rejected reservation timer returns an empty 500 instead of advertising an unusable connection.
* SR-HUB (`ce91dcc`) and SR-HTTP. The first invocation after an approved renewal saw the old 2030 expiry instead of 2031. The new epoch now precedes identity publication and the first input waits for that publication. A queued detach formerly discarded the replacement's Sequence and first call. The session now discards only retired input and orders writer outcomes with detach. A second transport loss during the Sequence flush leaves the session available for another replacement.
* SR-ACK (`5e5b3de`, `576d7cb`). A late Ack evicted unsent data during detach. A receipt callback could retire the writer before its next replay send. Timer rejection left a write outstanding. Regression tests check byte retention, lease release and seven progress events at 4,999, 5,000 and 5,001 ms before the scheduler delivers a delayed alarm.
* SR-HUB (`1cb811d`). A reserved frame allowed an item before the publisher received demand. A second request could enter while the first was still running. The application worker now grants one unit immediately before requesting it and waits for the call to return before issuing another. Both codecs verify the event order, terminal result and credit release.

### Results on the reviewed head

Linux x64, Temurin `27.0.1.1+4`, Gradle Wrapper `9.8.1`, .NET SDK `11.0.101`, ASP.NET Core `11.0.1` at `eaa350d1b3433cb72cdc1c80529274914e73374e`, Node `24.23.0`. The [reviewed head](https://github.com/IzuLoom/Korda/commit/576d7cb84f7fe52d4267003d4a56490e056eb5b2) produced `signalr-0-SNAPSHOT.jar` with SHA-256 `52676fdf2d7fd6e8deba6450a63f76c8ba1623248563391a2ad7606682bdf4cc`.

* Run `./gradlew --offline --max-workers=2 --no-build-cache --rerun-tasks --parallel --continue :signalr:checkAll :signalr:assemble :signalr-spring:assemble :signalr-lab:verifyVectors :signalr-lab:check`. A local `JAVA_TOOL_OPTIONS` banner initially failed two clean-stderr assertions. Removing the environment override and rerunning the unchanged suite passed 219 core tests (SR-C01 through SR-C05 respectively 41, 54, 54, 43 and 27), 8 lab tests, 3 vector audits and 76 bootstrap controls with zero test skips. Javadoc, documentation for 2,088 core and 177 lab methods and constructors, and all 272 core class files at 71.0 passed.
* A disposable loopback Exchange bridge loaded that JAR. It exposed the actual Counted observations missing from the earlier bridge and implemented the stream and barrier fixtures. `lab.raw.RawPeerCli --mode live` passed 58/58 including SR-P10. With `--suite interop --case <id>`, the official .NET 11.0.1 driver passed 33/33 (SR-I02 forced pairs, direct WS, binary SSE rejection and SR-I03 through SR-I07). The TypeScript driver with SignalR 11.0.0 passed 11/11 across SR-I11 default duplex, client results and groups, and binary SSE rejection. With `lab.raw.LoopbackRelayCli`, the .NET SR-I09 cases passed 2/2 in JSON and MessagePack, and the TypeScript SR-I11 stateful WebSocket cases passed 4/4 on both `/lab` and `/testhub` in JSON and MessagePack.
* [SR-G02](../../../../docs/signalr/acceptance/qualification.md) warmup passed. One offline `:signalr-lab:prepareRun` on this revision stopped at `:signalr-spring:verifyBytecode` with zero adapter classes. No candidate directory or publications were created. SR-MVC owns the missing adapter. SR-PACKAGE must repeat SR-G02 with a new revision and an unused run path after SR-MVC. SR-PACKAGE also owns the sealed consumers. SR-HOST and SR-ACCEPT still own the MVC and Boot runs, sustained load and the final verdict on all 38 required groups. No release qualification is claimed.

### Integration and independent checks

[Korda PR 66](https://github.com/IzuLoom/Korda/pull/66) passed [PR verification](https://github.com/IzuLoom/Korda/actions/runs/50487988825) and merged to `SignalR` at [`a0afb340cf022736614e6a926bb925e32eb55e5c`](https://github.com/IzuLoom/Korda/commit/a0afb340cf022736614e6a926bb925e32eb55e5c). Its tree matches the reviewed head. An empty Gradle home on the head and a repeat of `:signalr:checkAll :signalr:assemble` on the merge both passed 219/219 and reproduced the same core JAR SHA-256. Use `node .github/ci/gradle.mjs --no-daemon --max-workers=2 --no-build-cache --rerun-tasks :signalr:checkAll` for the cold check.

On the merge, the independent Java 27 and Kotlin 2.5.0 JVM 27 examples ran against the assembled core JAR. Five Java and one Kotlin negative compilations failed as expected. The [SR-P01](../../../../docs/signalr/acceptance/protocol.md) source inventory verified 28 blobs and 579 rows. From the Korda root, `JsonDotnetCrossCheckMain --codec-dll "$DLL"` passed 20 Java-to-.NET and 17 reverse cases plus three negative controls. `PackDotnetCrossCheckMain "$DLL"` passed 16 bidirectional cases and four negative controls. Use the locked Codec assembly as `DLL` and include the core JAR, runtime dependencies and compiled test classes on the classpath.

Repeating the loopback runs on the merged JAR passed 58 raw checks, 35 .NET cases and 15 TypeScript cases, including all six stateful WS cases. For recovery, start the relay with the host's loopback URI as `--upstream`. Use the relay URI as `--base-url` and the corresponding `--control-url` and `--relay-control-url` with the spawned host PID and challenge. Select `SR-I09` for .NET and `SR-I11-stateful-ws-lab` and `SR-I11-stateful-ws-testhub` for TypeScript. The bridge is local test scaffolding. Repeat these cases against both SR-HOST applications during SR-ACCEPT.

The [merge-event run](https://github.com/IzuLoom/Korda/actions/runs/50488250916) checked out `a0afb340cf022736614e6a926bb925e32eb55e5c` in both scope selection and the SignalR core job. Core, the SignalR gate, the selected security jobs and `CI / Verification` passed. Continue with SR-MVC from this merge.

## Task-06 · SR-MVC and SR-HOST

- **Owner, branches, and revisions**:
  - Owner: `deku2026`. Korda base before Task-06: `a0afb340cf022736614e6a926bb925e32eb55e5c` on `IzuLoom/Korda:SignalR`.
  - `IzuLoom/Korda` `task/SR-MVC`: initial delivery `3e0a08e770c44b157a936a4a5e446b9aa9749eb4`, independent audit fix `8eadf1b47aa73889c43603b16a7a9f78ac721aa5` (20 files strictly under `modules/signalr-spring/src/**`, zero Markdown, zero build/lock edits; exact 4 public types in `io.github.izuloom.korda.signalr.spring`, package-private `@Bean` methods, `AutoConfiguration.imports`, Boot isolated to `SignalRAutoConfiguration`, `jakarta.websocket.*` isolated to `JakartaUpgrade`, zero `signalr.internal.*` imports; audit fixed `ServletExchange` `onWritePossible()` lost-wakeup race and `JakartaUpgrade` `scheduleCloseHandshake` lock/handler ordering).
  - `IzuLoom/Korda` `task/SR-HOST`: initial delivery `e6d9c206a295d6e6aa11f164bd056267d1b642c2`, Phase 2 audit & live-driver fix `2260ae8a04ba1ba819cb8ba6fb1547d5e112c3a9`, final multi-recipient fan-out fix `5af98216afaace668a4fe7a98a09b2ab2676d541` (49 files strictly under `tests/signalr/spring-host/**` and `tests/signalr/src/test/java/lab/host/**`, zero Markdown, zero direct `korda:signalr` dependency, zero substitution/mavenLocal, zero Boot classes in `mvc`, strict `gradle.lockfile` and `verification-metadata.xml` in both hosts; final fix wrapped `authRefreshHub.SendToUser`, `labHub.Publish`, and `lab2Hub.Publish` with documented `fanOutSend` absorbing per-peer `HubFailure.Code.DISCONNECTED` while caller remains open).
  - Joint integration PR branch `task/signalr-task-06-mvc-host`: head [`a95cd95e49b6d60eab79f29c3aefad2bc75f0f37`](https://github.com/IzuLoom/Korda/commit/a95cd95e49b6d60eab79f29c3aefad2bc75f0f37) (70 files changed vs `origin/SignalR`: merges `task/SR-MVC` and `task/SR-HOST`, plus `SR-CI` progressive activation in `.github/ci/scopes.json` adding `"signalr-spring": { "srCore": true, "srSpring": true }` and setting `"all": ["mxc-all", "signalr-spring", "doc"]`).
  - Integrated via [Korda PR 67](https://github.com/IzuLoom/Korda/pull/67) (`[ci][build][signalr-spring] Implement Spring MVC/Boot adapter and standalone acceptance hosts`) onto `IzuLoom/Korda:SignalR` at merge commit [`07d2040ba5e5031df284f0a0ce6d7efdebc8a643`](https://github.com/IzuLoom/Korda/commit/07d2040ba5e5031df284f0a0ce6d7efdebc8a643).
  - Bound to integrated Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea` ([SR-SPRING](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/spring.md), [SR-API](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md), [SR-HTTP](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/transports.md), [SR-LAB](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/lab.md)).
- **CI verification**:
  - PR run [50503019289](https://github.com/IzuLoom/Korda/actions/runs/50503019289) on `a95cd95e49b6d60eab79f29c3aefad2bc75f0f37`: all 11 selected checks (`Read PR scopes`, `Check CI`, `Check shared Gradle build logic`, `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR Spring adapter (ubuntu-24.04)`, `SignalR / SignalR gate`, `CodeQL`, `security / CodeQL (actions)`, `security / CodeQL (java-kotlin)`, `security / Dependency review`, `security / Secret scan`, and `CI / Verification`) succeeded.
  - Post-merge run [50503375330](https://github.com/IzuLoom/Korda/actions/runs/50503375330) validating merge commit `07d2040ba5e5031df284f0a0ce6d7efdebc8a643`: all selected jobs (`SignalR / SignalR core`, `SignalR / SignalR Spring adapter`, `SignalR / SignalR gate`, `Check CI`, `Check shared Gradle build logic`, security checks, and `CI / Verification`) succeeded.
- **Environment and pinned toolchains (Linux x64, isolated caches)**:
  - Temurin JDK `27.0.1.1+4`, Temurin JDK `25.0.5.1+2-LTS`, Gradle Wrapper `9.8.1`, .NET SDK `11.0.101` (`Microsoft.AspNetCore.App 11.0.1`, `Microsoft.NETCore.App 11.0.1`), Node `v24.23.0` (`npm 11.21.3`), `actionlint 1.7.12`, `gitleaks 8.30.1`, and pinned upstream `dotnet/aspnetcore` `v11.0.1` @ `eaa350d1b3433cb72cdc1c80529274914e73374e`.
  - Gradle budget (`SR-G02`): `--no-daemon --max-workers=2 -Dorg.gradle.jvmargs="-Xmx1536m -XX:MaxMetaspaceSize=512m"` with `JAVA_TOOL_OPTIONS`, `_JAVA_OPTIONS`, and `JDK_JAVA_OPTIONS` unset.
- **Reproduction commands and observed results (clean HEAD `a95cd95e49b6d60eab79f29c3aefad2bc75f0f37`)**:
  - Full Gradle battery: `node .github/ci/gradle.mjs --no-daemon --max-workers=2 -Dorg.gradle.jvmargs="-Xmx1536m -XX:MaxMetaspaceSize=512m" --no-build-cache --rerun-tasks :signalr:checkAll :signalr-spring:checkAll :signalr:assemble :signalr-spring:assemble :signalr-lab:warmInputs :signalr-lab:check :signalr-lab:verifyVectors` (**PASS**, 0 skipped):
    - `:signalr`: `219/219` tests across 37 suites, `2,088/2,088` documented methods, `272/272` classes at bytecode `71.0`, strict Javadoc PASS.
    - `:signalr-spring`: `25/25` tests across 5 suites (covering `SPR-01`, `SPR-02`, `SPR-03`, `SPR-05` on real Tomcat 11.0.27), `405/405` documented methods, `34/34` classes at bytecode `71.0`, strict Javadoc PASS.
    - `:signalr-lab`: `11/11` tests (`HostSelfChecksTest` + vector inventory), `76/76` `BootstrapSelfCheck`, `19/19` bootstrap classes at `71.0`, `274/274` lab method docs (`464/464` standalone `spring-host` method docs), `:signalr-lab:verifyVectors` `3/3` PASS.
  - Cold-cache `SR-B02` (`env -i` with empty `GRADLE_USER_HOME`, JDK 27 + Node only, no `UPSTREAM` or `dotnet`): `node .github/ci/gradle.mjs --no-daemon --max-workers=2 -Dorg.gradle.jvmargs="-Xmx1536m -XX:MaxMetaspaceSize=512m" --no-build-cache --rerun-tasks :signalr:checkAll :signalr-spring:checkAll` (**PASS**, byte-identical JAR SHA-256 digests with warm and sealed outputs).
  - Build logic and CI checks: JDK 25 `./gradlew --no-daemon --max-workers=2 -p build-logic test --rerun-tasks` (**PASS**), `node --test .github/ci/*.test.mjs` (`29` pass / `0` fail / `1` pwsh-only skip locally), `node .github/ci/docs.mjs` (**PASS**), 4-module `node .github/ci/title.mjs --check-tasks` (**PASS**), `actionlint` (`0` errors), `gitleaks detect --source . -v` (`175` commits scanned, `0` leaks).
- **Sealed two-package candidate publication and `:signalr-lab:hostTest` / `:signalr-lab:verifyVectors`**:
  - Offline publication (`./gradlew --no-daemon --offline --max-workers=2 -Dorg.gradle.jvmargs="-Xmx1536m -XX:MaxMetaspaceSize=512m" :signalr-lab:prepareRun "-PsrRun=$RUN" --no-build-cache --rerun-tasks`): **PASS** (`runId=5ba0f68b-779d-481e-856c-4617fe30537a`, `files=60`, `version=0.1.0-sr.a95cd95e49b6d60eab79f29c3aefad2bc75f0f37`, `manifestSha256=39877e35b32119589f604d340278bb355b6c1480b0020a3882972a9629d26754`, `fixtures=f751e61a6121d984b339b9ee65844a15c9fd5dd33b72d83f9249a91f8c7e46fd`, `locks=b0f5b7b152487505514a2bbba80f2a1fa62d29d147faed61ec5cae4d5f303a16`).
  - Parallel execution (`./gradlew --no-daemon --max-workers=2 -Dorg.gradle.jvmargs="-Xmx1536m -XX:MaxMetaspaceSize=512m" :signalr-lab:hostTest "-PsrRun=$RUN" :signalr-lab:verifyVectors "-PsrRun=$RUN" --parallel --continue --no-build-cache --rerun-tasks`): **PASS** with clean `kordaRoot`:
    - `hostTest` attempt `9b62ed5c-f9c6-4b63-83eb-118aadcf67ad`: schema-1 `receipt.json` `PASS` (`receipt.sha256` `58018660d5e7d9a0fa285cfa0c056e55e6e2b9102cda462cc81348b4a063c8f2`).
    - `verifyVectors` attempt `3aaf97e3-c3f8-4196-96a4-7f7021229918`: schema-1 `receipt.json` `PASS` (`receipt.sha256` `6e1c90a8284b3661ee3a02fc32b4e1e1e642715f02c2e07f6b09a79711fe220b`).

| Sealed coordinate (`0.1.0-sr.a95cd95e49b6d60eab79f29c3aefad2bc75f0f37`) | Bytes | SHA-256 |
| --- | ---: | --- |
| `io.github.izuloom.korda:signalr` `.jar` | 521,390 | `52676fdf2d7fd6e8deba6450a63f76c8ba1623248563391a2ad7606682bdf4cc` |
| `io.github.izuloom.korda:signalr` `-sources.jar` | 262,745 | `f1b7bfe122367e12edfec6e46d435dc216c0a1558122f4169bcce3621c505c2b` |
| `io.github.izuloom.korda:signalr` `-javadoc.jar` | 4,281,584 | `6eb8a0c6ab74a6a610a1c961e5df8a995b6654b79008529a421b6a42880703b3` |
| `io.github.izuloom.korda:signalr` `.pom` | 1,947 | `f9838f78ba926cd687381bc932af3b12606fc444add37899be77dfdfa36c0d70` |
| `io.github.izuloom.korda:signalr` `.module` | 4,203 | `78d23282a302f32454901f027f4082d757377acc442cf1a5460994b8fddf53f3` |
| `io.github.izuloom.korda:signalr-spring` `.jar` | 96,822 | `fcbecf8cac040ba776e147dac455efef062ddec23fd964a9d6f78e61a54d1fa2` |
| `io.github.izuloom.korda:signalr-spring` `-sources.jar` | 53,479 | `4192b7ddc07e701f2ce04cf9e1f878c5b78efcc04efeba12d7e87ff334788629` |
| `io.github.izuloom.korda:signalr-spring` `-javadoc.jar` | 4,122,361 | `bf4496aa8a45a17c23db9132f7d3690a3bde1f437957c155fb4b243a2806a374` |
| `io.github.izuloom.korda:signalr-spring` `.pom` | 2,029 | `4bf2cf0166a56863b9a546179f3106c8fa271f46edb0468334c489c531dd79da` |
| `io.github.izuloom.korda:signalr-spring` `.module` | 4,723 | `c05f4fc1eb9269a50227a48dca2a1053c96af984aed5c927e5b18e3d51d1bb4f` |

- **Standalone full live interop runs against sealed `mvc` and `boot` hosts (all hosts exited cleanly `rc=0`)**:
  - Plain HTTP + `LoopbackRelayCli` for `RawPeerCli --mode live` and `.NET 11.0.1 Driver --suite all`; HTTPS (`--https-only --enable-query-token`) + TLS-terminating `LoopbackRelayCli` + `--ca-cert` for `TypeScript 11.0.0 Driver --suite all` (matching `@microsoft/signalr`'s `?access_token=` SSE transport under `SR-SPRING` TLS rules).

| Sealed host profile | Suite / driver | Result | JSONL rows | Observation SHA-256 |
| --- | --- | --- | ---: | --- |
| `mvc` (Spring MVC 7.1.0 + Tomcat 11.0.27) | `RawPeerCli --mode live` | `58/58` checks (8 suites) | 23 | `50ade79a58f4966beb12ceabbc1ca8a36367dec9389f68c5785ebd0150795c31` |
| `mvc` | `.NET 11.0.1 Driver --suite all` | `56/56` (`48/48` baseline + `8/8` negative) | 57 | `edf78457da587799a2ff5661f98deb25fa39886aa923d4c564d1c9dce896fcdc` |
| `mvc` (TLS + query token) | `TypeScript 11.0.0 Driver --suite all` | `39/39` (`30/30` baseline + `9/9` negative) | 140 | `927b482ead947dc5f89260af098ab46a8151ddf746516ba555d1bccefbdc2804` |
| `boot` (Spring Boot 4.2.0 + Tomcat 11.0.27) | `RawPeerCli --mode live` | `58/58` checks (8 suites) | 23 | `83e2af4883e89e094f456028010eef3af6228adc7f01b457224c051420064e6b` |
| `boot` | `.NET 11.0.1 Driver --suite all` | `56/56` (`48/48` baseline + `8/8` negative) | 57 | `0f3a944cf995f17454050a1861dd60e1e8a2047afe5a7fc7c362b5ac2db9f721` |
| `boot` (TLS + query token) | `TypeScript 11.0.0 Driver --suite all` | `39/39` (`30/30` baseline + `9/9` negative) | 140 | `b07e70a719ac0e5b4d307ad49fe47c533360ecf0e95dfe2d46652bc1f6026220` |

- **Evidence limitations, remaining work, and next runnable units**:
  - `SR-MVC` and `SR-HOST` deliver the Spring MVC/Boot adapter, external standalone `mvc`/`boot` acceptance hosts, and `:signalr-lab:hostTest` harness, and activate `signalr-spring` in `.github/ci/scopes.json`. `signalr-lab` and `signalr-all` remain dormant until their owners complete qualification wiring.
  - Final `SR-HOST` sign-off remains gated by `SR-PACKAGE` (independent sealed two-package publication/consumption audit and [SR-G02](../../../../docs/signalr/acceptance/qualification.md) packaging verification). Full 38-group qualification reconciliation, `SR-C06` sustained workload/stress runs, and final release verdict remain owned by `SR-ACCEPT`, and optional Native Image (`SR-S03`) remains owned by `SR-NATIVE`; no full qualification or release verdict is claimed here.
  - `implementation_authorized` remains `false` in Plan and contract `status` remains `candidate` in Design.
  - Next runnable units against `IzuLoom/Korda:SignalR` @ `07d2040ba5e5031df284f0a0ce6d7efdebc8a643`: `SR-PACKAGE`, followed by `SR-ACCEPT` and optional `SR-NATIVE`.

## Task-06 review · SR-MVC and SR-HOST

[Korda PR 68](https://github.com/IzuLoom/Korda/pull/68) merged into `SignalR` as [`ced94d01c514518bda201e6b247ad8c74a421a68`](https://github.com/IzuLoom/Korda/commit/ced94d01c514518bda201e6b247ad8c74a421a68). The [PR checks](https://github.com/IzuLoom/Korda/actions/runs/50513162985) and [merged-event rerun](https://github.com/IzuLoom/Korda/actions/runs/50513489142) both passed `CI / Verification`. The merged tree matches the tested head `58464e1ec1369a55e3240965c4707e4abd65091e`.

The [final candidate](#sr-driver-timing-fixes-and-final-task-06-candidate) passed the component checks and both Spring host matrices. It includes the related SR-DRIVER fixes. The preceding attempts below preserve the first discrepancies. SR-PACKAGE remains open and gates final SR-HOST sign-off.

`deku2026` reviewed [Korda PR 67](https://github.com/IzuLoom/Korda/pull/67) at `07d2040ba5e5031df284f0a0ce6d7efdebc8a643` and [Plan PR 54](https://github.com/IzuLoom/Korda-Plan/pull/54) at `d8bfdd238d3ab0176846b252bf530a015ebc293c`. Both follow-ups use `task/SR-MVC-SR-HOST-review` against `SignalR`. The integrated Design pin remains `d16fe4fe38708b95a9270cee854c8828fc9cceea`.

### Reproduced failures and corrections

- **SR-MVC** (`e843ace`, `a2ac71c`). When all I/O workers and queue slots were occupied, Tomcat returned 200 for a rejected opening SSE flush. The regression requires an empty 503 followed by a successful negotiation after capacity returns. Servlet operations retain the context until they return, recheck readiness against cancellation and preserve committed responses.
- **SR-MVC** (`2e2c6a5`, `cd79fd1`, `a003e2d`). An early container failure could leave a default 200 or an unresolved upgrade. A close could strand an in-flight send and a late callback could advance another send. The adapter now settles the upgrade, forwards aborts and retires writes once. Expiry of the five-second close grace releases waiters while preserving queued native disposal.
- **SR-MVC** (`06e5f25`, `1d0e34a`). A combined run denied the fixture's first WhoAmI invocation. Recomputing an expiry for each poll triggered three implicit refresh checks for the same credential. Stable fixture expirations fixed the race and the focused Tomcat test passed three consecutive runs. Nested template and wildcard routes ending in `/chat` now coexist with the hub. An exact nested `/chat/negotiate` still fails startup.
- **SR-HOST** (`4b2beb9`, `8aeae87`, `1ee3ed0`, `6142101`). Both hosts lost cancellation and disposal observations for tokens cancelled before listener registration. A single terminal decision now records the winning outcome. The host reader requires the intended failure for missing core and identity substitution controls. The earlier reader selected subsets of the official suites. It now executes both complete suites, checks the sealed vector digest and reconciles each observation against the run, attempt, profile and expected steps.

### Local verification

The [reviewed head](https://github.com/IzuLoom/Korda/commit/1d0e34a55fcc27fc6d12101271b931e230b9a4c0) ran on Linux x64 with Temurin `27.0.1.1+4`, Gradle `9.8.1`, .NET SDK `11.0.101`, ASP.NET Core `11.0.1` at `eaa350d1b3433cb72cdc1c80529274914e73374e` and Node `24.23.0`. From Korda, set `UPSTREAM` to that reference checkout and `RUN` to a fresh absolute manifest path.

```sh
node .github/ci/gradle.mjs --max-workers=3 --parallel --continue --no-build-cache --rerun-tasks :signalr:checkAll :signalr-spring:checkAll :signalr-lab:check :signalr-lab:warmInputs
./gradlew --offline --max-workers=3 :signalr-lab:prepareRun "-PsrRun=$RUN" --no-build-cache --rerun-tasks
./gradlew --max-workers=3 :signalr-lab:verifyVectors :signalr-lab:hostTest "-PsrRun=$RUN" --parallel --continue --no-build-cache --rerun-tasks
```

Core passed 219 tests, Spring passed 49 and the lab passed 15. All 76 bootstrap controls passed. Documentation audits covered 2,088 core, 443 Spring, 283 lab and 488 standalone host declarations with no gaps. Both library Javadocs passed.

The single offline publication sealed run `dd711c00-6145-4a27-9877-0846614f4d2b` with manifest SHA-256 `19a62811305d69f1a1547ea550402a8ca0ae67b91f6fc8cdfd3fcccaf8f68e4f`. Both artifacts use group `io.github.izuloom.korda` and version `0.1.0-sr.1d0e34a55fcc27fc6d12101271b931e230b9a4c0`.

| Artifact | Classes at 71.0 | Main JAR SHA-256 |
| --- | ---: | --- |
| `signalr` | 272 | `52676fdf2d7fd6e8deba6450a63f76c8ba1623248563391a2ad7606682bdf4cc` |
| `signalr-spring` | 34 | `efa80bda371a3a038717aae44fe7e6c50273bade0fbe3af7de2662be0664a19d` |

A clean checkout with empty Gradle and home directories passed both library checks and produced byte-identical main JARs. Both standalone consumers passed nine tests each on cold resolution. The three vector audits passed with receipt SHA-256 `553e0753a1ecb7f68f46ceec8acdae8b0ad790ffefa3b16d631c8e6e96dbba9a`.

### SR-HOST integration attempts and follow-up

Each revision used a new checkout, a fresh manifest and exactly one offline publication. The two main JAR hashes above stayed unchanged. The new changes are confined to fixtures and tests.

| Korda head | First discrepancy | Resolution |
| --- | --- | --- |
| `1d0e34a` | MVC passed 55/56 .NET cases. SR-I10 LongPolling JSON returned an unexpected invocation denial. | A delayed GET carrying the earlier scopes reproduced the denial when relative deadlines were rounded to the same second. Separate tests in both issuers reproduced the lost fraction. |
| `f91b02f` | On two CPUs MVC passed 56/56 .NET cases. One connection was still live at the five-second assertion. | The relay deliberately interrupts transports. Observe the 15-second inactive window plus the five-second SR-LAB allowance for those suites. Keep ordinary cleanup checks at five seconds and process shutdown at ten. Require a valid observation map and zero live connections. |

Two earlier two-CPU reference runs had timed out during the raw overlapping poll probe. The dedicated raw JVM now has two common-pool workers (`f91b02f`). Kestrel passed 58/58 raw checks, 56/56 .NET cases and 39/39 TypeScript cases. The reference used ASP.NET Core 11.0.1 with 28 pinned blobs and 579 vectors.

The [next candidate](https://github.com/IzuLoom/Korda/commit/d01a7d843bd26af58b09e564b08e450d5433c56b) adds explicit poll ordering tests (`7e557e9`), preserves the fractional part of relative lifetimes in the private Java fixture (`ce1f6bc`) and checks retirement after forced disconnects (`d01a7d8`). Explicit Unix deadlines still support equal-expiration policy checks. Neither the core refresh policy nor the official client code changed.

Repeat the warmup and one offline seal above with a new `RUN`, then start the readers from clean checkouts at the same head. For the two-CPU run, CPUs 2 and 3 were available.

```sh
taskset --cpu-list 2,3 ./gradlew --no-daemon --max-workers=2 :signalr-lab:verifyVectors :signalr-lab:hostTest "-PsrRun=$RUN" --parallel --continue --no-build-cache --rerun-tasks
./gradlew --offline --max-workers=2 :signalr-lab:packageTest "-PsrRun=$RUN" --no-build-cache --rerun-tasks
```

Run `ec38ff88-7eb7-479f-bfee-890a7d41f47a` has manifest SHA-256 `4de7d6999160e3b57812f4d69d1d01fa7df5295cbf68230d87db7ce907720365`. Both artifact families use `io.github.izuloom.korda` and version `0.1.0-sr.d01a7d843bd26af58b09e564b08e450d5433c56b`. The independent bytecode and cold JAR comparison passed again. The 219 core, 49 Spring and 15 lab tests, 76 bootstrap controls and 30 CI routing tests passed. The method audits covered 2,088 core, 443 Spring, 285 lab and 492 host declarations.

**External dependency** — The concurrent `packageTest` preflight rejected the missing `lab.packagecheck.*` test classes before an attempt could start. This is the SR-PACKAGE write scope. Its owner must supply the reader and independent consumers, then rerun both commands above against a fresh candidate. Final SR-HOST sign-off depends on SR-PACKAGE.

### SR-HOST attached poll lifetime

The `d01a7d8` run above passed the new delayed-poll checks on both profiles and all 56 MVC .NET cases. The live suite still failed with one active connection at 20 seconds. This attempt has no host PASS receipt.

A separate diagnostic sampled route counts once per second during the same client suite. One `/authRefreshHub` connection from the Long Polling MessagePack reconnect was still present at 103.9 seconds of observed life and was gone at the next sample. An attached poll has a 90-second wait **before** the 15-second inactive deadline. The earlier five- and twenty-second checks both missed this case. The independent Boot TypeScript diagnostic passed 39/39 and drained to zero.

[Revision 82b8380](https://github.com/IzuLoom/Korda/commit/82b8380df83dcba85a7d970a9bfc7fcbbb1b2d6c) applies the additional attached-poll budget only to the forced-cut routes `/authRefreshHub` and `/lab`. Ordinary cleanup retains the five-second check. Every live host must still reach zero and then exit within ten seconds. Separate host and relay processes run the clients concurrently. Failures from either client and both profiles are collected before the receipt decision.

The same commands with a new offline seal produced run `350bed24-4ce2-41a3-b84e-ab76ecc524eb`, version `0.1.0-sr.82b8380df83dcba85a7d970a9bfc7fcbbb1b2d6c`, manifest SHA-256 `d9be17df8fa8a4d4eef78809c4759a62793c1fc98d189b63d115ecf2a9bf3573`. The artifact group and both main JAR digests match the table above. The code change since `d01a7d8` affects only `HostQualificationTest.java`. The component checks and all 30 CI routing tests passed again. The lab method audit now covers 289 declarations. The parallel SR-PACKAGE preflight still reports no tests in `lab.packagecheck.*`.

### Independent consumption

Each Gradle host declared only the sealed adapter from Korda. MVC and Boot passed cold and offline checks with 11 tests each, including a run without Spring Security. The sealed vector reader passed three checks with receipt SHA-256 `d9af22353669515d892cf7ce17a5a494b99611d52bf8f83ddfa8fb7dd43c671c`.

A separate scratch Maven 3.10.2 project declared only `signalr-spring` from Korda. With the sealed file repository and an initially empty private cache, it ran `mvn -B -ntp -C -s settings.xml -Dmaven.repo.local=<private> -f pom.xml verify` and repeated with `-o` and fresh class output. Both runs passed 2/2 tests. The runtime code sources and SHA-256 values matched both main JARs, the core was transitive and plain MVC served a WebSocket JSON Echo with close code 1000 on Tomcat 11.0.27 without Boot. Missing core, corrupted adapter and unavailable version each failed in separate copies. The offline probe made zero requests to the mirror. All 60 sealed files remained unchanged. These supplemental checks leave the full SR-G01 consumer matrix with SR-PACKAGE.

### SR-HOST client scheduling

The concurrent attempt `e71215e7-b3fd-4df0-94fb-d48108566f8b` on `82b8380` retained two failures. MVC passed 58 raw checks and 39/39 TypeScript cases. Its .NET driver passed 55/56 and reported HTTP 404 during SR-I10 Long Polling JSON. Boot passed 58 raw checks and 56/56 .NET cases, including a poll that retired after about 96 seconds of observation. Its TypeScript driver passed 38/39 and reported an undefined handshake protocol after the SR-I11 SSE stop/start. No host receipt was issued.

In separate diagnostic trials, the affected .NET case passed three times. The TypeScript case passed twice and reproduced the same missing protocol once. The HTTP probe classifies POSTs after their responses, so the previous send can race the next negotiation. The .NET case arms a one-shot 502 and requests a relay reset with immediate reconnect enabled. The trace does not establish which request returned 404. The TypeScript host had already stopped before that 404. These diagnostic rows do not count as qualification results.

Two pairs on two processors also violated the SR-G02 CPU reserve. The scheduling regression failed at two processors and passed after [the reader change](https://github.com/IzuLoom/Korda/commit/846ac0c06b9ef169d14229af24296093c6060e55). The reader now runs one live pair at a time on two CPUs and permits two on three or more. Both suites still run, with the full roster, separate processes and identical checks. The change does not establish a cause for either client observation.

Revision `846ac0c06b9ef169d14229af24296093c6060e55` used the same commands on a fresh checkout and run `be7e3b49-c68b-426c-9908-bf6530ca27e2`. The manifest SHA-256 is `ba7636690cc571c2e25d8d58c101c96e47e31915b02c716a1a8dfd0a4bb65a96`. Both libraries have version `0.1.0-sr.846ac0c06b9ef169d14229af24296093c6060e55` and retain the group and main JAR hashes above. Core passed 219 tests, Spring passed 49, the lab passed 16 and the bootstrap checks passed 76. The lab audit now covers 291 declarations. The 30 CI routing tests passed. The 3/3 vector checks produced receipt SHA-256 `c6ab8cf76741840d39335376f164c26c92f6d71f5737e96fe66542fc730dfe0e`. The Maven cold, offline and three negative probes passed again. The concurrent package reader is still blocked at preflight by missing SR-PACKAGE classes.

The two-CPU run on `846ac0c` passed all six host tests. Both profiles passed 58/58 raw, 56/56 .NET and 39/39 TypeScript checks and reached zero active connections. Receipt SHA-256 `0ee71fd1a0e06d5d385abcfd79e7c5893cf1b8cf249353ebf76d5aa275c4b6dd`. The separate timing regressions below were still reproducible on the earlier clients.

### SR-DRIVER timing fixes and final Task-06 candidate

The follow-up also covers the two client probes exercised by SR-HOST. Regression commit `0a6a6c7` exposed both issues.

* In SR-I10 the old relay could inject a 502 and separately reset a different connection. Both long polling encodings failed the new sequencing assertion on the reference host. [The .NET driver](https://github.com/IzuLoom/Korda/commit/0a6fe39) holds a completed poll across each manual refresh and arms the next GET for exactly one 502. It checks that the fault precedes a fresh negotiation, that no second manual reset occurred and that the new connection ID differs. The targeted Kestrel run passed all five pairs.
* In SR-I11 the previous stop POST could finish after the next negotiation. Three Node regressions exposed a late response consuming the next handshake, a failed-send accounting error and acceptance of malformed first sends. [The TypeScript probe](https://github.com/IzuLoom/Korda/commit/58464e1ec1369a55e3240965c4707e4abd65091e) binds each send to its negotiated transport before awaiting HTTP. Only a successful response publishes a validated handshake. A resolved 503 still counts as a completed send. The private transport ID stays out of observations.

On isolated copies, run `npm ci --no-audit --no-fund`, `npm run check`, `npm run build` and `npm test` in `tests/signalr/ts`. Repeat `npm test` with `SR_DOTNET_DRIVER` pointing to the locked build's driver DLL. All ten Node checks and all seven shared CLI checks against .NET passed. The pinned reference self-check, Codec and Driver inventory verification passed. The full Kestrel runs below used separate hosts and relays and ended with zero active connections.

For Korda head `58464e1ec1369a55e3240965c4707e4abd65091e`, use the same warmup, single offline seal and reader commands above, with `taskset --cpu-list 0,1,4,5` on the host and vector invocation. This allowed two simultaneous client processes on separate JVM hosts. The previous two-CPU run exercised the single-pair limit. Use `--suite all --transport All --protocol all --seed 114514` for both official clients.

* Run `d3806e4b-e82e-4e31-b598-5c3ea6d46a3d` has manifest SHA-256 `99707a636966dc0b365367b48338bb9e26814872bc5dba4a9390de402e159f96`. Artifacts `io.github.izuloom.korda:signalr` and `io.github.izuloom.korda:signalr-spring` use version `0.1.0-sr.58464e1ec1369a55e3240965c4707e4abd65091e` and the main JAR hashes in the first table. Cold JARs and the four Spring public signatures matched.
* Core 219/219, Spring 49/49, lab 16/16, bootstrap 76/76, CI routing 30/30 and all documentation checks passed. Both independent Maven runs passed 2/2 and the three invalid input probes failed as intended. The vector receipt SHA-256 is `a0f3e9294bf732d5de2b986ec08f1d351e75fcf3acac9c8e0ecdaed0a67e5d47`.
* Each Gradle consumer passed 11/11 cold and offline. Both missing-core copies failed for the correct sealed JAR. The host reader passed 6/6 without skips. Its receipt SHA-256 is `0a30b660c0b07859c2da86f2be308500150a4a2f4d103f650e853fb018951512`. The final client runs drained to zero in at most 12.6 seconds. Process shutdown passed its separate ten-second deadline.

| Profile | Peer | Passed | JSONL rows | Observation SHA-256 |
| --- | --- | ---: | ---: | --- |
| kestrel | Raw | 58/58 | 23 | `8cc8d3498abf64a0e51c22739750382529eff9cac1eb4ab057224706b0fff0e7` |
| kestrel | .NET | 56/56 | 57 | `d16f3f0250d4cefdec5e3e29e2e0732986af4fd16d48b6405ea273f243e1f63a` |
| kestrel | TypeScript TLS | 39/39 | 140 | `da37f79870f0e2ac5b1bca2e4dbe0e569dfa43648e68208c5a3ed644e0daa7a8` |
| mvc | Raw | 58/58 | 23 | `04376fdac5057f619769bda022afb51ff4f1ce14e83eb47ab3da333e7a70972a` |
| mvc | .NET | 56/56 | 57 | `253e8e386e8e164930c7519e5796c649b94679f330faea6142784b1505e57bde` |
| mvc | TypeScript TLS | 39/39 | 140 | `a6b32f6fd3e70a3f954838e159dc2d347e50f9c142f243b88750cd770b36afed` |
| boot | Raw | 58/58 | 23 | `c52a5e51d98110ffb5d19780afd5711f3240f62cc9c2acb104e1fcacbdf4abc0` |
| boot | .NET | 56/56 | 57 | `3cff6338f839660610a3d74500be18ec37cf62b04a6ab1a5e574b791ca8ab887` |
| boot | TypeScript TLS | 39/39 | 140 | `d383a26ebeed7800396054c2ea6cf3c01c2d36d8b0954c930ec7bb3a931d250f` |

Comparison uses case, variant and step in recorded order. Run and attempt IDs, profile names and elapsed times vary. On both Java hosts all .NET rows agreed on the remaining fields. TypeScript agreed apart from the five SR-I11 upload-error labels. The same invocation failed on all three hosts. The client classifier recognizes the Kestrel wording as `HubException` and treats the SR-RUN text `Hub invocation failed.` as `Error`. Retain the original labels for SR-ACCEPT.

The first raw payload difference was the SR-P02 Unicode completion. Encoding the same moon character literally or as a JSON surrogate pair reproduced the Java and Kestrel digests respectively. The two SR-P03 handshakes at versions 0 and −1 returned the stricter Java errors while Kestrel accepted them. The SR-P10 connection ID varied across hosts. The probe verified the same ID and exact replay bytes within each session.

**Remaining work** — SR-PACKAGE must provide the missing `lab.packagecheck.*` tests and complete SR-G01 before final SR-HOST sign-off. SR-ACCEPT owns full comparison, pressure tests and the 38-group decision. The active `[signalr-spring]` CI selector checks the core and adapter. Client and host results above are local. Plan authorization metadata and Design status are unchanged.


## Task-07 · SR-PACKAGE

- **Owner, branches, and revisions**:
  - Owner: `deku2026`. Korda base before Task-07: `ced94d01c514518bda201e6b247ad8c74a421a68` on `IzuLoom/Korda:SignalR`.
  - `IzuLoom/Korda` `task/SR-PACKAGE`:
    - Red baseline commit `5a2b46d3b70201548c10b65c281e80efc66e7c05` (3 files in `lab.stage` and `lab.packagecheck`, 6/6 expected initial failures while passing `checkMethodDocs` and 71.0 bytecode checks).
    - Full implementation commit `60f3e3b4aaa708982aa2185b08654df1822c724e` (28 files strictly within `SR-PACKAGE` write scopes: `tests/signalr/src/main/java/lab/stage/**`, `tests/signalr/src/test/java/lab/packagecheck/**`, `tests/signalr/consumers/{core-maven,adapter-maven,core-gradle,adapter-gradle,kotlin}/**`; zero Markdown files, zero edits outside write scopes, zero Kotlin in `modules/signalr` or `modules/signalr-spring`).
    - First discrepancy and fix commits `6ad39534db001c7c088416aadd568eb3bd9dc0b3` and `a24e85a3da5e49b87c194914eab63320c9b871fc`: in `PackageQualificationTest.verifyDisposableTamperAndDescriptorMutationRejections`, Maven's fallback retries after `sealed` checksum/missing-JAR failures legitimately hit the run-private loopback `PackageCentralMirror` (`127.0.0.1`) and were intercepted with HTTP `403` before forwarding (`0` requests forwarded upstream). Added distinct `kordaExternalRequestCount()` (loopback 403 denials) and `kordaUpstreamForwardedCount()` (`0` throughout), verified `0` loopback hits across all positive consumer runs, verified Gradle `exclusiveContent` sends `0` Korda requests even to the loopback mirror during missing-JAR controls, and enforced exact failure-cause diagnostic fragments across all Maven and Gradle negative controls.
  - Integrated via [Korda PR 69](https://github.com/IzuLoom/Korda/pull/69) (`[build][signalr-spring] Implement SR-PACKAGE stage verification and independent consumers`) onto `IzuLoom/Korda:SignalR` at merge commit [`501b083f101b61bd333d8948cd4ab1285ce268d4`](https://github.com/IzuLoom/Korda/commit/501b083f101b61bd333d8948cd4ab1285ce268d4).
  - Bound to integrated Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea` ([SR-ARCH](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/architecture.md), [SR-SPRING](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/spring.md), [SR-API](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md), [SR-LAB](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/lab.md)) and validated against [SR-B02](../../../../docs/signalr/acceptance/build.md) and [SR-G01](../../../../docs/signalr/acceptance/qualification.md).
- **CI verification**:
  - PR run [50520921795](https://github.com/IzuLoom/Korda/actions/runs/50520921795) on `a24e85a3da5e49b87c194914eab63320c9b871fc`: all 11 selected checks (`Read PR scopes`, `Check shared Gradle build logic`, `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR Spring adapter (ubuntu-24.04)`, `SignalR / SignalR gate`, `CodeQL`, `security / CodeQL (actions)`, `security / CodeQL (java-kotlin)`, `security / Dependency review`, `security / Secret scan`, and `CI / Verification`) succeeded.
  - Post-merge run [50521298741](https://github.com/IzuLoom/Korda/actions/runs/50521298741) validating exact merge commit `501b083f101b61bd333d8948cd4ab1285ce268d4`: all 10 active jobs and `CI / Verification` succeeded.
- **Environment and pinned toolchains (Linux x64, isolated caches)**:
  - Temurin JDK `27.0.1.1+4` (SHA-256 `005e57ee860978acfeeff1be2b30f770664fe2b941e9b803c61c76992086d107`), Temurin JDK `25.0.5.1+2-LTS` (for `build-logic test`, SHA-256 `760f91b22c3efc9bd1b64ff950598231be82928cc807e30691a0e7a2995a62c0`), Gradle Wrapper `9.8.1`, Apache Maven `3.10.2` (SHA-256 `7d69999d218e025cf1c14691ba748a09706e47999bd505009403cef9d757c2df` verified against `gradle/libs.versions.toml`), Kotlin compiler `2.5.0` (`kotlin-compiler-2.5.0.jar` SHA-256 `44a42f73196008f43d58e64b66899bf5eec932108d21b7c09f78064991c44348`, `kotlin-stdlib-2.5.0.jar` SHA-256 `6163cdd7e635d01bf9f0329f9b4e7f67bb46454497c235e82d129fee470183a7`), .NET SDK `11.0.101` (`Microsoft.AspNetCore.App 11.0.1`, `Microsoft.NETCore.App 11.0.1`), Node `v24.23.0`, `actionlint 1.7.12`, `gitleaks 8.30.1`, and pinned upstream `dotnet/aspnetcore` `v11.0.1` @ `eaa350d1b3433cb72cdc1c80529274914e73374e`.
- **Reproduction commands and local results**:
  - Full module, lab, build-logic, and CI checks on `a24e85a3da5e49b87c194914eab63320c9b871fc`:
    - `node .github/ci/gradle.mjs --no-daemon --max-workers=3 -Dorg.gradle.jvmargs="-Xmx1536m -XX:MaxMetaspaceSize=512m" --parallel --continue --no-build-cache --rerun-tasks :signalr:checkAll :signalr-spring:checkAll :signalr-lab:check :signalr-lab:warmInputs`: **PASS** (`checkMethodDocs`: 2,088 core, 443 Spring, 421 lab, 194 consumer declarations with 0 gaps; strict private `javadoc --release 27 -Xdoclint:all -Werror -private` PASS; `BootstrapSelfCheck` 76/76 PASS; `StageManifestAndVerifierTest` 11/11 PASS; `ConsumerLayoutSelfCheckTest` 4/4 PASS).
    - JDK 25 `./gradlew --no-daemon --max-workers=2 -p build-logic test --rerun-tasks`, 4-module `node .github/ci/title.mjs --check-tasks`, `node --test .github/ci/*.test.mjs` (`29` pass / `0` fail / `1` pwsh-only skip), `node .github/ci/docs.mjs`, `actionlint` (`0` errors), `gitleaks detect --source . -v` (`209` commits scanned, `0` leaks): **PASS**.
  - Pre-merge joint qualification on single offline-sealed candidate `81f746e7-a527-4529-9acc-61e83bba7d17` (`version=0.1.0-sr.a24e85a3da5e49b87c194914eab63320c9b871fc`, `manifestSha256=74fe3f41474acbcb3592c41b872bb6e3378c460c5126cc11f46aa41b8b912bcd`, `fixtures=f751e61a6121d984b339b9ee65844a15c9fd5dd33b72d83f9249a91f8c7e46fd`, `locks=72cd01bec7d9864f3e31f9755682f6899873d0054b8a5c8e46f96722437dbbe5`):
    - `./gradlew --no-daemon --offline --max-workers=3 :signalr-lab:packageTest "-PsrRun=$RUN" --no-build-cache --rerun-tasks`: **PASS** (5/5, `receipt.sha256` `a8f39b36ec8c8bdb6b6a7a91188775c7cb2bae8391da3385b0b8c80a4f1e66cb`).
    - `./gradlew --no-daemon --max-workers=3 :signalr-lab:verifyVectors :signalr-lab:hostTest "-PsrRun=$RUN" --parallel --continue --no-build-cache --rerun-tasks`: **PASS** (`verifyVectors` 3/3 `receipt.sha256` `f5b21c115219a42ffbe9583cb0bfa3058e22caf2f361e3999a2d6d5b6b44f8b1`, `hostTest` 6/6 `receipt.sha256` `eaf5643a83e365edc2c1205f4dc08b61d68426841992558eae7312b55788c603`).
  - Post-merge cold-cache verification on clean checkout of merged commit `501b083f101b61bd333d8948cd4ab1285ce268d4` (empty `GRADLE_USER_HOME`, single offline `:signalr-lab:prepareRun` + `:signalr-lab:packageTest` + `:signalr-lab:verifyVectors`):
    - Sealed run `1c09a984-227a-4912-963d-088bacc6cb14`, `manifestSha256` `7b612ec81f992800f776ae03770930b7750bd8dc5f2d25eb496aecfac4f61436`, `files=60`, `fixtures=f751e61a6121d984b339b9ee65844a15c9fd5dd33b72d83f9249a91f8c7e46fd`, `locks=72cd01bec7d9864f3e31f9755682f6899873d0054b8a5c8e46f96722437dbbe5`.
    - `packageTest` attempt `7192462c-799d-4e13-960b-844107eac54d`: **PASS** (5/5, `receipt.sha256` `1e4fc39b7c2cc37c6974ae033bcf0176be1dd03f6d1eeed3a55e3e8020ac0180`).
    - `verifyVectors` attempt `26ced38d-b4b7-48ff-9aad-3b48573e9543`: **PASS** (3/3, `receipt.sha256` `d2b54855df63f1aecee1c882369b7e0a266e6ce5b9cff51ea63eea989a126b8f`).
    - Independent consumer & tamper verdicts (`package-evidence.json`):
      - `core-maven` & `adapter-maven` (Maven `3.10.2`, cold empty `-Dmaven.repo.local` + `-o` offline with `target/` wiped, `offlineMirrorDelta=0`, `7` + `7` consumer `.class` files at `71.0`, exact transitive GAVs in `effective-pom.xml` & `resolved-dependencies.txt`, runtime `ProtectionDomain` JAR origins & SHA-256s, real embedded Tomcat `11.0.27` plain MVC JSON & MessagePack echoes without Boot): **PASS**.
      - `core-gradle` & `adapter-gradle` (Gradle `9.8.1`, `exclusiveContent` with `metadataSources { gradleMetadata() }` alone, strict lockfiles & external `verification-metadata.xml`, cold empty `-g` + `--offline`, `offlineMirrorDelta=0`, `14` + `7` consumer `.class` files at `71.0`, `apiElements`/`runtimeElements` separation, Boot `4.2.0` single-mapping auto-configuration JSON & MessagePack echoes + auth/origin/scope denials + clean context close): **PASS**.
      - `kotlin` (external `K2JVMCompiler` `2.5.0` `-jvm-target 27 -Werror` against only resolved `signalr.jar` + `kotlin-stdlib-2.5.0.jar`, `5` `.class` files at `71.0`, negative type-mismatch compilation rejected, SAM & `chatExample` live run + `ProtectionDomain` SHA-256 + zero Kotlin entries in both sealed JARs, cold + `-o` offline `offlineMirrorDelta=0`): **PASS**.
      - Disposable tamper & descriptor mutation controls (`8/8` rejected with exact diagnostic causes; `mirrorKordaLoopbackDeniedRequests=3`, `mirrorKordaUpstreamForwardedRequests=0`, untouched sealed `run.json` & `repo/` re-verified after every test): 1-byte JAR mutation (`RunManifest`, `PublicationStageVerifier`, Maven, Gradle), 1-byte POM mutation (`PublicationStageVerifier`, Maven), missing `signalr.jar` (`adapter-maven` & `adapter-gradle`, `0` upstream Korda forwarding, `0` Gradle loopback hits), `msgpack-core` removed from `signalr.pom` & `signalr.module` with recalculated synthetic sidecars (`core-maven` & `core-gradle` fail), `signalr` removed from `signalr-spring.pom` & `signalr-spring.module` independently with recalculated synthetic sidecars (`adapter-maven` & `adapter-gradle` fail), and `RunManifest.verifyRepositoryIntegrity` rejection of all synthetic copies.

| Sealed coordinate (`0.1.0-sr.501b083f101b61bd333d8948cd4ab1285ce268d4`) | Bytes | SHA-256 |
| --- | ---: | --- |
| `io.github.izuloom.korda:signalr` `.jar` (`272` classes at `71.0`) | 521,390 | `52676fdf2d7fd6e8deba6450a63f76c8ba1623248563391a2ad7606682bdf4cc` |
| `io.github.izuloom.korda:signalr` `-sources.jar` | 262,745 | `f1b7bfe122367e12edfec6e46d435dc216c0a1558122f4169bcce3621c505c2b` |
| `io.github.izuloom.korda:signalr` `-javadoc.jar` | 4,281,631 | `26862c90f17881700453605186e1c1051dad4603ef29ea367aab9aa5e637ca7a` |
| `io.github.izuloom.korda:signalr` `.pom` | 1,947 | `99d7f76850255f65216914c153aac1cef5ca7aa9e99c83e67b7759b8cb090cbe` |
| `io.github.izuloom.korda:signalr` `.module` | 4,203 | `b875b11631f01d1b7dee8c084be90942c8556b32138320132d95dbf2dd237146` |
| `io.github.izuloom.korda:signalr-spring` `.jar` (`34` classes at `71.0`) | 99,774 | `efa80bda371a3a038717aae44fe7e6c50273bade0fbe3af7de2662be0664a19d` |
| `io.github.izuloom.korda:signalr-spring` `-sources.jar` | 55,500 | `e60532af0baa672f7f3a86d028c5388b07d2359dc7aa967b3033856b43c3bf25` |
| `io.github.izuloom.korda:signalr-spring` `-javadoc.jar` | 4,122,371 | `686025af5a1fd726ffe5f671bc64f69dba2cd4af38ca8f74278683dfa961e846` |
| `io.github.izuloom.korda:signalr-spring` `.pom` | 2,029 | `a446f634d839e50e13d1f52351d25d614623ebabb353470716ffb7f81570487e` |
| `io.github.izuloom.korda:signalr-spring` `.module` | 4,723 | `dafbac39c6fc9d112583392316319071d362e8d67b528d28903213c08d1b8ff1` |

- **Evidence limitations, remaining work, and next runnable units**:
  - `SR-PACKAGE` (`SR-B02`, `SR-G01`) is complete and unblocks final `SR-HOST` sign-off (both `packageTest` and `hostTest` passed against the same offline-sealed candidate).
  - Remaining batch work against `IzuLoom/Korda:SignalR` @ `501b083f101b61bd333d8948cd4ab1285ce268d4`: `SR-ACCEPT` (`lab.runner`, `lab.suite`, `protocolTest`, `interopTest`, `tsInteropTest`, `stressTest`, `verifyRun`, full 38-group qualification decision, and progressive activation of `[signalr-lab]` / `[signalr-all]` in `.github/ci/scopes.json`) and optional `SR-NATIVE` (`SR-S03` JVM AOT / GraalVM Native Image measurement).
  - No public release, tag, or full 38-group qualification verdict is claimed here; `implementation_authorized: false` in Plan and contract `status: "candidate"` in Design remain unchanged.

### SR-PACKAGE review of Task-07

Owner `deku2026` reviewed [Korda 69](https://github.com/IzuLoom/Korda/pull/69) and [Plan 56](https://github.com/IzuLoom/Korda-Plan/pull/56) on `task/SR-PACKAGE-review` in both repositories. The original run and receipt hashes match the retained files. The following qualifications supersede the original interpretation of the negative controls.

* The first difference was the one-byte JAR control. The original Gradle log reported `zip END header not found` from javac. A file name alone satisfied the assertion. The new control changes a ZIP timestamp byte while retaining readable classes. Gradle verifies the sealed JAR and module SHA-256 values before compiling. Only the descriptor under test gets a new digest when a dependency is removed. The POM checksum control now preserves valid XML.
* Ten previously accepted fixtures reproduced bad Gradle variant attributes, a profile dependency, a misplaced class and an adapter class bundled in core. All ten failed the new assertions before the fix. All 21 stage tests passed after it. The original 60-file publication also passed the stricter reader.
* The original Maven subprocesses used the account home and system temporary directory. The JVM isolation test reproduced both values before the fix. The child JVMs now use private directories. `mvn verify` and Gradle `check` must produce the exact successful method inventory on a fresh output tree for each pass. Echo probes check complete responses. Missing JDK evidence, repeated Boot mappings and reflected MessagePack invocations fail.
* The SR-BUILD producer still uses `lab.bootstrap.StagingVerifier` when sealing. The deeper `lab.stage` checks run in `packageTest`. A successful seal alone supplies no SR-G01 verdict.

The review ran on Linux x64 with the same pinned tool versions and reference as Task-07. Use the [SR-G02 environment](../../../../docs/signalr/acceptance/qualification.md) and a new absolute `RUN` outside a clean checkout. Run the following in Korda with the producer JDK 27 on PATH.

```sh
node .github/ci/gradle.mjs --max-workers=3 :signalr:checkAll :signalr-spring:checkAll :signalr-lab:check :signalr-lab:warmInputs --parallel --continue --no-build-cache --rerun-tasks
./gradlew --offline --max-workers=3 :signalr-lab:prepareRun "-PsrRun=$RUN" --no-build-cache --rerun-tasks
./gradlew --max-workers=3 :signalr-lab:packageTest :signalr-lab:verifyVectors :signalr-lab:hostTest "-PsrRun=$RUN" --parallel --continue --no-build-cache --rerun-tasks
```

The initial module rerun had two stderr differences caused by an inherited `JAVA_TOOL_OPTIONS` banner. Clearing that parent variable restored both clean-stderr assertions without source changes. Core passed 219/219 and Spring passed 49/49. The final lab check passed 46/46 plus 76 bootstrap controls. Private Javadoc passed with `--release 27 -Xdoclint:all -Werror`. All 30 CI routing tests passed with PowerShell available. The shared build logic tests passed on their separate JDK 25.

The [review revision](https://github.com/IzuLoom/Korda/commit/5fafa28ca0e1752fc0d5e24894dce91d8f62ba61) used run `c3af0141-78be-4948-9c32-0a4f212fc320` and manifest SHA-256 `5a91a549c0813ba738248832a1ed0089d5d93a226130d2f3bfb77054bd0a48ba`. Recomputed sizes and SHA-256 values matched all 60 files. Both coordinates use group `io.github.izuloom.korda` and version `0.1.0-sr.5fafa28ca0e1752fc0d5e24894dce91d8f62ba61`. Both main JARs match the original Task-07 merge byte for byte.

| Artifact | File | SHA-256 |
| --- | --- | --- |
| `signalr` | `.jar` | `52676fdf2d7fd6e8deba6450a63f76c8ba1623248563391a2ad7606682bdf4cc` |
| `signalr` | `-sources.jar` | `f1b7bfe122367e12edfec6e46d435dc216c0a1558122f4169bcce3621c505c2b` |
| `signalr` | `-javadoc.jar` | `a85d6e449367ee1079f9c573d8017f36cb7b20b94597acc7fed86a1bea3d0c13` |
| `signalr` | `.pom` | `e379d9ee7b91d7c2c7fb74e042359a969940ea5ea365384d37984bbcc49e4dec` |
| `signalr` | `.module` | `30201c01267d757639c810cf40dde4072a44a467815127276e3dfe954a4f5521` |
| `signalr-spring` | `.jar` | `efa80bda371a3a038717aae44fe7e6c50273bade0fbe3af7de2662be0664a19d` |
| `signalr-spring` | `-sources.jar` | `e60532af0baa672f7f3a86d028c5388b07d2359dc7aa967b3033856b43c3bf25` |
| `signalr-spring` | `-javadoc.jar` | `8f798bb2f4936637df24c7c77df7dc09f3b3afad05950712a86dc1be37e227a0` |
| `signalr-spring` | `.pom` | `e98c55dd8af761b2973a8448bb7e9d3bcdb6217976eb3ef86855948664e158cf` |
| `signalr-spring` | `.module` | `a671e2061318ab75320eb84fdc98526828bec368c2ce7f4f9b2f3191a0ade02f` |

The package reader passed 5/5. Maven core, Maven MVC, Gradle core and Gradle Boot produced 2, 2, 5 and 2 successful methods respectively in each mode. The Kotlin caller executed in both modes and the deliberately incorrect handler failed with a return type mismatch. All offline mirror deltas were zero. Eight controls rejected the defective inputs. Maven made three denied requests to the local mirror and no Korda request reached Central. The two single-byte controls failed on checksums. Removing core from the adapter failed the Maven compile and the Gradle compile classpath assertion. Removing MessagePack from core failed the Maven runtime dependency check and the Gradle runtime lock check.

| Reader | Passed | Receipt SHA-256 |
| --- | --- | --- |
| `packageTest` | 5/5 | `22d6f33bb90c5a8a5f44065e1b2af0126193b1195fcb9d8bd609396a2be3c6d1` |
| `verifyVectors` | 3/3 | `542aa69b00912d0ec2d390bcfeb9fa642c09aacc07f2d60c8acf5fb066a3997a` |
| `hostTest` | 6/6 | `e8f9410bb3893c6b8287d455d03e324716b051d35434caea9a8fcd26f3b9a82c` |

The three receipt digests and their manifest, commit, attempt, tool and fixture identities were independently verified. Each of MVC and Boot passed 58/58 raw checks, 56/56 .NET cases and 39/39 TypeScript cases. Both hosts reached zero active connections after the transport cuts. Each missing-core control failed for the expected immutable version.

#### Integration and merged candidate

[Korda PR 70](https://github.com/IzuLoom/Korda/pull/70) merged into `SignalR` at [`6858ee8b6485fec7a0d1b6147e7d865c8b5a7af7`](https://github.com/IzuLoom/Korda/commit/6858ee8b6485fec7a0d1b6147e7d865c8b5a7af7). All 11 [PR checks](https://github.com/IzuLoom/Korda/actions/runs/50548918047) passed. All ten active [merge jobs](https://github.com/IzuLoom/Korda/actions/runs/50549281486) passed, including `CI / Verification`. The [core](https://github.com/IzuLoom/Korda/actions/runs/50549281486/job/155974500140) and [Spring](https://github.com/IzuLoom/Korda/actions/runs/50549281486/job/155974500087) checkout logs show the merge SHA. The Git tree is identical to the reviewed revision.

A separate clean checkout used the same producer cache, fresh consumer caches, `warmInputs`, one offline `prepareRun` and the reader command above with only `packageTest` and `verifyVectors`. The merged version is `0.1.0-sr.6858ee8b6485fec7a0d1b6147e7d865c8b5a7af7` for both coordinates. Run `6ab850d5-cbfb-4bde-b7d7-ea4d679d2b01` has manifest SHA-256 `779e3ff7db9d17364d4e16be06c09f65b3495fa949b57a20735815094405b6c3`. Main and source JAR digests match the table above. The following files have new SHA-256 values.

| Artifact | File | SHA-256 |
| --- | --- | --- |
| `signalr` | `-javadoc.jar` | `aee1cc9b9505b5b9844bfc68f6d1398b7f46e540cf2bbab0a19e14cba6b21775` |
| `signalr` | `.pom` | `25199b206ecdba5f8aaa4aa7263d2858ad40ded324c1a21efe1a23f0fe2dce19` |
| `signalr` | `.module` | `159196b433a56497095ee8fb405f5fed80d78d156a35084f9b88d50217465f25` |
| `signalr-spring` | `-javadoc.jar` | `a91019d8d47a3239a4b80dc64c59de301e8067a37c205f7a98fca3577b5e9f4b` |
| `signalr-spring` | `.pom` | `d957b691472c6c8b80b367eed9fd0f3a1eb9eb752ca2faba0bf4e8a6497b5a19` |
| `signalr-spring` | `.module` | `ec2d8b28b97e0ad93e59ce37b67a0f808b13421dedd87dfb6d9fe4fe458352e9` |

The merged candidate passed `packageTest` 5/5 and `verifyVectors` 3/3 without skips. Their receipt SHA-256 values were `89643634b320dc345dfd3684940c6163360fd1d4099b57d7184b504869ccf108` and `759c293fb52602c5dbe85451f25cd1e27cb407d0851e3d902272257e114b9883`. All 60 staged files were verified again after the readers. All five consumers and eight mutation controls passed again. The host receipt above belongs to the reviewed revision.

The active `[build][signalr-spring]` checks cover the shared build and library lanes. The sealed package, vector and host evidence is local. SR-ACCEPT still owns the 38-group verdict and pressure tests. SR-NATIVE remains optional. No public release was performed.

## Task-08 · SR-ACCEPT

- **Owner, branches, and revisions**:
  - Owner: `deku2026`. Korda base before Task-08: `6858ee8b6485fec7a0d1b6147e7d865c8b5a7af7` on `IzuLoom/Korda:SignalR`.
  - `IzuLoom/Korda` branches integrated in `task/signalr-task-08-accept` (`540697f7f0f5b8502083b4a40b6ddcbb9fd8ec8e`, 23 files total vs `origin/SignalR`):
    - `task/SR-ACCEPT` (`de90ce76b5993ac6d034f92dc92b1b505a341e81`, 17 files strictly under `tests/signalr/src/main/java/lab/runner/**`, `tests/signalr/src/test/java/lab/suite/**`, and `tests/signalr/src/testFixtures/**`): implements the differential qualification runner, all 7 mandatory reader suites, fail-closed mutation checks (`SR-P12`, `SR-I12`, `SR-C06`, `SR-G03`), and `lab.runner.AcceptanceRunVerifier`.
    - `task/SR-MVC-accept-fix` (`b219d595dae9f16a64a72e6fb21ba5e70b88f21a`, cherry-picked as `2d21d6d65206ce5d5493f0a9e90773618a3d3c93`, 3 files in `modules/signalr-spring/src/**`): fixes the Tomcat 11 `Http11Processor` recycle-vs-flush race in `ServletExchange` without inverting Tomcat's `SocketWrapperBase.getLock()` lock order.
    - `task/SR-CI-accept-fix` (`76bd5c9abae4f461d2d7d706a6f20acac2c273ec`, cherry-picked as `540697f7f0f5b8502083b4a40b6ddcbb9fd8ec8e`, 3 files in `.github/**`): activates `"signalr-lab": { "srLab": true }`, `"signalr-all": { "srCore": true, "srSpring": true, "srLab": true }`, and `"all": ["mxc-all", "signalr-all", "doc"]` in `.github/ci/scopes.json`, and installs a temporary `isOffline`-guarded Google Maven Central mirror init script around `--offline :signalr-lab:prepareRun` in `.github/workflows/signalr.yml` with unit coverage in `.github/ci/gradle.test.mjs`.
  - Integrated via [Korda PR 71](https://github.com/IzuLoom/Korda/pull/71) (`[ci][build][signalr-all] Complete SR-ACCEPT differential qualification and activate SignalR lab CI scope`) onto `IzuLoom/Korda:SignalR` at merge commit [`816a87d3ddbef9c98901fe8a4f3d41263f978196`](https://github.com/IzuLoom/Korda/commit/816a87d3ddbef9c98901fe8a4f3d41263f978196).
  - Bound to integrated Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea` ([SR-ARCH](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/architecture.md), [SR-SPRING](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/spring.md), [SR-API](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/api/java.md), [SR-LAB](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/lab.md)) and validated against [SR-ACCEPT](../../../../docs/signalr/tasks/SR-ACCEPT.md), [SR-B03](../../../../docs/signalr/acceptance/build.md), and [SR-G01 / SR-G02 / SR-G03](../../../../docs/signalr/acceptance/qualification.md).
- **First discrepancies and fixes**:
  1. Initial PR #71 CI run [50641678664](https://github.com/IzuLoom/Korda/actions/runs/50641678664) (`f69cb888e8ff85db48e1fd3373826d54cf3a1e66`, local `run-01` `1da853f8-c2b6-4602-b2d2-18719ef058fb` passed locally in 2h37m43s) surfaced two real defects on 2-CPU GitHub `ubuntu-24.04` runners:
     - **Blocker B (`SR-CI`, attempt 1 job `156263135176`)**: `:signalr-lab:warmInputs` encountered Maven Central HTTP `429` and fell back to the Google Maven Central mirror, caching `build-logic` Kotlin DSL artifacts under the mirror URL; the subsequent `--offline :signalr-lab:prepareRun` then failed without the mirror declared. Fixed in `76bd5c9abae4f461d2d7d706a6f20acac2c273ec` via an `isOffline`-guarded init script removed on `trap cleanup EXIT`.
     - **Blocker A (`SR-MVC`, attempt 2 job `156264865359`)**: `:signalr-lab:stressTest` failed on `mvc` during `RunLifecycleCyclesAsync` (reproduced locally on 2 CPUs via `taskset -c 0,1` both through `LoopbackRelay` and directly against embedded Tomcat without a relay): on `SocketEvent.ERROR`, Tomcat 11 `CoyoteAdapter.asyncDispatch(ERROR)` recycled `Http11Processor` / `CoyoteOutputStream` (`ob = null`) immediately on `onError` return while `ServletExchange.runFlushOnIoPool` was still inside `ChunkedOutputFilter.flush()`, poisoning a subsequent `POST /lab/negotiate` response and causing `TransportEngine` rollback to evict the claimed reservation (`HTTP 404` on SSE connect).
  2. Initial `SR-MVC` fix (`ae969c63`, integrated as `10c1b117` in voided local `run-02`) held `ServletExchange.servletAccessLock` across `setWriteListener()` / `setReadListener()`. Full local `run-02` qualification and a 5x500 `StressDriver` A/B reproducer caught a JVM-confirmed ABBA deadlock (`jstack -l`: `korda-signalr-sched-2` held `servletAccessLock` entering Tomcat `Response.setWriteListener` -> `AbstractProcessor.executeDispatches` -> `SocketWrapperBase.getLock()`, while `http-nio-*-exec-7` held `SocketWrapperBase.getLock()` entering `ExchangeWriteListener.onWritePossible` -> `retainServletCall` -> `servletAccessLock`). Reworked in `b219d595dae9f16a64a72e6fb21ba5e70b88f21a` to enforce strict global lock order `SocketWrapperBase.getLock()` -> `servletAccessLock` -> inner locks by dropping `servletAccessLock` while retaining `activeServletCalls` before `setReadListener()` and `setWriteListener()`, verified with deterministic ABBA + recycle-fence tests, 600/600 2-CPU SSE direct & relay repros, and 5/5 500-cycle `boot` stress runs (0 deadlocks).
- **CI verification**:
  - PR #71 run [50691516932](https://github.com/IzuLoom/Korda/actions/runs/50691516932) on `540697f7f0f5b8502083b4a40b6ddcbb9fd8ec8e`: all 12 active jobs succeeded (`Read PR scopes`, `Check CI`, `Check shared Gradle build logic`, `SignalR / SignalR core (ubuntu-24.04)`, `SignalR / SignalR Spring adapter (ubuntu-24.04)`, `SignalR / SignalR qualification lab (ubuntu-24.04)` in 2h46m10s, `SignalR / SignalR gate`, `security / Secret scan`, `security / Dependency review`, `security / CodeQL (actions)`, `security / CodeQL (java-kotlin)`, and `CI / Verification`).
  - Post-merge run [50709444294](https://github.com/IzuLoom/Korda/actions/runs/50709444294) on exact merge commit `816a87d3ddbef9c98901fe8a4f3d41263f978196`: all 12 active jobs and `CI / Verification` succeeded (`2h44m42s` total). Checkout logs on [qualification lab](https://github.com/IzuLoom/Korda/actions/runs/50709444294/job/156476394816), [core](https://github.com/IzuLoom/Korda/actions/runs/50709444294/job/156476394829), and [Spring adapter](https://github.com/IzuLoom/Korda/actions/runs/50709444294/job/156476394874) confirm `HEAD` at `816a87d3ddbef9c98901fe8a4f3d41263f978196`; the CI lab job sealed `runId=084d8c56-6282-4da8-8ddc-b87dbceeb8f8` (`files=60`, `version=0.1.0-sr.816a87d3ddbef9c98901fe8a4f3d41263f978196`) and verified all 7 mandatory readers in 2h40m35s.
- **Host and pinned toolchains (Linux x64, isolated caches)**:
  - Temurin JDK `27.0.1.1+4`, Temurin JDK `25.0.5.1+2-LTS` (for `-p build-logic test` and `:mxc:tasks`), Gradle Wrapper `9.8.1`, Apache Maven `3.10.2`, Kotlin `2.5.0`, .NET SDK `11.0.101` (`Microsoft.AspNetCore.App 11.0.1`, `Microsoft.NETCore.App 11.0.1`), Node `24.23.0` (`@microsoft/signalr` `11.0.0`, `@microsoft/signalr-protocol-msgpack` `11.0.0`, `package-lock.json` SHA-256 `bca26bfc37fd2a0d6b5d3cfd3dc4e67d1e4c8d088fb1dd90ec4dd783c4c51dec`), `actionlint 1.7.12`, `gitleaks 8.30.1`, and pinned upstream `dotnet/aspnetcore` `v11.0.1` @ `eaa350d1b3433cb72cdc1c80529274914e73374e` (clean `src/SignalR`).
- **Reproduction commands and authoritative local qualification (`run-03` on `540697f7f0f5b8502083b4a40b6ddcbb9fd8ec8e`)**:
  - Clear `JAVA_TOOL_OPTIONS`, `_JAVA_OPTIONS`, `JDK_JAVA_OPTIONS`, and `SR_STRESS_DIAGNOSTIC_SECONDS`, and run in a clean `IzuLoom/Korda` checkout with isolated `TMPDIR`, `GRADLE_USER_HOME`, `NUGET_PACKAGES`, `npm_config_cache`, `PIP_CACHE_DIR`, and `DOTNET_CLI_HOME`:

```sh
node --test .github/ci/*.test.mjs
node .github/ci/docs.mjs
actionlint
gitleaks detect --source . --no-banner
JAVA_HOME="$JDK25_HOME" PATH="$JDK25_HOME/bin:$PATH" ./gradlew --no-daemon -p build-logic test --rerun-tasks
node .github/ci/gradle.mjs --no-daemon --parallel --continue --no-build-cache --rerun-tasks :signalr:checkAll :signalr-spring:checkAll :signalr-lab:check :signalr-lab:warmInputs
./gradlew --no-daemon --offline :signalr-lab:prepareRun "-PsrRun=$RUN" --no-build-cache --rerun-tasks
./gradlew --no-daemon :signalr-lab:checkAll "-PsrRun=$RUN" --parallel --continue --no-build-cache --rerun-tasks
java -cp tests/signalr/build/classes/java/main lab.runner.AcceptanceRunVerifier "$RUN" "$PWD"
```

  - Fast checks on `540697f7f0f5b8502083b4a40b6ddcbb9fd8ec8e`: `node --test .github/ci/*.test.mjs` (`30` pass, `0` fail, `1` pwsh-only skip), `docs.mjs` PASS, `actionlint` `0` errors, `gitleaks` (`223` commits, `0` leaks), JDK 25 `build-logic test` PASS, 4-module `title.mjs --check-tasks` PASS, JDK 27 `:signalr:checkAll :signalr-spring:checkAll :signalr-lab:check :signalr-lab:warmInputs` PASS (`272` core + `36` Spring + `58` lab.bootstrap classes @ `71.0`).
  - Sealed candidate `run-03`: `runId` `28d8dae9-6956-4cca-a095-17fba64170ea`, version `0.1.0-sr.540697f7f0f5b8502083b4a40b6ddcbb9fd8ec8e`, `run.json` manifest SHA-256 `8c3885a8f2b3c273d393c1b3be868cea32ac50b46863a1b8d1d0e0050590ac70` (`60` staged files), `fixtures` SHA-256 `f751e61a6121d984b339b9ee65844a15c9fd5dd33b72d83f9249a91f8c7e46fd` (`579` vectors), `locks` SHA-256 `72cd01bec7d9864f3e31f9755682f6899873d0054b8a5c8e46f96722437dbbe5`, `seed` `114514`. `:signalr-lab:checkAll` completed in `2h38m33s` and `AcceptanceRunVerifier` returned `"passed":true` with `"errors":[]`.

| Sealed coordinate (`0.1.0-sr.540697f7f0f5b8502083b4a40b6ddcbb9fd8ec8e`) | Bytes | SHA-256 |
| --- | ---: | --- |
| `io.github.izuloom.korda:signalr` `.jar` (`272` classes at `71.0`) | 521,390 | `52676fdf2d7fd6e8deba6450a63f76c8ba1623248563391a2ad7606682bdf4cc` |
| `io.github.izuloom.korda:signalr` `-sources.jar` | 262,745 | `f1b7bfe122367e12edfec6e46d435dc216c0a1558122f4169bcce3621c505c2b` |
| `io.github.izuloom.korda:signalr` `-javadoc.jar` | 4,281,684 | `0ad86b9e2a39f4b0579b8391d1f751a273dee1514e346e3807d990cda8804c2e` |
| `io.github.izuloom.korda:signalr` `.pom` | 1,947 | `f82d0701bff2a5f735d3c16c2704545c3285cca66c91f0c5e54a35452d71bce9` |
| `io.github.izuloom.korda:signalr` `.module` | 4,203 | `90a05c4d527bf5cdd86421d8ef13984fc3ff967efa66f44b9beadb9e5350d9df` |
| `io.github.izuloom.korda:signalr-spring` `.jar` (`36` classes at `71.0`) | 103,533 | `fe318e524dcb82d776ee543b5cc57801429ac8cbb04dcedb8f78af5ef16fa7c8` |
| `io.github.izuloom.korda:signalr-spring` `-sources.jar` | 56,649 | `ee944a8e911d13fc190108032e2a2f575d62e1c9141a1a5a2871cb46c1bb98ec` |
| `io.github.izuloom.korda:signalr-spring` `-javadoc.jar` | 4,122,381 | `acba00bb9c86b99a3b1d048735c943ee9693f281c5d1173e99c00305eb5fe31c` |
| `io.github.izuloom.korda:signalr-spring` `.pom` | 2,029 | `ec6fd524b827081d5fc68e31be67a6c6bae9cdac0c601832938e022e4ea15d24` |
| `io.github.izuloom.korda:signalr-spring` `.module` | 4,725 | `83bf7c60bf804ed51736a4844702d61f39d0da3c631614c3c11b5fd32e78c553` |

| Mandatory reader | Attempt ID | `receipt.sha256` | Verified evidence SHA-256 |
| --- | --- | --- | --- |
| `verifyVectors` | `277c4bdf-c017-421e-a095-f05bfbf41008` | `ddc5d698b2313a3a129bb5c36ea7cba4351ace25d8e3646ee9453a54314c0727` | — |
| `hostTest` | `63df6f40-5fda-49fb-8b6c-9cc17238327f` | `22da80126f921ff550362ae441a90f125c53ac8f01af66b9720a40b5b248e5a1` | — |
| `protocolTest` | `5aa8f276-c4e7-4756-becb-f6e753d52147` | `385804b182515876f39f3c89fc8a0a7ea6656bd56993b974c2b27d539732a064` | `470e5b2e795116408890692ca925bf0ae50859652da7db4745398dc4fe4f0837` |
| `interopTest` | `b6731d66-8868-47b0-85f0-5117216a139f` | `5c14583aba9673501512d584a7ad454c9e9dd5bb7e249e346b81946d90ec65dd` | `684a91d992fbecbfcbcb0d56a0b61a635356fc64a7e593648c182262d52387f0` |
| `tsInteropTest` | `bcc1c504-522a-4777-ac45-bef408a91634` | `575514adc91b0083f8e90e00f6b40054d6c0b499a80baafc16b29590db83d31c` | `77930c9770ffd0343d0871099ec4eccfbe815b2b5ad1e2694f3ef5518a044432` |
| `packageTest` | `37ab266a-1987-45b2-a519-02206b427a19` | `b5d5e36f12e2f1f6d8dc4bcc07add01951a6d8fe5d48184a53f0db50d0db53b2` | `1212b58ca36728d1425452bd1f22659164c41c900f7947d3ef177c41243ebcc3` |
| `stressTest` | `5485cb0d-8a46-4fa5-83b8-4d9b85565d91` | `415afc0679f468e8e3f89416966b9fa4880c3765648689f88b61d256a0fbe871` | `90470e919e77f100cd26b46ea7a91c41ae6af0422526cef897646a34ca32ff4d` |

- **Differential matrix, mutations, and full `SR-C06` sustained telemetry (`38/38` mandatory groups PASS, `0` skipped)**:
  - **Protocol (`protocolTest`)**: `32` codec vectors cross-checked across official .NET codec oracle and sealed `signalr.jar`, live `RawPeerCli --mode live` parity (`8` suites / `58` checks / `23` observations) passed on `mvc` and `boot`, `11/11` `SR-P12` live wire mutations detected, `0` Korda upstream mirror forwards.
  - **.NET `11.0.1` interop (`interopTest`)**: `56` cases (`48` baseline + `8` negative) / `57` observation rows across `ReferenceHost` (`fd280080...`), `mvc` (`7ffed584...`, `stopElapsedMs=95`), and `boot` (`7544007c...`, `stopElapsedMs=84`); `10/10` `SR-I12` differential mutations fail-closed.
  - **TypeScript `11.0.0` interop (`tsInteropTest`)**: `39` cases (`30` baseline + `9` negative) / `140` observation rows across `ReferenceHost` (`d835afab...`), `mvc` (`c4470cae...`, `stopElapsedMs=109`), and `boot` (`6250da12...`, `stopElapsedMs=100`); raw `observations.jsonl` labels preserved with `5` documented `SR-RUN-UPLOAD-ERROR-LABEL` equivalences on `SR-I11-testhub-core:*:upload-error` (`runtime.md:141`, `handoff.md:625`); `10/10` `SR-I12` differential mutations fail-closed.
  - **Packaging (`packageTest`)**: Maven `3.10.2`, Gradle `9.8.1`, and Kotlin `2.5.0` cold + offline consumers passed (`offlineMirrorDelta=0`), `8/8` `SR-G03` tamper & descriptor controls rejected (`3` loopback denials, `0` upstream Korda forwards).
  - **Stress (`stressTest`, `partial=false`)**: sealed-core deterministic probe passed (`springPresent=false`, `section1PermitsPeak=4096`, `section2ChecksPassed=11`, `section5ChecksPassed=7`) and `4/4` verifier negative controls (`reversed_recipient_observation`, `omitted_required_cut`, `retained_synthetic_lease`, `partial_diagnostic_flag`) fail-closed. Full 500 lifecycle cycles + 5m warmup + 60m sustained run per host (`77,981 / 77,981` ops admitted/completed, `0` failed, `78,000 / 78,000` group receipts with `0` missing/duplicates/cross-leaks, `60/60` WS cuts + `60/60` HTTP stalls, `finalActiveConnections=0`):
    - **`mvc`** (`stopElapsedMs=162`, `maxHeapBytes=397,362,176`, `finalHeapBytes=31,903,744`):
      - Pair latency (p50 / p95 / p99 / max ms): WS-json `1.946 / 3.196 / 4.300 / 276.548`, WS-msgpack `1.869 / 3.101 / 4.131 / 262.981`, SSE-json `2.572 / 4.213 / 5.345 / 507.215`, LP-json `3.390 / 4.695 / 5.668 / 507.733`, LP-msgpack `3.445 / 4.774 / 5.698 / 506.909`.
      - 6x10m windows (`W1..W6` p50/p95/p99 ms; maxFds / maxThreads / lastHeapBytes): `W1` `2.245/3.782/4.399` (`68` / `61` / `41,126,912`), `W2` `2.304/3.894/4.483` (`68` / `62` / `103,350,272`), `W3` `2.531/4.215/4.848` (`68` / `61` / `29,759,488`), `W4` `2.576/4.293/4.995` (`68` / `63` / `38,086,656`), `W5` `2.613/4.280/4.947` (`68` / `62` / `100,983,808`), `W6` `3.119/5.229/6.266` (`68` / `61` / `31,903,744`).
    - **`boot`** (`stopElapsedMs=118`, `maxHeapBytes=220,967,936`, `finalHeapBytes=107,777,024`):
      - Pair latency (p50 / p95 / p99 / max ms): WS-json `1.990 / 3.143 / 3.944 / 281.029`, WS-msgpack `1.963 / 3.071 / 3.881 / 262.315`, SSE-json `2.707 / 4.337 / 5.183 / 509.563`, LP-json `3.575 / 4.871 / 5.756 / 509.598`, LP-msgpack `3.541 / 4.795 / 5.635 / 510.281`.
      - 6x10m windows (`W1..W6` p50/p95/p99 ms; maxFds / maxThreads / lastHeapBytes): `W1` `2.545/4.252/4.872` (`97` / `62` / `77,046,784`), `W2` `2.636/4.422/5.118` (`97` / `64` / `124,285,952`), `W3` `2.640/4.426/5.137` (`97` / `62` / `46,582,784`), `W4` `2.463/4.254/4.951` (`97` / `62` / `124,711,936`), `W5` `2.804/4.788/5.749` (`97` / `64` / `86,825,984`), `W6` `2.805/4.742/5.655` (`97` / `62` / `107,777,024`).
- **Scope verdict, remaining optional work, and status invariants**:
  - All `38/38` mandatory qualification groups pass across both local `run-03` (`540697f7f0f5b8502083b4a40b6ddcbb9fd8ec8e`) and CI PR + post-merge qualification on `816a87d3ddbef9c98901fe8a4f3d41263f978196`.
  - Optional group `SR-S03` (`SR-NATIVE` / JVM AOT & GraalVM Native Image measurement) remains `not_run`.
  - No public Maven Central publication, Git tag, or external release was performed; `Design commit d16fe4fe38708b95a9270cee854c8828fc9cceea`, `implementation_authorized: false` in Plan, and contract `status: "candidate"` in Design remain unchanged.

## Task-08 review · SR-ACCEPT

Owner `deku2026` on `task/SR-ACCEPT-review` in Korda and Plan. The review
started from [Korda PR 71](https://github.com/IzuLoom/Korda/pull/71)
(`816a87d3ddbef9c98901fe8a4f3d41263f978196`) and
[Plan PR 58](https://github.com/IzuLoom/Korda-Plan/pull/58)
(`7a388377eebeb6bb85b1d654077854409eadc634`). Both merged into `SignalR`.
The [implementation](https://github.com/IzuLoom/Korda/actions/runs/50709444294)
and [handoff](https://github.com/IzuLoom/Korda-Plan/actions/runs/50728824759)
post-merge checks succeeded. The recorded `run-03` results above describe
the original checks. The findings below reopen the affected acceptance claims.

### Reproduction and changes

- **SR-G03**. On a disposable copy of `run-03` at `540697f7`, delete the
  stress report's `hosts`, `sealedCoreProbe`, `attemptId`, `manifestSha256`
  and skip fields and set `partial=true`. The original
  `lab.runner.AcceptanceRunVerifier` still returned `passed=true`. The
  regression in `AcceptanceEvidenceTest` now requires the specific missing
  field or host to fail and prevents a successful receipt. The four ACCEPT
  readers check their reports before receipt emission. The independent
  reducer additionally checks the package report, the sealed publication
  digests and the recorded client transcripts.
- **SR-P12 and SR-I12**. An unexecuted read with a failed result, a wrong
  codec and two decoders agreeing on an incorrect semantic value could pass.
  The codec comparison now uses frozen expectations and actual Microsoft
  reads, including F07/F09 and F04/F05. Interchanging steps on a connection
  or splicing another profile's row into a transcript must fail. Compare
  driver identity, scenario order and alias relationships. For scenarios
  summarized in a single client row, the Java comparator tests use paired
  checkpoints. The separate official-client controls retain their own
  network trials.
- **SR-C06**. The old HTTP fault could hold a POST on a connected SSE
  stream, and the evaluator could accept a lost scheduled operation or a
  missing heap observation. The revised trial rotates through long-poll
  GETs, records the actual holds, checks per-connection work and all 390
  sampling intervals, and shuts down with a pending replay write and a
  pending POST read. The old 77,981 operations per host do not meet the
  new 78,000-operation schedule including warmup.
- **SR-MVC**. The deterministic regression in
  `ServletExchangeDeterministicTest.containerErrorAndCompletionFenceInFlightIoPoolFlushBeforeContainerRecycle`
  observed one extra `AsyncContext.complete()` during the final flush.
  [1871bb6](https://github.com/IzuLoom/Korda/commit/1871bb62cb3f0c1310e272e014a583af0acda71e)
  retires the completed context under the lifecycle lock before waiting for
  active I/O. The callback still waits before releasing the request and
  response. Extra calls and accesses after recycling both reached zero.
  All 18 focused tests passed. No live Tomcat deadlock was observed.
- **SR-BUILD**. Even after the SR-ACCEPT changes at
  [0a5fed0](https://github.com/IzuLoom/Korda/commit/0a5fed03924247a062b9583c5647b4be3a39491e),
  the Gradle entry point accepted the incomplete report above because it
  stopped after checking receipts. The regression in
  `AcceptanceEvidenceTest.rejectsIncompleteStressEvidence` reproduced this.
  [6ee90bd](https://github.com/IzuLoom/Korda/commit/6ee90bd2357512f12c6407dad5502b0330374c77)
  runs the full reducer from `verifyRun`. The entry point now rejects the
  damaged copy with `EVIDENCE_INVALID` and identifies the stress report.

### Local qualification on Linux x64

The first review candidate at `0a5fed0`, run
`5ef7f973-8c5c-4097-9a25-1fad58578041`, was retired after the host and
.NET interop readers passed. It predates both additional fixes. Preserve
that incomplete attempt separately and exclude it from the verdict.

The second candidate at `6ee90bd`, run
`05e5bf49-e1cb-4470-a30f-f89b63278a2c`, passed the host reader. A separate
call to `AcceptanceMatrix.crossCheckImplementationGraph` on the integrated
Plan's `docs/signalr/implementation-graph.json` failed with
`Implementation graph lacks mandatoryValidationIds or tasks`. The synthetic
inventory used a different JSON key. This attempt was retired and retained
separately. [8cdaedc](https://github.com/IzuLoom/Korda/commit/8cdaedc9ff5d75973fa3c03d3c5e1403afe9fc96)
reads the actual `nodes[].validation` lists across 16 owners. The regression
failed before the change and now detects a missing SR-P12 even in the
presence of a complete summary. The real graph matched the 38 mandatory
IDs with only SR-S03 excluded.

The replacement at `8cdaedc9ff5d75973fa3c03d3c5e1403afe9fc96` uses Temurin
`27.0.1.1+4`, Gradle `9.8.1`, .NET SDK `11.0.101`, ASP.NET Core `11.0.1`
at `eaa350d1b3433cb72cdc1c80529274914e73374e` and Node `24.23.0`.
Core, Spring and lab passed 219, 52 and 70 unit tests respectively with
zero skips, failures or errors. The method documentation audits passed.
Run `fa9945a6-04e1-4fe0-bc38-fc83058d6678` sealed 60 files in a fresh
local Maven repository. Its manifest SHA-256 is
`a53e76b26910b3de6572d3835bc6f1f94c910a903e28d4a427fffdf03ce507db`.
Both coordinates use group `io.github.izuloom.korda` and version
`0.1.0-sr.8cdaedc9ff5d75973fa3c03d3c5e1403afe9fc96`.

| File SHA-256 | `signalr` | `signalr-spring` |
| --- | --- | --- |
| Main JAR | `52676fdf2d7fd6e8deba6450a63f76c8ba1623248563391a2ad7606682bdf4cc` | `205ed7610aee4e3219fe6ed1de89ecb74bd9f56c51c8536383f965a2b4dd0e7c` |
| Sources | `f1b7bfe122367e12edfec6e46d435dc216c0a1558122f4169bcce3621c505c2b` | `a52f3b345693355f1d1ea7683f7bb4c43daa480924f6b5625587e33c71494394` |
| Javadoc | `0f48b7e054708a67c41c1c2f74f393b5b7a6bcc4b3464b08a497708baaa3fda1` | `ab56150a55cad42b8da577be60464a02e1a7bd769464cf59b85f3208a1cb4cd5` |
| POM | `2039891e15fe63a5cc3b7f77e1fbc5ff7e5a9ce622b748ff8b17557406cd4c5a` | `e67673f3c656ffd341dcb3d6d07982c8e0ad5a569fa246deab4d82b543718a21` |
| Gradle metadata | `3da70828864fb040b9464da71d000c8415bada1f89d475255c71ab76eeb2e83c` | `1e279d20e3fb8350e05d37fb22a0bcc67287d6728575f1138f84d8d335f1028a` |

Use a clean checkout, the pinned `UPSTREAM` and a new absolute `RUN`
path for each reproduction. Execute the offline publisher once per candidate.

```sh
node .github/ci/gradle.mjs --no-daemon --parallel --max-workers=4 --continue --no-build-cache --rerun-tasks :signalr:checkAll :signalr-spring:checkAll :signalr-lab:check :signalr-lab:warmInputs
./gradlew --no-daemon --offline :signalr-lab:prepareRun "-PsrRun=$RUN" --no-build-cache --rerun-tasks
./gradlew --no-daemon :signalr-lab:checkAll "-PsrRun=$RUN" --parallel --continue --no-build-cache --rerun-tasks
java -cp tests/signalr/build/classes/java/main lab.runner.AcceptanceRunVerifier "$RUN" "$PWD"
```

### Local review results

The cumulative change covers 23 files. The Servlet exchange and regression
test and the bootstrap entry point are the only files outside SR-ACCEPT.
The submitted tree matches proposed merge `539006676dea0afcf3c6cd9f842dc49ed2aa6fd6`
for [Korda PR 72](https://github.com/IzuLoom/Korda/pull/72).

- **SR-B01–B03**. The title `[ci][build][signalr-all]` selected CI, shared
  build, core, Spring and lab. The 31 Node CI tests, actionlint, relative
  links and four Gradle task catalogs passed. Shared build logic on the
  repository's JDK 25 passed 39 tests with one Windows-only cleanup test
  skipped on Linux. All SignalR Java processes used the pinned JDK 27.
- **SR-G01–G03**. The seven readers passed 27 tests with zero skips. The
  full lab took 1 h 30 min 14 s. Gradle `verifyRun`, standalone reduction
  and an explicit call to `AcceptanceRunVerifier.verify` with the actual
  Plan graph all passed. The verifier accepted five reports with seven
  matching receipts. Maven 3.10.2 and Gradle cold and offline consumption
  passed, as did the isolated Kotlin 2.5.0 caller. Eight package controls
  were rejected and no Korda lookup reached the upstream mirror.
- **SR-P01–P12**. The sealed Java probe and Microsoft codec compared 32
  vectors. Both Java hosts passed the raw live comparisons. All 11 live
  and nine raw mutations were rejected. The suite checks the raw codec
  output before producing the report. The final verifier checks the report
  and probe records without rerunning the codecs.
- **SR-I01–I12 and SR-S01–S02**. Each profile exercised both WebSocket
  formats, both long-poll formats, SSE with JSON and the SSE binary denial.
  Each .NET 11.0.1 Java comparison covered 48 baseline and eight negative
  cases plus the integrity row. Each TypeScript 11.0.0 Java comparison
  covered 30 baseline and nine negative cases. Both rejected all ten
  comparator mutations. The first classified difference on both Java hosts
  was the SR-I11 WebSockets JSON upload error label. The same documented
  equivalence applies to all five pairs. No unclassified difference remained.
  The fixture and lock digests were
  `f751e61a6121d984b339b9ee65844a15c9fd5dd33b72d83f9249a91f8c7e46fd` and
  `72cd01bec7d9864f3e31f9755682f6899873d0054b8a5c8e46f96722437dbbe5`.

| Client | Lock file SHA-256 | Steps per endpoint |
| --- | --- | --- |
| .NET | `028573bfb6ab5fc773854813727b40ababc3d8304f9d1df428c5042eb21c2185` | 57 |
| TypeScript | `bca26bfc37fd2a0d6b5d3cfd3dc4e67d1e4c8d088fb1dd90ec4dd783c4c51dec` | 140 |

| Client | Endpoint | Observation SHA-256 |
| --- | --- | --- |
| .NET | Kestrel | `06392a6757e24b31a778d08d582c3a897cf764f8e9f23806af1762e78f96045d` |
| .NET | MVC | `70814071ebaa8e82051b5504c8301e26a50190cc1cdda697dc3ee3b78a69108f` |
| .NET | Boot | `d495908c05db7d9e5922b35c40d14a50ebf9d1a85781064bc4fc987c1ac9ddaa` |
| TypeScript | Kestrel | `522d8e5886b948408b51b25c9060d91b78c38ac58451511faa3da0177082a679` |
| TypeScript | MVC | `fa3d842dc260b7fe2f2de35b27501517c6d19659052b9d2d8f86fcf131f01d5a` |
| TypeScript | Boot | `3b53019479f8945512a65da9febf8c00b051301ae2190cb0b6869106f205cf14` |

### SR-C01–C06 measurements

The sealed core probe reached 4,096 permits, passed 11 pressure checks and
seven teardown checks without Spring. The Linux x64 host had eight CPUs and
15 GiB RAM. Two host processes ran concurrently with seed `114514` and
20 connections each. Each host completed 500 lifecycle cycles, 100 per pair.
Each completed 6,000 operations in the five-minute warmup and 72,000 in the
following hour. All 78,000 expected group receipts arrived per host. All
60 WebSocket disruptions and 60 long-poll stalls fired on each host with
minimum holds of 250 and 500 ms respectively. There were no lost schedules,
operation failures, unexpected reconnects, duplicate deliveries or remaining
active connections. MVC stopped in 130 ms and Boot in 104 ms.

Each latency row covers 14,400 sustained operations. Times are milliseconds.

| Host | Pair | p50 | p95 | p99 | Max |
| --- | --- | --- | --- | --- | --- |
| MVC | WebSockets-json | 1.737 | 2.597 | 3.172 | 289.545 |
| MVC | WebSockets-messagepack | 1.811 | 2.661 | 3.127 | 265.84 |
| MVC | ServerSentEvents-json | 2.446 | 3.838 | 4.376 | 9.506 |
| MVC | LongPolling-json | 3.22 | 4.21 | 4.788 | 7.078 |
| MVC | LongPolling-messagepack | 3.161 | 4.102 | 4.706 | 12.371 |
| Boot | WebSockets-json | 2.247 | 3.772 | 4.577 | 280.151 |
| Boot | WebSockets-messagepack | 2.123 | 3.573 | 4.361 | 262.964 |
| Boot | ServerSentEvents-json | 2.941 | 4.704 | 5.479 | 9.493 |
| Boot | LongPolling-json | 3.83 | 5.491 | 6.345 | 13.092 |
| Boot | LongPolling-messagepack | 3.659 | 5.225 | 6.006 | 11.464 |

Both hosts supplied 390 ten-second samples. Each sustained window covers
12,000 operations. Descriptor and thread counts are peaks. Heap values are
the last measured bytes per window. Neither process showed a sustained
increase in owned resources.

| Host | Window | p50 / p95 / p99 ms | FDs | Threads | Heap bytes |
| --- | --- | --- | --- | --- | --- |
| MVC | W1 | 2.396 / 4.043 / 4.748 | 68 | 61 | 33480704 |
| MVC | W2 | 2.331 / 3.925 / 4.503 | 68 | 63 | 34501632 |
| MVC | W3 | 2.416 / 3.997 / 4.586 | 68 | 63 | 44113920 |
| MVC | W4 | 2.357 / 3.92 / 4.474 | 68 | 61 | 95390720 |
| MVC | W5 | 2.299 / 3.821 / 4.415 | 68 | 61 | 33440768 |
| MVC | W6 | 2.213 / 3.687 / 4.212 | 68 | 61 | 76128256 |
| Boot | W1 | 3.133 / 5.219 / 6.154 | 97 | 62 | 106760192 |
| Boot | W2 | 3.147 / 5.19 / 6.061 | 97 | 63 | 32070656 |
| Boot | W3 | 2.98 / 4.983 / 5.911 | 97 | 64 | 48389120 |
| Boot | W4 | 2.862 / 4.783 / 5.695 | 97 | 62 | 150126592 |
| Boot | W5 | 2.784 / 4.645 / 5.503 | 97 | 62 | 41065472 |
| Boot | W6 | 2.699 / 4.593 / 5.328 | 97 | 62 | 163701760 |

### Integration

[PR verification](https://github.com/IzuLoom/Korda/actions/runs/50758436026)
passed all 12 selected jobs including
[CI / Verification](https://github.com/IzuLoom/Korda/actions/runs/50758436026/job/156680578564).
The [PR lab](https://github.com/IzuLoom/Korda/actions/runs/50758436026/job/156631639916)
sealed proposed merge `539006676dea0afcf3c6cd9f842dc49ed2aa6fd6`
and verified all seven readers on run `0b1fa557-72c7-435b-af7c-1d6e51da88a5`.
Before integration the branch required that gate and zero approvals.
The head matched the reviewed revision, with no requested reviews or
unresolved threads. No check was bypassed.

PR 72 merged into `SignalR` at
[`e2ba6703effa0af1d09e885642bf511c55da3b5c`](https://github.com/IzuLoom/Korda/commit/e2ba6703effa0af1d09e885642bf511c55da3b5c).
The local head, proposed merge and actual merge share tree
`3e2c0261fb2867054f15399f8c0ef9b7f8580614`. The
[merge workflow](https://github.com/IzuLoom/Korda/actions/runs/50773525735)
checked out the actual commit and passed all 12 selected jobs, including
[CI / Verification](https://github.com/IzuLoom/Korda/actions/runs/50773525735/job/156735377931).
The [merge lab](https://github.com/IzuLoom/Korda/actions/runs/50773525735/job/156681875370)
confirmed the merge SHA in preflight, sealed 60 files at version
`0.1.0-sr.e2ba6703effa0af1d09e885642bf511c55da3b5c` and verified all
seven readers on run `4cbc9248-5255-4276-87e0-c389b4aa656a` in 1 h 29 min 55 s.

The reviewed inventory, component checks, local qualification and both
GitHub gates close all 38 mandatory JVM groups for this revision. Optional
SR-S03 remains `not_run`. The recorded design commit, candidate status and
Plan authorization flag are unchanged. No public publication, tag or
deployment was performed.
