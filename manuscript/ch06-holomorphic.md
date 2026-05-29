---
title: 第6章：正則とは何か —— $\bar\partial f=0$ という片側の沈黙
series: complex-nabla
chapter: 6
order: 60
assumes:
  - partial_barpartial
  - complex_structure_J
introduces:
  holomorphicity:
    from: definition
    to: computation
  cauchy_riemann:
    from: definition
    to: computation
previews:
  fdz_closed:
    max_level: question
---

# 第6章：正則とは何か —— $\bar\partial f=0$ という片側の沈黙

### §6.0 第II部の問い

　第I部で、滑らかな $f(x,y)$ に対し

$$
df=f_z\,dz+f_{\bar z}\,d\bar z,\qquad
\partial f=f_z\,dz,\qquad
\bar\partial f=f_{\bar z}\,d\bar z
$$

と分解した。第II部「正則性とは何を捨てることか」の第一歩は、複素解析が<strong>特別視する関数</strong>を、この分解の言葉で言い直すことである。

　本章の結論を先に述べる。開領域 $U\subset\mathbb C$ 上の複素値関数 $f$ が<strong>正則</strong>（holomorphic）であるとは、

$$
f_{\bar z}=0
\quad\text{（$U$ 上のすべての点で）}
$$

すなわち

$$
\bar\partial f=0
$$

である。言い換えれば、<strong>$df$ の $d\bar z$ 成分を持たない</strong>関数である。

> <strong>注</strong>（用語）  
> 本書は日本語で「正則／非正則」を使う（`project-notes/notation-policy.md`）。初出のみ holomorphic / non-holomorphic を併記する。

---

### §6.1 実部と虚部 — $f=u+iv$

　$f(x,y)=u(x,y)+iv(x,y)$ と書く。$u,v$ は実関数、$F=(u,v)^\top:\mathbb R^2\to\mathbb R^2$ は実写像である。第1章の $df=f_x\,dx+f_y\,dy$ から、

$$
f_x=u_x+iv_x,\qquad f_y=u_y+iv_y.
$$

　Wirtinger 微分（第5章）：

$$
f_z=\frac12(f_x-i f_y),\qquad
f_{\bar z}=\frac12(f_x+i f_y).
$$

　したがって $f_{\bar z}=0$ は、実部・虚部について

$$
u_x=v_y,\qquad u_y=-v_x
$$

と同値である。これが<strong>Cauchy-Riemann 方程式</strong>（以下 CR 方程式）である。

> <strong>注</strong>（教科書との対応）  
> 多くの入門書は「$f$ が $z$ だけの関数として微分可能」と定義する。本書では第5章の $f_{\bar z}$ から出発し、CR 方程式は<strong>同値な言い換え</strong>として後から回収する。

---

### §6.2 複素構造 $J$ — 写像の「複素線形さ」

　第3章の $J=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}$ を用いる。$F$ のヤコビ行列 $DF$ が、各点で

$$
DF\,J=J\,DF
$$

を満たすとき、$F$ は<strong>複素線形</strong>な写像（実表示）と言える。成分で書けば CR 方程式そのものである。

　直観：微小変位 $\mathbf{v}$ に対し、先に $J$ で回してから $F$ で写すのと、$F$ で写してから $J$ で回すのとが同じ——回転（$i$ を掛ける）と整合した写像だけが正則関数の実写像になる。

---

### §6.3 正則性の同値条件（まとめ）

　開領域 $U$ 上で滑らかな $f=u+iv$ について、次は同値である。

1. $f_{\bar z}=0$（すなわち $\bar\partial f=0$）
2. $df=f_z\,dz$ だけで書ける（$d\bar z$ 成分がない）
3. CR 方程式 $u_x=v_y$, $u_y=-v_x$
4. $DF\,J=J\,DF$
5. （十分領域で）$f$ が $z$ のみの関数として複素微分可能で、$f'(z)=f_z$

　本書の<strong>中心の読み方</strong>は 1 と 2 である。

> **正則とは、$df$ の $d\bar z$ 成分を消すことである。**

---

### §6.4 正則な例

#### 6.4.1 $f(z)=z=x+iy$

　第5章より $f_z=1$, $f_{\bar z}=0$。$\partial f=dz$, $\bar\partial f=0$。

#### 6.4.2 多項式 $f(z)=z^2+3z+1$

　$z$ の多項式は $z$ だけで微分可能なので正則。$f_z=2z+3$, $f_{\bar z}=0$。

#### 6.4.3 $f(z)=e^z=e^x(\cos y+i\sin y)$

　$u=e^x\cos y$, $v=e^x\sin y$。$u_x=e^x\cos y=v_y$, $u_y=-e^x\sin y=-v_x$。正則。

#### 6.4.4 $f(z)=1/z$（$z\neq 0$）

　$z\neq 0$ では $f_z=-1/z^2$, $f_{\bar z}=0$。原点を除けば正則。

---

### §6.5 非正則な例 — 何が「残る」か

#### 6.5.1 $f(z)=\bar z$

　$f_{\bar z}=1$, $\bar\partial f=d\bar z$。<strong>片側だけ</strong>——$d\bar z$ 側だけが非零。

#### 6.5.2 $f(z)=|z|^2=x^2+y^2$

　$f_z=\bar z$, $f_{\bar z}=z$。<strong>両方</strong>の成分を持つ。正則でも純粋な「$\bar z$ 関数」でもない。

> <strong>注</strong>（第7章への伏線）  
> $|z|^2$ は物理・Cauchy-Green の検算で重要になる（`project-notes/cauchy-green-check.md`）。正則性を仮定すると消える内部項 $f_{\bar z}=z$ が、非正則な場では残る。

---

### §6.6 なぜ $d\bar z$ 側を消すのか — 複素解析の理想化

　一般の $C^\infty$ 関数 $f(x,y)$ は、$df$ の $dz$ 側・$d\bar z$ 側の<strong>両方</strong>を自由に持てる。複素解析は、そのうち

$$
f_{\bar z}=0
$$

を満たす関数だけを「良い関数」として選び、定理の主役にする。

　これは「現実の二変数場はすべてこの形」という主張ではない。<strong>理想化</strong>である。内部の $d\bar z$ 方向の変化（$\bar\partial f$）を見ないことで、境界積分だけで内部が決まるような強い定理群（第9–13章）が可能になる——その代償として、一般の場は第7章・第10章で扱う。

> <strong>注</strong>（物理）  
> 典型的な2次元ポテンシャル流や静電場では、正則な複素ポテンシャル $f$ として源のない理想場を表せることがある。ただし $\bar\partial f$ が常に「渦度」や「源」を意味するわけではない（`project-notes/physical-interpretation-guardrails.md`）。

---

### §6.7 本章のまとめ

* 正則 $\Leftrightarrow$ $f_{\bar z}=0$ $\Leftrightarrow$ $\bar\partial f=0$
* 同値に CR 方程式、$DFJ=JDF$
* 正則 $\Leftrightarrow$ $df$ に $d\bar z$ 成分がない
* $z$, 多項式, $e^z$, $1/z$（$z\neq 0$）は正則；$\bar z$, $|z|^2$ は非正則

> <strong>次の問い</strong>（第7章への橋）  
> 消された $d\bar z$ 成分 $\bar\partial f$ は、何を意味していたのか。  
> 一般の複素値1-form は $A\,dz+B\,d\bar z$ まで戻る——第7章へ。

---

<!-- 第II部 第6章。examples-index Chapter 6 と同期 -->
