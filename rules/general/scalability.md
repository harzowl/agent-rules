# Scalability and robustness

- Hot queries use an owned index. Linear scans belong to load or build paths and state why they are bounded.
- Streaming work is keyed by identity and invalidation state, reuses unchanged work, and cancels or supersedes stale builds instead of completing work no one can use.
- Background services and queues have one owner, named worker threads, bounded channels, generation or cancellation checks and typed failure reporting. Do not add raw thread spawns, unbounded channels or direct production `fs::write` calls; the repository checks reject them.
- Untrusted counts and allocations are checked against remaining input or a documented format limit before allocation. Hardening must not reject valid input or turn malformed input into silent content loss.
- User-data writes flush and fsync the temporary file, rename atomically, fsync the parent directory and rotate a backup where the format defines one.
- Per-frame UI and render updates compare revisions and reuse assets and entities. Do not rebuild a whole list or asset set when its source data did not change.
- Indexes whose order is observable preserve the original enumeration order.
- New indexes, caches, workers, streaming paths, parsers and persistence paths need stress, cancellation, malformed-input or durability tests proportionate to the risk, plus a trace span or budget when they affect frame or startup time.
- Numeric limits live in the owning design document or named code constant, not in prose rules.
