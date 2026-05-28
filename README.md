# ナブラ解体新書 副読本 — 複素解析編

[[project-notes/index|ノート索引・依存関係図]] · [[TODO|TODO]] · [[manuscript/README|原稿]]

『ナブラ解体新書 —— 行列表示の微分形式によるベクトル解析の抜け道 ——』の派生プロジェクト。複素解析を、親書と同じ「測定器＝複素値1-form」の視点で再構成する副読本の原稿管理用リポジトリ。

**設計 canonical:** [[project-notes/design-report|構想レポート（design-report）]]

## 構成

```
manuscript/       原稿（章ファイル）
project-notes/    符号規約・表記方針・物理解釈のガードレール
data/             用語・公式・例・標準項目の機械可読インデックス
scripts/          表記揺れ・LaTeX・プレビュービルド用チェックスクリプト
```

## ノートの読み方（Obsidian 風リンク）

Markdown ノートは `[[パス/ファイル名|表示名]]` で相互リンクしている。Obsidian では本リポジトリ直下を Vault として開くとグラフビューで関係が見える。

| 入口 | 内容 |
|---|---|
| [[project-notes/design-report]] | **構想レポート**（章立て・中心ペイン・部構成） |
| [[project-notes/operations]] | **日々の回し方**（執筆フロー・章の足し方・チェック） |
| [[project-notes/index]] | 依存関係の Mermaid 図つき索引 |
| [[project-notes/mcp-status]] | **MCP 現状**（有効サーバー・セットアップ） |

## Pre-writing accuracy checks

Before drafting chapters, this repository maintains several notes:

- [[project-notes/sign-conventions|sign-conventions]]
- [[project-notes/physical-interpretation-guardrails|physical-interpretation-guardrails]]
- [[project-notes/cauchy-green-check|cauchy-green-check]]
- [[project-notes/standard-complex-analysis-coverage|standard-complex-analysis-coverage]]
- [[project-notes/examples-index|examples-index]]
- [[project-notes/formula-index|formula-index]]
- [[project-notes/notation-policy|notation-policy]]

These files are intended to prevent sign errors, overstatements, and loss of standard complex-analysis coverage.

## チェックスクリプト

```bash
python3 scripts/check_terms.py
python3 scripts/check_formulas.py
python3 scripts/check_latex_delimiters.py
python3 scripts/list_chapters.py
bash scripts/build_preview.sh
```

詳細は [[scripts/README|scripts/README]] を参照。

## ライセンス

CC BY-NC 4.0（著作者：yokiikoy）
