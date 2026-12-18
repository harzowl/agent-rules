# Rule placement

These rules are shared across repositories. A repository keeps only rules that pass the locality test.

## Locality test

Does the rule depend on a fact unique to one repository — a product name, game or domain fact, file path, data format, reference checkout, or oracle? If yes, the rule stays in that repository. If no, it belongs in `agent-rules`.

Rules that apply to one language or toolchain live under `rules/<language>/`. Rules that apply to a subset of repositories belong in the matching language, preset or concern folder, not in a single repository.

A developer's local environment is never a repository fact. Local paths, usernames, host or machine names, desktop sessions, compositors, hardware, local test harnesses, personal asset locations and host-specific defaults stay out of rules, examples, templates and tracked configuration; required local setup belongs in ignored configuration.

## Adding, promoting and amending rules

Before adding, promoting or amending a rule, apply these checks:

- [ ] **Placement:** the rule passes the locality test, lives in the concern or language file that owns it, and uses environment-neutral examples and commands with repository-relative paths or placeholders.
- [ ] **Whole-set consistency:** review the proposed rule set against every related existing rule for overlap, contradictions and inconsistent terminology. Amend or replace existing wording instead of adding near-duplicates.
- [ ] **Enforceability and review:** every rule states a concrete condition a reviewer can check or a repository check can enforce. Add the check when mechanical enforcement is practical without false positives, including the hygiene scan for repository content; otherwise name the manual review condition. Reject vague guidance, environment assumptions and absolute wording that ignores legitimate exceptions.
- [ ] **Verified claims:** names, examples, links and behaviour claims match the resulting code and checks. Link a rule's canonical home instead of copying it.
- [ ] **Coverage:** when rules respond to an audit, review or incident, map each finding to a rule, or state that an existing rule covers it or that the finding is out of scope.
- [ ] **Pin update:** update every consumer repository's `agent-rules` pin in the same task and verify it with the shared status helper; the pre-push hook must accept the pin.

Additional rules:

- When a session in a consumer repository finds a general rule, add it to `agent-rules` in the same task.
- If the session cannot write to `agent-rules`, open a proposal issue there and mark the local change pending. Do not copy the rule into the consumer.
- Write the rule once. Link to its canonical section instead of restating it.
- Keep repository-specific examples in the owning repository. Use generic examples here.
- A local rule that survives belongs in the repository's own agent entry point and names the repository-specific fact that justifies it.
