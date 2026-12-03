# Parallel implementation and file ownership

This is a future product execution plan. The current research phase does not
authorize implementing these tasks. All product nodes remain `planned_candidate`.

## Four published modules

| Product directory | Maven role | Package/module boundary |
| --- | --- | --- |
| `modules/korda-mxc` | Stable SDK, private FFM/loading/runtime/static codecs | JPMS `io.github.izuloom.korda.mxc` |
| `modules/korda-mxc-dev` | Explicit dev API and versioned dev models | JPMS `io.github.izuloom.korda.mxc.dev` |
| `modules/korda-mxc-runtime` | Resource-only native jars with `linux-x86_64` and `linux-aarch64` classifiers | No public native-management API |
| `modules/korda-mxc-bom` | One aligned dependency-management cohort | Group `io.github.izuloom` |

`tests/consumer`, `tests/integration`, `eng/generate` and `eng/ci` are development
infrastructure, not additional published API modules. The stable Java package
prefix is `io.github.izuloom.korda.mxc`. The single stable module contains private
implementation packages so users do not assemble a graph of native helper jars.

## Exclusive ownership

| Shared or specialized area | Sole owner | Other owners' integration rule |
| --- | --- | --- |
| Root/module POMs, wrapper/toolchains, `module-info.java` | MXC-FOUNDATION | Supply a bounded patch proposal; do not independently edit shared files |
| Public facade declarations directly under the stable package | MXC-API | Implement internal services; request exact reviewed declaration amendments |
| Stable `config/` and static codec generation | MXC-SCHEMA | Use typed models and codecs; do not hand-copy Schema models |
| Dev module public types and adapters | MXC-DEV | Consume its explicit stable/dev seam |
| ABI generator, target-generated declarations and hand-written `internal/ffi/generated/` gateway | MXC-ABI-GENERATOR | Never hand-edit generated output; propose input/generator changes |
| Private `internal/loading/` | MXC-LOADER | Depend on the reviewed runtime singleton and manifest |
| Private `internal/lifetime/` | MXC-OWNERSHIP | Acquire operation leases; do not invent per-module close protocols |
| Private `internal/errors/` | MXC-ERRORS | Use one translation and native-error cleanup path |
| Private `internal/platform/` and `internal/policy/` | MXC-PLATFORM / MXC-POLICY, respectively | Keep capability reporting and policy enforcement separate |
| Private `internal/container/`, `process/`, `io/`, `async/`, `pty/`, `diagnostics/` | Corresponding task | Keep each state machine behind its C01/C03 seam |
| Native build and runtime provenance inputs | MXC-NATIVE-BUILD | Packaging consumes verified outputs and never silently rebuilds with different flags |
| Native Image metadata generation/resources | MXC-AOT | Consume the finite ABI signature inventory; do not duplicate descriptors |
| Runtime jar assembly and package checks | MXC-PACKAGING | Request POM changes from FOUNDATION; consume native-build outputs |
| `eng/ci` check names, dependency edges and workflows | MXC-CI | Supply the task-owned check entrypoint and required consumers |
| Consumer docs and example extraction | MXC-CONSUMER-DOCS | Use the exact packaged API and tested examples |
| `eng/release/check-review.py` | MXC-REVIEW | A narrow ownership exception inside RELEASE-ACCEPTANCE's release directory |

Each task owns the tests under its declared paths. A test that composes several
components belongs to its named integration task, not to whichever module happened
to need it first. A required signature or behavior change starts with a Design
contract amendment and synchronized Plan pin; it is not a private local fork.

## Start and acceptance dependencies

The graph's `start_dependencies` permit implementation to begin. Its
`acceptance_dependencies` name real integrated components required before
acceptance. Fixtures allow parallel work against a fixed contract, but never
replace the real acceptance dependency.

After FOUNDATION, the following can start concurrently against the fixed Design:

- CI, ABI generator, native build, loader and AOT configuration infrastructure.
- Stable Schema generation, public facade, dev mapping and independent consumers.
- Ownership, error translation, platform/policy, container/process/IO/async/PTY
  implementations against reviewed internal seams.
- Test harnesses, security/performance scenarios, packaging and documentation.

Acceptance follows the real task graph. Native builds precede ABI acceptance;
loader and binding acceptance precede lifetime/runtime composition. Process/IO
and cancellation are integrated before PTY/AOT integration acceptance. Real JVM,
AOT and Linux tests precede security/performance/compatibility acceptance. Package
consumers and independent review precede release-candidate readiness.

The union of start and acceptance dependencies must remain acyclic. Review pairs
do not create scheduling edges unless one result really gates another. A blocked
backend lane does not prevent authoring unrelated typed models or CI tests, but
it keeps that lane's acceptance open.

## Worktrees and integration

Use a task-named branch and isolated worktree from the current authorized product
integration branch when product work is later approved. The current Design/Plan
work always uses `task branch -> PR -> mxc`, with the actual base checked before
creation and merge. Never redirect this research to `main`.

Before integration, inspect the entire diff for ownership and repository purpose,
run the selected checks, resolve the acceptance dependencies, and obtain an
independent review. Integrate bounded coherent batches. Do not retain unsaved
formal outcomes only in a local worktree, conversation or private scratch note.
