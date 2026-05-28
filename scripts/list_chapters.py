#!/usr/bin/env python3
"""List chapter files under manuscript/ in sorted order with first H1 title."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"

H1_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def first_h1(path: Path) -> str | None:
    text = path.read_text(encoding="utf-8", errors="replace")
    match = H1_RE.search(text)
    return match.group(1).strip() if match else None


def main() -> int:
    if not MANUSCRIPT.is_dir():
        print(f"manuscript/ not found at {MANUSCRIPT}")
        return 0

    md_files = sorted(MANUSCRIPT.rglob("*.md"))
    if not md_files:
        print("(no .md files under manuscript/)")
        return 0

    for path in md_files:
        rel = path.relative_to(MANUSCRIPT)
        title = first_h1(path)
        if title:
            print(f"{rel}\t# {title}")
        else:
            print(rel)

    return 0


if __name__ == "__main__":
    sys.exit(main())
