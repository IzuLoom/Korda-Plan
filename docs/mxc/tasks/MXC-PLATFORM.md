# MXC-PLATFORM: Linux backend capability and prerequisite reporting

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Linux backend capability and prerequisite reporting. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed`, the complete public declaration catalog and these normative contracts:

- [MXC-C01: architecture-api](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C04: schema-security-linux](https://github.com/IzuLoom/Korda-Design/blob/25d79c5cdb7afc981c4cf28fec9ad3ebf5e4bbed/docs/mxc/contracts/MXC-C04-schema-security-linux.md).

The graph is the authoritative pin. During `bootstrap_empty` or `foundation_only`, these are intended contract
identities, not a claim that the anchor contains them. An `integrated` pin must point
to the actual merged Design contracts before this packet is considered an implementation input.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/platform/` | Linux platform probes, backend capability mapping and prerequisite diagnostics. |
| `tests/platform/` | Supported/restricted/absent backend fixtures and real host checks. |

Root/module POMs and `module-info.java` have one owner, MXC-FOUNDATION.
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

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-LOADER`, `MXC-ERRORS`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI registers the task-owned gate:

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
