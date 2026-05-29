---
title: 第8章 — (p,q)-form とは何か
series: complex-nabla
chapter: 8
part: 2
order: 72
---

# 第8章 — $(p,q)$-form とは何か — 複素値微分形式の高次化

## Pain

一変数では $dz,d\bar z$ だけだった。多変数では、それらを wedge すると何が起きるのか。

## 読了後に持つべきもの

- $dz_I\wedge d\bar z_J$ の記法
- $\Omega^{p,q}(U)$ — $(p,q)$-form の空間
- $\partial:\Omega^{p,q}\to\Omega^{p+1,q}$, $\bar\partial:\Omega^{p,q}\to\Omega^{p,q+1}$
- $\partial^2=\bar\partial^2=\partial\bar\partial+\bar\partial\partial=0$

---

### §8.0 一変数からのジャンプ

- 一変数：1-form は $A\,dz+B\,d\bar z$ まで
- 多変数：$dz_1\wedge dz_2$ など**反可換**な積が必要

### §8.1 多重インデックス

- $I=(i_1<\cdots<i_p)$, $J=(j_1<\cdots<j_q)$
- $dz_I=dz_{i_1}\wedge\cdots\wedge dz_{i_p}$
- $d\bar z_J=d\bar z_{j_1}\wedge\cdots\wedge d\bar z_{j_q}$

### §8.2 $(p,q)$-form

$$
\omega=\sum_{|I|=p,\,|J|=q} f_{IJ}\,dz_I\wedge d\bar z_J
$$

- 次数：$p$ は $dz$ 側、$q$ は $d\bar z$ 側
- 全次数 $p+q$

### §8.3 $\partial$ と $\bar\partial$ on forms

- $\partial f_{IJ}\,dz_k\wedge dz_I\wedge d\bar z_J$（$f_{IJ}$ を $z_k$ で微分）
- $\bar\partial f_{IJ}\,d\bar z_k\wedge dz_I\wedge d\bar z_J$
- **本編の外微分 $d$** との関係：$d=\partial+\bar\partial$ on forms

### §8.4 例（$n=2$）

- $(1,0)$-form：$f_1\,dz_1+f_2\,dz_2$
- $(0,1)$-form：$g_1\,d\bar z_1+g_2\,d\bar z_2$
- $(1,1)$-form：$h\,dz_1\wedge d\bar z_2$ など
- $\bar\partial$ が $(0,1)$-form を $(0,2)$-form へ

### §8.5 Dolbeault 複体の予告

- $\bar\partial^2=0$ $\Rightarrow$ cohomology — `future-branches.md` へ

---

## 執筆メモ

- [ ] 楔積符号規約を `sign-conventions.md` 拡張案として別節に
- [ ] $\Omega^{p,q}$ の次元カウント（組み合わせ）
- [ ] 一変数 $f\,dz$ は $(1,0)$-form の特殊例

## See also

- 本編『ナブラ解体新書』外微分・楔積章
- `project-notes/formula-index.md`
