# MXC-PLATFORM: Linux backend capability and prerequisite reporting

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Linux backend capability and prerequisite reporting. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `59761bcdc01911fa4dd3f87403252e9981da53e5`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C04-schema-security-linux.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-PLATFORM`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement `Mxc.platformSupport()` and `availableBackends()` as fresh native
queries returning `PlatformSupport`, `AvailableBackend`, `BackendId`,
`BackendCapability`, `IsolationTier`, `ProxyEnforcement` and
`BubblewrapNetworkSupport`. Unknown discovered wire values remain typed values;
they do not become executable containment choices. Intersect native discovery
with the actual SDK route table: process means Bubblewrap; explicit LXC exists;
Hyperlight's CLI presence does not create a streaming SDK path. Retain missing
tool/namespace/AppArmor/firewall diagnostics. Discovery is advisory and must not
run sudo, install prerequisites or weaken host controls. Match the selected
actual CPU/libc/binary requirements without a distribution-name equality gate.

## Client query lifetime

Every synchronous native discovery method enters through the client's counted
open-query lease. It uses caller-confined storage, always copies/frees native
results and releases the lease in finally. It consumes no process/lifecycle slot
and creates no executor. Race query admission with close: an admitted query is
retained through completion, later native queries fail CLOSED, and cached
runtimeInfo remains readable without a native call or query lease.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/platform/` | Linux platform probes, backend capability mapping and prerequisite diagnostics. |
| `tests/platform/` | Supported/restricted/absent backend fixtures and real host checks. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Map the upstream platform/capability API exactly, including Linux backend-specific availability and explicit not-applicable capabilities.
2. Distinguish compile-time support, runtime binary presence, kernel/namespace permissions, privilege requirements and currently usable isolation.
3. Return stable structured diagnostics through C01 types; avoid probing by starting an unisolated process.
4. Preserve the user-requested backend/security level. If the requested capability cannot be satisfied, report the exact unsupported or denied result rather than selecting a weaker backend.
5. Cache only invariants whose lifetime is valid; per-operation policy/prerequisite state must not be frozen from an unrelated earlier successful probe.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.

The local Linux SDK routes are Bubblewrap (default process backend) and explicit
LXC. Hyperlight has a Linux x86_64/KVM CLI but no route in this pinned SDK/C ABI
streaming dispatch: expose the limitation and never use CLI fallback. W365 Agents
is a dev client for a remote Windows service; it is not local Linux isolation.
WSLC, IsolationSession, ProcessContainer, WindowsSandbox and NVX MicroVM are
Windows-specific; Seatbelt is macOS-specific. Keep every such coverage entry
explicitly not applicable or unsupported as Design specifies.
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
**Acceptance dependencies:** `MXC-LOADER`, `MXC-ERRORS`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-platform
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Absent backend binary, denied namespace creation and insufficient kernel feature remain distinct.
- Capability inspection itself does not execute user commands or create an unsandboxed fallback.
- Each Linux-applicable manifest capability maps to a documented public result.
- Unsupported non-Linux capabilities remain explicit dispositions without Linux implementation stubs pretending to work.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
