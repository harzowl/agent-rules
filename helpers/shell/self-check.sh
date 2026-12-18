#!/usr/bin/env sh
set -eu

root=$(git rev-parse --show-toplevel)
cd "$root"

helpers/shell/format.sh --check
python3 helpers/python/hygiene.py --config hygiene.toml
python3 helpers/python/repo_labels.py validate-config --config .github/labels.toml
python3 helpers/python/statement_spacing.py --root .
python3 helpers/cpp/statement_spacing.py --root .
python3 helpers/cpp/documentation.py --root .
python3 helpers/cpp/style_check.py --root .
python3 -m unittest discover -s helpers/python/tests
python3 -m unittest discover -s helpers/cpp/tests
python3 -m unittest discover -s bootstrap/tests

export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$root/target/xtask-checks}"
rust_manifest=helpers/rust/xtask-checks/Cargo.toml

cargo fmt --manifest-path "$rust_manifest" -- --check
cargo test --manifest-path "$rust_manifest"
cargo clippy --manifest-path "$rust_manifest" --all-targets -- -D warnings
cargo run --quiet --manifest-path "$rust_manifest" -- check --root helpers/rust/xtask-checks/src
