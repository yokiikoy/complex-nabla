#!/usr/bin/env bash
# MCP ripgrep server — default cwd is project root.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
export PATH="${HOME}/.nvm/versions/node/v20.20.2/bin:${PATH:-/usr/bin:/bin}"
cd "$ROOT"
exec npx -y mcp-ripgrep@latest
