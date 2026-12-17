# Rustdoc

Rustdoc starts with a short summary sentence. When the item needs more context, put a blank `///` line after the summary, then write the longer description. The description must add what the name and signature do not: why the item exists, when it is called, invariants, or an example. Do not restate the field name or return type. If a field or function only needs a restatement, rename it or remove it.

Bad:

```rust
/// Retry limit.
pub retries: u32,
```

Good:

```rust
/// Maximum retry count for transient failures.
///
/// Zero disables retries. The value is read once when a client is built and
/// applies to every later request.
pub retries: u32,
```

For each new or changed doc comment, record at least one of:

- the source or format encoding;
- units, range, default or mask;
- the behaviour for zero, absent or invalid values;
- who consumes the value and how it changes behaviour;
- an invariant callers must preserve.

Reject label-only docs such as `Retry limit`, `Parsed flags`, `Raw bytes`, `Current state` and `Stored path`.

- Every module and every item rustdoc can show has a description, including private items. The description must add context; a restatement is not a description. The repository check enforces presence and rejects restatement-only docs; `missing_docs` is denied for the public API and CI builds docs with warnings denied.
- Use `no_run` for Rust examples that must compile but must not execute, `text` for shell or generated output, and `compile_fail` for rejected usage. Do not use `ignore` for Rust examples that can compile.
- Keep examples focused on one point. A long setup belongs in tests, not in a doc example.
- Before finishing, reread every new or changed Rustdoc comment and apply this rule instead of adding words.
