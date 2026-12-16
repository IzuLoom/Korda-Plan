# DOC-01 · Implement the headless extraction family

[Design input 5f1d1cfea9353735f3580313a007bbc9f41b3d73](https://github.com/IzuLoom/Korda-Design/blob/5f1d1cfea9353735f3580313a007bbc9f41b3d73/docs/libraries/documents.md) · H1 candidate · No implementation or publication.

API input · [documents-api declarations](https://github.com/IzuLoom/Korda-Design/blob/5f1d1cfea9353735f3580313a007bbc9f41b3d73/docs/api/documents-api.md) · [documents-html declarations](https://github.com/IzuLoom/Korda-Design/blob/5f1d1cfea9353735f3580313a007bbc9f41b3d73/docs/api/documents-html.md) · [documents-pdf declarations](https://github.com/IzuLoom/Korda-Design/blob/5f1d1cfea9353735f3580313a007bbc9f41b3d73/docs/api/documents-pdf.md) · [documents-tika declarations](https://github.com/IzuLoom/Korda-Design/blob/5f1d1cfea9353735f3580313a007bbc9f41b3d73/docs/api/documents-tika.md)

Revision 1 · planned candidate. No product or publication authority. Use the immutable DOC-01 revision 1 Design input pinned by this plan. Read the parsing boundary and the selected format's section before writing files. Activate the locator API when two independent consumers require matching citation semantics. Activate each external format only on documented demand. Record the triggering consumer and sample class in the handoff. Do not create empty packages for disabled formats.

## Delivery order and ownership

The module team owns only `modules/<artifactId>/`. Below, `main` means `src/main/java/io/github/izuloom/korda/documents/` and `test` means the matching `src/test/java/` package under that module. Each team owns its `build.gradle.kts`, `README.md`, `src/test/resources/cases/`, `src/main/resources/META-INF/native-image/io.github.izuloom.korda/<artifactId>/` and `consumers/`. Submit registration and lockfile input to the shared build owner. No other team's paths. Use Java with the shared JDK 27 toolchain and release 25 API. Restrict dependencies to public Central, pinned exact versions. No project, substituted, relative JAR, staged sibling or local Maven resolution.

Each team may derive independent test fixtures from this pinned input now. Within a module, assign contract, negative-case and external consumer fixtures to different owners. Compile adapter production paths only after the public documents-api version and binary hashes are verified. Launch HTML, PDF and detection in parallel then. No adapter waits for another. Product integration of a detector with a format parser is an extra host test after both are public.

## documents-api

**DOC-A1 · Values.** No Korda dependency. In `main` add the public records/enums/interfaces from DOC-01, one type per file, plus `internal/Frame.java` and `internal/ScalarIndex.java`. Validate recursively on every construction, copy collections and redact record diagnostics. Build framing vectors before parser code. Check `test/ValueTest.java` and `test/PositionTest.java` first. Add `Positions.java` with quote lookup, explicit access checks and bounded split. Reject oversized split before constructing any chunk.

**DOC-A2 · Text.** In the same package add `TextParser.java`, `DocumentException.java` and package-private `BoundedRead.java`. Implement dispatch, deadline, grant and late publication checks before UTF-8 conversion. Use a monotonic fake clock behind a package-private test seam, blocking stream with a release latch and executor recording dispatch count. No public test hooks. `test/TextParserTest.java` and `test/ResourceTest.java` run the following contract cases. Put deterministic inputs under `cases/text/` or synthesize them using code points.

| ID | Input and action | Expected observable result |
| --- | --- | --- |
| DOC-01A | Domain east, ID d1, revision 1, strict UTF-8 `A😀中\r\nB` where escapes denote CR and LF. Parse, locate [1,3), split size 3 overlap 1. | Eleven input bytes. One block `A😀中\nB` of five scalars. Quote `😀中`, prefix `A`, suffix LF followed by B. Chunks [0,3) and [2,5). Match the four golden hashes below. |
| DOC-01B | Reuse the saved quote on identical bytes. Then target revision 2 containing `Z😀中`. Next try `😀中😀中`, then `Z`, then denied access. | EXACT, CHANGED at [1,3), AMBIGUOUS, MISSING, FORBIDDEN in order. Last three carry no candidate. Original locator never changes. Same revision with altered raw hash fails CONFLICT. |
| DOC-01C | Save `aa` from `baac` then look in `bAAc\|baac\|aaa` and in `aaa`. Tamper saved suffix against the original version. | Unique matching context selects [6,8) with CHANGED. Two overlapping matches in the second case produce AMBIGUOUS. Tampered suffix yields MISSING. |
| DOC-01D | Empty block, BOM, decomposed `e` plus U+0301, lone CR, invalid bytes C3 28, U+0000, lone UTF-16 surrogate, end beyond block, overlap equal to size. | No chunks for empty. Strip BOM once. Preserve two decomposed scalars. LF for CR. MALFORMED for bad bytes or NUL. Invalid constructor, selection and split each fail synchronously. |
| DOC-01E | Limit 10 bytes on case A, then limit 11 with one wrong digest nibble. Run 65,537 scalars with size 1. | LIMIT after at most 11 bytes read, then DIGEST_MISMATCH before parsing. Oversized split fails LIMIT. Exactly one close per opened stream. |
| DOC-01F | Deny before open, revoke after final read, cancel halfway, advance clock to deadline, reject executor and fail close after valid input. | FORBIDDEN with zero opens, FORBIDDEN with no snapshot, CANCELLED, DEADLINE, UNAVAILABLE and CLEANUP. Failure plus close failure preserves the first failure. Borrowed executor stays usable. |

The golden values were independently calculated with Python UTF-8, `int.to_bytes(4,"big")` and hashlib SHA-256, with the declared profile and field ordering. These vectors check framing only.

| Value | SHA-256 |
| --- | --- |
| Raw bytes | `638b7b04fb84b811fb9a8d82ee0a84edde1f611e5ab2a1e015204be945e7df77` |
| Profile | `9ac6d9dc6baa8c5ceb0c7bb3733bf35d0a3dcd8d6830f7f893b6d2058db2719f` |
| Blocks | `5ea820ee9e56cb4678d47d4e214c30dc4bead71205403738dec92657ca6ce5e1` |
| First chunk | `c0c7b0ca6be6355ff9d28d42c093596d0542b1eeee3337377315c786e19eedbd` |

**DOC-A3 · Robustness.** Add `test/ScalarPropertyTest.java`. Seed 161216, 10,000 generated valid scalar strings of length 0–4096. Compare chunk selections against an independent `codePoints().toArray()` reference, check exact reassembly after dropping overlaps, and replay the first failing seed. Repeated single-character input of 4,194,304 scalars with a 4096-scalar match must yield AMBIGUOUS on another version without retaining all match positions. Catch quadratic regressions by checking matcher comparison counts at most `4 × (textLength + quoteLength)` excluding bounded context checks. Review the rejection order, memory estimate and cleanup counters before accepting the API.

## documents-html

**DOC-H1.** Resolve the public API and jsoup pin. Add `main/html/HtmlParser.java` and `main/html/BodyText.java`. Implement the bounded input protocol from Design locally within the adapter using public types. Add `test/html/HtmlParserTest.java`. Verify DOC-01E/F equivalents with format-specific data.

- **DOC-H2** Parse `<html><body><p>A &amp; B</p><script>bad</script><p hidden>secret</p><p>中</p></body></html>`. Expect one block `A & B 中`. Check malformed but recoverable HTML produces identical text and profile on both runtimes. A fragment without the required root fails WRONG_FORMAT.
- **DOC-H3** Inject an image reference pointing at the isolated harness's network sink. Expect zero network requests, no element markup and no metadata. Supply 129 nested elements and 100,001 body children in separate runs. Expect LIMIT, no retained DOM and no emitted chunks. Confirm process quota termination yields no partial data.

## documents-pdf

**DOC-P1.** Resolve the public API and PDFBox pin. Add `main/pdf/PdfParser.java`, `main/pdf/PageStripper.java` and `main/pdf/LimitedWriter.java`. Prevent one huge writer callback from bypassing caps. Check comments and metadata for payload leakage. Add `test/pdf/PdfParserTest.java` with synthetic PDFs generated separately from parsing, including a redistributable embedded font with its license.

- **DOC-P2** Build three pages with text ALPHA, a blank page and text BETA in that order. Expect exactly three blocks with indices 0, second empty and [0,4) on page 3 resolving BETA. Require byte-identical extracted block fixtures across external JVM/native runs including final separators. A 513-page PDF fails LIMIT before processing text.
- **DOC-P3** Check valid password-protected and empty-password encrypted documents both return ENCRYPTED, invalid magic returns WRONG_FORMAT, a header with no usable document fails MALFORMED and a scanned page gives one empty block. A synthetic text stream just above the scalar cap yields LIMIT. Confirm document and scratch handles released by renaming the scratch directory immediately after worker exit on each OS.

## documents-tika

**DOC-T1.** Resolve the public API and Tika Core pin. Add `main/tika/TikaDetector.java` and `test/tika/TikaDetectorTest.java`. Embed only reviewed reachability declarations for the single MIME resource and required Tika internals. No parser pack. Inspect runtime dependency tree for parser plugins.

- **DOC-T2** Detect the synthetic PDF bytes with text/plain requested. Return application/pdf regardless of the declared hint. Use UTF-8 `<!doctype html><html><body>ok</body></html>` for text/html and a ZIP fixture for application/octet-stream. Assert source seen once and closed once. A duplicate MIME resource or missing required one must fail the integration check or yield UNAVAILABLE.
- **DOC-T3** Repeat detection concurrently for 32 requests with unique source IDs and alternating formats, half revoked before read. Exactly 16 detections and 16 denials. A recognized type still requires the selected parser's fresh content hash and grant check.

## Qualification and handoff

1. From the product root run `./gradlew :documents-api:check :documents-api:nativeTest`. After its authorized release, run `./gradlew --parallel :documents-html:check :documents-html:nativeTest :documents-pdf:check :documents-pdf:nativeTest :documents-tika:check :documents-tika:nativeTest` for activated modules only. Substitute `gradlew.bat` on Windows. Use isolated outputs per job. Keep the native fixture's artifact bytes identical to the ordinary external consumer's. Require no fallback, no network, and identical outcomes for the complete case set.
2. In `consumers/` create separate bare Maven and Gradle Java consumers and the native entry point. Resolve only the candidate under test from its isolated staging repository. All other coordinates come from verified public Central versions. Check absence of sibling adapters, Korda execution, Spring and AI. Scan logs using a unique payload marker. Run 1,000 randomized close/cancel operations with maximum eight concurrent workers. Require zero leaked handles, leaked worker processes, writable out-of-scope files, outgoing connections, raw payload markers or incorrectly accepted outputs.
3. Using a real confined child on each claimed OS, force an overrun, worker loss and supervisor cancellation separately. Check enforcement, containment and deletion independently. Missing confinement prevents claiming untrusted-input qualification. Compare a 1 MiB text fixture and fixed 50-page document for 30 warmed runs per host, recording p50/p95, peak RSS, CPU and output hash. Any timeout, policy escape, differing hashes or RSS limit violation blocks promotion. Verify upgrades can reopen archived v1 locators and detect a changed parser profile on identical bytes.
4. Record artifact hashes, host, fixture hashes, case IDs, measured results, remaining blockers and next independent action in the canonical handoff. Do not copy raw documents, output text or staging binaries. A partial platform matrix or missing independent consumer remains unqualified.
