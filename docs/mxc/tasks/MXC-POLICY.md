# MXC-POLICY: Exact filesystem, network and isolation policy enforcement

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Exact filesystem, network and isolation policy enforcement. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `810366750845a5e3d43cb3369f6d53475ff4552a`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C04-schema-security-linux.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-POLICY`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement behavior behind `FilesystemPolicies.availableTools`, `userProfile`
and `temporaryFiles`, each with an ambient overload and an explicit
`List<EnvironmentEntry>` overload, plus `FilesystemPolicyFragment`. Public
config declarations remain SCHEMA-owned; private helpers belong in
`internal.policy`. Explicit lists must not consult ambient environment. Proposals
are immutable values and never auto-grant paths or perform privileged changes.
Preserve the schema's complete filesystem, egress/ingress/peer/port/proxy,
environment, lifecycle and legacy fields without normalization that broadens
access. An explicit UI block, including an empty/default one, fails Linux Java
execution preflight with POLICY_VALIDATION and absent native detail because
upstream Bubblewrap/LXC accept-and-ignore it. Exact JSON structural validation
can still represent UI. Preserve documented LXC subtree/DHCP/IPv6 limitations,
Unix-socket exposure and proxy responsibility; no weaker-backend retry exists.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/policy/` | Versioned policy validation, mapping and backend capability checks. |
| `tests/policy/` | Typed configuration-to-native policy mapping and real denial fixtures. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement every Linux-applicable filesystem/network/security Schema capability and its documented unsupported disposition from C04.
2. Preserve defaults, allow/deny ordering, path semantics, network/proxy behavior and backend-specific limits exactly as upstream defines them.
3. Reject invalid or unsatisfiable combinations before execution where specified, without removing a policy field or substituting a weaker backend.
4. Keep configuration validation, platform capability reporting and actual enforcement evidence distinct in diagnostics.
5. Expose deliberate policy choices through typed API values; prohibit hidden unrestricted fallback after backend failure.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.

Preserve the documented LXC network limitations, including the PID1/firewall
model, DHCP renewal interval and IPv6 restrictions from the source audit. Do not
state that Java enforces a stronger child-subtree network boundary than upstream.
An environment denying `NETLINK_ROUTE` is a real prerequisite failure, not a
reason to omit network policy or execute outside isolation.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-SCHEMA`, `MXC-CONTAINER`, `MXC-PLATFORM`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-policy
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Authorized filesystem/network operations work while specifically denied cases fail under the real selected backend.
- Path traversal, symlink and mount edge cases follow the source-backed backend contract.
- Network denial/proxy/allow-list cases preserve upstream semantics and failure reporting.
- Absent backend, denied namespace or incompatible policy causes no unsandboxed child to start.
- All security-related coverage rows have an implementation, explicit limitation or not-applicable disposition.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
