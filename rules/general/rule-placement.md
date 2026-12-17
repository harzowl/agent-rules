# Rule placement

These rules are shared across repositories. A repository keeps only rules that pass the locality test.

## Locality test

Does the rule depend on a fact unique to one repository — a product name, game or domain fact, file path, data format, reference checkout, or oracle? If yes, the rule stays in that repository. If no, it belongs in `agent-rules`.

Rules that apply to one language or toolchain live under `rules/<language>/`. Rules that apply to a subset of repositories belong in the matching language, preset or concern folder, not in a single repository.

## Adding and promoting rules

- When a session in a consumer repository finds a general rule, add it to `agent-rules` in the same task, then update the consumer's pin.
- If the session cannot write to `agent-rules`, open a proposal issue there and mark the local change pending. Do not copy the rule into the consumer.
- Write the rule once. Link to its canonical section instead of restating it.
- Keep repository-specific examples in the owning repository. Use generic examples here.
- A local rule that survives belongs in the repository's own agent entry point and names the repository-specific fact that justifies it.
