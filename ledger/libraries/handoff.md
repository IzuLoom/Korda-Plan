# H1 continuation

[Design PR 16](https://github.com/IzuLoom/Korda-Design/pull/16) · [Plan PR 36](https://github.com/IzuLoom/Korda-Plan/pull/36) · both target `next`. Scope is documentation and its verification only. No product implementation, merge or publication is authorized. Read the current snapshot first. The checkpoint links below preserve how work arrived, not the inputs for a new assignment.

## Revision and recovery

Design snapshot `9d2a1b92b415cd1d33a79e8ff5425f1958321374`. API inventory `91feaec65ce4d1b7f1deda24de252742565cfbecaa3d4b56782509bd1d8c6061`.

[Behavior index](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/libraries/README.md) · [Java surface](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/api/README.md) · [Implementation packets](../../docs/libraries/README.md) · [Execution graph](../../docs/libraries/graph.json)

**Delivered** · 17 packet pairs, 35 planned artifacts including 9 conditional, 34 Java catalogs with 597 public top-level types. The BOM has no Java API. The existing MXC 0.2.0 is solely a public input, with all three platforms previously tested by the maintainer. The API review added typed preparation, immutable dispatch bindings and recovery of the same sandbox operation after loss of an approval response. ADK owns the agent loop. No model or release credential was used.

**Verified scope** · Linux x64, OpenJDK 27.0.1.1, per-artifact target 17/21/25, 34 independent declaration compilations, 635 class files including nested types, 4,395 descriptors verified with javap. Compiler inputs and reproduction appear in the API index. These are documentation checks. No product JAR, runtime scenario, cloud call, Native Image, marketplace upload or OS qualification was performed for the new modules. See each PR's latest CI / Verification for the current Actions result.

**Implementation rehearsal** · 17/17 paired addenda on this snapshot. Reviewed packets include engineering, workspace, release, sandbox, execution, ci, device, execution-device, mcp, mcp-bridges, harness, usage, adk, harness-tools, documents, search, qualification. Reproduce the simulated work orders and negative controls below. All product gates remain pending.

**Next action** · Review the immutable design and graph together. In Plan run `python3 eng/ci/libraries.py --design ../Korda-Design`. Before an authorized implementation fetch the integrated Design history and add `--integrated`. A nonzero result while Design is pending is expected. If the merged SHA differs, compare trees and rebind the snapshot, manifest, all packet links and graph before dispatch. No mutable branch or superseded checkpoint can substitute.

After approval E1 and E2 can run concurrently with E3 vectors. The independent initial set is workspace, device-contracts, mcp-core, skills, harness-api and release-verification. Add documents-api only under its activation rule. Run `python3 eng/ci/libraries.py --task workspace --public mxc` to retrieve the exact assignment. Read back each authorized Central publication before unlocking its own consumers. The real target-host, provider and credential gates stay pending until their own implementations exist.

Fetch both PR heads, inspect their base and head with gh, and compare the Design input to the recorded commit. Check out clean worktrees, run Python 3 with eng/ci/requirements.txt and run **python3 eng/ci/run.py --all** in each. Check the latest PR-specific CI / Verification separately. Do not trust the branch push check as a substitute. Read the last completed row before assigning unfinished work. Reconcile Design-only checkpoints by reviewing the new immutable input and attaching its Plan packet. Never force-push.

On 2026-12-16 the effective rules for next returned no required checks. Rulesets 28739749 (Design) and 28739755 (Plan) target main and mxc only. The workflow runs on PRs to next. Passing CI and remote enforcement are distinct. No rule settings were changed.

## Reproduce the implementation rehearsal

1. Run both full checks as above. In Plan run `python3 eng/ci/libraries.py --design ../Korda-Design --rehearse` and again with `--optional`. For the full compiled replay add `--members ../fresh-abi` to the expanded command after generating the immutable listings. Check 34 member rosters, 4,395 members and 11,132 member-to-scenario links. For an assigned artifact follow [the member extraction instructions](../../docs/libraries/README.md#resolve-every-member) and [the phase-specific suite](../../docs/libraries/qualification.md#rehearsal-cases). Start with the task sheet and source lines from the pinned revision. Never select just the type rows.
2. The standard run covers 26 artifacts and 447 distinct artifact and candidate scenario pairs. The expanded run covers all 35 and 593 such pairs, including platform alignment, plus eight downstream consumer sets. Both require six rounds. Check 62/74 omitted-coordinate controls and 396/516 synthetic evidence controls respectively. A second identical result cannot replace a missing key. Neither fake publication nor a passing plan validator is a release decision.
3. Regression witnesses include the S-A3 batch digest, hidden HTML roots, stale gateway epochs, duplicate terminal deliveries, ADK confirmation versus approval identity, public-only peer gates and pre-stage TestKit versus sealed plugin acceptance. Recheck the INT-01 reverse-arrival byte trace and the uncertain-launch model before trusting the consumer reports. Use isolated hosts for all real claims. Do not infer product readiness, provider authority, mobile compatibility or Native Image support from this rehearsal.

## Detailed review record

The seven acceptance layers are in [IQ-01 through IQ-11](../../docs/libraries/qualification.md#execution-and-verification). The current binding has 267 case rows and 426 distinct artifact and scenario pairs. A scenario can exercise multiple types. These numbers count planned obligations, not test passes. Follow the [member extraction steps](../../docs/libraries/README.md#resolve-every-member) for exact JVM descriptors and line references. No generated listings belong in Git.

| Review area | Decisions now bound | Recovery check |
| --- | --- | --- |
| Workspaces and execution | Leases, durable reservation, transfer and output watermarks, recovery pagination, explicit writer loss | Interrupt before/after launch, block the oldest delivery, reverse cursor ordering and reopen twice |
| Device and tools | Authenticated relay, attenuated grants, typed progress/cancel, protocol and intent correlation | Lose route ownership, deliver obsolete progress or ACK, never send a second effect |
| Sessions and usage | Encrypted slots, append with writer lease, original state per event, confirmed projection, key rotation, ancestor-aware usage | Reopen after lost ACK, deny scope drift, replay a partial provider stream and correct the same fact |
| Documents and indexes | Byte and scalar positions, deterministic Unicode inputs, isolation, per-backend ranking and migration | Change version during citation, revoke grant before return and interrupt index swap |
| Delivery | Resolver parity, candidate identity, Runner status independent of cleanup, complete matrix and mutation controls | Withhold a mandatory case, mutate evidence, restart verification and refuse an unconfirmed release |

Mechanism probes use controlled fixtures. They do not establish product behavior. Recheck the 54-state one-effect abstraction in Design and its negative self-tests. Then run the full documentation suites in both checkouts and the immutable cross-repository check. For each work order use the same listing fingerprint and bind every member to actual tests before considering runtime evidence. Retain independent host blockers for PostgreSQL, physical OS families, trusted external services, real provider and native consumers. An incomplete or unavailable host is never a passing result.

## Previous PR checkpoints

| Checkpoint | Design input | Result | Next work |
| --- | --- | --- | --- |
| Architecture | [754c56f69f59fd096ea16ad07100af2ede2f4a6e](https://github.com/IzuLoom/Korda-Design/blob/754c56f69f59fd096ea16ad07100af2ede2f4a6e/docs/libraries/README.md) | Candidate scope and [dispatch order](../../docs/libraries/README.md) | Superseded by the active snapshot |
| [workspace](../../docs/libraries/workspace.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/workspace.md) | Reviewed packet | Use current snapshot above |
| [harness](../../docs/libraries/harness.md) | [a565c15d2c55](https://github.com/IzuLoom/Korda-Design/blob/a565c15d2c55a95d65d5f26aa21a5c415496eede/docs/libraries/harness.md) | Candidate packet pushed | Use current snapshot above |
| [release](../../docs/libraries/release.md) | [18637eb4c20b](https://github.com/IzuLoom/Korda-Design/blob/18637eb4c20b6e90c7b3eb3886f233025ae99199/docs/libraries/release.md) | Candidate packet pushed | Use current snapshot above |
| [documents](../../docs/libraries/documents.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/documents.md) | Reviewed packet | Use current snapshot above |
| [sandbox](../../docs/libraries/sandbox.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/sandbox.md) | Reviewed packet | Use current snapshot above |
| [engineering](../../docs/libraries/engineering.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/engineering.md) | Reviewed packet | Use current snapshot above |
| [usage](../../docs/libraries/usage.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/usage.md) | Reviewed packet | Use current snapshot above |
| [mcp](../../docs/libraries/mcp.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/mcp.md) | Reviewed packet | Use current snapshot above |
| [adk](../../docs/libraries/adk.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/adk.md) | Reviewed packet | Use current snapshot above |
| [search](../../docs/libraries/search.md) | [6a97c9289a32](https://github.com/IzuLoom/Korda-Design/blob/6a97c9289a326db2edd87b15c5d76604336d81b8/docs/libraries/search.md) | Candidate packet pushed | Use current snapshot above |
| [execution](../../docs/libraries/execution.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/execution.md) | Reviewed packet | Use current snapshot above |
| [ci](../../docs/libraries/ci.md) | [d33425e35753](https://github.com/IzuLoom/Korda-Design/blob/d33425e3575348e140b8f14b40fefaaef0d07c73/docs/libraries/ci.md) | Candidate packet pushed | Use current snapshot above |
| [mcp-bridges](../../docs/libraries/mcp-bridges.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/mcp-bridges.md) | Reviewed packet | Use current snapshot above |
| [device](../../docs/libraries/device.md) | [64f89cb96b5f](https://github.com/IzuLoom/Korda-Design/blob/64f89cb96b5f6692daeb541738bf0241fa0aa21a/docs/libraries/device.md) | Candidate packet pushed | Use current snapshot above |
| [execution-device](../../docs/libraries/execution-device.md) | [caa669f0c14d](https://github.com/IzuLoom/Korda-Design/blob/caa669f0c14d2bb4fae0558e332471e62dabc9cd/docs/libraries/execution-device.md) | Candidate packet pushed | Use current snapshot above |
| [harness-tools](../../docs/libraries/harness-tools.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/harness-tools.md) | Reviewed packet | Use current snapshot above |
| [qualification](../../docs/libraries/qualification.md) | [49d6720f878e](https://github.com/IzuLoom/Korda-Design/blob/49d6720f878e7b7af14d032be8dd4d138b51521b/docs/libraries/qualification.md) | Candidate packet pushed | Use current snapshot above |
