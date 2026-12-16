# H1 continuation

Resume from the latest PR head targeting **next** in each repository. Work is limited to documentation and its validation. No product changes, merge or publication. Historical MXC permissions are out of scope.

| Checkpoint | Design input | Result | Next work |
| --- | --- | --- | --- |
| Architecture | [754c56f69f59fd096ea16ad07100af2ede2f4a6e](https://github.com/IzuLoom/Korda-Design/blob/754c56f69f59fd096ea16ad07100af2ede2f4a6e/docs/libraries/README.md) | Candidate scope and [dispatch order](../../docs/libraries/README.md) | Independent producer contracts, evidence and graph |
| [workspace](../../docs/libraries/workspace.md) | [caf607d4cffa](https://github.com/IzuLoom/Korda-Design/blob/caf607d4cffab9dc5abe3c6b641a3b041c568a0c/docs/libraries/workspace.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [harness](../../docs/libraries/harness.md) | [a565c15d2c55](https://github.com/IzuLoom/Korda-Design/blob/a565c15d2c55a95d65d5f26aa21a5c415496eede/docs/libraries/harness.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [release](../../docs/libraries/release.md) | [18637eb4c20b](https://github.com/IzuLoom/Korda-Design/blob/18637eb4c20b6e90c7b3eb3886f233025ae99199/docs/libraries/release.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [documents](../../docs/libraries/documents.md) | [4cfbde5ed721](https://github.com/IzuLoom/Korda-Design/blob/4cfbde5ed721415efd1a9243eadfe6743dfb5431/docs/libraries/documents.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [sandbox](../../docs/libraries/sandbox.md) | [05713d51df99](https://github.com/IzuLoom/Korda-Design/blob/05713d51df992e051937ca4979f185556d99e12f/docs/libraries/sandbox.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [engineering](../../docs/libraries/engineering.md) | [dd371e9ee4e9](https://github.com/IzuLoom/Korda-Design/blob/dd371e9ee4e9f963cfdfaa189070ca1c698d3ea5/docs/libraries/engineering.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [usage](../../docs/libraries/usage.md) | [11b3e4ed9dda](https://github.com/IzuLoom/Korda-Design/blob/11b3e4ed9dda859f5018ef37b9d3ebe27c80e562/docs/libraries/usage.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [mcp](../../docs/libraries/mcp.md) | [649969672327](https://github.com/IzuLoom/Korda-Design/blob/649969672327eef4ded6d51a63b896a025c8cba7/docs/libraries/mcp.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [device](../../docs/libraries/device.md) | [fbf5013b0200](https://github.com/IzuLoom/Korda-Design/blob/fbf5013b0200085176387671cf4e0eb2a2f69e9a/docs/libraries/device.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [adk](../../docs/libraries/adk.md) | [c91c8671f75c](https://github.com/IzuLoom/Korda-Design/blob/c91c8671f75c60094583068c3ba82c08d7801429/docs/libraries/adk.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [search](../../docs/libraries/search.md) | [6a97c9289a32](https://github.com/IzuLoom/Korda-Design/blob/6a97c9289a326db2edd87b15c5d76604336d81b8/docs/libraries/search.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [execution](../../docs/libraries/execution.md) | [58d01d83bebf](https://github.com/IzuLoom/Korda-Design/blob/58d01d83bebf10bd530839be0201d2370f5840ff/docs/libraries/execution.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [ci](../../docs/libraries/ci.md) | [d33425e35753](https://github.com/IzuLoom/Korda-Design/blob/d33425e3575348e140b8f14b40fefaaef0d07c73/docs/libraries/ci.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |
| [mcp-bridges](../../docs/libraries/mcp-bridges.md) | [80351f2c6a23](https://github.com/IzuLoom/Korda-Design/blob/80351f2c6a2395d217d46f62509c6477fdf905b8/docs/libraries/mcp-bridges.md) | Candidate packet pushed | Verify pinned inputs and run the packet under separate implementation authority |

## Recovery

Fetch both PR heads, inspect their base and head with gh, and compare the Design input to the recorded commit. Check out clean worktrees, run Python 3 with eng/ci/requirements.txt and run **python3 eng/ci/run.py --all** in each. Check the latest PR-specific CI / Verification separately. Do not trust the branch push check as a substitute. Read the last completed row before assigning unfinished work. Reconcile Design-only checkpoints by reviewing the new immutable input and attaching its Plan packet. Never force-push.

On 2026-12-16 the effective rules for next returned no required checks. Rulesets 28739749 (Design) and 28739755 (Plan) target main and mxc only. The workflow runs on PRs to next. Passing CI and remote enforcement are distinct. No rule settings were changed.
