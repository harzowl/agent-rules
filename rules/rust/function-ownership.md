# Function ownership

Choose the owner before writing a function. Do not add a namespace struct just to group helpers.

- Put a method on a type when it constructs that type, reads or mutates its state, enforces an invariant, or needs private access.
- Put a private free function in the owning module when it is a pure transform, one-purpose helper, parser or codec step, or operates on foreign types without needing private access.
- Put shared behavior in the owning crate's public API instead of copying it into a caller.
- Keep framework systems and subsystem entry points as module-level functions that take their framework inputs; do not wrap them in a resource struct just to look object-oriented.
- Trait implementations own shared contracts. Inherent implementations own constructors and behavior specific to the type.
- If a new free function takes one owning value first and mainly reads or mutates that value, make it a method unless it is a system, trait adapter, codec helper or pure utility.
- Helpers that touch a type's internals stay beside that type's module or in the owning subsystem.
- Consolidate duplicate lookup paths for the same type behind one owner or shared helper.
