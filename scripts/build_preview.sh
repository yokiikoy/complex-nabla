#!/usr/bin/env bash
# Combine manuscript Markdown into a single HTML preview via Pandoc (ordered).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MANUSCRIPT="$ROOT/manuscript"
OUT_DIR="$ROOT/_build"
OUT_FILE="$OUT_DIR/preview.html"

ORDER=(
  00-preface.md
  00-introduction.md
  part-01-one-variable-complex-analysis.md
  ch01-complex-numbers-and-dz.md
  ch02-holomorphicity.md
  ch03-complex-integration.md
  ch04-cauchy-theorem.md
  ch05-holes-and-residues.md
  ch06-cauchy-kernel.md
  part-02-several-complex-variables.md
  ch07-multivariable-complexification.md
  ch08-pq-forms.md
  ch09-several-variable-holomorphicity.md
  ch10-where-one-variable-intuition-breaks.md
  part-03-examples-applications-and-beyond.md
  ch11-holomorphic-and-nonholomorphic-physics.md
  ch12-beyond-green-fourier-inner-products-and-i.md
  afterword.md
)

if ! command -v pandoc >/dev/null 2>&1; then
  echo "ERROR: pandoc is not installed or not on PATH."
  exit 1
fi

if [[ ! -d "$MANUSCRIPT" ]]; then
  echo "ERROR: manuscript/ not found"
  exit 1
fi

FILES=()
for name in "${ORDER[@]}"; do
  path="$MANUSCRIPT/$name"
  if [[ -f "$path" ]]; then
    FILES+=("$path")
  fi
done

if [[ ${#FILES[@]} -eq 0 ]]; then
  echo "WARNING: No ordered manuscript files found."
  exit 1
fi

mkdir -p "$OUT_DIR"
pandoc "${FILES[@]}" \
  --standalone \
  --metadata title="Complex Nabla — Preview" \
  --mathjax \
  -o "$OUT_FILE"

echo "Wrote $OUT_FILE (${#FILES[@]} file(s) combined)"
