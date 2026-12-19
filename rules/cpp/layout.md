# C/C++ module layout

- Follow the shared [directory layout](../general/layout.md) rule for grouping files by subsystem and splitting flat directories or numbered chunks.

- Group related files by subsystem; public headers own their declared types and families and implementations live in the matching subsystem directory. Reviewers check that a new file sits with the subsystem that owns it rather than beside unrelated modules.
- Headers are self-contained and include what they use; no implementation headers from public headers. Reviewers check a header by compiling it alone or reading its include set.
- One primary owner per header/source pair; private helpers stay in the `.cpp` anonymous namespace. Reviewers check that helpers touching one owner stay beside that owner.
- Tests live under the test tree, never mixed into production sources; test-support helpers follow the same rule and are exempt from production documentation and scalability checks. Reviewers check test placement and ownership.
