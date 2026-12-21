# SR-CI · Route the product checks through existing CI

Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea`

Start dependencies `none`

Acceptance dependencies `SR-BUILD`

Write scopes `.github/actions/setup-jdk/action.yml, .github/ci/gradle.test.mjs, .github/ci/scopes.json, .github/ci/title.mjs, .github/ci/title.test.mjs, .github/ci/verification.test.mjs, .github/workflows/ci.yml, .github/workflows/signalr.yml`

Validation `SR-B03`

## Inputs

- [SR-ARCH revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/architecture.md)
- [SR-LAB revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/lab.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-B03](../acceptance/build.md)

## Implementation sequence

1. Add failing Node selector tests for every title, the aggregate, union, invalid or repeated scope, and unchanged versus retitled PR. Use the existing CI selector branch and locked workflow checks.
2. Add the SignalR flags and reusable jobs from SR-B03. Route SignalR discovery and execution through the catalog’s signalrJava selection on every setup attempt. Keep the original defaults for other scopes. Check all local Gradle names against both projects and lab. Compose security and final verification with existing jobs. Keep workflow code limited to tool provisioning, checkout, job dependencies and task invocation.
3. Use one producer for each qualification checkout and its exact local bytes. Within that job, let Gradle schedule independent readers. Keep unrelated suites on separate jobs. Exercise failure, cancellation, no-selection and previous-verification reuse paths.
4. Test a title-only change and merged event fixture. Confirm no SignalR scope alone selects a host MXC task and no MXC-only title loses its original job.

## Exit

Run Node tests, actionlint and the routing matrix. Check title output, actual selected jobs and final verification. Full suite registrations become selectable only with their real implementations. Do not mark unimplemented checks green.
