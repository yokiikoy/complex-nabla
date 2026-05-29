---
title: 第13章：Cauchy核とは何か —— 点の値を取り出す特異測定器
series: complex-nabla
chapter: 13
order: 130
assumes:
  - residue
  - cauchy_integral_theorem
introduces:
  cauchy_kernel:
    from: definition
    to: computation
  cauchy_integral_formula:
    from: definition
    to: computation
previews:
  holomorphic_physics:
    max_level: question
---

# 第13章：Cauchy核とは何か —— 点の値を取り出す特異測定器

### §13.0 境界が内部を決める — 正則の場合

　第10章：非正則なら $\bar\partial f$ が内部項として必要。第12章：特異点の留数が閉曲線積分に残る。

　正則関数に対しては、より強いことが言える。<strong>境界上の値だけ</strong>から、内部の任意の点 $a$ での $f(a)$ を復元できる——それが<strong>Cauchy積分公式</strong>である。本書ではその核を

$$
K_a(z):=\frac{1}{2\pi i}\,\frac{dz}{z-a}
$$

と呼ぶ（<strong>Cauchy核</strong>、Cauchy kernel）。

> **Cauchy核とは、点の値を取り出す特異な測定器である。**

---

### §13.1 Cauchy核と留数

　$|z-a|=\varepsilon$ の小円 $\gamma$ 上で、$f$ が $\gamma$ とその内部で正則なら、

$$
\frac{1}{2\pi i}\oint_\gamma\frac{dz}{z-a}=1
$$

（第11–12章：$f\equiv 1$ の留数 $1$）。

　$K_a(z)\,f(z)$ の形の積分は、「$f$ を Cauchy核で重み付けした境界積分」——核が $z=a$ で特異だが、正則 $f$ との組み合わせで有限値になる。

---

### §13.2 Cauchy積分公式

　有界領域 $D$、$\partial D$ 反時計回り、$f$ は $D$ の<strong>閉包</strong>の近傍で正則、$a\in D$ 内部点。なら

$$
\boxed{
f(a)=\frac{1}{2\pi i}\oint_{\partial D}\frac{f(z)}{z-a}\,dz
}
$$

<strong>証明の骨格.</strong> $g(z):=(f(z)-f(a))/(z-a)$ は $z=a$ で除去可能特異（極限 $f'(a)$）。$D\setminus\{a\}$ 上で正則なので、$a$ の周りに小円 $\gamma$ を取り、第9章より

$$
\oint_{\partial D}\frac{f(z)}{z-a}\,dz
=\oint_\gamma\frac{f(z)}{z-a}\,dz.
$$

　$\gamma$ 上 $f(z)=f(a)+O(z-a)$ なので

$$
\frac{f(z)}{z-a}=\frac{f(a)}{z-a}+\text{（正則項）},
$$

留数は $f(a)$ のみ。よって $\oint f/(z-a)=2\pi i\,f(a)$。

---

### §13.3 代表例 — $f(z)=z^2$

#### 13.3.1 $a=\dfrac12$、$\partial D$ は $|z|=1$

　$|1/2|<1$ なので $a$ は内部。$\operatorname{Res}_{z=1/2}$ 的に：

$$
\frac{z^2}{z-1/2}\Big|_{\text{留数}}=\lim_{z\to 1/2}z^2=\frac14.
$$

$$
\frac{1}{2\pi i}\oint_{|z|=1}\frac{z^2}{z-1/2}\,dz
=f\!\left(\tfrac12\right)=\frac14.
$$

（`examples-index` ch13 代表例。）

#### 13.3.2 定数 $f\equiv c$

$$
\frac{1}{2\pi i}\oint\frac{c\,dz}{z-a}=c\cdot 1=c=f(a).
$$

---

### §13.4 微分公式 — Taylor 展開の種

　Cauchy公式を $a$ について微分（形式微分＋収束の見込み）：

$$
f^{(n)}(a)=\frac{n!}{2\pi i}\oint_{\partial D}\frac{f(z)}{(z-a)^{n+1}}\,dz
\quad(n=0,1,2,\ldots).
$$

　$n=0$ が $f(a)$。正則関数は内部で Taylor 級数

$$
f(z)=\sum_{n=0}^\infty\frac{f^{(n)}(a)}{n!}(z-a)^n
$$

を持つ——負のべきの係数（Laurent の $c_{-1},c_{-2},\ldots$）はすべて零。第12章：正則 $\Leftrightarrow$ すべての留数 $0$。

---

### §13.5 Cauchy-Green 表現 — 非正則版の回収

　第10章で予告した、正則性を外した公式：

$$
f(a)
=
\frac{1}{2\pi i}\oint_{\partial D}\frac{f(z)}{z-a}\,dz
-
\frac{1}{\pi}\iint_D\frac{f_{\bar z}(z)}{z-a}\,dx\,dy
$$

　第13.2 は $f_{\bar z}=0$ のとき第2項が消えて回収される。$|z|^2$ の検算は `project-notes/cauchy-green-check.md`。

> <strong>注</strong>（向き・係数）  
> $-1/\pi$ と反時計回りは検算済み。本文全体で `sign-conventions.md` と一致させる。

---

### §13.6 系 — 正則関数の剛性

　Cauchy公式から標準的な系を（証明は概略のみ）列挙する。

#### 13.6.1 一致定理

　領域 $U$ 上で正則な $f,g$ が、$U$ 内のある点列（極限点を持つ）で一致すれば $U$ 上で $f\equiv g$。正則関数は<strong>離散なデータから大域的に決まる</strong>。

#### 13.6.2 最大値原理

　$|f|$ は $D$ の内部で最大をとらない（$f$ 非定数）。境界データだけで内部の振幅も制御される——Cauchy核の「境界 $\to$ 内部」の強さの表れ。

#### 13.6.3 Liouville 定理

　全平面正則で有界なら $f$ は定数。

#### 13.6.4 代数学基本定理

　$P(z)$ 非定数多項式なら根を持つ（$1/P$ が全平面正則なら Liouville に矛盾）。

　本書の読み方：これらはすべて「$f_{\bar z}=0$ という理想化の上で、Cauchy核が境界と内部を結ぶ」帰結である。

---

### §13.7 第III部のまとめ

| 章 | 主役 |
|---|---|
| 11 | $dz/z$ — 閉じるが完全でない；穴 |
| 12 | 留数 $=dz/(z-a)$ の係数；留数定理 |
| 13 | Cauchy核；積分公式；Taylor・剛性 |

　第I部で $dz,d\bar z$ を置き、第II部で正則性＝$d\bar z$ 成分の沈黙、第III部で<strong>穴に残る $dz/(z-a)$</strong> を読んだ。複素解析の三層：

1. 捨てた $\bar\partial f$（非正則内部項）
2. 残した正則性（$f_{\bar z}=0$）
3. 特異点の離散データ（留数）

> <strong>次の問い</strong>（第IV部・第14章への橋）  
> 正則な複素ポテンシャル $f$ は、2次元の流れ・静電場としてどう読めるか。  
> $1/z$ と留数が、点源・点渦の強度になる——物理へ。

---

<!-- examples-index ch13_cauchy_z_squared, formula-index Cauchy kernel と同期 -->
