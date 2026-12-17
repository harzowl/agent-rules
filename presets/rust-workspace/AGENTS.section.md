<!-- agent-rules:start -->

## Shared agent rules

Shared rules live in `{{AGENT_RULES_PATH}}` as a pinned submodule. Read, in order:

1. [`rule-placement.md`]({{AGENT_RULES_PATH}}/rules/general/rule-placement.md)
2. [`working-style.md`]({{AGENT_RULES_PATH}}/rules/general/working-style.md)
3. [`review.md`]({{AGENT_RULES_PATH}}/rules/general/review.md)
4. [`docs.md`]({{AGENT_RULES_PATH}}/rules/general/docs.md)
5. [`git.md`]({{AGENT_RULES_PATH}}/rules/general/git.md)
6. [`testing.md`]({{AGENT_RULES_PATH}}/rules/general/testing.md)
7. [`security.md`]({{AGENT_RULES_PATH}}/rules/general/security.md)
8. [`dependencies.md`]({{AGENT_RULES_PATH}}/rules/general/dependencies.md)
9. [`ci.md`]({{AGENT_RULES_PATH}}/rules/general/ci.md)
10. [`scalability.md`]({{AGENT_RULES_PATH}}/rules/general/scalability.md)
11. [`rust/style.md`]({{AGENT_RULES_PATH}}/rules/rust/style.md)
12. [`rust/rustdoc.md`]({{AGENT_RULES_PATH}}/rules/rust/rustdoc.md)
13. [`rust/layout.md`]({{AGENT_RULES_PATH}}/rules/rust/layout.md)
14. [`rust/function-ownership.md`]({{AGENT_RULES_PATH}}/rules/rust/function-ownership.md)
15. [`python/tools.md`]({{AGENT_RULES_PATH}}/rules/python/tools.md)
16. [`shell/shell.md`]({{AGENT_RULES_PATH}}/rules/shell/shell.md)
17. [`nix/nix.md`]({{AGENT_RULES_PATH}}/rules/nix/nix.md)

Rules that depend on a fact unique to this repository stay in this repository. A general rule belongs in `agent-rules`: add it there in the same task, then update the pin.

Before starting work, run `{{AGENT_RULES_PATH}}/helpers/shell/agent-rules status`. If the pin is behind upstream `main`, tell the user and offer `{{AGENT_RULES_PATH}}/helpers/shell/agent-rules update`. The pre-push hook blocks a stale pin.

Run `tools/check.sh` before committing. Never bypass a hook.

## Project-specific rules

<!-- Add repository-specific rules here. Name the repository-specific fact that keeps each rule local. -->

<!-- agent-rules:end -->
