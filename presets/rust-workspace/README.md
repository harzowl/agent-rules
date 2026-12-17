# rust-workspace preset

Preset for a Rust workspace with Python tools, shell helpers and an optional Nix dev shell.

Bootstrap wires the shared rules for general, Rust, Python, shell and Nix work and adds:

- `tools/format.sh` and `tools/check.sh` wrappers that call the shared helpers;
- `.githooks/pre-commit` and `.githooks/pre-push`, including the blocking agent-rules pin check;
- PR workflow callers for format, lint and tests plus the weekly outdated-pin caller;
- generic issue templates, formatter and editor configuration, a toolchain pin and a minimal dev-shell template.

Templates are copied only when the target path does not already exist. Existing files are never overwritten. The managed block in `AGENTS.md` is replaced on re-runs.
