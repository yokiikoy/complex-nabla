---
title: 第18章：$i$ の正体 —— 幾何代数と全書の総括
series: complex-nabla
chapter: 18
order: 180
assumes:
  - complex_structure_J
  - dz_dbarz
  - holomorphicity
introduces:
  geometric_algebra:
    from: intuition
    to: computation
  book_synthesis:
    from: intuition
    to: computation
previews: {}
---

# 第18章：$i$ の正体 —— 幾何代数と全書の総括

### §18.0 副読本の終わりに

　『ナブラ解体新書 副読本 — 複素解析編』は、$dx=(1\ 0)$, $dy=(0\ 1)$ から始め、$dz=(1\ i)$, $d\bar z=(1\ -i)$、$\partial,\bar\partial$、正則性、$f\,dz$、Cauchy 理論、留数、物理と枝、無限遠まで来た。最章では、冒頭から使ってきた $i$ を<strong>幾何</strong>から回収し、全書を一文ずつ束ねる。

---

### §18.1 四元数 — なぜ平面だけか

　ハミルトンの四元数 $\mathbb H$ には $i,j,k$ があり、

$$
ij=k,\qquad ji=-k
$$

と<strong>非可換</strong>である。3次元空間の回転を「数の掛け算」だけで扱う一般化は、四元数でも完璧ではなく、さらに幾何代数（Clifford 代数）へ続く。

　本書が $\mathbb R^2$ に固定した理由の一つ：複素数 $\mathbb C$ は<strong>可換</strong>な2次元代数であり、$dz=dx+i\,dy$ という「測定器の束ね」が線形代数と整合する。平面複素解析は、この可換性の上に強い定理を築いている。

---

### §18.2 幾何代数 — 有向面積要素 $I$

　$\mathbb R^2$ の標準基底 $e_1,e_2$（$x,y$ 方向）に対し、幾何代数では<strong>楔積</strong>（外積）$e_1e_2$ を向き付き面積要素として導入する。第1章の $dx\wedge dy$ と同型の発想である。

　有向面積の単位

$$
I:=e_1e_2
$$

は、第3章の複素構造 $J$ と同じ役割を果たす：

$$
I^2=e_1e_2e_1e_2=-e_1e_1e_2e_2=-1.
$$

　すなわち $I$ は「$i$ と同型の平方根」——平面内の反時計回り向きを符号化する。

　複素数 $z=a+bi$ は、幾何代数では

$$
z=a+bI
$$

（スカラー $+$ 有向面積の倍数）として読める。第2章の $M(a+bi)=\begin{pmatrix}a&-b\\ b&a\end{pmatrix}$ は、この $I$ による回転・拡大の行列表示である。

> <strong>注</strong>（射程）  
> 3次元以上の幾何代数では $I=e_1e_2$ だけでなく高次のブレードが現れる。本書は $\mathbb R^2$ 固定のため $I^2=-1$ で足りる——親書『ナブラ解体新書』の高次元版への扉である。

---

### §18.3 $dz=dx+i\,dy$ の再読

　第4章の断言を総括する。

* $dx,dy$：実の横ベクトル測定器（親書から継承）
* $i$（または $I$）：有向面積の向き — 「$y$ 方向の読み取りに $x$ 方向を $90^\circ$ 回転して混ぜる」
* $dz=dx+i\,dy$：複素変位 $\Delta z=\Delta x+i\Delta y$ を1-form で測る<strong>複素値測定器</strong>

　これは記号の便宜ではなく、$\mathbb R^2$ 上の幾何と複素線形構造の<strong>同じデータ</strong>の二つの表現である。

---

### §18.4 正則性 — 何を捨て、何が戻るか

　全書の中心ペインを三行で：

1. **分解** $df=f_z\,dz+f_{\bar z}\,d\bar z$
2. **正則** $\bar\partial f=0$ — $d\bar z$ 成分を捨てる理想化
3. **戻り** 非正則なら $\bar\partial f$ が Cauchy-Green の内部項に；特異点なら $dz/(z-a)$ の留数に；$\log z$ の枝・$\infty$ のコンパクト化に

> **`dz` は、複素値の行ベクトルである。**  
> **正則とは、`df` の `d\bar z` 成分を消すことである。**  
> **複素解析は、$\bar\partial f$ を捨てたから強い。**  
> **捨てたものは、物理・非正則性・大域構造で戻る。**

（`project-notes/design-report.md` の中心フレーズ。）

---

### §18.5 親書・Co-Vector Space への位置づけ

　親書：$\mathbb R^3$ で $dx,dy,dz$、外微分、Hodge、ナブラ、Maxwell。本副読本：$\mathbb R^2$ で $dz,d\bar z$、正則性、Cauchy、留数、2次元物理。

　Project Co-Vector Space 上の枝：

* 本編 $\mathbb R^3$ $\to$ 平面 $\mathbb R^2$ への降下
* 正則性による内部項の理想化
* 非正則性 $\to$ Poisson・Fourier・複素 Hilbert 空間（第15章伏線）
* $i$ $\to$ 幾何代数 $I=e_1e_2$ への回収（本章）

---

### §18.6 読後に — 次の本へ

　複素解析編を終えた読者は、少なくとも次を持ち帰れるはずである。

* 複素線積分 $\int f\,dz$ は複素値1-form の積分
* コーシー定理は $d(f\,dz)=0$ のストークス
* 留数は $dz/(z-a)$ の係数
* Cauchy核は境界から内部を復元する特異測定器
* 正則性は $d\bar z$ 側を捨てる理想化；捨てたものは戻る

　序章（`manuscript/ch00-prologue.md`）が骨子のままなら、そこに「なぜ境界だけで内部が分かるのか」の動機を、本書の式で書き直すのが自然な次の作業である。

---

### §18.7 全書の章地図

| 部 | 章 | 一行 |
|---|---|---|
| I | 1–5 | $dx,dy\to dz,d\bar z$；$\partial,\bar\partial$ |
| II | 6–10 | 正則性；$f\,dz$；Cauchy；Cauchy-Green |
| III | 11–13 | $dz/z$；留数；Cauchy核 |
| IV | 14–18 | 物理；$\log z$；$\infty$；$i=I$ |

　——複素解析は、正則な場だけを見ることで何を捨て、何を可能にし、捨てたものがどこで戻るのかを追う本。ここまで来た。

---

<!-- examples-index ch18_clifford_i, design-report 総括と同期 -->
