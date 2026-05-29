---
title: 第2章：複素数とは何か —— $\mathbb R^2$ に入った回転・拡大・共役
series: complex-nabla
chapter: 2
order: 20
assumes:
  - dx_dy_2d
introduces:
  complex_as_matrix:
    from: definition
    to: computation
  complex_multiplication:
    from: intuition
    to: computation
previews:
  complex_vector_space:
    max_level: question
---

# 第2章：複素数とは何か —— $\mathbb R^2$ に入った回転・拡大・共役

### §2.0 平面の点に、別名を付ける

　第1章では、平面 $\mathbb R^2$ 上の点 $(x,y)$ と変位 $\mathbf{v}=\begin{pmatrix}\Delta x\\ \Delta y\end{pmatrix}$ を、$dx,dy$ という<strong>実</strong>の測定器で読んだ。本章では、同じ平面に<strong>複素数</strong>という別名を付ける。

　高校数学では

$$
z=x+iy
$$

と習う。$i$ は「$i^2=-1$ となる記号」として導入されることが多い。本書では、もう一歩だけ踏み込む。<strong>複素数の掛け算は、平面 $\mathbb R^2$ 上の線形変換（回転と拡大の合成）として読める</strong>——そのために $2\times 2$ 実行列を使う。

> <strong>注</strong>（本章の範囲）  
> 本章で扱うのは「複素数そのもの」である。ベクトルや行列の<strong>成分</strong>に $i$ が入る話——複素ベクトル空間——は第3章に回す。$dz=(1\ i)$ という測定器は第4章である。

---

### §2.1 複素平面と実平面

　点 $(x,y)\in\mathbb R^2$ に対し、

$$
z=x+iy,\qquad \bar z=x-iy
$$

と書く。$\bar z$ は<strong>共役</strong>と呼ぶ。幾何的には、$z$ は $x$ 軸方向 $x$、$y$ 軸方向 $y$ を複素数として束ねたものであり、$\bar z$ は $y$ 成分の符号を反転させた読み方である。

　変位 $\mathbf{v}=\begin{pmatrix}\Delta x\\ \Delta y\end{pmatrix}$ に対応する複素変位は

$$
\Delta z=\Delta x+i\Delta y
$$

である。第4章で $dz(\mathbf{v})=\Delta z$ となる——今は「点・変位の複素表示」だけを固定する。

---

### §2.2 複素数は $2\times 2$ 実行列

#### 2.2.1 断言

　複素数 $a+bi$ を、次の $2\times 2$ 実行列に対応させる：

$$
a+bi
\;\longleftrightarrow\;
\begin{pmatrix}
a&-b\\
b&a
\end{pmatrix}.
$$

　右辺を $M(a+bi)$ と書く。これは<strong>同型写像</strong>である：複素数の足し算・掛け算が、行列の足し算・掛け算に対応する。

> <strong>注</strong>（第1成分が $x$ 方向）  
> 第1章・親書と同様、第1成分が $x$（実部）、第2成分が $y$（虚部の係数）である。文献によっては虚部を第1成分に置く流儀もある。本書は $(x,y)$ 固定で統一する。

#### 2.2.2 掛け算＝行列積

　$(a+bi)(c+di)$ を計算すると $(ac-bd)+i(ad+bc)$ である。一方、行列積は

$$
\begin{pmatrix}a&-b\\ b&a\end{pmatrix}
\begin{pmatrix}c&-d\\ d&c\end{pmatrix}
=
\begin{pmatrix}
ac-bd&-(ad+bc)\\
ad+bc&\;\;ac-bd
\end{pmatrix},
$$

右辺は $M\bigl((ac-bd)+i(ad+bc)\bigr)$ である。つまり

$$
M\bigl((a+bi)(c+di)\bigr)=M(a+bi)\,M(c+di).
$$

　<strong>複素数の掛け算は、対応する実行列の積</strong>だ。

---

