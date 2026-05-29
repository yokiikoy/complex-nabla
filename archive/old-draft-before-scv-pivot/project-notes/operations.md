# 運用ガイド

[[project-notes/index|← ノート索引]] · [[README|リポジトリ概要]] · [[TODO|TODO]] · [[scripts/README|スクリプト]]

このリポジトリで原稿・準備ノートを **どう回すか** をまとめたページ。初めて触るときはここ → [[project-notes/index|index（依存関係図）]] → [[project-notes/sign-conventions|sign-conventions]] の順がよい。

---

## 1. 全体像

| 場所 | 役割 |
|---|---|
| [[manuscript/README]] | 本文原稿（章ごとの `.md`） |
| [[project-notes/index]] | 符号・表記・例・対応表（執筆前の安全柵） |
| `data/*.yaml` | 用語・公式・例の機械可読インデックス |
| [[scripts/README]] | 表記・LaTeX・プレビューのチェック |

**原則:** 本文を書く前に `project-notes/` で規約を固定し、執筆後に `scripts/` で検査する。

---

## 2. Obsidian として開く（推奨）

1. Obsidian → **Open folder as vault**
2. フォルダに **`complex-nabla/`（リポジトリ直下）** を指定
3. **Graph view** でノート間リンクを確認

### リンクの書き方

```markdown
[[project-notes/sign-conventions|符号規約]]
[[manuscript/ch04-dz-dbarz]]
[[README]]
```

- 拡張子 `.md` は付けない
- `|` の右が表示名（表の中では表示名なし `[[path]]` だけにすると安全）
- 各ノート先頭のパンくず・末尾の **See also** が入口

### 索引ハブ

- **依存関係（Mermaid）:** [[project-notes/index|project-notes/index]]
- **本ページ（運用）:** 今ここ

---

## 3. 執筆前（Pre-writing）

規約が未確定のまま章を書かない。最低限読むノート:

1. [[project-notes/sign-conventions|sign-conventions]] — 符号の根
2. [[project-notes/notation-policy|notation-policy]] — 表記
3. [[project-notes/formula-index|formula-index]] + [[project-notes/examples-index|examples-index]] — 当該章の公式・例

非正則・物理章に入る前に追加:

4. [[project-notes/cauchy-green-check|cauchy-green-check]]
5. [[project-notes/physical-interpretation-guardrails|physical-interpretation-guardrails]]

標準複素解析の網羅確認: [[project-notes/standard-complex-analysis-coverage|standard-complex-analysis-coverage]]

進捗チェックリスト: [[TODO|TODO]]

---

## 4. 執筆ワークフロー（1 章あたり）

```mermaid
flowchart LR
  A["notes を読む"] --> B["manuscript に章 MD"]
  B --> C["check_terms / formulas / latex"]
  C --> D{"警告?"}
  D -->|yes| B
  D -->|no| E["list_chapters"]
  E --> F["build_preview.sh"]
```

### 手順

