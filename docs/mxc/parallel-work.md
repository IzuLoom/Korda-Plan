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
| Public facade declarations directly under the stable package and qualified `internal/spi/` declarations/accessor | MXC-API | Implement internal services; request exact reviewed declaration amendments |
| Stable `config/` declarations, all Schema generation and both modules' generated validators/codecs | MXC-SCHEMA | Use fixed models and one generator; POLICY proposes helper behavior, DEV owns only handwritten Dev adapters |
| Dev module public types and adapters | MXC-DEV | Consume its explicit stable/dev seam |
| ABI generator, target-generated declarations and hand-written `internal/ffi/generated/` gateway | MXC-ABI-GENERATOR | Never hand-edit generated output; propose input/generator changes |
| Private `internal/loading/`, `eng/generate/runtime/` and generated RuntimeExpectations/audit resources | MXC-LOADER | Depend on compiled trusted manifest digests, verified bundles and the process defining-loader claim |
| Private `internal/lifetime/` | MXC-OWNERSHIP | Acquire operation leases; do not invent per-module close protocols |
| Private `internal/errors/` | MXC-ERRORS | Use one translation and native-error cleanup path |
| Private `internal/platform/` and `internal/policy/` | MXC-PLATFORM / MXC-POLICY, respectively | Keep capability reporting and policy enforcement separate |
| Private `internal/container/`, `process/`, `io/`, `async/`, `pty/`, `diagnostics/` | Corresponding task | Keep each state machine behind its C01/C03 seam |
| Native build, complete target/native-runtime classifier bundles/manifests and provenance | MXC-NATIVE-BUILD | Loader generation and packaging consume the same final bytes; no post-hash rebuild |
| Native Image metadata generation/resources | MXC-AOT | Consume the finite ABI signature inventory; do not duplicate descriptors |
| Runtime jar assembly and package checks | MXC-PACKAGING | Request POM changes from FOUNDATION; consume native-build outputs |
| `target/release/sbom/maven-cohort.cdx.json` | MXC-PACKAGING | RELEASE-ACCEPTANCE consumes and verifies the fixed sidecar |
| Native CPU sidecars under `target/release/sbom/native-linux-*.cdx.json` | MXC-NATIVE-BUILD | PACKAGING/release consumers preserve the separate target identities and exact bytes |
| `eng/ci` check names, dependency edges and workflows | MXC-CI | Supply the task-owned check entrypoint and required consumers |
| Consumer docs and example extraction | MXC-CONSUMER-DOCS | Use the exact packaged API and tested examples |
| `eng/release/check-review.py` | MXC-REVIEW | A narrow ownership exception inside RELEASE-ACCEPTANCE's release directory |

Each task owns the tests under its declared paths. A test that composes several
components belongs to its named integration task, not to whichever module happened
to need it first. A required signature or behavior change starts with a Design
contract amendment and synchronized Plan pin; it is not a private local fork.

The `implementation_tasks` arrays in the Design API/coverage catalogs describe
shared behavior and verification responsibility, not overlapping permission to
edit a public declaration. In particular, `FilesystemPolicies.java` and
`FilesystemPolicyFragment.java` remain SCHEMA-owned config declarations although
POLICY implements their private behavior. Root stable facade files remain
API-owned even when PROCESS, ASYNC, STREAMS, PTY or TELEMETRY implement them.
The exact per-task symbol/source/test bindings are maintained in
`docs/mxc/design-inputs.json` once the Design pin is integrated.

SCHEMA's one generator writes the main stable 1.0.0 codecs/validators to
`modules/korda-mxc/target/generated-sources/mxc-schema` and the Dev three-version
exact validators to `modules/korda-mxc-dev/target/generated-sources/mxc-schema`.
The Dev output is private to Dev. No generated file is hand-maintained, no
stable-to-Dev dependency is introduced, and the qualified SPI is not expanded
to expose a general JSON serializer.

Generated outputs also have disjoint owners: ABI uses main-module-local
`target/generated-sources/mxc-ffi` and product-root
`target/generated-native/mxc-ffi`; Schema uses each applicable module's
`target/generated-sources/mxc-schema`; LOADER uses main-module-local
`target/generated-sources/runtime` plus `target/generated-resources/runtime`.
Native bundle assembly precedes original-byte manifest hashing and generated
compiled expectations, which precede SDK compilation. PACKAGING then consumes
that exact cohort. Task acceptance dependencies do not authorize reordering
these build artifacts or introducing a Maven module cycle.

## Start and acceptance dependencies

FOUNDATION accepts the real Maven reactor with `validate`, fixed toolchain checks
and target-only JPMS descriptor fixtures. Final exports cannot compile against
empty packages, and package-info.java alone does not fix that Java 25 restriction.
Temporary package-private fixture anchors stay under `target/foundation-jpms/`;
they are never production placeholder types or published artifacts. This makes
the foundation independently acceptable before other tasks start. Real full
product compilation begins when API/SCHEMA/DEV have materialized the actual
exported packages, and their integration/consumer gates require those sources.
Fixture success does not accept an absent production API or justify circular
start dependencies between foundation and its consumers.

The graph's `start_dependencies` permit implementation to begin. Its
`acceptance_dependencies` name real integrated components required before
acceptance. Fixtures allow parallel work against a fixed contract, but never
replace the real acceptance dependency.

API acceptance proves declarations, Javadoc, immutable-value rules and facade
binding to the specified private seams. Concrete native behavior is accepted by
its named component tasks and the composed JVM/AOT/Linux gates. Consumer
compilation can use the real locally installed API/Dev modules before complete
package acceptance; fresh-runtime, classifier and full packaged execution remain
PACKAGING/AOT acceptance. These are distinct acceptance scopes, not permission
to retain successful product stubs or create a circular dependency on release.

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

Every task other than FOUNDATION and CI has an explicit MXC-CI acceptance edge.
Those tasks may implement their owned command drivers in parallel, but acceptance
requires the integrated runner, its reviewed registration and the real driver.
FOUNDATION uses its direct bootstrap entrypoint; CI first executes its own
self-tests directly and then proves that the new common runner invokes them.
This makes the runner requirement schedulable without a foundation/CI cycle.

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
