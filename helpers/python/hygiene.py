#!/usr/bin/env python3
"""Scan repository text for private, machine-local and repository-specific content."""

from __future__ import annotations

import argparse
import fnmatch
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("local_path", re.compile(r"(?<![\w.-])/(?:home|Users)/[A-Za-z0-9._-]+/")),
    (
        "local_path",
        re.compile(r"(?<![\w~])~/(?!Library(?:/|\b))[A-Za-z0-9_-]"),
    ),
    (
        "local_path",
        re.compile(r"(?:\$HOME|\$\{HOME\})/(?!Library(?:/|\b))[A-Za-z0-9_-]"),
    ),
    ("local_path", re.compile(r"/r\x6ft/")),
    ("local_path", re.compile(r"(?<![\w.-])/tmp/[A-Za-z0-9._-]+")),
    (
        "local_path",
        re.compile(r"(?<![\w.-])/(?:media|mnt)/[A-Za-z0-9._-]+/"),
    ),
    (
        "local_path",
        re.compile(r"(?<![\w.-])/(?:private/)?var/folders/[A-Za-z0-9._-]+/"),
    ),
    ("local_path", re.compile(r"(?<![\w.-])/Volumes/[A-Za-z0-9._-]+/")),
    ("local_path", re.compile(r"(?<![\w.-])/run/user/[0-9]+/")),
    ("local_path", re.compile(r"\b[A-Za-z]:[\\/]Users[\\/][A-Za-z0-9._-]+")),
    ("local_path", re.compile("%USERPR" + "OFILE%")),
    ("machine_name", re.compile(r"\b[a-zA-Z0-9-]+\.(?:local|lan|internal|home)\b")),
    (
        "local_environment",
        re.compile(
            r"(?i)\bmy\s+(?:local\s+)?"
            r"(?:machine|host|laptop|desktop|workstation|computer|setup|"
            r"environment|test\s+harness|compositor|desktop\s+session)\b"
        ),
    ),
    (
        "local_environment",
        re.compile(
            r"(?i)\b(?:on|from)\s+this\s+"
            r"(?:machine|host|laptop|desktop|workstation|computer)\b"
        ),
    ),
    (
        "local_environment",
        re.compile(
            r"(?i)\b(?:measured|benchmarked|tested|verified|profiled)\s+"
            r"(?:on|with|using|in)\s+(?:an?\s+|the\s+)?"
            r"(?:[A-Za-z0-9._-]+\s+){0,3}"
            r"(?:gpu|nvidia|rtx|gtx|radeon|wayland|x11|xorg|hyprland|"
            r"sway|kde|gnome|compositor|display\s+server|desktop\s+session|"
            r"local\s+test\s+harness|desktop|laptop|workstation|machine|host)\b"
        ),
    ),
    ("credential", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    (
        "credential",
        re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    ),
    ("credential", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("credential", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    (
        "credential",
        re.compile(
            r"(?i)\b(?:token|secret|password|passwd|api[_-]?key)"
            r"\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"
        ),
    ),
)


@dataclass(frozen=True)
class Config:
    """Configuration loaded from a hygiene TOML file."""

    exclude: tuple[str, ...] = ()
    patterns: tuple[re.Pattern[str], ...] = ()
    deny_terms: tuple[str, ...] = ()


@dataclass(frozen=True)
class Failure:
    """One hygiene finding that does not echo sensitive matched text."""

    path: str
    line: int
    kind: str
    detail: str

    def render(self) -> str:
        """Formats the finding for a terminal report."""
        return f"{self.path}:{self.line}: [{self.kind}] {self.detail}"


def load_config(path: Path) -> Config:
    """Loads configuration values and compiles custom patterns and deny terms."""
    if not path.exists():
        return Config()

    data = tomllib.loads(path.read_text(encoding="utf-8"))
    rules = data.get("rules", {})
    deny = data.get("deny", {})
    patterns = tuple(re.compile(item) for item in rules.get("patterns", []))
    terms = tuple(str(item) for item in deny.get("terms", []))
    exclude = tuple(str(item) for item in rules.get("exclude", []))

    return Config(exclude=exclude, patterns=patterns, deny_terms=terms)


def is_excluded(relative: str, config: Config) -> bool:
    """Returns whether a repository-relative path is exempt from scanning."""
    return any(fnmatch.fnmatch(relative, pattern) for pattern in config.exclude)


def candidate_files(root: Path) -> list[str]:
    """Returns tracked files, or all files outside build and VCS directories."""
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            check=True,
            capture_output=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return fallback_files(root)

    names = [name for name in result.stdout.decode("utf-8").split("\0") if name]

    return sorted(names)


def fallback_files(root: Path) -> list[str]:
    """Walks a non-git tree, skipping VCS, build and cache directories."""
    skipped = {".git", "target", "__pycache__", ".ruff_cache"}
    names: list[str] = []

    for path in root.rglob("*"):
        if not path.is_file() or any(part in skipped for part in path.parts):
            continue

        names.append(path.relative_to(root).as_posix())

    return sorted(names)


def find_failures(root: Path, config: Config) -> list[Failure]:
    """Scans matching text files and returns findings in sorted order."""
    failures: list[Failure] = []
    deny_patterns = [
        (term, re.compile(r"\b" + re.escape(term) + r"\b", re.IGNORECASE))
        for term in config.deny_terms
    ]

    for relative in candidate_files(root):
        if is_excluded(relative, config):
            continue

        path = root / relative

        try:
            data = path.read_bytes()
        except OSError:
            continue

        if b"\0" in data:
            continue

        text = data.decode("utf-8", "replace")

        failures.extend(scan_text(relative, text, config, deny_patterns))

    return failures


def scan_text(
    relative: str,
    text: str,
    config: Config,
    deny_patterns: list[tuple[str, re.Pattern[str]]] | None = None,
) -> list[Failure]:
    """Scans one text blob for configured and built-in classes."""
    failures: list[Failure] = []
    lines = text.splitlines()
    resolved_deny = deny_patterns or [
        (term, re.compile(r"\b" + re.escape(term) + r"\b", re.IGNORECASE))
        for term in config.deny_terms
    ]

    for number, line in enumerate(lines, start=1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                failures.append(
                    Failure(relative, number, kind, f"{kind} pattern matched")
                )

        for index, pattern in enumerate(config.patterns):
            if pattern.search(line):
                failures.append(
                    Failure(
                        relative, number, "custom", f"custom pattern {index} matched"
                    )
                )

        for term, pattern in resolved_deny:
            if pattern.search(line):
                failures.append(
                    Failure(relative, number, "deny", f"forbidden term '{term}'")
                )

    return failures


def main(argv: list[str] | None = None) -> int:
    """Runs the hygiene scan and returns a process exit code."""
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument("--root", default=".", help="repository root to scan")
    parser.add_argument("--config", default="hygiene.toml", help="hygiene config path")

    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    config_path = Path(args.config)

    if not config_path.is_absolute():
        config_path = root / config_path

    config = load_config(config_path)
    failures = find_failures(root, config)

    for failure in failures:
        print(failure.render(), file=sys.stderr)

    if failures:
        print(f"hygiene: {len(failures)} finding(s)", file=sys.stderr)

        return 1

    print("hygiene: ok")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
