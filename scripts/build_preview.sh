#!/usr/bin/env bash
# Combine manuscript Markdown into a single HTML preview via Pandoc.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MANUSCRIPT="$ROOT/manuscript"
OUT_DIR="$ROOT/_build"
OUT_FILE="$OUT_DIR/preview.html"

if ! command -v pandoc >/dev/null 2>&1; then
  echo "ERROR: pandoc is not installed or not on PATH."
  echo "Install pandoc (https://pandoc.org/installing.html) and retry:"
  echo "  bash scripts/build_preview.sh"
  exit 1
fi

if [[ ! -d "$MANUSCRIPT" ]]; then
  echo "ERROR: manuscript/ directory not found at $MANUSCRIPT"
  exit 1
fi

mapfile -t FILES < <(find "$MANUSCRIPT" -name '*.md' -type f | sort)
if [[ ${#FILES[@]} -eq 0 ]]; then
  echo "WARNING: No .md files under manuscript/. Writing stub preview."
  mkdir -p "$OUT_DIR"
  cat > "$OUT_FILE" <<'EOF'
<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Preview</title></head>
<body><p>No manuscript chapters yet. Add .md files under manuscript/.</p></body></html>
EOF
  echo "Wrote $OUT_FILE"
  exit 0
fi

mkdir -p "$OUT_DIR"

pandoc "${FILES[@]}" \
  --standalone \
  --metadata title="Complex Nabla — Preview" \
  --mathjax \
  -o "$OUT_FILE"

echo "Wrote $OUT_FILE (${#FILES[@]} file(s) combined)"
