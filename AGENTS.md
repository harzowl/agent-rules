# Agent entry point

This repository follows its own rules. Read, in this order:

1. [`rules/general/rule-placement.md`](rules/general/rule-placement.md)
2. [`rules/general/working-style.md`](rules/general/working-style.md)
3. [`rules/general/review.md`](rules/general/review.md)
4. [`rules/general/docs.md`](rules/general/docs.md)
5. [`rules/general/git.md`](rules/general/git.md)
6. [`rules/general/testing.md`](rules/general/testing.md)
7. [`rules/general/security.md`](rules/general/security.md)
8. [`rules/general/dependencies.md`](rules/general/dependencies.md)
9. [`rules/general/ci.md`](rules/general/ci.md)
10. [`rules/general/scalability.md`](rules/general/scalability.md)
11. [`rules/rust/style.md`](rules/rust/style.md)
12. [`rules/rust/rustdoc.md`](rules/rust/rustdoc.md)
13. [`rules/rust/layout.md`](rules/rust/layout.md)
14. [`rules/rust/function-ownership.md`](rules/rust/function-ownership.md)
15. [`rules/python/tools.md`](rules/python/tools.md)
16. [`rules/shell/shell.md`](rules/shell/shell.md)
17. [`rules/nix/nix.md`](rules/nix/nix.md)

## Self-hosting checks

Run `tools/check.sh` before committing. It runs formatting, the hygiene scan, the Python tests and the shared Rust checks against this repository. The hooks in `.githooks` run the same checks. Never bypass a hook.

A general rule belongs here. Repository-specific facts stay in the consumer repository that owns them.
