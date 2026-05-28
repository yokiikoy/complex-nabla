#!/usr/bin/env bash
# MCP filesystem server — project root only.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
export PATH="${HOME}/.nvm/versions/node/v20.20.2/bin:${PATH:-/usr/bin:/bin}"
exec npx -y @modelcontextprotocol/server-filesystem "$ROOT"
