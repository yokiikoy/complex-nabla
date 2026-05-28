# Scripts

[[README|← リポジトリ]] · [[project-notes/operations|運用ガイド]] · [[project-notes/mcp-status|MCP 現状]] · [[project-notes/index|ノート索引]] · [[project-notes/mcp-plan|mcp-plan]]

本文執筆前・執筆中の精度チェック用スクリプト。いずれも標準ライブラリ（bash + Python 3 stdlib）のみ。

## check_terms.py

表記揺れ候補を検出する。

```bash
python3 scripts/check_terms.py
```

走査対象: `manuscript/`, `project-notes/` 以下の `.md`

検出例:

- `d\overline z`, `\overline{\partial}` など非推奨表記
- `Cauchy kernel` と `Cauchy核` の混在
- `複素値1-form` と `複素1-form` の混在

方針: [[project-notes/notation-policy|notation-policy]]（`notation-policy.md` は意図的な反例を含むため除外）

警告のみ出力し、終了コードは常に 0。

## check_formulas.py

中心公式の出現箇所を一覧する。

```bash
python3 scripts/check_formulas.py
```

対象文字列: `dz=dx+i`, `d\bar z=dx-i`, `f_z=`, `f_{\bar z}=`, `d(fdz)`, `\bar\partial f\wedge dz`, 楔積の順序など。

符号規約の確認用。同一定式が異なる楔積順で現れた場合は [[project-notes/sign-conventions|sign-conventions]] と照合する。

索引: [[project-notes/formula-index|formula-index]]

## check_latex_delimiters.py

Markdown 内 LaTeX 区切りの簡易バランスチェック。

```bash
python3 scripts/check_latex_delimiters.py
```

- `\[` / `\]` の個数一致（ERROR）
- `$$` の偶数個（ERROR）
- `$` の偶数個（WARNING のみ — 誤検出あり）
- `\begin{...}` / `\end{...}` の対応（ERROR）

## list_chapters.py

`manuscript/` 内の章ファイルをファイル名順に表示。可能なら最初の `#` 見出しも表示。

```bash
python3 scripts/list_chapters.py
```

原稿索引: [[manuscript/README|manuscript]]

## build_preview.sh

Pandoc が利用可能なら `manuscript/` の Markdown を結合して HTML を生成。

```bash
bash scripts/build_preview.sh
```

出力: `_build/preview.html`

Pandoc 未インストール時はインストール案内を表示して終了。

## 推奨ワークフロー

1. 章を書く前に [[project-notes/sign-conventions|sign-conventions]] を確認
2. 執筆後に上記 3 つの Python チェックを実行
3. 構成確認に `list_chapters.py`
4. 読みやすさ確認に `build_preview.sh`

## See also

- [[project-notes/operations|運用ガイド]]
- [[project-notes/index|依存関係図]]
- [[TODO|TODO]]
- [[project-notes/mcp-status|MCP 現状]]
- [[scripts/mcp/README|scripts/mcp]]
- [[project-notes/mcp-plan|mcp-plan]]
