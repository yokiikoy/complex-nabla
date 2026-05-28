#!/usr/bin/env python3
"""Basic LaTeX delimiter balance checks for Markdown files."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN_DIRS = ("manuscript", "project-notes")


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for name in SCAN_DIRS:
        base = ROOT / name
        if not base.is_dir():
            continue
        files.extend(sorted(base.rglob("*.md")))
    return files


def count_unescaped(text: str, token: str) -> int:
    """Count occurrences not preceded by backslash."""
    pattern = re.compile(r"(?<!\\)" + re.escape(token))
    return len(pattern.findall(text))


def check_begin_end(text: str) -> list[str]:
    begins = re.findall(r"\\begin\{([^}]+)\}", text)
    ends = re.findall(r"\\end\{([^}]+)\}", text)
    issues: list[str] = []
    if len(begins) != len(ends):
        issues.append(
            f"MISMATCH \\begin/\\end counts: {len(begins)} begin, {len(ends)} end"
        )
    from collections import Counter

    bc, ec = Counter(begins), Counter(ends)
    for env in sorted(set(begins) | set(ends)):
        if bc[env] != ec[env]:
            issues.append(f"MISMATCH environment `{env}`: begin={bc[env]}, end={ec[env]}")
    return issues


def check_file(path: Path) -> list[tuple[str, str]]:
    text = path.read_text(encoding="utf-8")
    rel = str(path.relative_to(ROOT))
    issues: list[tuple[str, str]] = []

    display_open = count_unescaped(text, "\\[")
    display_close = count_unescaped(text, "\\]")
    if display_open != display_close:
        issues.append(
            (
                "ERROR",
                f"{rel}: \\[ count ({display_open}) != \\] count ({display_close})",
            )
        )

    dd_count = text.count("$$")
    if dd_count % 2 != 0:
        issues.append(("ERROR", f"{rel}: odd number of $$ delimiters ({dd_count})"))

    # Inline $ — many false positives; warning only
    dollar_count = count_unescaped(text, "$")
    if dollar_count % 2 != 0:
        issues.append(
            (
                "WARNING",
                f"{rel}: odd number of $ delimiters ({dollar_count}) — may be false positive",
            )
        )

    for msg in check_begin_end(text):
        issues.append(("ERROR", f"{rel}: {msg}"))

    return issues


def main() -> int:
    files = iter_markdown_files()
    if not files:
        print("INFO: No markdown files to check.")
        return 0

    all_issues: list[tuple[str, str]] = []
    for path in files:
        all_issues.extend(check_file(path))

    if not all_issues:
        print("OK: LaTeX delimiter checks passed.")
        return 0

    errors = [m for level, m in all_issues if level == "ERROR"]
    warnings = [m for level, m in all_issues if level == "WARNING"]

    for msg in errors + warnings:
        print(msg)

    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s). Exit code 0.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
