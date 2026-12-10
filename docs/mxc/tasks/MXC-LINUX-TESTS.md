# MXC-LINUX-TESTS: Actual Linux backend parity and prerequisite matrix

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Actual Linux backend parity and prerequisite matrix. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `810366750845a5e3d43cb3369f6d53475ff4552a`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C05-native-image.md).
- [MXC-C07 revision 4: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-LINUX-TESTS`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Run genuine Bubblewrap and explicit LXC suites independently on compatible
Linux x86_64 and AArch64 hosts, with JVM and Native Image. Ubuntu is an example
runner; no distribution-name or additional minimum-image gate applies. Record
actual kernel, bwrap/LXC/helper/libc/AppArmor/capability prerequisites. LXC
unprivileged no-network and privileged network profiles prove different cases;
never substitute one for another. Include inherited stdio only for Bubblewrap,
LXC rejection, binary pipes, explicit PTY and forced termination/container stop.
All local generic lifecycle routes remain unsupported. Hyperlight CLI, remote
Windows W365 and non-Linux backends have explicit exclusion/refusal cases,
never automatic fallback. Matching-CPU execution is mandatory even if an
artifact can be cross-compiled. Both matching CPU lanes must consume the exact
same reviewed main-JAR SHA-256 containing both internal runtime families. Assert
RuntimeInfo.runtimeId() matches the host and only that family is extracted/loaded.
Build the target-specific AOT consumer from that same JAR with all bundled
resources retained; do not replace it with a CPU-specific main JAR.

For each real PTY backend lane, exceed the output bridge's pipe capacity, let
the child exit, and delay the Java reader. Assert the Java owner waits for
natural output EOF before native finalization, or explicitly records partial
output at the drain deadline/selected closure. Exercise raw/canonical terminal
input separately; bridge-pipe flush is not application acknowledgement and input
close is not a guaranteed raw-mode half-close. Compare observable output while
preserving the native bridge's unreported-reader-error limitation. A successful
standalone LivePty experiment cannot substitute for these isolated backend cases.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `tests/integration/linux/` | Per-backend real integration suites and explicit host prerequisite probes. |
| `tests/integration/parity/` | Shared scenario definitions against upstream and Java SDK paths. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement every applicable Linux backend lane and capability disposition from C04, using real engine/backend execution rather than mock platform results.
2. Run common scenarios through the upstream reference path and Java path with equivalent inputs, security policy, command, filesystem and network conditions.
3. Compare externally observable lifecycle, process status, output, filesystem/network outcomes and errors. Explain allowed language-level API differences without changing native policy.
4. Run on matching x86_64/aarch64 targets where distribution declares support; keep unavailable architecture/kernel/backend conditions visible.
5. Enforce cleanup of processes, sessions, descriptors, mounts and temporary roots even when a case fails or is terminated.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

For local `mxc` integration, run ordinary JVM and Native Image on the available
matching CPU. Exercise each available backend with the same policies in Java and
upstream. Record each unavailable profile and the remaining profile-specific
assertions. The two-CPU matrix below applies to release and promotion.
See the [current local Linux integration profile](../test-and-acceptance-plan.md#current-local-linux-integration).

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-JVM-TESTS`, `MXC-POLICY`, `MXC-AOT`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-linux-tests
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Each declared Linux backend completes its required lifecycle/process/IO/security scenarios.
- Same-scenario Java and upstream observations match the accepted contract.
- Missing privilege, kernel support or backend executable blocks that lane instead of producing a pass.
- Both matching Linux CPU lanes execute ordinary JVM and actual Native Image consumers from the same main-JAR digest against the same engine policy corpus; selected-only runtime extraction is asserted.
- Failure cleanup leaves no stray isolated children or temporary resources.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
