# H1 continuation

Resume from the latest PR head targeting **next** in each repository. Work is limited to documentation and its validation. No product changes, merge or publication. Historical MXC permissions are out of scope.

| Checkpoint | Design input | Result | Next work |
| --- | --- | --- | --- |
| Architecture | [754c56f69f59fd096ea16ad07100af2ede2f4a6e](https://github.com/IzuLoom/Korda-Design/blob/754c56f69f59fd096ea16ad07100af2ede2f4a6e/docs/libraries/README.md) | Candidate scope and [dispatch order](../../docs/libraries/README.md) | Independent producer contracts, evidence and graph |
| [workspace](../../docs/libraries/workspace.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/workspace.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [harness](../../docs/libraries/harness.md) | [a565c15d2c55](https://github.com/IzuLoom/Korda-Design/blob/a565c15d2c55a95d65d5f26aa21a5c415496eede/docs/libraries/harness.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [release](../../docs/libraries/release.md) | [18637eb4c20b](https://github.com/IzuLoom/Korda-Design/blob/18637eb4c20b6e90c7b3eb3886f233025ae99199/docs/libraries/release.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [documents](../../docs/libraries/documents.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/documents.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [sandbox](../../docs/libraries/sandbox.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/sandbox.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [engineering](../../docs/libraries/engineering.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/engineering.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [usage](../../docs/libraries/usage.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/usage.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [mcp](../../docs/libraries/mcp.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/mcp.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [adk](../../docs/libraries/adk.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/adk.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [search](../../docs/libraries/search.md) | [6a97c9289a32](https://github.com/IzuLoom/Korda-Design/blob/6a97c9289a326db2edd87b15c5d76604336d81b8/docs/libraries/search.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [execution](../../docs/libraries/execution.md) | [182e619521cf](https://github.com/IzuLoom/Korda-Design/blob/182e619521cf01c44b4d833f6d4b1306f1b42082/docs/libraries/execution.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [ci](../../docs/libraries/ci.md) | [d33425e35753](https://github.com/IzuLoom/Korda-Design/blob/d33425e3575348e140b8f14b40fefaaef0d07c73/docs/libraries/ci.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [mcp-bridges](../../docs/libraries/mcp-bridges.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/mcp-bridges.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [device](../../docs/libraries/device.md) | [64f89cb96b5f](https://github.com/IzuLoom/Korda-Design/blob/64f89cb96b5f6692daeb541738bf0241fa0aa21a/docs/libraries/device.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [execution-device](../../docs/libraries/execution-device.md) | [caa669f0c14d](https://github.com/IzuLoom/Korda-Design/blob/caa669f0c14d2bb4fae0558e332471e62dabc9cd/docs/libraries/execution-device.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [harness-tools](../../docs/libraries/harness-tools.md) | [3a6498b95917](https://github.com/IzuLoom/Korda-Design/blob/3a6498b959178de6a8c97d7b17b9bcc0f69e1ae7/docs/libraries/harness-tools.md) | Reviewed packet | Check dependencies and run after implementation authorization |
| [qualification](../../docs/libraries/qualification.md) | [49d6720f878e](https://github.com/IzuLoom/Korda-Design/blob/49d6720f878e7b7af14d032be8dd4d138b51521b/docs/libraries/qualification.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |

## Revision and recovery

Design snapshot `6f2b99264221dde3273da1d8b39dfed967061eeb`. The [task graph](../../docs/libraries/graph.json) and [index](../../docs/libraries/README.md) have one active pin for all contracts. Prior checkpoint links record the earlier handoffs. Use the snapshot and packets for active inputs. The graph is ready for review. Freeze upstream declarations before each adapter.


**API checkpoint** · [Reviewed declarations](https://github.com/IzuLoom/Korda-Design/tree/3cd2d918d3c36aef0ddfc3f2903bca01111d0ec4/docs/api) · 491 public types across 25 artifacts passed the isolated declaration check under JDK 27.0.1.1. These inputs supplement the behavior pin pending a final combined snapshot. No runtime qualification.

Fetch both PR heads, inspect their base and head with gh, and compare the Design input to the recorded commit. Check out clean worktrees, run Python 3 with eng/ci/requirements.txt and run **python3 eng/ci/run.py --all** in each. Check the latest PR-specific CI / Verification separately. Do not trust the branch push check as a substitute. Read the last completed row before assigning unfinished work. Reconcile Design-only checkpoints by reviewing the new immutable input and attaching its Plan packet. Never force-push.

On 2026-12-16 the effective rules for next returned no required checks. Rulesets 28739749 (Design) and 28739755 (Plan) target main and mxc only. The workflow runs on PRs to next. Passing CI and remote enforcement are distinct. No rule settings were changed.
