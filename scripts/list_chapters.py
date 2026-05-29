#!/usr/bin/env python3
"""List manuscript files in reading order with first H1 title."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"

H1_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)

# New 12-chapter structure (SCV pivot 2026-05)
READING_ORDER = [
    "00-preface.md",
    "00-introduction.md",
    "part-01-one-variable-complex-analysis.md",
    "ch01-complex-numbers-and-dz.md",
    "ch02-holomorphicity.md",
    "ch03-complex-integration.md",
    "ch04-cauchy-theorem.md",
    "ch05-holes-and-residues.md",
    "ch06-cauchy-kernel.md",
    "part-02-several-complex-variables.md",
    "ch07-multivariable-complexification.md",
    "ch08-pq-forms.md",
    "ch09-several-variable-holomorphicity.md",
    "ch10-where-one-variable-intuition-breaks.md",
    "part-03-examples-applications-and-beyond.md",
    "ch11-holomorphic-and-nonholomorphic-physics.md",
    "ch12-beyond-green-fourier-inner-products-and-i.md",
    "afterword.md",
    "README.md",
]


def first_h1(path: Path) -> str | None:
    text = path.read_text(encoding="utf-8", errors="replace")
    match = H1_RE.search(text)
    return match.group(1).strip() if match else None


def main() -> int:
    if not MANUSCRIPT.is_dir():
        print(f"manuscript/ not found at {MANUSCRIPT}")
        return 0

    seen: set[str] = set()
    for name in READING_ORDER:
        path = MANUSCRIPT / name
        if not path.is_file():
            print(f"(missing)\t{name}")
            continue
        seen.add(name)
        title = first_h1(path)
        if title:
            print(f"{name}\t# {title}")
        else:
            print(name)

    extra = sorted(
        p.name
        for p in MANUSCRIPT.glob("*.md")
        if p.name not in seen
    )
    for name in extra:
        path = MANUSCRIPT / name
        title = first_h1(path)
        label = f"(extra)\t{name}"
        if title:
            print(f"{label}\t# {title}")
        else:
            print(label)

    return 0


if __name__ == "__main__":
    sys.exit(main())
