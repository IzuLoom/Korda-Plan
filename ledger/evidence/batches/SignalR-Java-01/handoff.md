# SignalR-Java-01 handoff

Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea`

## Current state

The [Java server plan](../../../../docs/signalr/README.md) is integrated on
`SignalR` via [Plan PR 42](https://github.com/IzuLoom/Korda-Plan/pull/42)
(`b5348d202f2decea0bfe2527f9995323560ae061`) and bound to the integrated
[Design PR 17](https://github.com/IzuLoom/Korda-Design/pull/17) merge commit
`d16fe4fe38708b95a9270cee854c8828fc9cceea` on `IzuLoom/Korda-Design:SignalR`.
The [graph](../../../../docs/signalr/implementation-graph.json)
pins revision 2 of all eight contracts with exact SHA-256 hashes (`state: "integrated"`,
`implementation_authorized: false`).
Use JDK 27 only, with `--release 27` and class-file version 71.0.
The Korda baseline is `4f124b9ea4c0015abdfe4a4ec412b696699fccd1`.
The Plan base is `6fab7e339dd5f4cc46f0c93d3353109b5bbe6881`.
The Design base is `c6a797f9c6f91b7e78790d856831b00fc8565667`.
No Java implementation, binary, deployment or publication was performed.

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
passing. [Post-PR findings](../../../../docs/signalr/reviews/executor.md)
are incorporated. This follow-up binds the plan to the integrated Design merge
commit and passes `eng/ci/signalr.py --design ../Korda-Design --require-integrated`.
There is no authorization to publish a library from a documentation change.
