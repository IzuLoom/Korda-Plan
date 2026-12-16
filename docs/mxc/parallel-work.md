# Parallel implementation and file ownership

This is the pinned product ownership and dependency specification. Its original
graph and packets retain the research baseline's `planned_candidate` state.
The user separately authorized Task-01 (FOUNDATION and staged CI migration);
[CURRENT-PHASE.md](../../CURRENT-PHASE.md) records current authority and the
[canonical handoff](../../ledger/evidence/batches/Korda-Mxc-01/handoff.md#task-01-execution-checkpoint)
records execution. The broader dependency-ready list below does not extend this
bounded package's authority to other tasks.

## One published product and one Java module

| Product directory | Maven role | Package/module boundary |
| --- | --- | --- |
| Root `pom.xml` | Private reactor aggregator; install and deploy skipped | No consumer parent and no published product artifact |
| `modules/mxc` | Self-contained, parent-free `io.github.izuloom.korda:mxc` JAR | One JPMS module `io.github.izuloom.korda.mxc`; stable, config and Dev packages |
| `modules/mxc/target/native-runtime/<runtimeId>/` | Private build staging for both Linux native resource families | No runtime artifact or user-selected classifier |

The same main JAR contains the public SDK, private FFM/loading/runtime/static
codecs and all supported Linux runtime resources. The loader selects the matching
runtime internally and fails closed if it is absent or unsupported. A future
platform extends this product's resource set; it does not add a public coordinate.
Sources and Javadoc remain normal attachments of the same GAV. Third-party
transitive dependencies remain normal Maven dependencies.

`tests/consumer`, `tests/integration`, `eng/generate` and `eng/ci` are development
infrastructure, not published SDK products. Consumers declare one product dependency
and do not import a product BOM or select a separate Dev/runtime dependency.

## Exclusive ownership

| Shared or specialized area | Sole owner | Other owners' integration rule |
| --- | --- | --- |
| Root aggregator and sole product POM, wrapper/toolchains, sole `module-info.java` | MXC-FOUNDATION | Supply a bounded patch proposal; do not independently edit shared files |
| Existing HelloWorld source/test removal and initial root package-info migration | MXC-FOUNDATION | Bootstrap-only ownership; API begins after FOUNDATION and owns later stable package declarations |
| Public facade declarations directly under the stable package and unexported same-module `internal/spi/` declarations/accessor | MXC-API | Implement internal services; request exact reviewed declaration amendments |
| Stable `config/` declarations, all Schema generation and both generated codec roots inside the same product | MXC-SCHEMA | Use fixed models and one generator; POLICY proposes helper behavior, DEV owns only handwritten Dev adapters |
| Dev package public types and adapters | MXC-DEV | Consume the unexported same-module seam; retain explicit Dev execution permission |
| ABI generator, target-generated declarations and hand-written `internal/ffi/generated/` gateway | MXC-ABI-GENERATOR | Never hand-edit generated output; propose input/generator changes |
| Private `internal/loading/`, `eng/generate/runtime/` and generated RuntimeExpectations/audit resources | MXC-LOADER | Depend on compiled trusted manifest digests, verified bundles and the process defining-loader claim |
| Private `internal/lifetime/` | MXC-OWNERSHIP | Acquire operation leases; do not invent per-module close protocols |
| Private `internal/errors/` | MXC-ERRORS | Use one translation and native-error cleanup path |
| Private `internal/platform/` and `internal/policy/` | MXC-PLATFORM / MXC-POLICY, respectively | Keep capability reporting and policy enforcement separate |
| Private `internal/container/`, `process/`, `io/`, `async/`, `pty/`, `diagnostics/` | Corresponding task | Keep each state machine behind its C01/C03 seam |
| Native build, complete internal target/native-runtime bundles/manifests and target notices/provenance | MXC-NATIVE-BUILD | Loader generation and packaging consume the same final bytes; no post-hash rebuild |
| Native Image metadata generation/resources | MXC-AOT | Consume the finite ABI signature inventory; do not duplicate descriptors |
| Sole product JAR assembly, SDK LICENSE/NOTICE/licenses resources and package checks | MXC-PACKAGING | Request POM changes from FOUNDATION; consume native-build outputs |
| `target/release/sbom/maven-product.cdx.json` | MXC-PACKAGING | RELEASE-ACCEPTANCE consumes and verifies the fixed sidecar |
| Native CPU sidecars under `target/release/sbom/native-linux-*.cdx.json` | MXC-NATIVE-BUILD | PACKAGING/release consumers preserve the separate target identities and exact bytes |
| `products.json`, canonical `eng/ci/`, legacy `scripts/ci/` adapters and workflows | MXC-CI | Supply task-owned entrypoints or bounded release-helper amendments; one planner/registry/verifier, no duplicate implementations |
| Consumer docs and example extraction | MXC-CONSUMER-DOCS | Use the exact packaged API and tested examples |
| `eng/release/check-review.py` | MXC-REVIEW | A narrow ownership exception inside RELEASE-ACCEPTANCE's release directory |
| Existing `docs/releasing.md` and candidate records under `docs/releases/` | MXC-RELEASE-ACCEPTANCE | Migrate Hello commands to independent SDK consumers and preserve immutable release history |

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

SCHEMA's one generator writes stable 1.0.0 codecs/validators to
`modules/mxc/target/generated-sources/mxc-schema/` and the Dev three-version
exact validators to `modules/mxc/target/generated-sources/mxc-schema-dev/`.
Both roots are implementation details of the single Java module and use disjoint
FQCNs. Dev public signatures do not enter stable signatures. The internal SPI is
unexported and is not expanded into a general JSON serializer or public native seam.

Generated outputs have disjoint owners: ABI uses product-module-local
`target/generated-sources/mxc-ffi/` and product-root
`target/generated-native/mxc-ffi/`; SCHEMA owns the two schema roots above;
LOADER owns `modules/mxc/target/generated-sources/runtime/` and
`modules/mxc/target/generated-resources/runtime/`. AOT owns only its
`META-INF/native-image/io.github.izuloom.korda/mxc/` resources. PACKAGING's source
resource ownership is limited to `META-INF/LICENSE`, `META-INF/NOTICE` and
`META-INF/licenses/`; it does not overlap native-image metadata or generated
native resources. NATIVE-BUILD owns target-specific native notices and manifests.

For both target runtime families, native builds and ELF inspection produce the
complete final `modules/mxc/target/native-runtime/<runtimeId>/` bundles first.
Original-byte manifest hashing then generates compiled RuntimeExpectations and
copies the verified resources. Java compilation and the single main-JAR package
follow. Independent consumers use that exact JAR. No post-hash rebuild, second
runtime module, or target-specific replacement main JAR is permitted. Task
acceptance dependencies do not reorder these build-artifact prerequisites.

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

Within the separately authorized task scope, the graph's `start_dependencies`
permit implementation to begin. Its
`acceptance_dependencies` name real integrated components required before
acceptance. Fixtures allow parallel work against a fixed contract, but never
replace the real acceptance dependency.

API acceptance proves declarations, Javadoc, immutable-value rules and facade
binding to the specified private seams. Concrete native behavior is accepted by
its named component tasks and the composed JVM/AOT/Linux gates. Consumer
compilation can use the real locally installed product declarations before complete
package acceptance; fresh-cache resolution, embedded runtime selection and full
packaged execution remain PACKAGING/AOT acceptance. These are distinct acceptance scopes, not permission
to retain successful product stubs or create a circular dependency on release.

After FOUNDATION, the following become dependency-ready against the fixed
Design; only the tasks included in the current authorization may start:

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

Use an isolated checkout based on the current remote `mxc` integration tip.
Task-01 product development and all Design/Plan integration remain on the `mxc`
line; task PRs target only the corresponding repository's `mxc`. Check the actual
base before creation and merge. Integrate after independent review and the
required `CI / Verification`, then verify the merged commit's checks. Do not
promote this work to `main`, create release tags or publish Maven packages.

Before integration, inspect the entire diff for ownership and repository purpose,
run the selected checks, resolve the acceptance dependencies, and obtain an
independent review. Integrate bounded coherent batches. Do not retain unsaved
formal outcomes only in a local worktree, conversation or private scratch note.
