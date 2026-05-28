# MCP 現状（Status）

[[project-notes/mcp-plan|← 導入計画]] · [[project-notes/operations|運用ガイド]] · [[scripts/mcp/README|ラッパースクリプト]]

**このファイルが MCP の「いま何が有効か」の単一の参照先。** 計画・将来枠は [[project-notes/mcp-plan|mcp-plan]]。

最終更新: 2026-05-28

---

## サマリー

| 項目 | 状態 |
|---|---|
| Phase | **1 のみ有効**（filesystem + git + ripgrep） |
| 設定ファイル | `.cursor/mcp.json`（**gitignore・ローカルのみ**） |
| テンプレ | `.cursor/mcp.example.json`（リポジトリにコミット可） |
| ラッパー | `scripts/mcp/*.sh` |
| 検証 | `bash scripts/mcp/verify.sh` |
| Cursor 組み込み MCP | browser / app-control 等 — **本リポジトリ設定とは別** |

---

## 有効な MCP サーバー（Phase 1）

| ID | パッケージ | 起動 | スコープ | 主な用途 |
|---|---|---|---|---|
| `cn-filesystem` | `@modelcontextprotocol/server-filesystem` | `scripts/mcp/filesystem.sh` | リポジトリ直下のみ | 原稿・project-notes の読み書き |
| `cn-git` | `mcp-server-git` (PyPI) | `scripts/mcp/git.sh` | 本リポジトリ | status / diff / log |
| `cn-ripgrep` | `mcp-ripgrep` (npm) | `scripts/mcp/ripgrep.sh` | cwd = リポジトリ根 | 表記・公式の横断検索 |

### 設定 JSON（実体）

`.cursor/mcp.json` の内容（`${workspaceFolder}` は Cursor が置換）:

```json
{
  "mcpServers": {
    "cn-filesystem": {
      "command": "bash",
      "args": ["${workspaceFolder}/scripts/mcp/filesystem.sh"]
    },
    "cn-git": {
      "command": "bash",
      "args": ["${workspaceFolder}/scripts/mcp/git.sh"]
    },
    "cn-ripgrep": {
      "command": "bash",
      "args": ["${workspaceFolder}/scripts/mcp/ripgrep.sh"]
    }
  }
}
```

---

## 未導入（Deferred）

| Phase | サーバー | 理由 |
|---|---|---|
| 2 | duckdb / sqlite | `data/*.yaml` インデックス未構築 |
| 2 | citation / BibTeX | `references.bib` なし |
| 3 | pandoc MCP | `scripts/build_preview.sh` で代替 |
| 3 | sympy MCP | 必要になったら追加 |
| 4 | local RAG | プライバシー審査後 |
| — | 任意 shell MCP | セキュリティ上、当面禁止 |

---

## 前提条件

| ツール | 用途 | 確認 |
|---|---|---|
| Node.js + `npx` | filesystem, ripgrep | `~/.nvm/.../npx`（ラッパーが PATH に追加） |
| `uvx` | git MCP | `~/.local/bin/uvx` |
| `rg` | ripgrep MCP の実体 | `/usr/bin/rg` |
| git リポジトリ | git MCP | 本ディレクトリで `git init` 済み |

---

## セットアップ手順

1. ラッパーに実行権限（初回のみ）  
   `chmod +x scripts/mcp/*.sh`
2. 設定を置く（未作成の場合）  
   `cp .cursor/mcp.example.json .cursor/mcp.json`
3. 検証  
   `bash scripts/mcp/verify.sh`
4. **Cursor をリロード**（Developer: Reload Window または再起動）
5. Cursor → Settings → MCP で `cn-filesystem` / `cn-git` / `cn-ripgrep` が緑になるか確認

---

## 運用上のルール

- `.cursor/mcp.json` は **コミットしない**（`.gitignore` 済み）
- git MCP で **force push / hard reset しない**（commit/push も人手）
- ripgrep はプロジェクト外パスを指定しない
- 表記・公式チェックは MCP に加え [[scripts/README|scripts/check_*.py]] も継続利用

---

## トラブルシュート

| 症状 | 対処 |
|---|---|
| MCP が赤 / 起動しない | `bash scripts/mcp/verify.sh` → npx / uvx / rg の PATH |
| npx が ENOENT | ラッパー内 NVM パスを環境に合わせて編集 |
| filesystem が他ディレクトリに触る | `filesystem.sh` の `$ROOT` がリポジトリ根か確認 |
| 変更が反映されない | Cursor ウィンドウをリロード |

---

## 関連ドキュメント

| ファイル | 内容 |
|---|---|
| [[project-notes/mcp-plan]] | フェーズ計画・セキュリティ方針 |
| [[project-notes/operations]] | 執筆ワークフロー §8 |
| [[scripts/mcp/README]] | ラッパー詳細 |
| `.cursor/mcp.example.json` | 再セットアップ用テンプレ |

---

## See also

- [[project-notes/index|ノート索引]]
- [[README|README]]
- [[scripts/README|scripts/README]]
