---
title: 第1章：$\mathbb R^2$ の微分形式とは何か —— まず何も捨てない二次元の測定器
series: complex-nabla
chapter: 1
order: 10
assumes:
  - basic_calculus
  - basic_linear_algebra
introduces:
  dx_dy_2d:
    from: definition
    to: computation
  one_form_2d:
    from: definition
    to: computation
  wedge_2d:
    from: intuition
    to: formula
  exterior_derivative_2d:
    from: intuition
    to: formula
  stokes_2d:
    from: intuition
    to: formula
previews:
  dz_dbarz:
    max_level: question
parent_book:
  ref: nabla-kaitai/ch01-ch05
  note: 三次元版の要約を \mathbb R^2 に落とす。詳細は親書参照。
---

# 第1章：$\mathbb R^2$ の微分形式とは何か —— まず何も捨てない二次元の測定器

### §1.0 なぜ平面で、なぜもう一度 $dx$ からか

　複素解析は、本質的に<strong>2次元</strong>の話である。複素数 $z=x+iy$ は平面 $\mathbb R^2$ 上の点 $(x,y)$ に別名を付けたものだ（第2章）。だから複素解析編では、舞台を $\mathbb R^2$ に固定する。

　読者のなかには、『ナブラ解体新書』（以下、<strong>親書</strong>）を通読した人もいるだろう。親書では $\mathbb R^3$ 上で $dx,dy,dz$ を横ベクトルとして定義し、楔積、積分、外微分 $d$、ストークスの定理まで進んだ。複素解析編はその<strong>平面版のおさらい</strong>から始める。

> <strong>注</strong>（親書を読んでいない読者へ）  
> 親書を読んでいなくても本章だけで足りるよう、$\mathbb R^2$ 版の最小限をここに置く。三次元や Maxwell 方程式まで追う必要はない。ただし「$dx$ は測定器である」という比喩は、親書と同じ用法で使う。

> <strong>注</strong>（本章の位置づけ）  
> 構想レポート（`project-notes/design-report.md`）のとおり、<strong>複素解析に入る前に、まだ何も捨てない一般の二次元場</strong>を確認する章である。第4章以降で $dz,d\bar z$ を置き、第6章以降で「$d\bar z$ 成分を捨てる」正則性に入る。本章では捨てるものはない。

　さて、平面 $\mathbb R^2$ 上の変位を、親書と同様に<strong>縦ベクトル</strong>で書く：

$$
\mathbf{v}:=
\begin{pmatrix}
\Delta x\\
\Delta y
\end{pmatrix}.
$$

　これは「東に $\Delta x$、北に $\Delta y$ 動いた」という情報を並べたものである。実行ベクトル（変位そのもの）が縦、測定器が横——この構図は親書 §1.1.3 から変わらない。

---

### §1.1 $dx,dy$ — 成分を抜き出す横ベクトル

#### 1.1.1 断言

　本書（複素解析編）では、$\mathbb R^2$ 上の標準座標 $(x,y)$ に対し、次を<strong>定義</strong>する：

$$
dx:=\begin{pmatrix}1&0\end{pmatrix},\qquad
dy:=\begin{pmatrix}0&1\end{pmatrix}.
$$

　これらは $1\times 2$ の<strong>横ベクトル</strong>（行ベクトル）である。変位 $\mathbf{v}$ に左から掛けると

$$
dx(\mathbf{v})=\Delta x,\qquad dy(\mathbf{v})=\Delta y
$$

となる。親書の $dx=(1\ 0\ 0)$ から、$z$ 成分を落とした形だと思えばよい。

> <strong>注</strong>（演算子と結果）  
> $dx$ 単体は<strong>演算子</strong>、$dx(\mathbf{v})$ は<strong>スカラー</strong>（実数）である。$\Delta x$ と混同しない。親書 §1.1.6 の記号契約を平面版でそのまま使う。

> <strong>注</strong>（コンマなしの略記）  
> 横ベクトルの略記 $(1\ 0)$ ではコンマを打たない。親書と同じ。

#### 1.1.2 リーマン和の一行

