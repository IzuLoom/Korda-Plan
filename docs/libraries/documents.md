# DOC-01 · Implement the headless extraction family

[Design input 9d2a1b92b415cd1d33a79e8ff5425f1958321374](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/libraries/documents.md) · H1 candidate · No implementation or publication.

API input · [documents-api declarations](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/api/documents-api.md) · [documents-html declarations](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/api/documents-html.md) · [documents-pdf declarations](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/api/documents-pdf.md) · [documents-tika declarations](https://github.com/IzuLoom/Korda-Design/blob/9d2a1b92b415cd1d33a79e8ff5425f1958321374/docs/api/documents-tika.md)

Revision 3 · planned candidate. No product or publication authority. Use the immutable DOC-01 Design input pinned by this plan. Read the parsing boundary and the selected format's section before writing files. Activate the locator API when two independent consumers require matching citation semantics. Activate each external format only on documented demand. Record the triggering consumer and sample class in the handoff. Do not create empty packages for disabled formats.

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

**DOC-A3 · Robustness.** Add `test/ScalarPropertyTest.java`. Use the DR02 generator with seed 161216 for 10,000 valid scalar strings of length 0–4096. Compare chunk selections against an independent `codePoints().toArray()` reference, check exact reassembly after dropping overlaps, and replay the first failing seed. Repeated single-character input of 4,194,304 scalars with a 4096-scalar match must yield AMBIGUOUS on another version without retaining all match positions. Catch quadratic regressions by checking matcher comparison counts at most `4 × (textLength + quoteLength)` excluding bounded context checks. Review the rejection order, memory estimate and cleanup counters before accepting the API.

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

## Execution and verification

This packet extends DOC-A1…DOC-T3 with decision-level checks for every exported type. A module owns its package tree only. The path column is module-relative with Java brace groups denoting one same-named file per listed type. Implement every record constructor and accessor, all validation, identity and redaction semantics and every method from the corresponding typed declaration. The module owner owns package-info.java, module build, fixture declarations and external consumer. Split the remaining files by row. No adapter imports a neighbor's internal helpers.

### 1. Declaration and behavior ledger

| Decision | Top-level declarations | Production paths | Tests | Required observation |
| --- | --- | --- | --- | --- |
| DEC-documents-api | Source, DocumentVersion | src/main/java/io/github/izuloom/korda/documents/{Source,DocumentVersion}.java | DOC-01A, DX01 | Exact version tuple, profile and raw digest stay distinct. Invalid revision, ID, pairing and hash shape fail before publication. |
| DEC-documents-api | Block, Snapshot | src/main/java/io/github/izuloom/korda/documents/{Block,Snapshot}.java | DOC-01D, DX02 | Canonical page numbering, normalized text and digest. No post-construction list mutation. |
| DEC-documents-api | Locator, Chunk | src/main/java/io/github/izuloom/korda/documents/{Locator,Chunk}.java | DOC-01A, DX03 | Scalar offset and quote lengths agree. Recomputed chunk ID matches each known frame. |
| DEC-documents-api | Status, Resolution, Access | src/main/java/io/github/izuloom/korda/documents/{Status,Resolution,Access}.java | DOC-01B, DX04 | Only EXACT and CHANGED reveal a candidate. Authorization failure at either boundary yields FORBIDDEN. |
| DEC-documents-api | Positions | src/main/java/io/github/izuloom/korda/documents/Positions.java | DOC-01C, DOC-A3, DX05 | Select, resolve and split agree with independent range and overlap oracles. No cross-page hit or unbounded hit list. |
| DEC-documents-api | Limits, Request | src/main/java/io/github/izuloom/korda/documents/{Limits,Request}.java | DOC-01E, DX06 | All four limits equal defaults at the maxima. Out-of-bounds limits and unsupported MIME essence fail synchronously. |
| DEC-documents-api | Input, Control | src/main/java/io/github/izuloom/korda/documents/{Input,Control}.java | DOC-01F, DX07 | Each authorized call owns one fresh stream with exactly one close. At most one excess probe byte. No opens after denial. |
| DEC-documents-api | Detector, DocumentParser, TextParser | src/main/java/io/github/izuloom/korda/documents/{Detector,DocumentParser,TextParser}.java | DOC-01A, DX08 | Constructor borrows its executor. Detection and extraction read independently. Strict UTF-8, CR and BOM behavior survive every input split. |
| DEC-documents-api | Failure, DocumentException | src/main/java/io/github/izuloom/korda/documents/{Failure,DocumentException}.java | DOC-01F, DX09 | Every enum round-trips by name. Stable error priority, no stack cause with input bytes, exactly one completion. |
| DEC-documents-html | HtmlParser | src/main/java/io/github/izuloom/korda/documents/html/HtmlParser.java | DOC-H1, DOC-H2, DOC-H3, DX10 | detect and parse remain independent. Golden body, depth cutoff and pre-removal node counts match with zero fetches. |
| DEC-documents-pdf | PdfParser | src/main/java/io/github/izuloom/korda/documents/pdf/PdfParser.java | DOC-P1, DOC-P2, DOC-P3, DX11 | Page callbacks preserve the blank middle page. Ciphertext, denied extraction, malformed structures and quotas release no partial result. |
| DEC-documents-tika | TikaDetector | src/main/java/io/github/izuloom/korda/documents/tika/TikaDetector.java | DOC-T1, DOC-T2, DOC-T3, DX12 | The pinned MIME table appears once. Only three allowed essences escape, with no parser pack or implicit service lookup. |

### 2. Private files and parallel work

* Core values owner writes `internal/Frame.java` and `internal/ScalarIndex.java` in the API package's internal subpackage. Expose implementation helpers across that artifact's Java packages only through unexported internals. Frame has putField, putUnsigned, putVersion, putBlocks and finish operations. ScalarIndex builds validated boundaries once and maps windows without rescanning preceding text. Use a single implementation per artifact. Add `ValueTest` and `FrameTest` before linking Positions.
* Core positions owner implements `Positions.java` with private prefix-table, match-observer and checked split preflight. No injected runtime or database. Add `PositionTest` and `ScalarPropertyTest`. The stream owner independently implements package-private `BoundedRead.java`, `LineNormalizer.java` and `TaskOwner.java` beside TextParser. Add `ResourceTest` and `TextParserTest` with package-scoped clock and stream fakes. Constructor validation remains in the published records.
* For each adapter, keep local package-private `VerifiedRead.java` and `TaskOwner.java` under its package suffix. Reproduce the admission, hash, close and final-check protocol against public ports. HTML uses `BodyText.java`, PDF uses `PageStripper.java` and `LimitedWriter.java`, Tika uses `MimeTable.java`. Private copies may not be pulled from another module by source set, project dependency or local test JAR. Run the same external protocol assertions for every advertised member.
* A separate test owner prepares `consumers/java/`, `consumers/kotlin/` and `consumers/native/` with independent entry points per module. Build an isolated fixture under `src/integrationTest/java/io/github/izuloom/korda/documents/fixture/` in each artifact that needs worker tests. Use `WorkerParent`, `SyntheticChild`, `AttemptJournal` and `CrashCutTest` for bounded exchange, injected termination and restart. This fixture is an external contract test. It adds no parser production scheduler or storage dependency.

### 3. Core byte and algorithm cases

| ID | Arrange and execute | Exact assertions |
| --- | --- | --- |
| DX01 | Construct the DOC-01A profile and the HTML/PDF profiles using independent framing. Mutate parser only, upper-case digest, introduce a 97-character ID, then revision 0. | All invalid input shapes fail synchronously. The HTML profile is `bb1d8ab9ad14ded130457fcee2eb29f35282862a7e5e372c4166c93bca808187`. The PDF profile is `6d6f90712ca500ddbd990e2f9ff5d7d1a8f6056d988b593521d775fac2aafa50`. |
| DX02 | Start with a mutable one-element block list containing empty page 1. Construct the snapshot. Clear the list. Attempt to replace a returned block. Repeat with a gap, duplicate page, CR, NUL and incorrect textHash. | One immutable empty block remains. Digest `096c170a694280f935ba8797505835d36fb5bdd9ae2e870c74d717bfdb1a494d`. Mutation through returned list fails. Malformed snapshots are never accepted. |
| DX03 | Use DOC-01A and compare its entire 42-byte text digest frame. Capture `[1,3)`. Repeat at page edges with 33 characters before and after. Flip one chunk digest nibble. | UTF-16 indices 1…4, UTF-8 indices 1…8 after LF normalization. Contexts truncate to 32 scalars each. Forged ID fails. |
| DX04 | For an exact quote check allow at entry and deny on final poll. Throw during the first policy lookup. Repeat on conflicting raw hashes, then allow both. Construct every Status with both a present and an absent candidate. | Revoked and throwing cases reveal only FORBIDDEN. Authorized conflict gives CONFLICT. Exactly five of the ten status/candidate combinations are valid. |
| DX05 | Implement a reference using raw scalar arrays and direct substrings. Enumerate all 37,026 small split inputs and the three large overlapping cases below. Run the saved quote `aa` against two pages ending and starting with a single a. | Counts, sums, contexts and offsets agree. No match across page boundary. No locator allocated before both preflight sums pass. |
| DX06 | Exercise 1 and maximum boundaries of all four limits, plus zero and maximum plus one byte, scalar, page or nanosecond. Supply a MIME parameter or upper-case essence. | Positive bounds accepted, all malformed requests rejected, no executor submission. |
| DX07 | Return exactly cap bytes followed by EOF, then cap+1 with an incorrect hash. Make a positive-length read yield zero. Fail a final close after success or after digest mismatch. | Success, LIMIT, IO, CLEANUP, DIGEST_MISMATCH respectively. Zero unbounded loops. Open count equals close count. |
| DX08 | Provide DOC-01A as one-byte reads and every possible two-part split. Separately test hex `efbbbfefbbbf41`, `410d0d0a42`, `c080`, `eda080` and `f09f98`. Swap bytes after detect, before parse. | Original snapshot invariant. First two decode to U+FEFF followed by A and A followed by two LF and B. Remaining byte strings yield unknown on detect and MALFORMED on parse. Swapped data fails expectedHash. |
| DX09 | At the exact deadline also revoke and cancel. Repeat with permission retained. Reject executor submission. Iterate all Failure names and construct an exception per code. Inject a canary into an IOException. | FORBIDDEN then CANCELLED then UNAVAILABLE. Accessor and enum name agree. Future terminal callback count 1, no canary, the host pool still executes a sentinel. |

For DX05, 65,536 one-character splits succeed and 65,537 fail LIMIT. At the maximum block size 4,194,304 use size 4096 with overlaps 2048, 2049 and 2050. Require (2047 chunks, 8,384,512 scalars), (2048, 8,388,607) and LIMIT respectively. For the repeated-quote stress case in DOC-A3 choose the saved quote at least 32 characters away from either end so both contexts match multiple overlapping positions. Count **scalar comparisons**, excluding the fixed context test, in a test build. Do not use a timing threshold as proof of linear work.

### 4. Vendor consumers and exact reproduction

1. **DX10.** Run DOC-H2 on the isolated adapter. Assert the framed text digest from Design, the profile in DX01 and exactly one page. Check tags preceded by ASCII whitespace and a BOM, `<htmlx>` and `<html>`. Only the last of the two literal tags qualifies. Construct 127 nested div elements with no text beneath body and then 128. Body at depth one produces accepted depth 128 and rejected depth 129. Separately insert 99,999 and 100,000 empty span children of body. Expected totals are 100,000 and 100,001. Repeat by setting hidden on body itself. For a separate nested-hidden fixture replace a counted node with a hidden div rather than adding one. No filtering or malformed-input recovery may move the quota check after removal.
2. **DX11.** Generate three separate pages in memory with the reviewed font, at (72,720), 12 pt, one text operation on first and third and no stream on the second. Compare exact output bytes and block digest from Design. Run start/end event sequences 1,3 and 1,1 manually on a test stripper seam. The first leaves the middle slot empty and the second fails MALFORMED. Feed a surrogate pair and CRLF split over separate writes, including zero-length writes. A dangling surrogate fails MALFORMED. A single write over quota stops at the first excess scalar. Encrypted PDF rejection is tested separately from an unavailable crypto provider, with zero extracted bytes in both cases.
3. **DX12.** Load the pinned XML once per call. Record its cardinality, 399,103 bytes and SHA-256 in Design. Replay the five synthetic inputs listed there. Require application/pdf, text/html, application/octet-stream, text/plain, application/octet-stream after allowlisting. Insert a second resource of identical name, remove it and separately edit one byte. Each corrupted installation must be rejected. Drive 32 invocations at a barrier on four workers. No cross-thread metadata, stale classification or forbidden result.
4. To reproduce the independent mechanism observations, compile only disposable synthetic probes against the release JARs and [PDFBox POM](https://repo.maven.apache.org/maven2/org/apache/pdfbox/pdfbox/3.0.8/pdfbox-3.0.8.pom) and [Tika POM](https://repo.maven.apache.org/maven2/org/apache/tika/tika-core/4.3.0/tika-core-4.3.0.pom). Use PDFBox IO and FontBox 3.0.8, commons-logging 1.4.0, commons-io 2.22.0, SLF4J API 2.0.20, commons-secure-xml 1.1.1, commonmark with GFM tables and strikethrough 0.33.0. Limit the fixture heap to 256 MiB. Keep unrelated adapters off each product-consumer classpath. Only licensed synthetic test data may enter fixtures.

### 5. Controlled crash and restart schedule

Run a disposable host fixture at each barrier below. The parent owns a grant counter, immutable attempt ID, isolated staging directory and a separate transaction log. Wait for the named barrier, terminate the **test child only** or release the fault, wait for process-tree evidence, then start a fresh coordinator against the same private fixture directory. Inspect the host records through the authorized fixture reader.

| Case | Barrier and fault | Required visibility after recovery |
| --- | --- | --- |
| DX13 | Child has announced length, parent has half the response. Terminate the child. Then replay with length above 18 MiB and duplicate frame. | No snapshot or version row. IO on premature EOF, LIMIT before overlong allocation, MALFORMED for a duplicate. Exactly one cleanup receipt for the attempt. |
| DX14 | Hold completed frame before authority check. Revoke. In another run fail scratch disposal. | FORBIDDEN then CLEANUP. No exposure. Quarantine only the affected attempt. A disjoint worker remains eligible. |
| DX15 | Terminate the fixture publisher immediately after syncing private bytes, then on a new run immediately after head commit but before acknowledgement. | First restart has no visible version and an identified orphan. Second finds one version and returns the same digest on recheck. Conflicting replay never rewrites the prior record. |
| DX16 | Import an archived v1 fixture. Reject a changed profile with old hash, unsupported schema and inconsistent body length. Force failure between writing the parallel view and switching the head. | Original bytes and saved locators unchanged. No changed head without successful CAS. A subsequent authorized read reproduces the old digest. |

### 6. Native and dependency failure isolation

Use the ENG-01 sealed consumer inputs for `:documents-api:integrationTest` and `:documents-api:nativeTest` then each activated adapter's corresponding tasks against its own sealed candidate after public API verification. Keep all native and JVM fixtures distinct per process. Assert IDs DX01–DX09 on the API, DX10 on HTML, DX11 on PDF, DX12 on Tika and DX13–DX16 in each activated host fixture. Runtime resource negatives must remove one required item in a separate image or installation. For PDF inspect actual CMap and embedded font execution. For HTML verify decoded named entities. For Tika verify the audited XML. Missing active metadata may never produce a successful empty extraction. Test an image built with one scratch directory and run from a different private location, no ambient source tree or JDK. Keep the candidate digest stable across the pair.

### 7. Completion and regression rule

For every selected case retain the ID, artifact digest, dependency-lock digest, JVM/image identity, host and backend, normalized outcome, SHA-256 of synthetic content, close count, exit and cleanup evidence. Do not retain raw content or host paths. Fail a case on an unobserved assertion, unexpected operation, active writer after cleanup, publication before final authorization, or hash divergence. A changed dependency or normalization profile reruns the core golden vectors, the affected adapter, migration and worker cuts. Block only the affected format's support claim on a missing external prerequisite. If the API identity contract itself fails, block every new consumer of that identity until the restored public version resolves and passes again.

## Rehearsal cases

Build DR01 and DR02 first with independent framing and generation code. Each adapter owner then runs its own row separately after documents-api is publicly verified. Use the same case IDs for every advertised JVM and native consumer. Run DR06 against each installed worker, including the detector. These fixtures use local synthetic bytes only.

| Binding | Public types | File | Cases | Observation |
| --- | --- | --- | --- | --- |
| DEC-documents-api | Source, DocumentVersion, Block, Snapshot, Locator, Chunk, Positions, Access, Resolution | src/test/java/io/github/izuloom/korda/documents/GoldenSnapshotTest.java | DR01, DR02 | Independent framing and randomized scalar slicing match. A conflicting extraction is never presented as a relocated citation. |
| DEC-documents-api | Control, Input, TextParser, Request, Limits, Failure, DocumentParser, Detector | src/integrationTest/java/io/github/izuloom/korda/documents/fixture/WorkerParent.java | DR01, DR06 | One bounded input, one response, no result from a second frame, invalid dispatch or unsupported invocation. |
| DEC-documents-html | HtmlParser | src/test/java/io/github/izuloom/korda/documents/html/RootVisibilityTest.java | DR03, DR06 | A hidden root or ancestor suppresses output even when a detached DOM node retains text. Quotas still apply. |
| DEC-documents-pdf | PdfParser | src/test/java/io/github/izuloom/korda/documents/pdf/AdmissionTest.java | DR04, DR06 | Magic recognition is independent of structural proof. Invalid data cannot publish an empty success. |
| DEC-documents-tika | TikaDetector | src/test/java/io/github/izuloom/korda/documents/tika/ClassifierTest.java | DR05, DR06 | Exact MIME suggestions never change a parser's independent verification. No need for a parser in the detector build. |

**DR01.** Use DOC-01A exactly. For the worker test fix attempt a1, PARSE, text-1, limits 11 bytes, 5 scalars, 1 page and a frozen 1000000000 ns remaining. Compare lengths and raw SHA-256 against this independent Python struct.pack big-endian and hashlib replay. The first four rows omit the transport length. The last three include it. The LIMIT row is a simulated failed response to the same attempt with no snapshot.

| Frame | Bytes | Digest |
| --- | ---: | --- |
| Snapshot | 281 | `b1feb51ba0bb40832741e9b013d7056f83580ff3659723be6ee3ce0943ed49ee` |
| Locator [1,3) | 294 | `30e695b63632ff769d58a1c8217cb16f6fecd90b9d3f705feb469bf2649f805e` |
| Chunk [0,3) | 362 | `1a40d9e769f1bf5d2400a78ec0716c43693d28d24cfba7db8ffdd486b099126e` |
| Chunk [2,5) | 362 | `753858a9a4ca780ae17324a2001f917374e7d3b225c1df378fca0ceb0490e320` |
| Input | 189 | `0c783390a0b6f0c109c5779bc4e5d4446e1eba778195ef9b234c34378b4ccd67` |
| PARSED response | 390 | `abd89f0b13c480eca67285b054620277b3cacfc9bb8c4d8e612defdedff91028` |
| FAILED response | 114 | `dfcad3638817294c4102c76654e1a701ca116402acac428ca70fa23e40656466` |

Rebuild a second structurally valid snapshot with final B replaced by C, recomputed textHash and unchanged source, rawHash and profileHash. An authorized resolver reports CONFLICT even though the literal quote remains. Revoking either grant before disclosure yields FORBIDDEN. With an executor invoking the task synchronously inside execute require UNAVAILABLE and no source open. For an unsupported requested type and denied permission, a non-rejecting asynchronous executor gives FORBIDDEN before any source open.

**DR02.** Use a 32-bit unsigned state starting at 161216. Each draw first advances state to (1664525 × state + 1013904223) modulo 4294967296, then returns the unsigned state. For case i from 0 through 9999 draw n modulo 4097, size 1 plus next draw modulo 4096, overlap next draw modulo min(17,size). Generate n scalars in order by taking the high three bits of one draw per scalar as a zero-based index into [U+0041,U+000A,U+1F600,U+4E2D,U+00E9,U+0301,U+FEFF,U+200D]. Feed generated text directly to a synthetic block without BOM stripping. Compare split and reassembly with DOC-A3. First tuple is (2880,1267,15). Hash the ordered concatenation of F(i), F(n), F(size), F(overlap), F(text) for all cases. Expect `7137ca4c0f1fd7d24d6c1c8d07df9a613adad3dd4479509768585832aa33ba31`. A changed draw order must invalidate the fixture.

**DR03.** Parse `<html><body hidden>SECRET</body></html>` and `<html hidden><body>SECRET</body></html>`. Repeat with hidden="false". All four produce the empty block digest of DX02 with no SECRET disclosure. A hidden body containing 100000 spans fails LIMIT. Malformed but recoverable `<html><body><div hidden>SECRET</div><p>A<p>B` emits exactly `A B`, block digest `71a717fab45c86dedaf804f366d14e537e85a3eee663ee1e5ecf1ca2fe3528c5`. A NUL between abc and def in the body makes detection unknown and parse MALFORMED. As a negative control, an independent jsoup 1.24.1 invocation retaining body after removal returned SECRET on the first two inputs and silently dropped NUL.

**DR04.** Detect the five bytes 255044462d then parse them under a fresh grant. Expect application/pdf then MALFORMED. Detect hex 20255044462d312e37 then parse. Expect application/octet-stream then WRONG_FORMAT and no PDFBox open. A text parser given raw %PDF- plus invalid UTF-8 reports WRONG_FORMAT for a supported text request. Do not combine the parser jars for these tests.

**DR05.** With the pinned Tika 4.3.0 resource the independent Linux JVM probe classified 20255044462d312e37 as application/pdf, 3c68746d6c783e as text/plain and efbbbfefbbbf3c68746d6c3e as text/html. Assert these three results with different request hints. The separate HTML adapter strips only one BOM on that last fixture and refuses the root. For an activated host composition re-run classification and parse against grants revoked between phases. No source opens in the denied parse. No detector candidate depends on an adapter being installed.

**DR06.** Read and write the two complete DR01 transport frames one byte at a time, then in a single write. Recreate each adapter's invocation using its own fixture. Hold EOF after one complete response. Require no publication. Release EOF and clean exit for one publication. Independently change kind, attempt, length to ffffffff, append another response, omit the final byte, or return a nonzero child exit. Require MALFORMED, MALFORMED, LIMIT, MALFORMED, IO and IO respectively with zero publications. A cleanup failure after a truncated frame preserves IO and separately quarantines the worker. A supervisor cancellation before any other failure yields CANCELLED. Compare hashes and absence of orphan visibility after reopening a fresh coordinator.
