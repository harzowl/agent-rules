#!/usr/bin/env sh
set -eu

root=$(git rev-parse --show-toplevel)
cd "$root"

tools/format.sh --check
python3 docs/agent-rules/helpers/python/hygiene.py --config hygiene.toml

export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$root/target/agent-rules-checks}"
cargo run --quiet --manifest-path docs/agent-rules/helpers/rust/xtask-checks/Cargo.toml -- check --root src
