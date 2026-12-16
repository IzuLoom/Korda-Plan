# H1 continuation

[Design PR 16](https://github.com/IzuLoom/Korda-Design/pull/16) · [Plan PR 36](https://github.com/IzuLoom/Korda-Plan/pull/36) · both target `next`. Scope is documentation and its verification only. No product implementation, merge or publication is authorized. Read the current snapshot first. The checkpoint links below preserve how work arrived, not the inputs for a new assignment.

## Revision and recovery

Design snapshot `3125eb4d2088e9a796622a7786d2d698a6dfdd95`. API inventory `3085c62288ffcdfc1e92c95c1c1730b94a6b8e02b8a8450ba18f5044e6198b16`.

[Behavior index](https://github.com/IzuLoom/Korda-Design/blob/3125eb4d2088e9a796622a7786d2d698a6dfdd95/docs/libraries/README.md) · [Java surface](https://github.com/IzuLoom/Korda-Design/blob/3125eb4d2088e9a796622a7786d2d698a6dfdd95/docs/api/README.md) · [Implementation packets](../../docs/libraries/README.md) · [Execution graph](../../docs/libraries/graph.json)

**Delivered** · 17 packet pairs, 35 planned artifacts including 9 conditional, 34 Java catalogs with 578 public top-level types. The BOM has no Java API. The existing MXC 0.2.0 is solely a public input, with all three platforms previously tested by the maintainer. The API review added typed preparation, immutable dispatch bindings and recovery of the same sandbox operation after loss of an approval response. ADK owns the agent loop. No model or release credential was used.

**Verified scope** · Linux x64, OpenJDK 27.0.1.1, per-artifact target 17/21/25, 34 independent declaration compilations, 614 class files including nested types, 4,208 descriptors verified with javap. Compiler inputs and reproduction appear in the API index. These are documentation checks. No product JAR, runtime scenario, cloud call, Native Image, marketplace upload or OS qualification was performed for the new modules. See each PR's latest CI / Verification for the current Actions result.

**Decision review** · 17/17 packets with detailed design and test instructions. Completed packets in this pass: engineering, workspace, release, sandbox, execution, ci, device, execution-device, mcp, mcp-bridges, harness, usage, adk, harness-tools, documents, search, qualification. Next: compare both PR heads and run the cross-repository check below. Keep runtime gates pending.

**Next action** · Review the immutable design and graph together. In Plan run `python3 eng/ci/libraries.py --design ../Korda-Design`. Before an authorized implementation fetch the integrated Design history and add `--integrated`. A nonzero result while Design is pending is expected. If the merged SHA differs, compare trees and rebind the snapshot, manifest, all packet links and graph before dispatch. No mutable branch or superseded checkpoint can substitute.

After approval E1 and E2 can run concurrently with E3 vectors. The independent initial set is workspace, device-contracts, mcp-core, skills, harness-api and release-verification. Add documents-api only under its activation rule. Run `python3 eng/ci/libraries.py --task workspace --public mxc` to retrieve the exact assignment. Read back each authorized Central publication before unlocking its own consumers. The real target-host, provider and credential gates stay pending until their own implementations exist.

Fetch both PR heads, inspect their base and head with gh, and compare the Design input to the recorded commit. Check out clean worktrees, run Python 3 with eng/ci/requirements.txt and run **python3 eng/ci/run.py --all** in each. Check the latest PR-specific CI / Verification separately. Do not trust the branch push check as a substitute. Read the last completed row before assigning unfinished work. Reconcile Design-only checkpoints by reviewing the new immutable input and attaching its Plan packet. Never force-push.

On 2026-12-16 the effective rules for next returned no required checks. Rulesets 28739749 (Design) and 28739755 (Plan) target main and mxc only. The workflow runs on PRs to next. Passing CI and remote enforcement are distinct. No rule settings were changed.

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
