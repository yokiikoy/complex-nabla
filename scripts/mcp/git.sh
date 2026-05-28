#!/usr/bin/env bash
# MCP git server — this repository only.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
UVX="${UVX:-${HOME}/.local/bin/uvx}"
exec "$UVX" mcp-server-git --repository "$ROOT"
