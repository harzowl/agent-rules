# CI and hooks

- Enable the repository hooks once per clone as the contribution guide describes. A commit or push is valid only if the hooks actually ran.
- Never make a hook not run, or return success without running its checks. That includes `git commit -n`/`--no-verify`, `git push --no-verify`, skip variables such as `SKIP`, `[skip ci]`/`[ci skip]`, a changed `core.hooksPath`, deleting a hook, or editing one into a no-op.
- If a hook fails, fix the cause. If the hook itself is wrong, change the hook in its own commit and explain why.
- Every pull request runs CI, including maintainer-authored pull requests. Do not try to skip CI on a pull request; it always runs unless the change is docs-only.
- Docs-only changes may skip lint and tests while formatting always runs. The classification allowlist fails closed, so any unrecognized path runs the full job.
- Do not merge until the hosted check passes.
- Local check scripts run the same commands as CI. Keep local and CI tool versions in step.
- Never suppress a warning or bypass a check to make it pass.
- Batch related tickets into one pull request so one check covers them.
