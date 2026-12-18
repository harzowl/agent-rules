# C/C++ function ownership

- Choose the owner before writing a function. Member functions own construction, state access, mutation, invariants and private access. Free functions in the owning module namespace own pure transforms, parsers, codecs and one-purpose helpers. Reviewers check the function's owner against the state it touches.
- Sub-namespaces are allowed for module and subsystem ownership; use a name that identifies the owned subsystem or role, not `utils` or `helpers`. Reviewers check that namespace names identify an owning subsystem.
- Write nested namespaces using the repository dialect: `namespace owner::subsystem { ... }` where supported; otherwise declare the same hierarchy with nested `namespace` blocks. Keep one spelling per repository. Reviewers check that the spelling matches the repository dialect.
- Do not add a class or struct solely to group static helpers; use a sub-namespace or owning-module functions. Use an anonymous namespace in `.cpp` for translation-unit-private helpers. Reviewers check helper-only classes and structs.
- In C, functions taking the owning struct or handle pointer live in that type's module/header; file-local helpers are `static`. Reviewers check placement and linkage.
- Shared behaviour lives in the owning module API; subsystem entry points stay free functions taking dependencies; helpers touching internals stay beside the owner; consolidate duplicate lookup paths. Reviewers check shared behaviour and duplicate lookup paths.
