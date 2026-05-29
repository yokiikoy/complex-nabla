---
title: 第12章：留数とは何か —— $dz/(z-a)$ 成分を読む
series: complex-nabla
chapter: 12
order: 120
assumes:
  - dz_over_z
  - holomorphicity
introduces:
  laurent_expansion:
    from: definition
    to: computation
  residue:
    from: definition
    to: computation
  residue_theorem:
    from: definition
    to: computation
previews:
  cauchy_kernel:
    max_level: question
---

# 第12章：留数とは何か —— $dz/(z-a)$ 成分を読む

### §12.0 展開の中で積分が選ぶ係数

　第11章：$\oint dz/(z-a)=2\pi i$。一般の複素値1-form $\omega=f\,dz$ が $z=a$ 付近で特異なとき、小さな円 $|z-a|=\varepsilon$ への積分 $\oint \omega$ は、$f$ の<strong>局所展開</strong>の特定の係数だけに依存する。

　本章の結論：

> **留数とは、特異1-form に残る $dz/(z-a)$ 成分の係数である。**

---

### §12.1 Laurent 展開

　$f$ が $0<|z-a|<R$ で正則（$z=a$ は孤立特異点）なら、Laurent 級数

$$
f(z)=\sum_{n=-\infty}^{\infty} c_n (z-a)^n
$$

が成り立つ。1-form として

$$
f\,dz=\sum_{n=-\infty}^{\infty} c_n (z-a)^n\,dz.
$$

　$n\neq -1$ の項 $(z-a)^n\,dz$ は、小さな円 $|z-a|=\varepsilon$ 上で

$$
\oint (z-a)^n\,dz=0
\quad(n\neq -1)
$$

である（$n=-1$ 以外は原関数が円上で単値に取れる、または $z=e^{it}$ の計算で確認）。

　$n=-1$ だけが残る：

$$
\oint f\,dz=c_{-1}\oint \frac{dz}{z-a}=2\pi i\,c_{-1}.
$$

---

### §12.2 留数の定義

$$
\operatorname{Res}_{z=a}(f\,dz):=c_{-1}
$$

　すなわち $f(z)$ の Laurent 展開で $(z-a)^{-1}$ の係数。記号 $\operatorname{Res}_{z=a} f$ も許す（文脈で $f\,dz$ の係数と読む）。

　第11章の例：$f(z)=1/(z-a)$ なら $c_{-1}=1$、

$$
\operatorname{Res}_{z=a}\frac{dz}{z-a}=1,\qquad
\oint_{|z-a|=\varepsilon}\frac{dz}{z-a}=2\pi i.
$$

> <strong>注</strong>（表記）  
> $dz/(z-a)$ と $(z-a)^{-1}dz$ は同義（`project-notes/notation-policy.md`）。

---

### §12.3 単純極 — 計算公式

　$z=a$ が $f$ の<strong>単純極</strong>（simple pole）なら

$$
\operatorname{Res}_{z=a} f
=\lim_{z\to a}(z-a)\,f(z).
$$

#### 12.3.1 $f(z)=\dfrac{1}{z-a}$

　留数 $1$。第11章と一致。

#### 12.3.2 $f(z)=\dfrac{e^z}{z-a}$（$a\neq 0$）

　$\operatorname{Res}_{z=a}=\lim_{z\to a}e^z=e^a$。

#### 12.3.3 $f(z)=\dfrac{1}{z^2}$

　$z=0$ で $c_{-1}=0$（二重極、留数零）。$\oint_{|z|=\varepsilon} dz/z^2=0$。

---

### §12.4 留数定理

　$D$ 有界領域、$\partial D$ 反時計回り。$f$ は $D$ 内の有限個の点 $a_1,\ldots,a_k$ を除き正則。外側にも特異点がなければ、

$$
\oint_{\partial D} f\,dz
=2\pi i\sum_{j=1}^{k}\operatorname{Res}_{z=a_j} f.
$$

　証明の骨格：各 $a_j$ の周りに小さな円 $\gamma_j$ を取り、$D$ から円盤を除いた領域で $f$ は正則——第9章のコーシー定理で $\oint_{\partial D}f\,dz=\sum_j \oint_{\gamma_j} f\,dz$（向きに注意）——各小円で §12.1。

> **閉曲線積分は、内部の特異点の $dz/(z-a)$ 係数だけを読む。**

---

### §12.5 代表例 — 部分分数

#### 12.5.1 $f(z)=\dfrac{1}{z(z-1)}$

　部分分数：$f=\dfrac{1}{z-1}-\dfrac{1}{z}$。

* $z=0$：$\operatorname{Res}=-1$
* $z=1$：$\operatorname{Res}=+1$

　単位円 $|z|=1/2$（両特異点外）なら $\oint f\,dz=0$。円 $|z|=2$（両方内側）なら $\sum \operatorname{Res}=0$ だが、$|z|=1/2$ は $0$ のみ内側：$\oint=2\pi i(-1)=-2\pi i$。

#### 12.5.2 $f(z)=\dfrac{z^2+1}{z(z-1)}$

　$f=z+1+\dfrac{1}{z}+\dfrac{1}{z-1}$（除算）より

$$
\operatorname{Res}_{z=0}=1,\qquad
\operatorname{Res}_{z=1}=1.
$$

　$|z|=2$ の円で $\oint f\,dz=2\pi i(1+1)=4\pi i$（`examples-index` の ch12 代表例）。

---

### §12.6 正則関数との関係

　$f$ が $D$ 上<strong>正則</strong>なら Laurent 展開は Taylor 級数（$c_n=0$ for $n<0$）。すべての点で留数 $0$——第9章の $\oint_{\partial D}f\,dz=0$ と一致。

　複素解析が「正則性で捨てた」内部自由度（$\bar\partial f$）とは別に、<strong>特異点の $dz/(z-a)$ 成分</strong>が閉曲線積分の「離散データ」として残る——第III部の第二の柱である。

---

### §12.7 本章のまとめ

* Laurent 展開：$f\,dz=\sum c_n(z-a)^n dz$
* 積分に残るのは $c_{-1}\,dz/(z-a)$ のみ
* $\operatorname{Res}_{z=a} f=c_{-1}$、$\oint=2\pi i\sum \operatorname{Res}$
* 単純極：$\operatorname{Res}=\lim_{z\to a}(z-a)f(z)$

> <strong>次の問い</strong>（第13章への橋）  
> $dz/(z-a)$ は特異だが、正則 $f$ と組み合わせると<strong>内部の値</strong>を境界から取り出す核になる。  
> Cauchy核 $K_a(z)=\dfrac{1}{2\pi i}\dfrac{dz}{z-a}$ へ。

---

<!-- examples-index ch12_residue_* と同期 -->