　関数 $f(x,y)$ を $x$ 方向だけ動いて積分するとき、小区間の変位 $\mathbf{v}_i=\begin{pmatrix}\Delta x_i\\ 0\end{pmatrix}$ に対し $\Delta x_i=dx(\mathbf{v}_i)$ である。リーマン和は

$$
\sum_i f(\xi_i)\,dx(\mathbf{v}_i)
$$

と書ける。積分記号 $\int f\,dx$ の末尾の $dx$ は、この測定器の慣用記法である（第8章で複素版を読み直す）。

---

### §1.2 一次形式 — $P\,dx+Q\,dy$

　係数 $P(x,y)$, $Q(x,y)$ を付けて、

$$
\omega:=P\,dx+Q\,dy
$$

と書く。これは<strong>一次形式</strong>（1-form）である。記号的には横ベクトル

$$
\omega=\begin{pmatrix}P&Q\end{pmatrix}
$$

と同一視できる：$\omega(\mathbf{v})=P\,\Delta x+Q\,\Delta y$。

　物理でいえば、平面内の仕事 $P\,dx+Q\,dy$ は「$x$ 方向の力 $P$ と $y$ 方向の力 $Q$」が変位に対して仕事をした量である。複素解析編では、のちに<strong>複素値</strong>の係数を付けた $f\,dz$ が主役になるが、<strong>本章では係数は実数のまま</strong>にしておく。一般性を失わない。

> <strong>注</strong>（$df$ との関係）  
> スカラー関数 $f(x,y)$ の全微分 $df=f_x\,dx+f_y\,dy$ は、1-form の典型例である。親書 §1.2 で三次元版を扱った。平面版は $dz$ 成分を除いた $df=f_x\,dx+f_y\,dy$ だけである。

---

### §1.3 楔積 — 向き付き面積 $dx\wedge dy$

　2つの変位 $\mathbf{v}_1,\mathbf{v}_2$ が張る平行四辺形の<strong>向き付き面積</strong>を測る装置が、2-form $dx\wedge dy$ である。親書第2章で三次元版を詳しく導入した。平面では結論だけ固定する：

$$
dx\wedge dy(\mathbf{v}_1,\mathbf{v}_2)
=
\Delta x_1\,\Delta y_2-\Delta x_2\,\Delta y_1
$$

（$\mathbf{v}_k=(\Delta x_k,\Delta y_k)^T$）。これは高校数学の行列式 $\begin{vmatrix}\Delta x_1&\Delta x_2\\ \Delta y_1&\Delta y_2\end{vmatrix}$ と同じ符号付き面積である。

　重要な性質：

* 順序を入れ替えると符号が反転：$dx\wedge dy=-dy\wedge dx$
* $\mathbf{v}_1=\mathbf{v}_2$ ならゼロ（潰れた平行四辺形）

> <strong>注</strong>（親書との対応）  
> 親書では $dx\wedge dy$ を $3\times 3$ 反対称行列で表した。平面では $2\times 2$ の世界に落ち、上の式だけ覚えれば十分である。

---

### §1.4 外微分 — 局所のズレ $d\omega$

　1-form $\omega=P\,dx+Q\,dy$ の<strong>外微分</strong>を

$$
d\omega:=\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dx\wedge dy
$$

と<strong>定義</strong>する。右辺は 2-form である。係数

$$
(\nabla\times \mathbf{F})_z=\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}
\qquad\text{（}\mathbf{F}=(P,Q)\text{）}
$$

とベクトル解析の「$z$ 成分の回転」と一致する——ただし本章では<strong>回転ベクトルという名前は使わず</strong>、$d\omega$ として読む。

　例：$\omega=-y\,dx+x\,dy$（平面内の回転流に似た1-form）では $P=-y$, $Q=x$ なので

$$
d\omega=(1-(-1))\,dx\wedge dy=2\,dx\wedge dy\neq 0.
$$

　例：$\omega=df=f_x\,dx+f_y\,dy$ では $P=f_x$, $Q=f_y$ なので

$$
d(df)=\left(f_{yx}-f_{xy}\right)dx\wedge dy=0
$$

（$f$ が十分滑らかなら）。完全形式の外微分はゼロ——親書 §5.1 の平面版である。

