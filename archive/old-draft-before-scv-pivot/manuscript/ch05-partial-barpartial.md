---
title: 第5章：$\partial,\bar\partial$ とは何か —— 外微分 $d$ を二つに割る
series: complex-nabla
chapter: 5
order: 50
assumes:
  - dz_dbarz
  - exterior_derivative_2d
introduces:
  wirtinger_derivatives:
    from: definition
    to: computation
  partial_barpartial:
    from: definition
    to: computation
previews:
  holomorphicity:
    max_level: question
---

# 第5章：$\partial,\bar\partial$ とは何か —— 外微分 $d$ を二つに割る

### §5.0 測定器が分かれたら、微分も分かれる

　第1章で $df=f_x\,dx+f_y\,dy$。第4章で $dz=(1\ i)$, $d\bar z=(1\ -i)$。同じ関数 $f(x,y)$ の全微分を、どちらの基底で書くか——それが本章の仕事である。

　結論を先に述べる。滑らかな $f$ に対し、

$$
df=f_z\,dz+f_{\bar z}\,d\bar z
$$

と書け、ここで

$$
f_z=\frac12(f_x-i f_y),\qquad
f_{\bar z}=\frac12(f_x+i f_y)
$$

である。さらに

$$
\partial f:=f_z\,dz,\qquad
\bar\partial f:=f_{\bar z}\,d\bar z,\qquad
d=\partial+\bar\partial
$$

と<strong>定義</strong>する。$\partial,\bar\partial$ は、外微分 $d$ を $dz$ 側と $d\bar z$ 側に<strong>分解</strong>したものだ。

> <strong>注</strong>（符号規約）  
> Wirtinger 微分の符号は文献で入れ替わることがある。本書は `project-notes/sign-conventions.md` に固定した規約を使う。Cauchy-Green 検算（`cauchy-green-check.md`）と整合している。

---

### §5.1 実基底から複素基底へ

　第1章の

$$
df=f_x\,dx+f_y\,dy
$$

に、第4章の逆変換

$$
dx=\frac12(dz+d\bar z),\qquad
dy=\frac{dz-d\bar z}{2i}
$$

を代入する。整理すると

$$
df=
\frac12(f_x-i f_y)\,dz+
\frac12(f_x+i f_y)\,d\bar z.
$$

　係数を $f_z$, $f_{\bar z}$ と定義すれば、

$$
df=f_z\,dz+f_{\bar z}\,d\bar z
$$

となる。これは<strong>基底変換の代数</strong>に過ぎない。

> <strong>注</strong>（$f$ の変数）  
> $f$ は $f(x,y)$ として与える。$f(z,\bar z)$ と書いても、$x,y$ への依存を通じて $f_x,f_y$ を計算する（$z,\bar z$ は独立変数ではない）。

---

### §5.2 $\partial$ と $\bar\partial$

$$
\partial f:=f_z\,dz,\qquad
\bar\partial f:=f_{\bar z}\,d\bar z.
$$

　したがって $df=\partial f+\bar\partial f$、記号的に $d=\partial+\bar\partial$（関数に対する作用として）。

> <strong>注</strong>（記号の混同）  
> 本書の $\partial f$ は 1-form $f_z\,dz$ を指す。偏微分演算子 $\partial/\partial x$ とは文脈で区別する。

---

### §5.3 代表例

#### 5.3.1 $f(z)=z=x+iy$

　実関数として $f(x,y)=x+iy$ なら $df=dx+i\,dy$、よって $f_x=1$, $f_y=i$（$i$ は定数）。

$$
f_z=\frac12(1-i\cdot i)=\frac12(1+1)=1,\qquad
f_{\bar z}=\frac12(1+i\cdot i)=\frac12(1-1)=0.
$$

　$\partial f=dz$、$\bar\partial f=0$。

#### 5.3.2 $f(z)=\bar z=x-iy$

　$df=dx-i\,dy$、$f_x=1$, $f_y=-i$。

$$
f_z=0,\qquad f_{\bar z}=1.
$$

　$\partial f=0$、$\bar\partial f=d\bar z$。

#### 5.3.3 $f(z)=|z|^2=x^2+y^2$

　$f_x=2x$, $f_y=2y$。

$$
f_z=x-iy=\bar z,\qquad f_{\bar z}=x+iy=z.
$$

　$\partial f=\bar z\,dz$、$\bar\partial f=z\,d\bar z$。正則でも非正則でもない——<strong>両方の成分</strong>を持つ。

> <strong>注</strong>（第6章への伏線）  
> 第6章の「正則」は $f_{\bar z}=0$、すなわち $\bar\partial f=0$ である。$|z|^2$ は正則ではない。

---

### §5.4 楔積との接続 — $d(f\,dz)$ の予告

　第8章の中心式

$$
d(f\,dz)=\bar\partial f\wedge dz
$$

の符号確認のため、第4章の面積規約をここで一度だけ使う。$f=z$ なら $f\,dz=z\,dz$、

$$
d(f\,dz)=df\wedge dz=(f_z\,dz+f_{\bar z}\,d\bar z)\wedge dz
=f_{\bar z}\,d\bar z\wedge dz
$$

（$dz\wedge dz=0$）。$f_z=1$, $f_{\bar z}=0$ なら $d(f\,dz)=0$——正則関数が作る $f\,dz$ は閉形式、という第8章の議論の種である。

---

### §5.5 第I部のまとめ

　第I部「行列表示の複素値微分形式」で置いたもの：

| 章 | 主役 |
|---|---|
| 1 | $dx,dy$ — 実測定器、まだ何も捨てない |
| 2 | 複素数 — $2\times 2$ 行列、回転と拡大 |
| 3 | $J$ — 成分に $i$、複素線形写像 |
| 4 | $dz,d\bar z$ — 複素値測定器 |
| 5 | $\partial,\bar\partial$ — $d$ の分解 |

> <strong>次の問い</strong>（第II部・第6章への橋）  
> 複素解析が「特別視する関数」とは、$df$ の<strong>どちらの成分を持たない</strong>関数なのか。  
> $\bar\partial f=0$ —— 正則性 —— へ進む。

---

<!-- 第I部完。examples-index Chapter 5 と同期 -->
