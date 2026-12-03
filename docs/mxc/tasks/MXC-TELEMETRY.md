# MXC-TELEMETRY: Telemetry controls and the Linux consent trampoline boundary

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Implement the exact telemetry query/action surface and Linux not-applicable
semantics. Keep the necessary internal FFM callback stub safe and deterministic.
This packet describes future product work, not an implemented SDK.

## Inputs

Read Design commit `8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 1: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C02 revision 2: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C05 revision 2: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/8eb6737ca90fc00a0343dd4c393ea1e0f6abf8c6/docs/mxc/contracts/MXC-C05-native-image.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

For telemetry source details, read `src/ffi/mxc_ffi/src/lib.rs` and the native/API
coverage manifests. Source facts and the Java facade must agree.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-TELEMETRY`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Expose exactly `Telemetry` and its six controls through `Mxc.telemetry()`;
use `ConsentState`, `ConsentStatusReason`, `ConsentDecision`,
`ConsentActionResult`, `TelemetryPolicy`, `ConsentMessage`, `ConsentPrompt`,
`ConsentStatus`, `ConsentActionOutcome` and `ConsentPresenter`. Linux native
controls return not-applicable, and the presenter's callback count is zero.
The consent request nevertheless passes a valid non-null internal trampoline;
passing null is native status 100, not successful not-applicable behavior.
Preserve `not-applicable` versus action `notApplicable` spellings and the
asymmetric NOT_APPLICABLE collection predicates. Keep the policy from the same
status response; never manufacture consent state or a Linux telemetry service.
Test Throwable containment/native-thread upcalls only in an explicitly labeled
mechanism fixture; it does not establish an actual Linux consent callback.

## Client query lifetime

Native telemetry queries use C03's counted client query lease acquired atomically
with the close gate. Retain caller-confined inputs/results through native return,
destroy matching result storage and release the lease in finally. No process
admission slot or query executor is created. Client close observes active leases;
new native queries after close fail CLOSED. Include close racing consent-policy
inspection, native failure and result translation, without claiming a Linux
native presenter callback that the fixed engine never invokes.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/korda-mxc/src/main/java/io/github/izuloom/korda/mxc/internal/diagnostics/` | Native telemetry adapters, result parsing, static consent trampoline and SDK diagnostic handling. |
| `tests/diagnostics/` | Actual MXC telemetry outcomes, controlled callback safety fixtures and `check.py`. |

Public declarations are owned by MXC-API. Shared native metadata is owned by
MXC-AOT. Root/module build files are owned by MXC-FOUNDATION and gate registration
by MXC-CI. Do not duplicate binding descriptors or introduce a second loader.

## Implementation steps

1. Implement the C01 typed facade for `mxc_telemetry_get_consent`,
   `mxc_telemetry_request_consent`, `mxc_telemetry_withdraw_consent`,
   `mxc_telemetry_get_consent_status`, `mxc_telemetry_needs_consent_prompt` and
   `mxc_telemetry_get_policy`. Preserve exact wire values and result fields.
2. Initialize out storage to zero, decode owned strings/JSON within their valid
   lifetime and call `mxc_string_free` once in every applicable success/failure
   cleanup path. Preserve effective versus stored consent and policy distinctions.
3. Linux telemetry consent/policy is not applicable. Request/withdraw preserve
   the upstream successful `notApplicable` action result; do not display a
   consent UI or pretend a Windows policy exists on Linux.
4. The request ABI rejects a null presenter before choosing the Linux result.
   Allocate a valid static trampoline returning `int` with two pointer parameters
   and keep its stub/context alive through the synchronous call. The actual Linux
   engine must invoke that presenter zero times.
5. Catch every Throwable at the trampoline and convert it to the documented
   presenter-error sentinel; no Java exception may unwind through C. Register the
   same static method through C05 direct-upcall metadata.
6. A controlled native callback fixture may invoke the trampoline and a native
   thread to test FFM lifetime/exception mechanics on JVM/AOT. Label that evidence
   as a mechanism fixture; it is not an MXC Linux callback behavior claim.
7. Implement any C01 SDK-owned diagnostic listener without leaking addresses or
   secrets, executing user code under native locks, or inventing unsupported
   native event streams. Follow C03's declared dispatch and cleanup semantics.

## Behavior and edge cases

There is no generic asynchronous native log/telemetry callback stream in the
pinned Linux C ABI. Do not require real MXC to emit nonexistent callbacks, and do
not add a polling/event framework merely because another platform has a consent
presenter. Native consent callback mechanics and Java-owned diagnostics are
separate responsibilities with separate evidence.

Reject malformed UTF-16 or embedded NUL before encoding the optional locale.
Preserve absent fields and unknown output values according to C01/C04 rather than
coercing them into consent. A failed native call leaves a defined null out pointer;
never free uninitialized memory or free the same owned string twice.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-ABI-GENERATOR`, `MXC-OWNERSHIP`, `MXC-ERRORS`, `MXC-CI`.

Work against reviewed signatures in parallel, then integrate the actual bindings,
lifetime and error paths. Actual Native Image metadata is accepted by MXC-AOT.

## Validation

From the future product root:

```bash
python3 eng/ci/run.py --check mxc-telemetry
```

The task creates `tests/diagnostics/check.py` and registers it through MXC-CI.
Required observable cases are:

- All six actual MXC functions return the source-defined Linux result and typed
  facade mapping, including effective/stored consent and policy distinctions.
- A null native presenter is rejected; a valid static presenter produces the
  Linux result with an invocation counter of exactly zero.
- Owned strings and error results are released exactly once; null/failed out
  storage is never passed to a deallocator.
- The controlled native fixture tests callback exception containment, native
  thread access, stub lifetime and cleanup independently on JVM and Native Image.
- SDK-owned diagnostics, if declared, obey reentrancy/redaction/close rules and
  are not mislabeled as upstream native events.

## Acceptance and stopping condition

Every applicable telemetry helper has the exact typed disposition, real Linux
not-applicable behavior is verified, callback mechanics have correctly labeled
fixture evidence, and the integrated ownership/error/AOT paths agree. Keep
concise conclusions and reproduction conditions; raw probes and binaries remain
local. Stop after the authorized product integration boundary. No consent UI,
Windows experiment, telemetry service or Maven publication is authorized here.
