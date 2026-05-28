# MCP ラッパースクリプト

[[project-notes/mcp-status|← MCP 現状]] · [[project-notes/mcp-plan|導入計画]]

Cursor 用 MCP サーバーの起動ラッパー。`.cursor/mcp.json` から `bash scripts/mcp/*.sh` で呼ばれる。

## ファイル

| スクリプト | MCP ID | 説明 |
|---|---|---|
| `filesystem.sh` | `cn-filesystem` | `@modelcontextprotocol/server-filesystem` — リポジトリ根のみ |
| `git.sh` | `cn-git` | `mcp-server-git` — 本リポジトリ |
| `ripgrep.sh` | `cn-ripgrep` | `mcp-ripgrep` — cwd をリポジトリ根に固定 |
| `verify.sh` | — | 3 サーバーの起動スモークテスト |

## 検証

```bash
chmod +x scripts/mcp/*.sh   # 初回のみ
bash scripts/mcp/verify.sh
```

## パス調整

WSL / NVM / uv の場所が異なる場合は各 `.sh` 先頭の `PATH` または `UVX` を編集する。

## See also

- [[project-notes/mcp-status|MCP 現状（Status）]]
- [[project-notes/operations|運用ガイド]]
