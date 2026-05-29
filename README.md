# ナブラ解体新書 副読本 — 複素解析編

[[project-notes/concept|コンセプト]] · [[project-notes/index|ノート索引]] · [[TODO|TODO]] · [[manuscript/README|原稿]]

『ナブラ解体新書』派生。**一変数複素解析を微分形式で読み直し、多変数複素解析（SCV）への文法的橋を架ける**副読本。

---

## 新しい中心ペイン

> 物理数学では一変数複素解析で止まりがち。SCV 専門書は急に高度になる。  
> 本書は、本編読者がすでに持つ微分形式で、その**中間の谷**を埋める。

詳細: [[project-notes/concept|concept.md]]

---

## 三部構成 · 12章

| 部 | 章 | 内容 |
|---|---|---|
| **第一部** 一変数複素解析 | 1–6 | $dz$, 正則, $f\,dz$, Cauchy, 留数, Cauchy核 |
| **第二部** 多変数複素解析 | 7–10 | $\mathbb C^n$, $(p,q)$-form, $\bar\partial$-問題, 直観の限界 |
| **第三部** 応用・発展 | 11–12 | 物理, Cauchy-Green, Fourier, 内積, $i$ の正体 |

原稿: [[manuscript/README|manuscript/]]

---

## 本書の立場

- **標準的一変数複素解析の代替ではない。** 多変数化への**橋**である。
- 主語: 行列表示された**複素値微分形式**
- 記号: [[project-notes/sign-conventions|sign-conventions]]（一変数 locked）

---

## 本編との関係

本編（$\mathbb R^3$, $dx,dy,dz$, 外微分, Maxwell）→ 本書（$\mathbb C$, $dz,d\bar z$ → $\mathbb C^n$, $(p,q)$-form）

---

## 旧18章案について

2026-05 SCV ピボット以前の18章ドラフトは削除せず退避:

- **ディレクトリ:** `archive/old-draft-before-scv-pivot/`
- **Git ブランチ:** `backup-before-scv-pivot`

---

## リポジトリ構成

```
manuscript/       新12章原稿（骨格）
archive/          旧18章稿・旧 project-notes スナップショット
project-notes/    concept, pain-chain, 符号規約, …
data/             YAML インデックス
scripts/          チェック・プレビュー
```

## チェック

```bash
python3 scripts/check_terms.py
python3 scripts/check_formulas.py
python3 scripts/check_latex_delimiters.py
python3 scripts/list_chapters.py
bash scripts/build_preview.sh
```

## ライセンス

CC BY-NC 4.0（著作者：yokiikoy）
