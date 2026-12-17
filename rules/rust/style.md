# Rust style

- Blank lines separate ideas and nested blocks. Put a blank line before a doc comment or outer attribute that starts a new item, field or section, and before a statement-level block or `let` when another statement precedes it. The repository check enforces this.
- Put a blank line before a `return` statement or a block's trailing expression when another statement precedes it. For example, the line after `let handle = images.add(image);` before `Some(handle)` needs a blank line. The repository check enforces this.
- Model closed sets as enums and handle them with `match`. Do not pass strings or raw integers through the codebase.
- Derive closed-set values and their metadata from the type that owns them. Do not keep a literal array, second match table, help string or parallel completion list of values that an enum or type already defines. Expose parsing, validation, labels, hints and help through that type or its derive (for example a `ValueEnum`), and derive placeholder names from the field or identifier that already names them. Add explicit metadata only when it carries information the type or binding cannot provide.
- Use newtypes for IDs, units and indices that could be swapped silently.
- Name every structure. Every field has a name, including single-field newtypes (`pub struct FormId { raw: u32 }`). No tuple structs, tuple enum variants or anonymous tuples in public APIs or stored data. A local tuple is fine when a name adds nothing.
- Public library fields never use fixed-size arrays for components. Use a named-field type such as `Point { x, y, z }`; callers resolve components by name, never by an index such as `[0]`. The repository check rejects array-typed public struct and enum fields.
- Do not introduce generic component types named `Vector2`, `Vector3`, `Vector4`, `Matrix3` or `Matrix4` in a library API. Name the value for its role, such as `Position`, `TextureCoordinate`, `RotationMatrix` or `TransformMatrix`. The repository check rejects those generic type names.
- Use role-named value types instead of reusing one type for other meanings. A velocity uses `Velocity`, a displacement uses `Offset`, a direction uses `Direction`, and box sizes use `Extents`. Do not add contextual copies of a shared role type such as `NodePosition` or `ModelVelocity`.
- Reuse shared types instead of redeclaring the same layout under another name. The repository check rejects duplicate color layouts where configured.
- Do not use numbered generic names for fields or enum data, such as `row0`, `layer_1` or `parameter_2`. Use an ordinal word such as `first_row` or a role name. The repository check rejects digits in field names.
- Public functions take unit wrapper types instead of bare scalars for values with units.
- Do not write separate constants for values that form a closed set, such as indices or codes. Use an enum with `index` and `from_index` conversions. Keep plain constants for independent limits, masks and bit flags. The repository check rejects variant-like constant groups.
- No magic numbers inline. Name masks, limits and bit flags in a private or owner-scoped `const` with a doc comment, or wrap them in a newtype with named accessors. Do not expose free public constants; follow [encapsulation](../general/encapsulation.md). Constants inline, so there is no runtime cost.
- No `#[allow(clippy::...)]` or `#[expect(clippy::...)]`. If clippy complains, fix the code. The repository check rejects both.
- `Result` with typed errors at boundaries. No panics for bad input.
- Borrow instead of cloning. Take `&str` rather than `String` in APIs.
- `unsafe` only when it buys a measured speed or memory win that safe code cannot. Put `#[allow(unsafe_code)]` and a `// SAFETY:` comment on the item. Crate roots use `#![deny(unsafe_code)]`.
