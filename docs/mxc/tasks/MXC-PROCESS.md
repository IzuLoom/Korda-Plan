# MXC-PROCESS: Process execution, waiting and termination semantics

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Process execution, waiting and termination semantics. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `5b55507403c5e32da17297d1091e66e4185b5b49`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/5b55507403c5e32da17297d1091e66e4185b5b49/docs/mxc/contracts/MXC-C04-schema-security-linux.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-PROCESS`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement the internal services used by `Mxc.run*`, `spawn*` and
`MxcProcess.pid`, `poll`, `waitFor*`, `terminate`, `warnings` and
`outputMetadata`. `poll()` reads the cached terminal observation without
claiming, closing or discarding any stdio. Do not emulate it with a zero-timeout
wait, because the first wait assigns unclaimed endpoints to discard/EOF.
`WaitResult` preserves native exit code, timedOut and the C03 terminal-reason
precedence. Getters use copied Java snapshots; native getter access stays on the
control owner. After terminal try-wait, finish the C03 PTY drain barrier before
native wait; ordinary pipe mode keeps its separate finalization ordering. Copy
metadata and warnings after native wait and before freeing the handle. Nonzero
workload and failed sandbox launcher exits are data; native call failures are
typed SDK errors.

Public `terminate()` is a terminal observer and uses the same first-observer
transition as `waitFor`/`waitForAsync`: still-unclaimed output becomes discard
drain and still-unclaimed stdin closes. It never steals directly claimed or
capture-owned endpoints. Internal owning-operation cancellation/termination
flags do not run this public-observer transition and cannot steal capture input
or output. `poll()` remains cached and side-effect-free.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/process/` | Launch, state, wait, signal/terminate and exit-result adapters. |
| `tests/process/` | Real command invocation, exit/signaling, wait ordering and failure-path tests. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement each declared process launch form without shell-string reinterpretation unless the public API explicitly requests a shell. Preserve arguments, environment, working directory and encoding rules.
2. Use the upstream ownership and blocking behavior audit to route waits and state reads through the C03 operation protocol.
3. Keep natural process exit, nonzero exit, signal termination, caller cancellation and caller timeout as separate observations.
4. Implement the exact native forced tree/container termination; there is no Java graceful-signal or escalation setting. Cancel only terminates a process when the selected operation owns that behavior.
5. Coordinate exit observation with stream draining and process close. Resolve the one terminal result once and ensure abandoned waits do not strand native handles.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Revision 1 execution and terminal protocol

The request execution timeout is unsigned 32-bit integer milliseconds; absent
or zero means no limit. Preserve nonzero values and the upstream launch-relative
deadline. Poll try-wait every 20 ms on the control owner; do not add a second
Java execution deadline starting at queue admission or spawn return.

Termination is the native forced tree/container action, with no promised graceful
SIGTERM stage. Cancellation, caller observation timeout, request timeout, client
close and nonzero workload exit remain distinct reasons/results. A successful
spawn followed by a setup/launcher exit 1 is still a real exit with useful stderr,
not automatic proof that the SDK invocation itself failed.

After observing terminal exit, native wait still runs on the same control owner
for authoritative finalization, followed by warnings/metadata copy before free.
For PTY, first start the configured Java output-drain deadline (two seconds by
default) and wait for natural output EOF or the IO owner's explicit IO/drain
failure or caller-selected endpoint-release result.
Do not call native wait/free early: LivePty finalization has a short native
bridge cutoff that can silently truncate an output pipe under backpressure.
Ordinary non-PTY pipes do not use that bridge barrier. Publish the final cached
WaitResult only after native finalization and retain stream failure separately
without rewriting the chosen process terminal cause. Completion of process
cleanup requires both control cleanup and IO drain/close. Preserve the primary
failure and retain partial output when teardown adds another error.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-CONTAINER`, `MXC-OWNERSHIP`, `MXC-ERRORS`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-process
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Argument/environment Unicode, empty arguments and working directory are faithfully received by a real child.
- Zero/nonzero exit, signal termination and launch failure stay distinguishable.
- Repeated and concurrent wait/state requests follow the documented sharing contract.
- Terminate racing natural exit remains idempotent and retains the correct exit evidence.
- Public terminate handles unclaimed endpoints like the first wait, while direct/capture ownership remains intact; internal cancellation flags never invoke the public endpoint-claim transition.
- Process close during a blocked wait neither frees a live native handle nor waits forever outside C03 bounds.
- PTY terminal observation starts the drain deadline but cannot trigger native wait/free until natural bridge EOF or an explicit incomplete-output decision; ordinary pipe exit ordering remains independently tested.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
