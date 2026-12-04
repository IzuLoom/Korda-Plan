# MXC-SECURITY-TESTS: No-fallback and isolation regression acceptance

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

No-fallback and isolation regression acceptance. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `a9bc752ae6461ff6bde5a46846f5fab0504c1e4b`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/contracts/MXC-C04-schema-security-linux.md).
- [MXC-C06 revision 3: Single Maven artifact, internal runtime bundles and release acceptance](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/contracts/MXC-C06-maven-distribution.md).
- [MXC-C07 revision 2: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/a9bc752ae6461ff6bde5a46846f5fab0504c1e4b/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-SECURITY-TESTS`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement C07's eight concrete security fixture groups with disposable
files/roots and local listeners in the configured test namespace. Every denied
case requires a corresponding working positive control so a broken host cannot
fake enforcement. Cover readonly/readwrite/deny/missing-overlay paths,
symlink/mount/concurrent replacement, deny-over-allow/CIDR/port/DNS, proxy direct
bypass/provider exit and no-fallback host sentinels. Record Unix-socket exposure
and LXC root/init subtree limits as limitations. Test present-UI Java preflight
separately from upstream accept-and-ignore compatibility. Never disable host
AppArmor, namespaces, seccomp or firewall protections to obtain passing tests.
Security acceptance requires the genuine backend on each applicable JVM/AOT
release lane; fixtures only isolate failure paths.

Race PTY terminal exit with a full bridge pipe, cancellation and client close.
Assert native handle wait/free cannot precede the IO owner's natural EOF or
explicit endpoint-release/failure decision. After a Java-detected drain failure,
the bridge's later native EOF cannot turn partial output into successful capture.
Do not claim detection of native bridge read failures that the C ABI hides.
This is a lifetime/integrity regression, separate from policy enforcement.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `tests/security/` | Required policy denial, fallback prevention, loading integrity and race regressions. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Build the threat-oriented test matrix from C04 without extending the claimed threat model beyond upstream.
2. Prove a denied/missing requested backend never launches the user command outside isolation; use a controlled sentinel outside the sandbox to detect accidental execution.
3. Verify filesystem and network deny behavior, invalid policy rejection, path/symlink treatment and inherited environment/descriptor rules under real supported backends.
4. Exercise runtime jar/library tampering, unsafe extraction, wrong ABI, stale handles, callback-after-close and concurrent destroy as explicit failures.
5. Keep backend limitations and residual upstream constraints visible in acceptance notes; do not label the SDK a stronger sandbox than the engine.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

### Linux-only routing preflight

Before any state-aware native dispatch, including dry-run, reject excluded
containment values and known nonlocal sandbox ID prefixes `iso`, `microvm`,
`wsb`, `wslc` and `w365` (the text before the first `:`). Return
UNSUPPORTED_CONTAINMENT with empty native detail and make zero native calls.
Do not parse or reconstruct the rest of an opaque ID. The fixed native dispatch
can actually route `w365` to a remote Windows service from Linux; platform
compilation is not a local-isolation boundary. Unknown/malformed prefixes may
reach native parsing for its exact error, since the fixed source has no external
route for them. Test both explicit containment and ID routing, with dryRun true
and false, and assert the gateway invocation count stays zero for every excluded
case. No remote Windows probe or network request is authorized by these tests.

Also reject any present top-level excluded backend block: `appContainer`,
`macos_sandbox`, `processContainer`, `seatbelt`, `wslc`, `hyperlight`, `microvm`,
`windowsSandbox`, `isolationSession` or `w365Agents`. This includes a mixed
request whose containment is otherwise valid Bubblewrap/LXC. Check structural
version/phase validation first, then Linux scope, then the separate UI policy
refusal; never ignore an inapplicable policy block. Test each field and a legal
Linux-containment/mixed-excluded-block request with zero native dispatch.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-LINUX-TESTS`, `MXC-POLICY`, `MXC-LOADER`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-security-tests
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Every no-fallback sentinel stays untouched when isolation cannot be established.
- Required denied filesystem/network actions are actually denied by each declared backend lane.
- Tampered native assets and unsafe load paths are rejected before native execution.
- Close/cancellation stress produces no use-after-free, uncontrolled callback or leaked executable child.
- The exact security regression suite runs on both JVM and applicable AOT lanes.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
