---
title: 第7章 — 多変数化とは何か
series: complex-nabla
chapter: 7
part: 2
order: 71
---

# 第7章 — 多変数化とは何か — $dz$ が $dz_1,\dots,dz_n$ に増えるとき

## Pain

一変数複素解析の $z,dz,d\bar z$ は、多変数ではどう増えるのか。

## 読了後に持つべきもの

- $\mathbb C^n$ と座標 $z_k=x_k+i y_k$
- $dz_k=dx_k+i\,dy_k$, $d\bar z_k=dx_k-i\,dy_k$
- 多変数の $d=\partial+\bar\partial$（0-form 上の作用）
- 一変数の式の**機械的な写像**ルール

---

### §7.0 なぜ多変数か

- 物理：複数の独立変数（時間＋空間、複数周波数、…）
- 数学：SCV は $(p,q)$-form と $\bar\partial$-問題へ
- 本書の射程：全体系ではなく**文法の拡張**

### §7.1 $\mathbb C^n$ と複素構造

- $\mathbb C^n\cong\mathbb R^{2n}$
- $J$ の直和（各 $(x_k,y_k)$ 平面に $J$）
- $z=(z_1,\dots,z_n)$, $\bar z=(\bar z_1,\dots,\bar z_n)$

### §7.2 測定器の行ベクトル

$$
dz_k=(1\ 0\ \cdots\ i\ \cdots\ 0\ 0)\ \text{（$2n$ 成分、$x_k,y_k$ 位置）}
$$

- インデックス集合 $I=(i_1,\dots,i_p)$, $J=(j_1,\dots,j_q)$ の導入（第8章へ）

### §7.3 多変数 Wirtinger

- $f(z_1,\dots,z_n)$ に対し $f_{z_k}=\frac12(\partial_{x_k}-i\partial_{y_k})$
- $f_{\bar z_k}=\frac12(\partial_{x_k}+i\partial_{y_k})$
- $df=\sum_k f_{z_k}\,dz_k+\sum_k f_{\bar z_k}\,d\bar z_k$

### §7.4 $\partial$ と $\bar\partial$（0-form）

- $\partial f=\sum_k f_{z_k}\,dz_k$
- $\bar\partial f=\sum_k f_{\bar z_k}\,d\bar z_k$
- $d=\partial+\bar\partial$ は 0-form では一変数と同型

### §7.5 多変数正則の第一定義（予告）

- $\bar\partial f=0$ $\Leftrightarrow$ すべての $k$ で $f_{\bar z_k}=0$ — 第9章

---

## 執筆メモ

- [ ] $n=2$ の具体例で $dz_1,dz_2$ を成分表示
- [ ] 一変数公式との対照表を1ページ
- [ ] 本編の $\mathbb R^n$ 楔積との接続

## See also

- `project-notes/pain-chain.md`（第7章ペイン）
- `project-notes/future-branches.md`
