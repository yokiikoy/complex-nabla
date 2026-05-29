# Concept — 本書のコンセプト（canonical）

[[project-notes/index|← 索引]] · [[README|リポジトリ]] · [[archive/old-draft-before-scv-pivot/README|旧18章稿]]

**2026 SCV ピボット以降の設計 canonical 文書。** 旧 `design-report.md` はアーカイブ参照。

---

## 中心ペイン

> 本書は、一変数複素解析を微分形式で読み直すだけの本ではない。  
> 本書の主眼は、**一変数複素解析から多変数複素解析への文法的な橋**を架けることである。  
> 標準的な物理数学では一変数複素解析で止まりがちであり、本格的な多変数複素解析の書籍は急に高度になる。  
> 本書は、本編読者がすでに持っている微分形式を使って、その**中間の谷**を埋める。

---

## 問題意識

通常の物理数学では、複素解析は一変数で終わりがちである。  
多変数複素解析（SCV）の専門書に進むと、急に $(p,q)$-form、$\bar\partial$-問題、複素多様体、Kähler 幾何、層、コホモロジーなどの高度な世界に飛ぶ。

その中間にある「一変数を学んだ人が直観で済ませてしまいがちな多変数化」を、微分形式で**ちゃんと橋渡し**する物理数学の本は少ない。

---

## 本書の目的

一変数複素解析を、微分形式・$\partial,\bar\partial$・複素値1-form の言葉で読み直し、  
そのまま $dz_1,\dots,dz_n$、$d\bar z_1,\dots,d\bar z_n$、$(p,q)$-form へ自然に多変数化する。

---

## 本書の立場

- **標準的一変数複素解析の代替ではない。** 教育順序は尊重し、読み方を足す。
- 主語は **行列表示された複素値微分形式**。
- 多変数部は SCV 全体系ではなく **文法の橋**。

### 一変数で固定する読み方

| 対象 | 読み方 |
|---|---|
| $dz$ | 複素値の行ベクトル $(1\ i)$ |
| $d\bar z$ | 反複素方向の測定器 |
| $d=\partial+\bar\partial$ | 外微分の複素分解 |
| 正則性 | $\bar\partial f=0$ — $df$ の $d\bar z$ 成分を消す |
| $f\,dz$ | 複素値1-form |
| Cauchy 定理 | 閉じた $f\,dz$ への Stokes |
| 留数 | $dz/(z-a)$ 成分の係数 |
| 多変数へ | $(p,q)$-form と $\bar\partial$-問題 |

---

## 三部構成

| 部 | 章 | 目的 |
|---|---|---|
| **第一部** | 1–6 | 一変数複素解析を測定器・形式の言葉で通す |
| **第二部** | 7–10 | $\mathbb C^n$、$(p,q)$-form、多変数正則性、直観の限界 |
| **第三部** | 11–12 | 物理・PDE・Fourier・内積・$i$ の回収 |

章一覧: [[manuscript/README|manuscript/README]]

---

## 旧18章案

2026-05 までの18章・四部構成は `archive/old-draft-before-scv-pivot/` および Git ブランチ `backup-before-scv-pivot` に退避。写し・統合の対応表はアーカイブ README を参照。

---

## See also

- [[project-notes/pain-chain|pain-chain]]
- [[project-notes/future-branches|future-branches]]
- [[project-notes/sign-conventions|sign-conventions]]
- [[project-notes/standard-complex-analysis-coverage|coverage]]
