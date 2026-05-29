# MCP Plan

[[project-notes/mcp-status|→ MCP 現状（Status）]] · [[project-notes/index|← 索引]] · [[scripts/mcp/README|ラッパー]]

Cursor MCP サーバーの導入計画。**いま何が有効かは [[project-notes/mcp-status|mcp-status]] を見る。**

実運用設定: `.cursor/mcp.json`（gitignore 対象）。テンプレ: `.cursor/mcp.example.json`。

## Goals

- 原稿・project-notes・data YAML を横断検索する
- 公式・用語の表記揺れを執筆中に検出する
- Pandoc プレビュー・SymPy 符号確認を半自動化する
- 参考文献（BibTeX）を章執筆時に参照する

## Recommended MCP servers (phased)

### Phase 1 — read-only, low risk ✅ 導入済み

| Server | Role | Notes |
|---|---|---|
| filesystem | Project-scoped file read/write | `cn-filesystem` — ルートを本リポジトリ配下に限定 |
| git | Status, diff, log | `cn-git` — 破壊的操作は禁止（commit/push は人手） |
| ripgrep / search | Cross-file pattern search | `cn-ripgrep` — `scripts/check_*.py` の補助 |

### Phase 2 — structured data

| Server | Role | Notes |
|---|---|---|
| sqlite or duckdb | Index concepts/formulas/examples | `data/*.yaml` を同期する軽量 DB |
| citation / BibTeX | Reference lookup | `references.bib` 追加後に有効化 |

### Phase 3 — build & math assist

| Server | Role | Notes |
|---|---|---|
| pandoc / build | HTML/PDF preview | `scripts/build_preview.sh` と役割分担 |
| python / sympy | Symbolic sign checks | Cauchy-Green 定数・楔積符号の検算 |

### Phase 4 — optional

| Server | Role | Notes |
|---|---|---|
| local RAG | Embeddings over manuscript + notes | オフラインのみ、外部 API は要審査 |

## Explicitly defer

- 任意 shell 実行 MCP（初期段階では入れない）
- 外部 fetch 無制限 MCP（信頼ドメイン限定後に検討）

## Security checklist

- [x] `.cursor/mcp.json` をコミットしない（`.gitignore` 済み）
- [x] filesystem の allowed paths をプロジェクトルートに限定（`filesystem.sh`）
- [x] MCP サーバーの起動コマンドと引数を目視確認（`scripts/mcp/`）
- [ ] Git MCP で force push / hard reset を無効化または使わない（運用ルール）
- [ ] 外部 fetch は allowlist ドメインのみ
- [x] API キーは環境変数または Cursor secrets、リポジトリに置かない（Phase 1 はキー不要）

## Workflow integration

1. 章執筆前: [[scripts/README|check_terms / check_formulas / check_latex_delimiters]]
2. 執筆中: MCP search（`cn-ripgrep`）で [[project-notes/notation-policy|notation-policy]] / [[project-notes/sign-conventions|sign-conventions]] を参照
3. 章完成後: `build_preview.sh` で結合 HTML、`list_chapters.py` で構成確認
4. 符号疑義: SymPy MCP（未導入）または [[project-notes/cauchy-green-check|cauchy-green-check]] を更新

## Next steps

- [x] `.cursor/mcp.example.json` → `.cursor/mcp.json`（ローカル）
- [x] Phase 1 ラッパー `scripts/mcp/*.sh` + `verify.sh`
- [ ] Cursor リロード後、MCP パネルで 3 サーバー接続確認
- [ ] Decide sqlite vs duckdb for formula/concept index
- [ ] Add `references.bib` before enabling citation MCP

## See also

- [[project-notes/mcp-status|MCP 現状（Status）]] ← **まずここ**
- [[scripts/mcp/README|scripts/mcp/README]]
- [[scripts/README|scripts/README]]
- [[project-notes/index|依存関係図]]
- [[README|README]]
