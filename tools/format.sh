#!/usr/bin/env sh
set -eu

root=$(git rev-parse --show-toplevel)
cd "$root"

helpers/shell/format.sh "$@"

manifest=helpers/rust/xtask-checks/Cargo.toml
case "${1:-}" in
    --check) cargo fmt --manifest-path "$manifest" -- --check ;;
    "") cargo fmt --manifest-path "$manifest" ;;
esac
