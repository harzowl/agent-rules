<!-- agent-rules:start -->

## Shared agent rules

Shared rules live in `{{AGENT_RULES_PATH}}` as a pinned submodule. Read [`rules/README.md`]({{AGENT_RULES_PATH}}/rules/README.md) in order, starting with [`rule-placement.md`]({{AGENT_RULES_PATH}}/rules/general/rule-placement.md). Follow [`agent-protocol.md`]({{AGENT_RULES_PATH}}/rules/general/agent-protocol.md) on every reply, tool call or edit; it defines the grounding, verification and stop conditions.

Rules that depend on a fact unique to this repository stay in this repository. A general rule belongs in `agent-rules`: add it there in the same task, then update the pin.

Before starting work, run `{{AGENT_RULES_PATH}}/helpers/shell/agent-rules status`. If the pin is behind upstream `main`, tell the user and offer `{{AGENT_RULES_PATH}}/helpers/shell/agent-rules update`. The pre-push hook blocks a stale pin.

Run `tools/check.sh` before committing. Maintainer pull requests skip hosted check jobs unless the maintainer adds the `ci:run` label; see [`ci.md`]({{AGENT_RULES_PATH}}/rules/general/ci.md) for the hosted-check and label rules. Never bypass a hook.

## Project-specific rules

<!-- Add repository-specific rules here. Name the repository-specific fact that keeps each rule local. -->

<!-- agent-rules:end -->