1. **準備** — 上記 Pre-writing ノートで当該章の行を確認（[[project-notes/standard-complex-analysis-coverage|coverage 表]]）
2. **執筆** — `manuscript/chXX-....md` を追加または更新
3. **リンク** — 章 MD の先頭パンくずと See also を更新（[[#6. 新しい章・ノートを足す|§6]]）
4. **検査**

```bash
python3 scripts/check_terms.py
python3 scripts/check_formulas.py
python3 scripts/check_latex_delimiters.py
python3 scripts/list_chapters.py
bash scripts/build_preview.sh   # Pandoc がある場合
```

5. **YAML（任意）** — 新用語・公式が出たら `data/` を更新（[[#7. data YAML|§7]]）

詳細: [[scripts/README|scripts/README]]

---

## 5. 執筆順（推奨）

[[project-notes/design-report|構想レポート]] の部構成に沿う。

| 順 | 章 | 参照 |
|---|---|---|
| 1 | 1–3（短く）→ 4–6 | [[project-notes/sign-conventions|sign-conventions]] |
| 2 | 8–10 | [[project-notes/cauchy-green-check|cauchy-green-check]] |
| 3 | 11–13 | [[project-notes/examples-index|examples-index]] |
| 4 | 序章 | [[manuscript/ch00-prologue|ch00]] — ロードマップ確定後 |
| 5 | 14–18 | [[project-notes/physical-interpretation-guardrails|guardrails]] |

**読者順:** 序章 → 第I部(1–5) → 第II部(6–10) → 第III部(11–13) → 第IV部(14–18)

---

## 6. 新しい章・ノートを足す

### 章（manuscript）

1. `manuscript/chXX-topic.md` を作成
2. **先頭**にパンくずを置く（既存章をコピーしてよい）:

   ```markdown
   [[manuscript/README|← 原稿]] · [[project-notes/index|索引]] · [[project-notes/sign-conventions|sign-conventions]]
   ```

3. **末尾**に `## See also` — 関連 project-notes 3〜5 本
4. [[manuscript/README|manuscript/README]] の章一覧表に 1 行追加
5. [[project-notes/examples-index|examples-index]] / [[project-notes/standard-complex-analysis-coverage|coverage]] に該当行があれば章ファイルへリンクを足す（または逆に examples から `[[manuscript/chXX...]]`）

### project-notes

1. `project-notes/新規.md` を作成
2. 先頭: `[[project-notes/index|← 索引]]` + 依存ノート
3. 末尾: `## See also`
4. [[project-notes/index|index.md]] — Mermaid と一覧表にノードを追加
5. 依存先ノートの See also から新ノートへリンクを **双方向** で張る

---

## 7. data YAML

| ファイル | 内容 |
|---|---|
| `data/concepts.yaml` | 用語（[[project-notes/notation-policy|notation-policy]] と対応） |
| `data/formulas.yaml` | 中心公式（[[project-notes/formula-index|formula-index]] と対応） |
| `data/examples.yaml` | 代表例（[[project-notes/examples-index|examples-index]] と対応） |
| `data/standard-topics.yaml` | 標準項目（[[project-notes/standard-complex-analysis-coverage|coverage]] と対応） |

**運用:** Markdown が正（人間が読む原本）。YAML は検索・将来の MCP/DB 用。章執筆で用語・公式が増えたら **両方** 更新するか、TODO に追記して後で同期。

---

## 8. MCP・Cursor（任意）

Phase 1 導入済み。詳細: [[project-notes/mcp-status|MCP 現状]] · 計画: [[project-notes/mcp-plan|mcp-plan]]

- 実設定 `.cursor/mcp.json` は **コミットしない**
- 検証: `bash scripts/mcp/verify.sh`
- テンプレ `.cursor/mcp.example.json` をローカルにコピーして編集

---

## 9. 親リポジトリとの関係

兄弟: `nabla-kaitai`（ナブラ解体新書 本編）

- 用語 **測定器**・**複素値1-form**・行ベクトル 1-form は親書第 1 章と揃える
- 第 4 章執筆時に親書 `manuscript/ja/ch01` への対応表を TODO に残している → [[manuscript/ch04-dz-dbarz|第 4 章骨子]]

---

## 10. 困ったとき

| 症状 | 見る場所 |
|---|---|
| 符号が合わない | [[project-notes/sign-conventions|sign-conventions]] → [[project-notes/cauchy-green-check|cauchy-green-check]] |
| 表記揺れ警告 | [[project-notes/notation-policy|notation-policy]] + `check_terms.py` |
| 公式の出現箇所 | `check_formulas.py` + [[project-notes/formula-index|formula-index]] |
| 章の並び | `list_chapters.py` + [[manuscript/README|manuscript/README]] |
| 全体の関係 | [[project-notes/index|project-notes/index]] |

---

## See also

- [[project-notes/index|ノート索引（Mermaid）]]
- [[README|README]]
- [[TODO|TODO]]
- [[scripts/README|scripts/README]]
- [[project-notes/mcp-plan|mcp-plan]]
