# GitHub CI templates

GitHub requires reusable workflows to live under `.github/workflows/`, so the callable workflows live there:

- `format.yml`
- `lint.yml`
- `tests.yml`
- `hygiene.yml`
- `outdated.yml`

Consumers call them with `uses: harzowl/agent-rules/.github/workflows/<name>@<pinned-ref>`.

This folder holds the rest of the GitHub-facing material: issue templates, the pull request template and the composite action for installing formatting tools. Bootstrap copies issue templates only into repositories that do not already have their own.

The composite action is optional; the reusable format workflow installs the same pinned tools directly.

The weekly outdated-pin caller must grant `contents: read` and `issues: write` so it can open or update the single pin issue.
