# MXC-CI: Dependency-aware product validation entrypoint

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Dependency-aware product validation entrypoint. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `be8171fd0d93b615cf684a3532bef6d15ba5afb8`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C07 revision 2: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-CI`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Consume all 29 task IDs and the exact check-to-handler table in
`docs/mxc/product-ci-plan.md`; no dynamically inferred task name may create a
successful empty gate. Each coverage row's `test_families` names one of these
registered gates. Each handler maintains the concrete case IDs that exercise
its mapped symbols/source rows. Keep source selection, real Git event bounds,
changed dependency propagation, prerequisite setup and execution in Python;
YAML is the checkout/event/invocation entry. Required unavailable environments
produce a nonzero blocked result. Product checks are separate from Design/Plan
checks and never publish artifacts during this research.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `eng/ci/registry.py` | Product source/module/check registry and actual consumer dependencies. |
| `eng/ci/run.py` | One local/Actions selector with --check, --all and event-bound diff modes. |
| `eng/ci/checks.py` | Bounded handlers invoking Maven, native build, ABI and Linux acceptance commands. |
| `eng/ci/tests/` | Real temporary-Git dispatcher/dependency tests plus migrated existing release/verification safety tests. |
| `products.json` | Sole product ownership metadata; retain `packages: [mxc]`, remove the SDK Hello smoke expectation. |
| `eng/ci/products.py`, `plan.py`, `verification.py` | Canonical product lookup, planning and final verification behind the shared registry. |
| `eng/ci/check_release_pom.py`, `product_release.py`, `release_tag.py`, `release_notes.py`, `sync_product_choices.py` | Canonical migrated existing release/version/inventory helpers; release tasks submit bounded amendments to this owner. |
| `scripts/ci/` | Existing named CLI files retained only as thin compatibility adapters; no second planner, registry, checker or verifier. |
| `.github/workflows/` | Thin checkout/environment/runner entrypoints and explicitly gated release workflow. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement the exact check IDs used by this graph: one mxc-<lowercase task suffix> per task, except MXC-CI whose self-check is mxc-ci. Register native/header/Schema/generator consumers explicitly.
2. Support python3 eng/ci/run.py --check ID for an exact named gate, --all for the complete declared suite, and normal PR/push event bounds. These are future product commands, separate from the documentation runner in this Plan repository.
3. Classify paths additively, take the dependency closure and deduplicate actions. A Schema change reaches generation, API, JVM/AOT consumers and package gates; a prose-only change selects no product build.
4. Use the actual PR merge base and complete push before/after range; route deleted and both renamed paths. Test registry edits removing a dependency against surviving current users.
5. Declare machine prerequisites and supported Linux CPU/libc lanes per C06/C07. Missing privileged backend support is an explicit blocked required job, never a successful skipped isolation acceptance.
6. Make each gate return nonzero on required test failure or incomplete required evidence. Keep publication behind separate explicit authorization and never upload temporary experimental artifacts from Design or Plan.

## Migrate the actual bootstrap pipeline

Read the pinned single-artifact research record and the existing product paths
before changing them. The actual build currently uses `products.json` smoke
entries to decide both `java -jar` and `native-image -jar` execution; removing
Hello without replacing this rule would silently remove AOT coverage.

1. Keep `products.json` as the sole product ownership declaration and keep the
   product package list `[mxc]`. Remove the SDK Hello smoke value. Put source-to-
   check dependencies in the one canonical `eng/ci/registry.py`; do not copy a
   separate product list into another planner or workflow.
2. Migrate the actual `scripts/ci` implementations into canonical same-stem
   `eng/ci` modules. Preserve existing CLI/environment contracts through thin
   adapters: `products.py product --tree HEAD`; `plan.py [base] [head] --full`;
   `verification.py` with NEEDS/GitHub environment; `check_release_pom.py product
   version`; `set-release-version.sh` forwarding those arguments; `product_release.py
   collect|status|bundle|publish|verify product version candidate`; `release_tag.py
   prepare|check`; `release_notes.py product tag`; `sync_product_choices.py --check`.
   No adapter reimplements selection, version validation, signing or verification.
3. Migrate `test_plan`, `test_verification`, `test_release_pom`,
   `test_product_release`, `test_release_tag` and `test_release_notes` into
   `eng/ci/tests/`, preserving their real-Git and release-safety assertions.
   Add adapter parity and single-registry ownership tests. Old tests may forward
   to canonical tests if compatibility requires their path; they must not fork.
4. Update `.github/workflows/{ci,build,release,release-tag,security}.yml` as thin
   event/checkout/runner adapters. Their plan outputs must derive from the shared
   registry. Select independent consumer JVM and AOT gates from true dependency
   impact, never from a nonempty Hello smoke field. SDK main-JAR invocation is
   replaced by the designated test consumer main. Missing real drivers remain
   visibly blocked until their owning tasks integrate.
5. Retain the external `CI / Verification` check identity and migrate its
   hardcoded Build/Rehearse/CodeQL job expectations to the new declared lane
   plan. Validate required jobs against actual planned and observed results;
   missing, cancelled or required skipped jobs cannot pass. Recheck sparse
   checkout and release-control path lists to include canonical `eng/ci` files
   and use trusted triggering revision controls for release decisions.
6. Public-readback verification compares the exact product POM/main/source/
   Javadoc files, then launches the independent consumer against the downloaded
   SDK and resolved dependencies. It never invokes the new library as a JAR main.
   A legacy Hello verifier is allowed only for read-only replay of the exact
   audited published `0.1.0` at source
   `26191a0c92f611b55055d427abee7ccc61aa5a7e`. Arbitrary tagged smoke metadata,
   an unknown older version or a failed SDK gate must not select that verifier.
7. Preserve committed 0-SNAPSHOT development POMs. The release-version adapter
   stamps a chosen candidate in a disposable checkout before native manifests,
   hashes and Java expectations. Effective product POM version is the only
   runtime sdkVersion input; declaration api_version is not one.

Bootstrap CI acceptance validates scheduling, adapter parity and failures using
controlled command outcomes; it does not claim unfinished engine drivers passed.
RELEASE-ACCEPTANCE and other component tasks later exercise the real consumers
and full candidate with this same runner and canonical helpers. They supply
changes to CI-owned shared files through this owner, preserving one writer.

## Behavior and edge cases

The check registry is the single owner of CI names and dependency edges. Other tasks submit their check registrations to this owner; they do not add private YAML path logic.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** The task-owned validation and reviewed input contracts.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run the task-owned self-tests directly from the future product root, then verify
that this task's new runner and registration execute the same real test entrypoint:

```bash
python3 -m unittest discover -s eng/ci/tests -v
```

The following must also pass before accepting MXC-CI; it is this task's own
deliverable rather than a dependency on a separately accepted copy of itself:

```bash
python3 eng/ci/run.py --check mxc-ci
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- A normal Markdown-only product change selects zero build checks.
- ABI generator changes select all real binding consumers once.
- Two overlapping changed paths invoke a shared check once.
- Multi-commit push, divergent PR, deleted module, renamed input and removed rule are evaluated using real Git fixtures.
- A missing Linux prerequisite is reported distinctly from a test assertion failure and cannot become release success.
- Removing the Hello smoke entry does not remove required JVM/AOT consumer gates; all legacy named CLI adapters use the same canonical planner and verifier.
- Required job omission/cancellation/skip, stale hardcoded job names and incomplete sparse release-control checkout fail the final verification gate.
- Public-readback routes SDK candidates to independent consumers; only the exact audited immutable Hello release can select read-only legacy verification.
- Candidate stamping preserves the committed 0-SNAPSHOT source and precedes native manifest/trust generation; inconsistent versions and unknown downgrade attempts fail.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
