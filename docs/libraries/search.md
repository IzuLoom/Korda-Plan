# SEARCH-01 · Implement version-safe search

[Design input 7543407295e52a5158dea4b1bac282858c6ebb33](https://github.com/IzuLoom/Korda-Design/blob/7543407295e52a5158dea4b1bac282858c6ebb33/docs/libraries/search.md) · H1 candidate · No implementation or publication.

API input · [search-api declarations](https://github.com/IzuLoom/Korda-Design/blob/7543407295e52a5158dea4b1bac282858c6ebb33/docs/api/search-api.md) · [search-sqlite declarations](https://github.com/IzuLoom/Korda-Design/blob/7543407295e52a5158dea4b1bac282858c6ebb33/docs/api/search-sqlite.md) · [search-lucene declarations](https://github.com/IzuLoom/Korda-Design/blob/7543407295e52a5158dea4b1bac282858c6ebb33/docs/api/search-lucene.md) · [search-pgvector declarations](https://github.com/IzuLoom/Korda-Design/blob/7543407295e52a5158dea4b1bac282858c6ebb33/docs/api/search-pgvector.md)

Revision 1 · planned candidate · optional. Use the pinned SEARCH-01 and DOC-01 inputs. Activate when a named consumer shows a shared retrieval or permission gap. Pick SQLite for offline lexical queries, Lucene for measured scale or ranking needs and PostgreSQL for an authorized embedding corpus. Each engine can be selected independently. A consumer with no gap should use its engine's existing APIs. No provisioned secrets, live services or implementation are part of this packet.

## Ownership and concurrency

A team owns `modules/<artifactId>/` exclusively. Under each module `main` denotes `src/main/java/io/github/izuloom/korda/search/`, `test` and `integration` denote that package under `src/test/java/` and `src/integrationTest/java/`. The same module owns `build.gradle.kts`, `README.md`, `consumers/`, `src/test/resources/cases/`, `src/integrationTest/resources/schema/` and narrow metadata under `src/main/resources/META-INF/native-image/io.github.izuloom.korda/<artifactId>/`. Submit settings, checksum, verification and CI inputs to the shared engineering owner. No access to sibling implementation paths or test classes.

1. Start fixture generation, release-input audit and isolated engine provisioning independently. Use literal inputs below. Each engine gets a dedicated temporary store, role, writable asset tree and port per JVM/native test process. No ordinary production database.
2. Wait for a verified public documents-api GAV before compiling search-api. Start adapters in parallel after verifying **both** public search-api and documents-api with exact Central hashes. Each adapter needs only its two public Korda dependencies plus the specific vendor coordinates pinned in SEARCH-01. Do not resolve staged siblings even for tests.
3. Within each engine, assign storage, query and external consumer tests to separate file owners. Shared `main/<engine>/<Factory>.java` and lifecycle integration have one owner. No mutable shared state between parallel test cases. Execute the numbered transitions inside each stateful case serially.

## search-api

**S-A1 · Surface.** Create one Java file per public SEARCH-01 declaration in `main`. Enforce non-null inputs, unmodifiable copies, redacted diagnostics and record invariants at construction. Build `SearchFormat.java`, `internal/Frame.java`, `internal/Tokenizer.java` and `internal/RequestHash.java`. Implement the DOC-01 framing independently of any unpublished helper. In `build.gradle.kts` generate the classifier from Java 25's scalar categories into the module's generated resources. Pin the table digest and reject unreviewed changes. Require disjoint output directories and deterministic repeated generation. No runtime service lookup.

**S-A2 · Pure tests.** In `test/TokenTest.java` verify `中文索引` becomes `u4e2d u6587 u7d22 u5f15`, `Ab9-xy` becomes `aab9 axy`, punctuation-only input yields no tokens and an empty search predicate fails. A 257-character ASCII run fails LIMIT. Test query token count 64 and 65, non-BMP letters, combining marks and invalid UTF-16. Walk every valid scalar against the frozen classification. Use `test/FrameTest.java` for the golden fixture below, truncations at every byte, duplicate sources, wrong chunk hash, oversized length and unknown schema. Malformed persisted input must fail CORRUPT before storage mutation. Mutate an encoded array after decoding and verify the decoded result is stable.

**S-A3 · Golden fixture.** Use Scope east/p1/1. Parse the following exact UTF-8 strings without a trailing newline with DOC-01 TextParser, revision 1, page 1, block 0. Split size 32 overlap 0. A single full-text chunk with empty contexts should result per document. The names d1–d3 are source IDs.

| Source | Text | Chunk ID |
| --- | --- | --- |
| d1 | 中文索引 | `2d1b49a9b4270ee977088e338535d9013bd0fbd710a0ac03c983875c9674727f` |
| d2 | 中索文引 | `727892245db311b795a1ab6de5d5823d98eb06b82e5bf08410c369b2a4ea6ce7` |
| d3 | 中文索引 | `02eeeb56682134ad707375488ed27c761504ff3582d740231901a1cb94dce2f1` |

For profile SQLITE, scalar-v1, model absent, dimension 0, operation `op1`, expected generation 0, all three replacements, embeddings absent and no deletions, request hash must be `be8773353012f7afc5e79a1bdc77a24ec6449fad3b83e6265ce47c693fa76d8f`. Reordering the map preserves the hash. Changing a byte of a valid replacement changes it. These are independent Python calculations of the framed fields, pending actual Java parity.

## search-sqlite

**S-S1 · Storage.** Add `main/sqlite/SqliteSearch.java`, `Store.java` and `Writer.java` in the same package. Implement header and path checks, separate reader connections, the exact DDL under `schema/sqlite-v1.sql` for test provisioning and a documented host procedure. Insert the initial generation-0 header. Probe the FTS5 virtual table and verified driver library before serving. In `integration/sqlite/StoreTest.java` exercise BEGIN IMMEDIATE, receipt replay, term removal, rollback and close/reopen.

**S-S2 · Query.** Implement `main/sqlite/LexicalQuery.java` and `integration/sqlite/QueryTest.java` using bound parameters and SearchFormat tokens. Run the shared cases below. Add a fault between deletion from terms and chunks, and between chunk insertion and terms insertion. Either failure must roll back both tables and keep the original generation. Verify both anti-joins on rowid return zero rows and FTS5 integrity succeeds. Keep a second writer connection open holding an immediate transaction. A conflicting operation must return BUSY or DEADLINE before committing any mutation.

**S-S3 · Driver.** Test a path containing spaces and non-ASCII characters. Inspect the selected JNI architecture, private extraction directory, digest and cleanup after process exit. Run explicit tests for disabled temporary execution and a missing exported native library in isolated installations. Require an explicit unavailable result when no trusted native binary can load. Never claim a test passed by falling back to an unverified system library.

## search-lucene

**S-L1 · Storage.** Add `main/lucene/LuceneSearch.java`, `Rows.java`, `Writer.java` and `ReaderLease.java`. Provision a generation-0 commit with the reviewed profile. Use SEARCH-01's owner key only on the head and its chunks. Keep receipts owner-free. Install a reference-counted reader only after successful commit. In `integration/lucene/CommitTest.java` hold a lease during replacement. An old lease may finish before publication. A new query must open the new generation. After all readers close the prior directory must be replaceable, including on Windows.

**S-L2 · Query.** Add `main/lucene/TokenStreamV1.java` and `LexicalQuery.java`. Compare emitted positions and terms byte-for-byte with the S-A2 vectors. Use explicit sort and score retrieval. In `integration/lucene/QueryTest.java` verify phrase ordering, version filters, tie ordering and repeated phrase tokens. Inject a failed commit before metadata publication. Reopen and require prior head, receipt set and chunks. Inject a successful commit followed by failed reader refresh. Subsequent calls must block or report UNAVAILABLE until reopened at the committed generation. Exercise the real packaged codec reader in a fresh process and after a directory move.

## search-pgvector

**S-P1 · Database.** Add `main/pgvector/PgVectorSearch.java`, `Session.java` and `Writer.java`. Under `schema/postgres-v1.sql` provide an isolated migration and rollback fixture with literal test roles and schemas. The product adapter must never execute privileged DDL. Provision an isolated PostgreSQL 19 fixture with extension 1.0.0 and verified TLS. Record actual server version, extension, database driver and scope role. Use separate roles and protected schemas for east and west. Validate privilege, RLS, header, dimension and absent approximate indexes before writes. Missing server or extension is an unmet gate.

**S-P2 · Exact ranking.** Add `main/pgvector/VectorQuery.java` and `integration/pgvector/DistanceTest.java`. Use model `fixture_1`, width 3, d1 vector [1,0,0], d2 [0,1,0], d3 [-1,0,0]. For [1,0,0] expect d1,d2,d3 with cosine distances 0,1,2 within 0.000001. A filter permitting only d2,d3 with topK 1 must return d2. A zero or non-finite vector, two components or another model must fail before query execution. Assert the physical connection mapping works after pool reuse and in the native executable.

**S-P3 · Scope and recovery.** In `integration/pgvector/ScopeTest.java` check that the east role cannot select west rows, insert a west scope, change role or create objects in trusted schemas. Reuse a pool session across cancellations and verify timeout, transaction and schema state reset. Force disconnect before commit, drop only the acknowledgement after commit, and interrupt receipt reconciliation. The last two must leave zero duplicate operations. Reconcile on a new fenced session. While an unresolved transaction still owns the lock, no absence decision or replay is legal.

## Shared external acceptance cases

Instantiate these in every adapter under its own `integration/<engine>/ContractTest.java`. Use its actual database or directory. Avoid mock storage. Use deterministic barrier hooks outside the public surface. Recreate the base fixture per row. For vectors substitute S-P2 for the lexical checks in S-02 and the literal predicate in S-08. Use the S-P2 predicate and its result order for paging.

| ID | Action | Required result |
| --- | --- | --- |
| S-01 | Begin op1 at 0. Stage all fixture entries. Query before commit, commit once, reopen, replay byte-identical batch. | Empty generation 0 before commit, then generation 1 with three chunks. Replay returns identical receipt and unchanged counts. Changed hash at same operation ID fails CONFLICT. |
| S-02 | Search 中文 as phrase and independent terms, topK 3, size 1. Use exact source d2 revision 1 filter and then revision 2. | Phrase order d3,d1. Independent order d3,d1,d2. Filter returns d2 for independent terms and none for revision 2. No mixed score kinds. Explain returns only matching permitted topK hits. |
| S-03 | Request next page twice concurrently. Repeat with a different grant, elapsed TTL, an unknown token, revoked grant, restarted process. | Exactly one advance for the original token. Duplicate, expired, unknown and restarted tokens give EXPIRED. Other grant or revoked grant gives DENIED. Wrong grant leaves the owner's page intact. |
| S-04 | After page one commit a d1 revision 2 tombstone. Try stale revision 1 upsert and old cursor. | Generation 2. New query and explanation omit d1. Old cursor STALE unless evicted. Obsolete write CONFLICT, no generation change. Original citation needs fresh authorization. |
| S-05 | Two writers expect generation 1. Race independent operations on the same store. Interrupt writes before and after durability. | At most one new receipt at generation 2. Contender BUSY or CONFLICT. Restart reveals one complete generation. Unknown outcome reconciles to the exact receipt or fenced absence. |
| S-06 | Revoke before final response. Cancel or expire mid-read. Close twice. Pass a corrupt payload or wrong profile header. | No hit leaks. DENIED, CANCELLED or DEADLINE per trigger. Subsequent calls CLOSED. Corruption fails CORRUPT and mismatched profile fails UNSUPPORTED. No fallback. |
| S-07 | Build a new store from a retained snapshot while modifying d3 and deleting d1. Try cutover before replay, then after catch-up. | Early switch rejected. New route has exact current heads, identical expected authorized chunk IDs and no tombstone resurrection. Rollback cannot revive revoked data. |
| S-08 | Send literal text containing punctuation and SQL or FTS operators, a copied source in a second partition, empty filters and over-limit input. | No operator effect, cross-partition rows or diagnostic spill. Empty filter sees only the current permitted corpus. Reject invalid bounds before storage access. |

## Qualification and handoff

Run `./gradlew :search-api:check :search-api:nativeTest`, then after verified public inputs run `./gradlew --parallel :search-sqlite:check :search-sqlite:nativeTest :search-lucene:check :search-lucene:nativeTest :search-pgvector:check :search-pgvector:nativeTest` for the activated adapters. Use `gradlew.bat` on Windows. These shorthand checks are local feedback. Use the engineering packet's sealed candidate properties and all named gates including `integrationTest` for final acceptance. Each module supplies independent Maven and Gradle consumers and a separate no-fallback native executable using identical candidate bytes. Assert absence of other stores, Google runtimes, Spring and parser adapters.

For each engine, synthesize 10,000 documents using IDs d00000 through d09999, one chunk each with `中文索引` plus a space and the ID. For vector load use [1,(i modulo 97)/97,0] at index i. Seed 161216. Insert batches of 100, rebuild once, verify all IDs and measure elapsed rebuild time and peak disk usage. Run eight concurrent readers for 100 queries each at topK 20, pageSize 10. Independently replace every tenth source in a second pass while readers execute. Record warm and cold p50/p95/p99, peak RSS, observed timeouts, stale restarts and visibility after each acknowledged deletion. Require zero cross-scope hits, duplicate IDs on stable snapshots, unreported partial reads, unexpected timeouts, leaked readers or sessions. Set a reference machine and a reviewed per-engine performance budget before qualification. Compare the median of five identical runs. Block new p95 or rebuild time over the reviewed budget or over 120% of the last qualifying same-host baseline. Record raw figures for the first baseline. Never claim cross-engine latency parity.

Finish only after rerunning the pinned consumer on each declared OS/architecture, reviewing DDL privileges, observing cleanup, and verifying working-set limits and no sensitive data in logs. Report version pins, host, case IDs, candidate and fixture hashes, results, discrepancies and next independent work in the canonical handoff. Real storage availability and AOT are mandatory gates for an activated adapter.
