#!/usr/bin/env python3
"""List occurrences of central formulas across manuscript and project-notes."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN_DIRS = ("manuscript", "project-notes")

# Human-readable label, substring to search (as it appears in source files)
TARGETS: list[tuple[str, str]] = [
    ("dz = dx + i dy", "dz=dx+i"),
    ("d\\bar z = dx - i dy", "d\\bar z=dx-i"),
    ("Wirtinger f_z", "f_z="),
    ("Wirtinger f_{\\bar z}", "f_{\\bar z}="),
    ("d(f dz)", "d(fdz)"),
    ("\\bar\\partial f \\wedge dz", "\\bar\\partial f\\wedge dz"),
    ("dz \\wedge d\\bar z", "dz\\wedge d\\bar z"),
    ("d\\bar z \\wedge dz", "d\\bar z\\wedge dz"),
]

# Also match spaced variants for d(f dz)
ALT_PATTERNS: dict[str, list[str]] = {
    "d(f dz)": ["d(f\\,dz)", "d(f\\, dz)", "d(f dz)"],
}


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for name in SCAN_DIRS:
        base = ROOT / name
        if not base.is_dir():
            continue
        files.extend(sorted(base.rglob("*.md")))
    return files


def find_lines(path: Path, needle: str) -> list[int]:
    lines: list[int] = []
    text = path.read_text(encoding="utf-8")
    for i, line in enumerate(text.splitlines(), start=1):
        if needle in line:
            lines.append(i)
    return lines


def main() -> int:
    files = iter_markdown_files()
    if not files:
        print("No markdown files found.")
        return 0

    print("Central formula occurrence report\n" + "=" * 40)

    for label, needle in TARGETS:
        print(f"\n## {label}")
        print(f"   search: {needle!r}")
        found_any = False
        for path in files:
            needles = ALT_PATTERNS.get(label, [needle])
            hit_lines: set[int] = set()
            for n in needles:
                hit_lines.update(find_lines(path, n))
            if hit_lines:
                found_any = True
                rel = path.relative_to(ROOT)
                line_str = ", ".join(str(ln) for ln in sorted(hit_lines))
                print(f"   {rel}: lines {line_str}")
        if not found_any:
            print("   (not found)")

    print("\n" + "=" * 40)
    print("Review sign conventions if the same identity appears with different wedge order.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