> <strong>注</strong>（$d$ の完全な導入）  
> 「なぜこの式か」の発見的導入は親書第5章の仕事である。複素解析編では<strong>結果としての式</strong>を先に固定し、第5章以降の計算に使う。

---

### §1.5 ストークスの定理 — 平面版（Green の公式）

　有界領域 $D\subset\mathbb R^2$ と、その境界 $\partial D$（反時計回りとする）に対し、

$$
\int_{\partial D}\omega
=
\iint_D d\omega
$$

が成り立つ。$\omega=P\,dx+Q\,dy$ の成分表示では、

$$
\oint_{\partial D} P\,dx+Q\,dy
=
\iint_D \left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dx\,dy
$$

これは<strong>Green の公式</strong>として知られる。親書 §5.6 ストークスの定理の $k=1$, $n=2$ の場合である。

　解釈：境界 $\partial D$ 上の1-form の積分（大域）は、内部 $D$ 上の $d\omega$ の積分（局所ズレの集積）に等しい。$d\omega=0$ なら境界積分はゼロ——閉形式は境界だけで測っても「ズレがない」。

> <strong>注</strong>（向き）  
> $\partial D$ の向きと $dx\wedge dy$ の向きを合わせる。符号規約は `project-notes/sign-conventions.md` で第4章以降と整合させる。本章の Green 公式は実1-form 版としてここで固定する。

---

### §1.6 具体例 — 単位円盤

　$D=\{x^2+y^2\le 1\}$、$\omega=-y\,dx+x\,dy$ とする。§1.4 より $d\omega=2\,dx\wedge dy$ である。面積要素 $dx\wedge dy$ の積分は $\iint_D dx\,dy=\pi$（単位円の面積）なので、

$$
\iint_D d\omega=2\pi.
$$

　境界 $\partial D$（単位円、反時計回り）では、パラメータ $x=\cos t$, $y=\sin t$ で

$$
\oint_{\partial D}(-y\,dx+x\,dy)
=
\int_0^{2\pi}\bigl(-\sin t\cdot(-\sin t)+\cos t\cdot\cos t\bigr)\,dt
=
\int_0^{2\pi}1\,dt=2\pi.
$$

　ストークスが数値的に一致する。$d\omega\neq 0$ なので、1-form は「閉じていない」——境界積分だけでは内部の情報を失う。

---

### §1.7 親書との対応表

| 親書（$\mathbb R^3$） | 本章（$\mathbb R^2$） |
|---|---|
| $dx=(1\ 0\ 0)$ など | $dx=(1\ 0)$, $dy=(0\ 1)$ |
| 1-form $\omega=P\,dx+\cdots$ | $\omega=P\,dx+Q\,dy$ |
| $dx\wedge dy$（2-form） | 同上（平面に限定） |
| $d\omega$（第5章） | $(Q_x-P_y)\,dx\wedge dy$ |
| ストークス $\int_{\partial S}\omega=\iint_S d\omega$ | Green 公式 |
| 第6章以降 ホッジ・ナブラ | 複素解析編では別ルート（第4章〜） |

---

### §1.8 本章のまとめ — まだ何も捨てていない

　本章で固定したもの：

* $dx,dy$ は変位から成分を抜く横ベクトル
* 任意の1-form $\omega=P\,dx+Q\,dy$ を扱える
* $d\omega=(Q_x-P_y)\,dx\wedge dy$ で局所のズレを測る
* ストークス（Green）で境界と内部を結ぶ

　ここまで、<strong>複素数も $dz$ も正則性も登場していない</strong>。係数 $P,Q$ は実数でもよいし、後から複素値に拡張してもよい。1-form の $d\bar z$ 側を<strong>特別扱いしていない</strong>——つまり、まだ何も捨てていない。

> <strong>次の問い</strong>（第2章・第4章への橋）  
> では、複素解析はこの一般性に<strong>何を足し、何を捨てる</strong>のか。  
> 複素数（第2章）、複素構造 $J$（第3章）、そして複素値測定器 $dz=(1\ i)$（第4章）へ進む。

---

<!-- 執筆メタ: examples-index Chapter 1, standard-topics r2_differential_forms -->
