# C/C++ documentation

Use Doxygen comments with `@` commands for declarations and fields:

- `@brief` summary sentence and optional `@details` context that adds what the name and declaration do not.
- `@param[in]`, `@param[out]`, `@param[in,out]` for contracts, units, range and ownership.
- `@return` or `@retval` for success and failure meaning.
- `@throws` where exceptions are used; `@pre`, `@post` and `@invariant` for contracts.
- `@note`, `@warning`, `@see`, `@copydoc`, `@tparam`, `@code`/`@endcode`, `@deprecated` and `@since` where applicable.
- Document every header, namespace, type, enum value, field, constant, declaration and non-obvious private helper, including private items. Reject label-only and restatement-only docs.
- Keep declaration docs beside the header declaration; implementation comments explain why.

The documentation check enforces Doxygen presence, tag structure, matching `@param` names, `@return` or `@retval` on non-void functions and rejection of label-only or restatement-only summaries. Reviewers check that the prose adds context about encoding, units, range, ownership or invariants and stays beside the declaration.

```cpp
/// @brief Read one chunk header at `offset`.
///
/// Validates that the header fits in the container before writing `out`.
///
/// @param[in] reader Bounds-checked view over the input bytes.
/// @param[in] offset Position from the start of `reader`.
/// @param[out] out Receives the parsed header on success.
/// @return `true` when a header was read; `false` when the input is truncated.
/// @pre `offset` is within `reader`.
/// @post On failure `out` is not modified.
/// @see Container::parse
bool readChunkHeader(const ByteReader &reader, size_t offset, ChunkHeader &out);
```
