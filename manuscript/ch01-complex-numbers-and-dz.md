---
title: 第1章 — 複素数と dz とは何か
series: complex-nabla
chapter: 1
part: 1
order: 11
---

# 第1章 — 複素数と $dz$ とは何か — $(1\ i)$ という複素値の測定器

## Pain

複素数は平面上の点であるだけでなく、回転・拡大を表す。  
では $dz=dx+i\,dy$ は何を測っているのか。

## 読了後に持つべきもの

- $dx=(1\ 0)$, $dy=(0\ 1)$ を横ベクトル測定器として読める
- $dz=(1\ i)$, $d\bar z=(1\ -i)$ が複素値1-form である
- 複素数の掛け算＝$2\times 2$ 行列（第2章旧稿 ch02 から統合）

---

### §1.0 本編からの接続（短く）

- 親書の $dx,dy$ を $\mathbb R^2$ に降ろす（**詳細は本編参照**；旧 ch01 全文は写さない）
- まだ何も捨てない：一般の $\omega=P\,dx+Q\,dy$

### §1.1 複素平面と $z=x+iy$

- 点 $(x,y)$ と $z=x+iy$
- 共役 $\bar z=x-iy$
- 複素数 $a+bi$ の $2\times 2$ 行列表示（回転・拡大）

### §1.2 複素ベクトル空間の最低限

- $\mathbb C^n\cong\mathbb R^{2n}$
- $J^2=-I$（「$i$ を掛ける」の実表示）— 旧 ch03 から圧縮

### §1.3 $dz=(1\ i)$, $d\bar z=(1\ -i)$

- 変位 $\mathbf{v}=\begin{pmatrix}\Delta x\\ \Delta y\end{pmatrix}$ に対する測定
- $dz(\mathbf{v})=\Delta x+i\Delta y$
- 基底変換 $dx=\frac12(dz+d\bar z)$, $dy=\frac{dz-d\bar z}{2i}$

### §1.4 楔積と面積形式（一変数版）

- $dx\wedge dy$, $d\bar z\wedge dz=2i\,dx\wedge dy$（`sign-conventions.md`）

### §1.5 Wirtinger 微分の予告

- $df=f_z\,dz+f_{\bar z}\,d\bar z$, $d=\partial+\bar\partial$ — 第2章へ

---

## 執筆メモ

| 旧稿 | 写す範囲 |
|---|---|
| archive ch02 | §1.1–1.2 行列・回転 |
| archive ch03 | §1.2 のみ（$J$） |
| archive ch04 | §1.3–1.4 中心 |
| archive ch01 | §1.0 1段落＋ストークスへのリンクのみ |

## 代表例（TODO）

- [ ] $dz$ が $(1\ i)$ であることの数値確認
- [ ] $z=x+iy$ で $dz=dx+i\,dy$

## See also

- `project-notes/sign-conventions.md`
- `archive/old-draft-before-scv-pivot/manuscript/ch04-dz-dbarz.md`
