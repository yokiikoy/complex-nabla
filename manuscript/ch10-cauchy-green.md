---
title: 第10章：非正則な場では何が起きるのか —— Cauchy-Green と内部項
series: complex-nabla
chapter: 10
order: 100
assumes:
  - cauchy_integral_theorem
  - d_of_fdz
introduces:
  cauchy_green_stokes_form:
    from: definition
    to: computation
previews:
  cauchy_integral_formula:
    max_level: question
---

# 第10章：非正則な場では何が起きるのか —— Cauchy-Green と内部項

### §10.0 境界だけでは足りない

　第9章：正則なら $\int_{\partial D}f\,dz=0$。しかし現実の二変数場や $|z|^2$, $\bar z$ のような関数では、一般に

$$
\oint_{\partial D} f\,dz\neq 0.
$$

　第8章の恒等式 $d(f\,dz)=\bar\partial f\wedge dz$ と第1章のストークスを、<strong>正則性を仮定せず</strong>適用すれば、非正則性が<strong>内部項</strong>として現れる。本章は第II部のクライマックスである。

---

### §10.1 一般のストークス公式

　有界領域 $D$、$\partial D$ 反時計回り、$f$ は $D$ 上 $C^1$ とする。$\omega=f\,dz$ に対し

$$
\int_{\partial D} f\,dz
=
\iint_D d(f\,dz)
=
\iint_D \bar\partial f\wedge dz.
$$

　第8章より $d(f\,dz)=f_{\bar z}\,d\bar z\wedge dz$。面積規約 $d\bar z\wedge dz=2i\,dx\wedge dy$ より

$$
\boxed{
\int_{\partial D} f\,dz
=
2i\iint_D f_{\bar z}(x,y)\,dx\,dy
}
$$

　$f_{\bar z}=0$ なら右辺は零——第9章のコーシー定理。$f_{\bar z}\neq 0$ なら、境界積分は<strong>内部の $\bar\partial f$ を積分した値</strong>と一致する。

> **複素解析が捨てたものは、非正則な場では内部項として戻ってくる。**

（本書の中心テーゼの第II部での引用。詳細な guardrails は `project-notes/physical-interpretation-guardrails.md`。）

---

### §10.2 成分表示での読み方

　$f=u+iv$, $f_{\bar z}=\frac12(f_x+i f_y)$。実座標での内部積分

$$
2i\iint_D f_{\bar z}\,dx\,dy
=
i\iint_D (f_x+i f_y)\,dx\,dy
$$

は、$f$ の複素微分の「$\bar z$ 方向」成分を領域全体に集積した量である。正則ならこの量は境界積分を<strong>一意に零</strong>に固定する。非正則なら、境界と内部の<strong>両方</strong>の情報が要る。

---

### §10.3 検算 — $f(z)=\bar z$ on 単位円盤

　$f_{\bar z}=1$, $f_z=0$。

<strong>境界.</strong> $|z|=1$ で $z\bar z=1$。$\bar z\,dz$ を $t$ でパラメータ：

$$
z=e^{it},\quad dz=ie^{it}dt,\quad \bar z=e^{-it},
$$

$$
\oint_{|z|=1}\bar z\,dz
=\int_0^{2\pi} e^{-it}\cdot ie^{it}\,dt
=\int_0^{2\pi} i\,dt
=2\pi i.
$$

<strong>内部.</strong>

$$
2i\iint_{|z|<1} 1\,dx\,dy
=2i\cdot\pi
=2\pi i.
$$

　一致する。非正則な $\bar\partial f=d\bar z$ が、面積 $2i\,dx\wedge dy$ として境界積分を「支えている」。

---

### §10.4 検算 — $f(z)=|z|^2$ と Cauchy-Green 公式

　$f_{\bar z}=z$, $f_z=\bar z$, $f(0)=0$。

<strong>境界</strong> $|z|=1$：$|z|^2=1$ なので

$$
\oint_{|z|=1}|z|^2\,dz=\oint dz=0.
$$

<strong>内部</strong>：$2i\iint_{|z|<1} z\,dx\,dy$。対称性より $\iint x\,dx\,dy=\iint y\,dx\,dy=0$、$\iint z\,dx\,dy=0$。よって $0$。

　ここでは境界・内部とも零——$f(0)=0$ と整合。

　より深い検算は、点 $a$ の値を境界<strong>と</strong>内部から復元する<strong>Cauchy-Green 表現公式</strong>（第13章で本格導入）：

$$
f(a)
=
\frac{1}{2\pi i}\int_{\partial D}\frac{f(z)}{z-a}\,dz
-
\frac{1}{\pi}\iint_D
\frac{f_{\bar z}(z)}{z-a}\,dx\,dy
$$

　$a=0$, $D$ 単位円, $f(z)=|z|^2=z\bar z$ のとき $f_{\bar z}=z$, 境界上 $|z|=1$ で $f/ z=\bar z$：

$$
\frac{1}{2\pi i}\oint \bar z\,dz=1,\qquad
-\frac{1}{\pi}\iint_{|z|<1}\frac{z}{z}\,dx\,dy
=-\frac{1}{\pi}\cdot\pi=-1,
$$

　和 $1+(-1)=0=f(0)$（`project-notes/cauchy-green-check.md` で検証済み）。

> <strong>注</strong>（第13章への伏線）  
> 本章の $\int_{\partial D}f\,dz=\iint \bar\partial f\wedge dz$ は「$f\,dz$ そのもの」のストークス。Cauchy-Green 公式は「$f(a)$ を取り出す核 $1/(z-a)$」付きの表現——第13章の Cauchy 積分公式の非正則版である。

---

### §10.5 正則 vs 非正則 — 第II部の対照表

| | 正則 $f_{\bar z}=0$ | 非正則 $f_{\bar z}\neq 0$ |
|---|---|---|
| $d(f\,dz)$ | $0$ | $\bar\partial f\wedge dz\neq 0$（一般） |
| $\int_{\partial D}f\,dz$ | $0$（単連結＋正則） | 一般に $\neq 0$ |
| 内部項 | なし | $2i\iint f_{\bar z}\,dx\,dy$ |
| 境界だけで内部決定？ | はい（のちに Cauchy 核で点値も） | いいえ——$\bar\partial f$ が要る |

---

### §10.6 第II部のまとめ

　第II部「正則性とは何を捨てることか」で固定したこと：

| 章 | 主役 |
|---|---|
| 6 | 正則 $=\bar\partial f=0$ — $d\bar z$ 成分の沈黙 |
| 7 | 非正則 — $\bar\partial f$ が戻る |
| 8 | $f\,dz$, $d(f\,dz)=\bar\partial f\wedge dz$ |
| 9 | コーシー定理 $=\int_{\partial D}f\,dz=0$ |
| 10 | 内部項 $2i\iint f_{\bar z}$ — Cauchy-Green |

> <strong>次の問い</strong>（第III部・第11章への橋）  
> 正則でも $d(1/z)=0$ ではない領域がある。穴を一周すると $\oint dz/z=2\pi i$。  
> 外微分では見えないが積分では見えるもの——$dz/z$ へ。

---

<!-- examples-index Chapter 10, cauchy-green-check と同期 -->
