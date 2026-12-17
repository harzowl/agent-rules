#!/usr/bin/env sh
set -eu

root=$(git rev-parse --show-toplevel)
exec "$root/helpers/shell/self-check.sh" "$@"
