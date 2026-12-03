# MXC-CI: Dependency-aware product validation entrypoint

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Dependency-aware product validation entrypoint. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C07: testing-product-ci](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `eng/ci/registry.py` | Product source/module/check registry and actual consumer dependencies. |
| `eng/ci/run.py` | One local/Actions selector with --check, --all and event-bound diff modes. |
| `eng/ci/checks.py` | Bounded handlers invoking Maven, native build, ABI and Linux acceptance commands. |
| `eng/ci/tests/` | Real temporary-Git dispatcher and dependency tests, without product behavior claims. |
| `.github/workflows/` | Thin checkout/environment/runner entrypoints and explicitly gated release workflow. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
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

## Behavior and edge cases

The check registry is the single owner of CI names and dependency edges. Other tasks submit their check registrations to this owner; they do not add private YAML path logic.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** The task-owned validation and reviewed input contracts..

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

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

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
