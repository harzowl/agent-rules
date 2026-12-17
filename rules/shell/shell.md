# Shell scripts

- Start scripts with `#!/usr/bin/env sh` and `set -eu`. Resolve the repository root with `git rev-parse --show-toplevel` instead of assuming the current directory.
- Keep scripts POSIX-compatible where possible. Quote variable expansions and pass shell-checked arguments.
- Format shell scripts with `shfmt -i 4 -ci`.
- A hook that needs a pinned toolchain re-enters the repository development shell when Nix is available and the shell is not already active, so local results match CI.
- Hooks must never bypass their checks; fix the cause instead.
