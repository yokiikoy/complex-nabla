#!/usr/bin/env python3
"""Scan manuscript and project-notes for notation inconsistencies."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN_DIRS = ("manuscript", "project-notes")

# Files that intentionally show discouraged forms as negative examples
EXCLUDE_FILES = frozenset(
    {
        Path("project-notes/notation-policy.md"),
    }
)

# (pattern, message, severity) — severity: warn | info
RULES: list[tuple[re.Pattern[str], str, str]] = [
    (re.compile(r"d\\overline\s*z"), "Use `d\\bar z` instead of `d\\overline z`", "warn"),
    (re.compile(r"d\\overline\{z\}"), "Use `d\\bar z` instead of `d\\overline{z}`", "warn"),
    (re.compile(r"\\overline\{\\partial\}"), "Use `\\bar\\partial` instead of `\\overline{\\partial}`", "warn"),
    (re.compile(r"\\overline\{\\partial\}"), "Use `\\bar\\partial` instead of `\\overline\\partial`", "warn"),
    (re.compile(r"holomorphic function"), "Prefer Japanese 正則 with optional (holomorphic) per notation-policy", "info"),
    (re.compile(r"non-holomorphic function"), "Prefer Japanese 非正則 with optional (non-holomorphic)", "info"),
]

# Pairs where both appearing in the same file may indicate inconsistency
MIXED_PAIRS: list[tuple[re.Pattern[str], re.Pattern[str], str]] = [
    (
        re.compile(r"Cauchy kernel"),
        re.compile(r"Cauchy核"),
        "Mixed English `Cauchy kernel` and Japanese `Cauchy核` in the same file",
    ),
    (
        re.compile(r"複素値1-form"),
        re.compile(r"複素1-form"),
        "Mixed `複素値1-form` and `複素1-form` — prefer 複素値1-form",
    ),
    (
        re.compile(r"\\bar\\partial"),
        re.compile(r"\\overline\{\\partial\}"),
        "Mixed `\\bar\\partial` and `\\overline{\\partial}`",
    ),
    (
        re.compile(r"d\\bar\s*z"),
        re.compile(r"d\\overline"),
        "Mixed `d\\bar z` and `d\\overline...` forms",
    ),
]


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for name in SCAN_DIRS:
        base = ROOT / name
        if not base.is_dir():
            continue
        files.extend(sorted(base.rglob("*.md")))
    return files


def check_file(path: Path) -> list[str]:
    rel = path.relative_to(ROOT)
    if rel.as_posix() in {p.as_posix() for p in EXCLUDE_FILES}:
        return []

    text = path.read_text(encoding="utf-8")
    messages: list[str] = []

    for pattern, msg, severity in RULES:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            prefix = "WARNING" if severity == "warn" else "INFO"
            messages.append(f"{prefix} {rel}:{line}: {msg}")

    for pat_a, pat_b, msg in MIXED_PAIRS:
        if pat_a.search(text) and pat_b.search(text):
            messages.append(f"WARNING {rel}: {msg}")

    return messages


def main() -> int:
    files = iter_markdown_files()
    if not files:
        print("INFO: No markdown files found under manuscript/ or project-notes/")
        return 0

    all_messages: list[str] = []
    for path in files:
        all_messages.extend(check_file(path))

    if not all_messages:
        print("OK: No notation warnings.")
        return 0

    for msg in sorted(all_messages):
        print(msg)

    print(f"\nTotal: {len(all_messages)} message(s). Exit code 0 (warnings only).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
