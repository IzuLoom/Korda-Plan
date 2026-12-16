# MXC-PERFORMANCE: Measured latency, throughput and resource-cost acceptance

Status: `planned_candidate`; `implementation_authorized: false`.

## Outcome

Measured latency, throughput and resource-cost acceptance. Implement only this bounded component after separate product authorization.
The paths below belong to the future product repository; no product source is created in Design or Plan.

## Inputs

Read Design commit `59761bcdc01911fa4dd3f87403252e9981da53e5`, the
[complete public declaration catalog](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/api/public-api.json)
and these exact candidate contract revisions:

- [MXC-C03 revision 1: Ownership, async cancellation and bounded IO](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C03-ownership-async-io.md).
- [MXC-C05 revision 4: GraalVM Native Image and automatic FFM configuration](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C05-native-image.md).
- [MXC-C07 revision 5: Testing, resource costs and product CI](https://github.com/IzuLoom/Korda-Design/blob/59761bcdc01911fa4dd3f87403252e9981da53e5/docs/mxc/contracts/MXC-C07-testing-product-ci.md).

The graph is the authoritative pin. This full commit is already merged into
Design `mxc`; the listed contract versions are fixed by that immutable input.
Integrated design inputs remain candidates and do not authorize implementation
or close the explicitly unverified backend/release evidence gates.
Source-dependent work uses MXC `v1.1.0` at `c66201839d63cae2239db5e92f1f1d6076cf5181`
and the source/ABI/API/Schema manifests carried by the pinned Design commit.

## Exact declaration and source inputs

Read this task's exact symbol IDs, source coverage count and test families in `docs/mxc/design-inputs.json` (`task_id: MXC-PERFORMANCE`).
The bound Design `public-api.json` is the complete signature/Javadoc authority;
`coverage-links.json` gives every original source row and rationale. These are
implementation inputs, not proof that a product symbol is implemented. A shared
behavior mapping does not override the exclusive file ownership below.

Use C07's exact workloads: startup 10 warmups/50 measurements, binary
1 MiB/64 MiB output 10/30, 64 KiB ping-pong and simultaneous 16 MiB input plus
16 MiB on each output, concurrency 1/8/32/64, 100 iterations per cancellation
race, 10000 fixture lifecycles and 1000 genuine launches for resource retention.
Verify every byte/checksum and stream fairness before timing. Separate cold
JVM/image startup, warmed client cost and equivalent native/backend baselines.
Report p50/p95/p99 and peak heap/RSS/fds/owner threads with fixed host/load/tool
conditions. Default 64 children permit 48 MiB endpoint queues, up to 2 GiB
retained captures and explicitly requested 1 GiB input, plus copies/native
memory/128 Java owner thread stacks. Each PTY adds two native bridge threads,
so 64 concurrent PTYs may add another 128 native thread stacks; ordinary pipes
do not have that bridge cost. Measure those separate populations and test
constrained heaps and incremental allocation. Include short-lived PTY output
larger than bridge capacity and stalled readers: the selected drain barrier must
preserve bytes or report partial/error, never benchmark silently truncated output
as higher throughput.
Synchronous discovery/telemetry query leases create no SDK executor or process
slot; their concurrency belongs to caller threads. Measure any query workload
separately rather than misreporting the process-owner bound as a global thread
limit for the entire application or native engine.
Freeze a genuine production baseline before applying C07's reproducible >20%
regression investigation rule. This research has no accepted sandbox benchmark.

## Single-product size and extraction costs

Record the complete main-JAR byte size, each embedded runtime family's native
resource bytes and compressed/uncompressed archive totals. Both Linux acceptance
lanes consume the same exact main-JAR digest. Measure cold extraction and warm
cache reuse for only the selected runtimeId; assert that unselected families
are neither extracted nor loaded. Keep packaging/download size separate from
native-backend execution time and resource use.

The selected AOT configuration includes every bundled runtime resource. Record
the corresponding executable-size baseline and per-family resource-byte totals; do not
claim target pruning or introduce a custom pruning Feature as an optimization.
A single multi-runtime JAR does not make the built executable cross-platform.
The current JDK 21 marker-resource probe is not a native extraction, AOT-size or
real sandbox performance result. Retain the genuine-backend prerequisite for
those measurements and report unavailable host lanes separately.

## Files and ownership

| Product path | Ownership and contents |
| --- | --- |
| `tests/performance/` | Reproducible real engine workloads and compact result summarization tools. |

The non-published root aggregator, sole product POM and `module-info.java`
have one owner, MXC-FOUNDATION.
Product check registrations have one owner, MXC-CI. Submit bounded integration
changes to those owners instead of editing their shared files concurrently.
Public facade declarations belong to MXC-API; stable config types to MXC-SCHEMA;
dev-only types to MXC-DEV. Preserve those boundaries.

## Implementation steps

1. Use the C07 measurement protocol with equivalent upstream and Java workloads, fixed native engine/backend, warmup, repetitions and recorded machine conditions.
2. Separate process/backend cost, FFM crossing, Java allocation/GC, buffering, wait scheduling and native memory/descriptor usage.
3. Measure JVM cold/warm behavior and Native Image startup/steady state separately, including streaming, PTY, concurrent waits, cancellation and teardown.
4. Use accepted resource bounds as correctness gates and report observed performance without inventing a universal parity target unsupported by evidence.
5. Keep raw samples local; retain concise reviewed aggregate conclusions, exact conditions and reproduction commands in the authorized product reporting location.

## Behavior and edge cases

Use the exact input contract for defaults, nullability, errors, ownership and concurrency. Do not replace an unavailable native capability with a successful stub, weaken isolation or invent a competing core mechanism.
A missing contract decision is a Design defect, not permission to select a new architecture.
If discovered, stop the affected implementation path and request a reviewed Design amendment;
continue independent work with valid inputs.

For local `mxc` integration, measure on the available matching CPU after the
same-policy correctness controls pass on the genuine backend. Record both resource
inventories and the measured runtime digest. A later cross-CPU release comparison
requires the same complete JAR.
See the [current local Linux integration profile](../test-and-acceptance-plan.md#current-local-linux-integration).

## Dependencies

**Start dependencies:** `MXC-FOUNDATION`.
**Acceptance dependencies:** `MXC-LINUX-TESTS`, `MXC-AOT`, `MXC-CI`.

Start dependencies permit work against reviewed contract fixtures. Acceptance dependencies
must be integrated and exercised as real components before acceptance. A local stub can
isolate a test but cannot satisfy a real engine, backend or AOT gate.

## Validation

Run from the future product root after MXC-CI is accepted and has registered
this task-owned command driver:

```bash
python3 eng/ci/run.py --check mxc-performance
```

Create the task-owned command driver listed in `docs/mxc/product-ci-plan.md`. It must execute the real build/test assertions below; an empty successful script is not acceptance. Register it through MXC-CI.

The gate must run these observable cases and return nonzero on failure:

- Repeated runs produce distributions and resource counts for each required workload.
- Backpressure and concurrent waits stay within documented configured bounds.
- Long repeated lifecycle stress has no unbounded handles, descriptors or buffers.
- Comparisons use equal isolation/backend semantics and identify confidence/variance limits.
- No compiler, mock or document-CI duration is presented as product performance.

Record exact toolchain/engine versions and Linux prerequisites. If a required
CPU/backend/privilege prerequisite is absent, report a blocked gate; do not count
it as a successful skip. Keep raw logs, binaries and experiment material local.

## Acceptance and stopping condition

The owned implementation matches every referenced contract, required positive and
negative cases pass, acceptance dependencies are integrated, public coverage is
traceable, and independent review finds no unresolved critical defect. Retain a
concise reproducible outcome rather than raw logs. Stop at the authorized product
integration boundary; do not publish Maven packages or change another product.
