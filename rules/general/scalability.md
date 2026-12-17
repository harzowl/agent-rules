# Scalability and robustness

## Per-frame work and indexes

- Per-frame systems resolve shared derived state once per frame or cache it by input revision or key, then pass it by reference. Hot paths do not format strings, look up settings by formatted name, allocate temporary collections or clone request payloads unless their inputs changed. Compare a cheap key before constructing or submitting a payload.
- Per-frame UI and render updates compare revisions and reuse assets and entities. Do not rebuild a whole list or asset set when its source data did not change.
- Hot queries use an owned index. Linear scans belong to load or build paths and state why they are bounded.
- When an index exists, callers use it instead of rescanning stored records or entries. Relationship, enable-state and cycle checks avoid per-item allocation and repeated traversal of the same chain.
- Indexes whose order is observable preserve the original enumeration order.

## Sharing, locks and workers

- Large immutable buffers and parsed geometry are shared through `Arc` or borrowed views. Parsers accept shared or borrowed bytes instead of requiring callers to copy them into owned buffers. Transform and placement code composes matrices or emits converted values without cloning full geometry.
- Caches coalesce concurrent work for the same key so one item is loaded and parsed once. Each cache has one owner and a bound; configured bounds and residency are observable.
- Do not hold a runtime or state lock across file I/O, decompression, parsing, asset preparation or other expensive work. Snapshot or copy the minimum data under a short lock, release it, then process outside the lock.
- Blocking payload or asset loading stays off the frame thread. Streaming work is keyed by identity and invalidation state, reuses unchanged work, and cancels or supersedes stale builds instead of completing work no one can use.
- Background services and queues have one owner, named worker threads, bounded channels, generation or cancellation checks and typed failure reporting. Every worker, preload, streaming and retirement queue is bounded, cancellation-aware and scoped to work that is needed. Do not add raw thread spawns, unbounded channels or direct production `fs::write` calls; the repository checks reject them.

## Untrusted input and failures

- Untrusted counts, dimensions, levels, recursion depth and coordinate limits are checked against documented format or engine maxima before allocating or recursing. Validation also bounds derived work such as selected nodes, queued elements and recursive traversal, not only input byte counts. Extreme or malformed values produce an error or skip, never runaway CPU or memory use. Hardening must not reject valid input or turn malformed input into silent content loss.
- Do not discard `Result` or `Option` outcomes from fallible mutations with `let _ =`; when a value is deliberately unused, state why or count the failure. Do not collapse corruption, I/O errors and a missing item into one silent miss. Classify and report failures with counts or trace fields.
- Multi-record loaders stage changes and commit loaded markers and statistics only after success, or report partial state explicitly. Skipped asset, decode or loading results are counted and diagnosable.

## Persistence

- User-data writes flush and fsync the temporary file, rename atomically, fsync the parent directory and rotate a backup where the format defines one.
- Metadata, validation and listing paths read only the bounded prefix they require; copies and backups stream instead of buffering the whole file. Whole-file reads belong to parsing that needs the complete payload. Durability requirements stay unchanged.

## Verification and observability

- New indexes, caches, workers, streaming paths, parsers and persistence paths need stress, cancellation, malformed-input or durability tests proportionate to the risk.
- Performance-sensitive paths expose trace counters for work avoided and work performed.
- Budget tests assert deterministic work counts (items loaded, chunks reused, cache hits, suppressed requests) in addition to generous wall-clock ceilings. Trace tooling surfaces the recorded metric fields instead of ignoring them.
- Numeric limits live in the owning design document or named code constant, not in prose rules.
