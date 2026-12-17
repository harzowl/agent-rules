# Nix

- On Nix or NixOS, run a missing command through Nix (`nix develop --command ...` or `nix shell <package> --command ...`) instead of installing it or skipping the check.
- Treat Nix and NixOS as one supported environment among the others; see [documentation](../general/docs.md).
- Format `.nix` files with `nixfmt`. A flake pins the toolchain and registry inputs; update pins deliberately and run the full check afterwards.
- A hook that needs the pinned toolchain re-enters the flake when Nix is available and the dev shell is not already active.
