# MXC-PTY: Real terminal IO, resize and session shutdown

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Real terminal IO, resize and session shutdown. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `be8171fd0d93b615cf684a3532bef6d15ba5afb8`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C01 revision 2: Architecture and public Java API](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/contracts/MXC-C01-architecture-api.md).
- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C04 revision 3: Exact Schema mapping and Linux security](https://github.com/IzuLoom/Korda-Design/blob/be8171fd0d93b615cf684a3532bef6d15ba5afb8/docs/mxc/contracts/MXC-C04-schema-security-linux.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-PTY`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Implement `Mxc.spawnPty*`, `MxcPtyProcess`, `PtySize` and Dev PTY gateway
calls through the same process/IO ownership. The record is
`PtySize(int columns, int rows)`, default columns 80/rows 24; both dimensions are
1..32767 even though the C carrier is unsigned 16-bit. Reject 0,32768,65535.
PTY has stdin plus merged stdout and no stderr endpoint. Resize uses the bounded
control queue and the exact synchronous/asynchronous interruption protocol in
C03/the declaration catalog; cached size changes only after actual native
success. Native stdio exposes ordinary bridge pipes even for PTY: Java never
receives the terminal master and EIO always remains an IO failure. Execute real
terminal detection, resize and binary data cases in JVM/AOT
on both target CPUs before accepting this task.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `modules/mxc/src/main/java/io/github/izuloom/korda/mxc/internal/pty/` | PTY launch, byte IO, terminal size and closure adapters. |
| `tests/pty/` | Real terminal behavior, resize, EOF, close and cancellation fixtures. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Expose only the PTY operations and options in C01 and map each to the actual Linux C ABI behavior.
2. Implement merged terminal IO through the upstream bridge's ordinary stdin/stdout pipes. Preserve the distinction between a child terminal and the actual transferred pipe descriptors; do not add terminal-master EIO handling or ioctl calls to those pipe fds.
3. Validate resize dimensions and race resize with process exit/close under the handle lease protocol.
4. Use bounded buffering and the accepted async cancellation/wakeup mechanism for blocking terminal reads.
5. Drain or cancel terminal pumps in the precise C03 shutdown order and release native terminal/process/container resources once.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

## Revision 1 terminal values and EOF

Use integer public rows/columns in 1..32767, default 24 rows by 80 columns, even
though the raw C carrier is unsigned 16-bit. The upstream FFI rejects 32768 and
65535; test both boundaries before narrowing to short. Terminal stdout contains
merged output and stderr is absent. Every transferred descriptor is a pipe;
an EIO result remains an IO failure. The upstream bridge consumes master-specific
EOF/EIO semantics internally and does not expose all bridge read failures.

On terminal try-wait, begin the configured Java output-drain deadline (two seconds
by default) and defer native wait/free. Finalize only after the IO owner reports
natural output EOF,
or after Java records an IO/drain failure or the caller's explicit discard/cancel
semantics and the IO owner acknowledges endpoint release. Upstream LivePty
finalization cancels a blocked output bridge after its own roughly one-second
wait: finalizing early can silently lose
buffered terminal bytes. Never use that native cutoff as successful Java drain.
If a claimed output reader stays stalled, retain available bytes and report the
deadline error; do not claim complete output because native finalization returns.

Closing the Java stdin pipe causes the native bridge's canonical VEOF request,
not a guaranteed terminal half-close. A raw-mode application may require its own
protocol or explicit termination. Flush establishes delivery into the bridge
pipe only, not terminal delivery or application acknowledgement. The upstream
bridge adds two native threads per PTY process; include them in resource tests.
Normal EOF proves only the bridge transport's observed end, not integrity when
the native bridge fails without a public error indication.

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-PROCESS`, `MXC-STREAMS`, `MXC-ASYNC`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-pty
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- A real PTY child observes a terminal and the declared initial dimensions.
- Resize changes are observed by the child; invalid dimensions fail before a native unsafe call.
- Binary/control input, EOF and terminal close follow documented Linux behavior.
- A blocked PTY read exits under cancellation/close within its contract without leaking a native descriptor.
- A short-lived child writes more than the bridge pipe capacity and exits while the Java reader is slow. Natural EOF before native finalization preserves the exact bytes; a drain deadline or forced close reports partial/error, never clean success.
- Canonical and raw-mode stdin close tests verify the VEOF limitation; flush is never treated as child acknowledgement.
- A labeled native bridge fixture reproduces early-finalization truncation and verifies the chosen ordering; genuine isolated PTY integration remains a separate required lane.
- JVM and Native Image run the same actual terminal interaction corpus.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
