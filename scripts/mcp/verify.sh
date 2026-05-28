#!/usr/bin/env bash
# Smoke-test MCP wrapper scripts (stdio servers; timeout = OK).
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$DIR/../.." && pwd)"
export PATH="${HOME}/.nvm/versions/node/v20.20.2/bin:${HOME}/.local/bin:${PATH:-}"

echo "MCP verify — $ROOT"
echo

for name in filesystem git ripgrep; do
  script="$DIR/${name}.sh"
  if [[ ! -x "$script" ]]; then
    echo "FAIL $name: not executable ($script)"
    exit 1
  fi
  if timeout 2 "$script" </dev/null >/dev/null 2>&1; then
    echo "OK   $name (stdio server started)"
  else
    code=$?
    if [[ $code -eq 124 ]]; then
      echo "OK   $name (stdio server started; timed out waiting — expected)"
    else
      echo "FAIL $name (exit $code)"
      exit 1
    fi
  fi
done

echo
echo "Prerequisites:"
command -v rg >/dev/null && echo "  rg: $(command -v rg)" || echo "  rg: MISSING"
command -v npx >/dev/null && echo "  npx: $(command -v npx)" || echo "  npx: MISSING"
command -v uvx >/dev/null && echo "  uvx: $(command -v uvx)" || echo "  uvx: MISSING"
test -f "$ROOT/.cursor/mcp.json" && echo "  .cursor/mcp.json: present" || echo "  .cursor/mcp.json: missing (copy from mcp.example.json or run setup)"
echo
echo "Reload Cursor window after changing .cursor/mcp.json"
