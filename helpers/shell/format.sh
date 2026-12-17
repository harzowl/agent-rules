#!/usr/bin/env sh
set -eu

check=0

case "${1:-}" in
    --check) check=1 ;;
    "") ;;
    *)
        echo "usage: format.sh [--check]" >&2
        exit 2
        ;;
esac

root=$(git rev-parse --show-toplevel)
cd "$root"

if [ -f Cargo.toml ]; then
    if [ "$check" -eq 1 ]; then
        cargo fmt --all -- --check
    else
        cargo fmt --all
    fi
fi

if [ -f taplo.toml ]; then
    if [ "$check" -eq 1 ]; then
        taplo fmt --check
    else
        taplo fmt
    fi
fi

nix_files=$(git ls-files '*.nix')

if [ -n "$nix_files" ]; then
    if [ "$check" -eq 1 ]; then
        # shellcheck disable=SC2086
        nixfmt --check $nix_files
    else
        # shellcheck disable=SC2086
        nixfmt $nix_files
    fi
fi

shell_files=$(git ls-files '*.sh' '.githooks/*' 'helpers/shell/*' 'helpers/shell/hooks/*')

if [ -n "$shell_files" ]; then
    if [ "$check" -eq 1 ]; then
        # shellcheck disable=SC2086
        shfmt -d -i 4 -ci $shell_files
    else
        # shellcheck disable=SC2086
        shfmt -w -i 4 -ci $shell_files
    fi
fi

python_files=$(git ls-files '*.py')

if [ -n "$python_files" ]; then
    if [ "$check" -eq 1 ]; then
        # shellcheck disable=SC2086
        ruff format --check $python_files
    else
        # shellcheck disable=SC2086
        ruff format $python_files
    fi
fi

prettier_files=$(git ls-files '*.md' '*.yml' '*.yaml' '*.json')

if [ -n "$prettier_files" ]; then
    if [ "$check" -eq 1 ]; then
        # shellcheck disable=SC2086
        prettier --check $prettier_files
    else
        # shellcheck disable=SC2086
        prettier --write $prettier_files
    fi
fi
