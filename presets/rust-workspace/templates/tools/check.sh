#!/usr/bin/env sh
set -eu

root=$(git rev-parse --show-toplevel)
cd "$root"

tools/format.sh --check
python3 docs/agent-rules/helpers/python/hygiene.py --config hygiene.toml

if [ -x tools/check-rust.sh ]; then
    tools/check-rust.sh
fi