### §2.3 幾何学的意味 — 回転と拡大

　特に $z=r e^{i\theta}=r(\cos\theta+i\sin\theta)$（$r\ge 0$）のとき、行列 $M(z)$ は

$$
\begin{pmatrix}
r\cos\theta&-r\sin\theta\\
r\sin\theta&\;\;r\cos\theta
\end{pmatrix}
$$

である。これは平面ベクトル $\begin{pmatrix}x\\ y\end{pmatrix}$ に対し、<strong>原点まわりに角度 $\theta$ 回転し、長さを $r$ 倍する</strong>線形変換だ（反時計回りを正とする）。

　したがって、複素数を「数」とだけ見るのではなく、<strong>平面の変形の指令</strong>として読める。掛け算 $w z$ は、先に $z$ で変形し、次に $w$ で変形する合成である。

#### 2.3.1 例：$i$ は $90^\circ$ 回転

$$
M(i)=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}.
$$

　$\begin{pmatrix}1\\ 0\end{pmatrix}$（東向き）に作用させると $\begin{pmatrix}0\\ 1\end{pmatrix}$（北向き）になる。$i$ は「$90^\circ$ 回転」の指令である。これが $i^2=-1$（$180^\circ$ 回転）と整合する。

---

### §2.4 共役・絶対値・逆元

#### 2.4.1 共役

　共役 $\overline{a+bi}=a-bi$ は、行列表示では

$$
M(\bar z)=\begin{pmatrix}a&b\\ -b&a\end{pmatrix}
$$

——$y$ 方向の耦合符号が反転する。幾何的には、実軸に関する反射と向きの反転を含む操作である。

#### 2.4.2 絶対値

　$|z|=\sqrt{z\bar z}=\sqrt{a^2+b^2}$。行列では $\det M(z)=a^2+b^2=|z|^2$ である。

#### 2.4.3 割り算＝逆行列

　$z\neq 0$ のとき、複素数 $1/z$ は行列 $M(z)^{-1}$ に対応する。具体式：

$$
\frac{1}{a+bi}=\frac{a-bi}{a^2+b^2}.
$$

　<strong>複素数の割り算は、対応する $2\times 2$ 行列の逆行列</strong>だと言える。

---

### §2.5 具体計算 — $e^{i\theta}$ と回転

　$z=e^{i\theta}=\cos\theta+i\sin\theta$ は $|z|=1$ の回転だけを表す。点 $1$（東）を $\theta$ 回転させると

$$
e^{i\theta}\cdot 1=\cos\theta+i\sin\theta
$$

——複素平面上の単位円上の点 $(\cos\theta,\sin\theta)$ になる。

　変位 $\mathbf{v}=\begin{pmatrix}1\\ 0\end{pmatrix}$ に対し、第1章の $dx,dy$ で読むと $dx(\mathbf{v})=1$, $dy(\mathbf{v})=0$ である。複素表示では $\Delta z=1$ だ。回転後の複素座標 $e^{i\theta}\cdot 1$ は、行列 $M(e^{i\theta})$ を $\mathbf{v}$ に作用させた結果と一致する。

---

### §2.6 本章のまとめ

　本章で固定したもの：

* $z=x+iy$, $\bar z=x-iy$ — 平面への別名
* $a+bi\longleftrightarrow\begin{pmatrix}a&-b\\ b&a\end{pmatrix}$ — 掛け算＝行列積
* 幾何：掛け算＝回転と拡大の合成
* 共役・絶対値・逆元

　まだ<strong>ベクトルの成分に $i$ を入れた</strong>わけではない。複素数は「スカラー」として、平面変形の指令として読んだ。

> <strong>次の問い</strong>（第3章への橋）  
> 複素数が分かったとして、<strong>行列やベクトルの成分に $i$ が入る</strong>とはどういうことか。  
> すなわち、複素ベクトル空間と複素構造 $J$（$J^2=-I$）とは何か。

---
