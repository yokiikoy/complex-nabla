---
title: 第3章：複素ベクトル空間とは何か —— 行列の中に $i$ を入れるということ
series: complex-nabla
chapter: 3
order: 30
assumes:
  - complex_as_matrix
introduces:
  complex_structure_J:
    from: definition
    to: computation
  complex_linear_map:
    from: definition
    to: formula
previews:
  dz_dbarz:
    max_level: question
  hermitian_inner_product:
    max_level: intuition
---

# 第3章：複素ベクトル空間とは何か —— 行列の中に $i$ を入れるということ

### §3.0 第2章の先へ — 「成分に $i$」

　第2章では、複素数 $a+bi$ 自体を $2\times 2$ 実行列 $M(a+bi)$ として読んだ。しかし第4章で

$$
dz=(1\ i)
$$

と書きたい。右辺は<strong>行ベクトルの第2成分に記号 $i$ が入っている</strong>。これは「複素数 $a+bi$ というスカラー」とは別の話だ。

　本章の主題は、<strong>複素ベクトル空間</strong>——成分に $i$ が入るベクトルと、それに整合する線形写像——を、実ベクトル空間と複素構造 $J$ の言葉で説明することである。

> <strong>注</strong>（複素解析での位置づけ）  
> 複素解析の主役は、のちの $f\,dz$ や $\bar\partial f$ である。複素内積 $\langle f,g\rangle=\int\bar f g$ は本章では<strong>伏線</strong>にとどめる。Fourier 解析・量子力学編で主役になる（構想レポート §7）。

---

### §3.1 $\mathbb C^n$ と $\mathbb R^{2n}$

　$n$ 個の複素数

$$
\mathbf{z}=
\begin{pmatrix}
z_1\\ \vdots\\ z_n
\end{pmatrix},
\qquad z_k=x_k+i y_k
$$

を、$2n$ 個の実数

$$
\begin{pmatrix}
x_1\\ y_1\\ \vdots\\ x_n\\ y_n
\end{pmatrix}
\in\mathbb R^{2n}
$$

と同一視する。これは<strong>忘れる写像ではない</strong>——情報は失われない。複素ベクトル空間 $\mathbb C^n$ は、実ベクトル空間 $\mathbb R^{2n}$ に「複素数の掛け算が作用する」追加構造を載せたものだ。

　平面（$n=1$）では、$\mathbb C\cong\mathbb R^2$ であり、第2章の $z=x+iy$ と同じ。

---

### §3.2 複素構造 $J$ — 「$i$ を掛ける」

#### 3.2.1 平面での $J$

　$\mathbb R^2$ 上で、複素数 $i$ を掛ける操作は、実ベクトル $\begin{pmatrix}x\\ y\end{pmatrix}$ を

$$
J\begin{pmatrix}x\\ y\end{pmatrix}
=
\begin{pmatrix}-y\\ x\end{pmatrix}
$$

とする線形変換である。行列表示は

$$
J=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}.
$$

　第2章の $M(i)$ と同じ。性質：

$$
J^2=-I,\qquad J\neq\pm I.
$$

　$J$ は「反時計回りに $90^\circ$ 回転」——すなわち「$i$ を掛ける」——を実ベクトル空間上で実現する<strong>複素構造</strong>である。

> <strong>注</strong>（複素構造の定義）  
> 一般に、有限次元実ベクトル空間 $V$ 上の線形変像 $J$ が $J^2=-I$ を満たすとき、$V$ は複素ベクトル空間の実表示を持つ。本書では $V=\mathbb R^2$（および $\mathbb R^{2n}$）に固定する。

#### 3.2.2 $n$ 次元への拡張

　$\mathbb R^{2n}$ では、各複素成分ごとに $J$ を作用させる：

$$
J=
\begin{pmatrix}
0&-1\\
1&0
\end{pmatrix}
\oplus\cdots\oplus
\begin{pmatrix}
0&-1\\
1&0
\end{pmatrix}
\quad\text{（$n$ 個の直和）}.
$$

---

### §3.3 複素線形写像 — $A_{\mathbb R}J=JA_{\mathbb R}$

　複素ベクトル空間間の線形写像 $A:\mathbb C^n\to\mathbb C^m$ は、実表示 $A_{\mathbb R}:\mathbb R^{2n}\to\mathbb R^{2m}$ として書ける。複素線形であることは、$i$ を掛ける操作と可換であること：

$$
A_{\mathbb R}\,J=J\,A_{\mathbb R}.
$$

　直観：複素写像は「回転 $J$ と整合した」実線形写像に限られる。

---

### §3.4 複素行列 $A=B+iC$ の実ブロック表示

　複素 $n\times n$ 行列 $A=B+iC$（$B,C$ は実行列）の実表示は、$2n\times 2n$ ブロック行列

$$
A_{\mathbb R}=
\begin{pmatrix}
B&-C\\
C&B
\end{pmatrix}
$$

である。第2章の $M(a+bi)$ が $n=1$ の場合。

　例：$A=i$（$1\times 1$）なら $A_{\mathbb R}=J$。例：複素数 $z=a+bi$ によるスカラー倍 $w\mapsto z w$ は、実表示で $M(z)$（第2章）そのものである。

---

### §3.5 複素内積 — 伏線

　関数空間では、後に

$$
\langle f,g\rangle=\int \bar f\,g
$$

のような<strong>複素内積</strong>（Hermitian 内積）が登場する。共役 $\bar f$ が左側に来るのは、物理・解析の標準規約である。

　複素解析編の第I部では、内積は主役にしない。<strong>複素構造 $J$ と測定器 $dz,d\bar z$</strong>が主役である。内積は「第2章の共役 $\bar z$ が、のちに解析の別の入口になる」程度に覚えておけばよい。

---

### §3.6 $J$ から $dz=(1\ i)$ へ

　第1章の実測定器 $dx=(1\ 0)$, $dy=(0\ 1)$ は、変位 $\begin{pmatrix}\Delta x\\ \Delta y\end{pmatrix}$ から成分を抜く。複素構造 $J$ は、同じ変位を「$i$ を掛けた向き」へ回す。

　第4章では、<strong>測定器の行ベクトル自体</strong>に $i$ を載せて

$$
dz=dx+i\,dy=(1\ i)
$$

と断言する。これは「$dx$ の結果に $i$ 倍した $dy$ の結果を足す」という<strong>複素値1-form</strong>の定義であり、$J$ を変位に作用させるのとは別の（だが整合する）操作である。

　関係を一言で言えば：$J$ は<strong>変位側</strong>の複素構造、$dz$ は<strong>測定器側</strong>の複素束ねである。

---

### §3.7 本章のまとめ

* $\mathbb C^n\cong\mathbb R^{2n}$ — 同一視
* $J^2=-I$ — 「$i$ を掛ける」の実表示
* 複素線形 $A_{\mathbb R}J=JA_{\mathbb R}$
* $A=B+iC$ のブロック $\begin{pmatrix}B&-C\\ C&B\end{pmatrix}$
* 複素内積は伏線

> <strong>次の問い</strong>（第4章への橋）  
> では、$dx,dy$ という実の測定器は、<strong>複素値測定器</strong>としてどう束ねられるのか。  
> $dz=(1\ i)$, $d\bar z=(1\ -i)$ へ進む。

---
