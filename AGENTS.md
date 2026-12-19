# Agent entry point

This repository follows its own rules. Read [`rules/README.md`](rules/README.md), starting with [`rules/general/rule-placement.md`](rules/general/rule-placement.md). Follow [`rules/general/agent-protocol.md`](rules/general/agent-protocol.md) on every reply, tool call or edit.

## Self-hosting checks

Run `tools/check.sh` before committing. It runs formatting, the hygiene scan, the Python tests and the shared Rust checks against this repository. The hooks in `.githooks` run the same checks. Never bypass a hook.

A general rule belongs here. Repository-specific facts stay in the consumer repository that owns them.
