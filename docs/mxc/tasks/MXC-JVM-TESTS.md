# MXC-JVM-TESTS: Complete ordinary JVM behavioral and fault matrix

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Complete ordinary JVM behavioral and fault matrix. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `302002758edd3a49a0dff7180820f0382f74d96f`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C07 revision 2: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/302002758edd3a49a0dff7180820f0382f74d96f/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-JVM-TESTS`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Compose all public symbol behaviors and source coverage families using
JUnit BOM 6.1.3, Jupiter/Platform launcher and Surefire/Failsafe 3.5.4. Separate
pure API/state tests, labeled native mechanism fixtures and real engine/backend
integration. Real classpath and JPMS consumer execution uses verified packaged
runtime resources from the one product JAR, not an untracked local library override.
Stable and Dev use the same module/dependency. Assert the new runtimeId accessor
matches the selected embedded family and keep experimental authorization explicit. Include all native
status/detail cases, schema corpus, source-backed unsupported paths and C03
race/stream contracts. Fail a required unavailable backend lane as blocked;
the researched NETLINK_ROUTE launcher exit is not a positive isolated run.

Compose the PTY terminal-observation/drain/finalization barrier with capture,
direct readers, cancellation and close. A short-lived child must emit more than
the bridge pipe capacity before exit; delayed readers prove natural EOF preserves
bytes and an expired drain budget yields partial/error. Keep the native LivePty
mechanism regression separate from genuine isolated PTY execution. Include
ordinary-pipe EIO behavior for the transferred PTY endpoints, canonical VEOF vs
raw-mode input closure, and two additional native bridge threads per PTY.

Exercise shared admission and owner retention for handleless Dev lifecycle/dry-run
calls. Controlled blocked-native fixtures must prove before-entry cancellation,
in-flight observer detachment, late-result disposal, exactly-once result
destruction and aggregate client-close behavior. Real Linux generic phases retain
their unsupported results; no cancellation test may invent rollback or success.

Race synchronous discovery/telemetry query leases with client close, native
failure and copied-result translation failure. Admitted queries keep storage
through finally destruction/release; later native queries fail CLOSED. They do
not charge the shared process/lifecycle slot or create another executor. Cached
runtimeInfo remains readable after close without a native entry. Test immutable
numeric equality/hash at extreme BigDecimal scales and ExactRequest's original
text/version equality separately from native execution.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `tests/jvm/` | Public API behavioral suite and controlled native fault/race fixtures. |
| `tests/integration/jvm/` | Real engine JVM integration runner and machine prerequisite reporting. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Turn every supported public coverage row and normative C01-C04 behavior into a named test requirement.
2. Separate pure Java contracts, controlled ABI failure fixtures and real upstream-engine/backend integration so each result states its evidence class.
3. Exercise invalid inputs, allocation errors, native errors, repeated close, callback exceptions, cancellation/timeouts and interrupted waits.
4. Use deterministic coordination for concurrency tests and sustained bounded stress for lifetime/IO leakage; never rely solely on sleeps.
5. Test both classpath and JPMS consumer execution with the documented native-access configuration.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-PROCESS`, `MXC-STREAMS`, `MXC-ASYNC`, `MXC-PTY`, `MXC-POLICY`, `MXC-TELEMETRY`, `MXC-DEV`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-jvm-tests
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- All public supported operations have positive and applicable negative behavioral cases.
- Controlled fixtures verify hard-to-trigger errors without being reported as Linux isolation passes.
- Real engine launch/wait/stream/PTY/security paths run on the declared Linux backend lanes.
- Repeated lifecycle runs reach stable native handle/file-descriptor/buffer counts.
- Failures retain reproducible conditions and return nonzero to the common check entrypoint.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
