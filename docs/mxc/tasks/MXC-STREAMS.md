# MXC-STREAMS: Bounded full-duplex process IO and backpressure

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Bounded full-duplex process IO and backpressure. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `810366750845a5e3d43cb3369f6d53475ff4552a`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C02 revision 3: Native ABI, generated bindings and library loading](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C02-abi-binding-loader.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/810366750845a5e3d43cb3369f6d53475ff4552a/docs/mxc/contracts/MXC-C03-ownership-async-io.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-STREAMS`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement `MxcProcess.stdin/stdout/stderr` and `capture(CaptureOptions)` plus
`Mxc.run*` capture through the C03 native-descriptor engine. Use `CaptureOptions`,
`CaptureOverflow` and `ExecutionResult` exactly, including cloned byte arrays,
per-stream truncation markers and explicit charset decoding. Preserve partial
read/write counts; treat EAGAIN/EINTR, hangup with remaining bytes and EPIPE
according to C03. POSIX errno uses FFM call-state capture, variadic fcntl starts
at argument 2, and signal layouts/constants come from target probes. Snapshot
pending SIGPIPE after blocking it and before each write; consume only a newly
generated signal following EPIPE, preserving preexisting pending signals.
Repeated access returns one serialized wrapper per direction; capture competes
atomically with direct claims and first-wait discard. Never silently steal a
claimed stream or report a drain timeout as complete EOF.
`capture` on inherited stdio fails with IllegalStateException before consumption;
it cannot silently discard a supplied finite input when no pipe exists.

All transferred descriptors, including PTY stdin and merged output, are ordinary
pipes. Keep EIO as an error; no transferred descriptor is a PTY master. For PTY,
the native owner must defer wait/free after terminal observation until this IO
owner reports natural stdout EOF or an explicit incomplete-output decision.
Do not allow the native bridge's one-second finalization cutoff to manufacture
a clean-looking EOF before Java has drained the available output.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/io/` | Input/output adapters, bounded buffers, pumps and per-stream completion state. |
| `tests/io/` | Binary/Unicode/large stream, backpressure, half-close and shutdown cases. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Implement the C01 streaming and capture APIs over native IO using the C03 buffer ownership and scheduling model.
2. Drain stdout and stderr independently while accepting stdin. Do not wait for process exit before draining pipes, and do not serialize full-duplex directions behind one blocked lock.
3. Enforce the exact bounded-memory/backpressure policy. A slow consumer must not trigger unbounded accumulation or hold a native pointer past callback/read validity.
4. Preserve bytes and documented decoder boundaries across partial reads/writes. Handle zero-byte progress, EOF, broken pipe and closed stdin explicitly.
5. Coordinate consumer cancellation, pump failures, process exit and close so every producer has a defined wakeup and cleanup path.
6. Implement capture limits and truncation/failure behavior from C01; do not silently discard output or retain unlimited data.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.

Follow C03's Linux descriptor path: one bounded poll/pump loop coordinates stdin,
stdout and stderr using FFM nonblocking descriptor operations. Record descriptor
ownership and close ordering explicitly. Do not assume Java interruption can
cancel an arbitrary blocking native stream call. Bubblewrap supports inherited
stdio; LXC rejects it in this source version. Capture, pipe and explicit PTY
semantics remain separate and retain their upstream backend dispositions.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Revision 1 buffers, stream claims and shutdown

Use one 256 KiB Java queue per present endpoint and at most a 64 KiB service
quantum per ready endpoint. Poll for at most 20 ms and only include an output
with queue space or stdin with pending bytes. Reuse confined native scratch
buffers. Preserve partial progress, retry EINTR after checking control flags,
and treat EAGAIN/EWOULDBLOCK as readiness backpressure, not EOF.

Capture defaults are 16 MiB retained stdout and 16 MiB retained stderr, overflow
FAIL, at most 16 MiB defensively copied input, and a two-second post-terminal
drain deadline. TRUNCATE retains the configured prefix and continues draining;
FAIL requests termination and reports partial bytes. Capture atomically claims
all endpoints before any data consumption and conflicts with prior direct claims.

First wait or public terminate assigns still-unclaimed outputs to discard drains and closes unclaimed
stdin. It never steals a directly claimed stream; such a caller must drain in
parallel. A later getter/capture of an endpoint assigned to discard/EOF fails.
Capture-owned streams are also preserved. Internal operation-cancellation and
termination flags do not run the public-observer transition or steal capture.
A descendant holding a pipe end cannot extend the terminal drain deadline;
expiry closes through the IO owner and reports incomplete output, never clean EOF.

The same configured deadline, two seconds by default, begins at observed child exit for a PTY bridge,
before native finalization. A full claimed output queue is still backpressure;
if its consumer does not resume before the deadline, retain buffered bytes,
close through the IO owner and surface DRAIN_TIMEOUT/IOException after those
bytes. Explicit forced closure also records incomplete output before allowing
native wait/free. Capture and first-wait discard consumers continue pumping normally to natural
EOF; TRUNCATE remains a deliberate retained-prefix policy rather than a hidden
native truncation. Do not treat arbitrary native bridge failure as detectable
integrity loss when the C ABI exposes only pipe EOF.

An explicit output-stream close instead discards its Java buffer and requests
owner-side endpoint closure. It may cause a workload broken pipe; it is neither
an implicit discard drain nor successful full capture. Preserve that selected
close result when releasing the PTY finalization barrier.

Read/write/flush queue interruption becomes InterruptedIOException, records
accepted/transferred bytes and restores interrupt status. Stdin close rejects new
writes, drains already accepted bytes only within closeTimeout, then requests
owner-side close. On timeout it discards unsent bytes and throws IOException for
incomplete delivery. Never close a native descriptor from the blocked caller.
For PTY, delivered pipe EOF asks the upstream bridge to send canonical VEOF; it
does not guarantee terminal half-close for raw-mode applications. Successful
write/flush proves bridge-pipe delivery, not child consumption or acknowledgement.

Block SIGPIPE on the IO owner before each write's pending-signal snapshot, consume
only newly pending SIGPIPE after EPIPE as C03 defines, and restore the prior mask.
Preserve a preexisting pending signal and do not install a process-wide handler.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-PROCESS`, `MXC-OWNERSHIP`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-streams
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- A real child saturating both stdout/stderr while reading stdin completes without deadlock.
- A deliberately slow consumer respects the measured memory bound and backpressure semantics.
- Binary payloads and split multibyte text round-trip exactly under the chosen byte/text APIs.
- Early consumer close, broken pipe, cancellation and child exit wake all affected IO operations.
- Capture-limit boundary and over-limit behavior match C01 in JVM and Native Image.
- A terminal child exits with queued bridge output larger than pipe capacity; both natural EOF completion and explicit two-second drain failure obey the PTY finalization barrier without silent success after native truncation.
- Direct claimed readers, capture, first-wait/public-terminate discard and TRUNCATE exercise that barrier separately; retained bytes precede any forced-drain IOException.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
