---
title: 第4章：$dz,d\bar z$ とは何か —— $(1\ i)$ と $(1\ -i)$ という複素値の測定器
series: complex-nabla
chapter: 4
order: 40
assumes:
  - dx_as_row_vector
  - dy_as_row_vector
  - complex_numbers_as_matrices
  - complex_structure_J
introduces:
  dz_dbarz:
    from: definition
    to: computation
  complex_valued_one_form:
    from: definition
    to: computation
previews:
  partial_barpartial:
    max_level: question
  holomorphicity:
    max_level: intuition
parent_book:
  ref: nabla-kaitai/ch01
  note: dx, dy の測定器定義を \mathbb R^2 へ継承
---

# 第4章：$dz,d\bar z$ とは何か —— $(1\ i)$ と $(1\ -i)$ という複素値の測定器

### §4.0 親書から降りてきた測定器

　本書は、『ナブラ解体新書』（以下、<strong>親書</strong>）の副読本である。親書第1章では、$\mathbb R^3$ 上の変位を縦ベクトル $\mathbf{v}=\begin{pmatrix}\Delta x\\ \Delta y\\ \Delta z\end{pmatrix}$ として読み、

$$
dx=\begin{pmatrix}1&0&0\end{pmatrix},\qquad
dy=\begin{pmatrix}0&1&0\end{pmatrix},\qquad
dz=\begin{pmatrix}0&0&1\end{pmatrix}
$$

を<strong>横ベクトル（行ベクトル）としての測定器</strong>だと<strong>断言</strong>した。$dx(\mathbf{v})=\Delta x$ である。微小変位そのものを語るときは $\Delta x$ や $dx(\mathbf{v})$ と書き、$dx$ 単体は演算子である——この<strong>記号契約</strong>は、複素解析編でもそのまま守る。

　複素解析編では、舞台を平面 $\mathbb R^2$ に固定する。第1章で一般の二次元1-form、第2章で複素数、第3章で複素構造 $J$（$J^2=-I$）を扱ったあと、いよいよ<strong>成分に $i$ が入った測定器</strong>を置く。本章の主役はそれである。

> <strong>注</strong>（副読本としての立場）  
> 本書は「複素解析の定理集の再掲」ではない。中心の問いは、構想レポート（`project-notes/design-report.md`）に書いたとおり、
>
> **複素解析は正則な場だけを見ることで何を捨てているのか。捨てたものは物理では何として戻ってくるのか。**
>
> である。本章は、その問いに答えるための<strong>最初の道具</strong>——$dz,d\bar z$——を置く章だ。正則性 $\bar\partial f=0$ の議論は第6章以降である。

> <strong>注</strong>（$\mathbb R^2$ 固定）  
> 親書は $\mathbb R^3$ を基本としたが、複素解析編は $\mathbb R^2$（座標 $(x,y)$、複素座標 $z=x+iy$）に固定する。楔積 $dx\wedge dy$、面積形式、Stokes の式もすべて平面版を用いる。符号の詳細は `project-notes/sign-conventions.md` に固定してある。

　さて、高校以来、複素解析の入門では $z=x+iy$ や $\bar z=x-iy$ に慣れ親しんでいる。しかし、<strong>$dz$ とは何か</strong>、<strong>$d\bar z$ とは何か</strong>、と問われると、答えは教科書によってぶれる。微分記号 $d$ の末尾に $z$ が付いている——それで十分、とされることも多い。

　本書では、親書と同じ勇気で<strong>断言</strong>する。

---

### §4.1 複素座標と変位

#### 4.1.1 点と変位

平面 $\mathbb R^2$ 上の点を $(x,y)$ で表す。複素数

$$
z=x+iy,\qquad \bar z=x-iy
$$

は、同じ点を別の記号で読む方法である（第2章）。変位は、親書と同様に<strong>縦ベクトル</strong>で書く：

$$
\mathbf{v}:=
\begin{pmatrix}
\Delta x\\
\Delta y
\end{pmatrix}.
$$

第1章では、任意の1-form $\omega=P\,dx+Q\,dy$ がこの $\mathbf{v}$ に作用できることを確認した。ここでは、<strong>複素数を値に取る</strong>1-form を置く。

#### 4.1.2 形式の $dz$ と積分記号の $dz$

親書 §1.1.6 の<strong>記号契約</strong>を、平面版で繰り返す。

* $dz$（単体）：<strong>演算子</strong>。変位 $\mathbf{v}$ を食べて複素数を返す。
* $dz(\mathbf{v})$：その作用の結果。スカラー（ここでは<strong>複素数</strong>）。
* $\Delta z$：変位ベクトルから読んだ複素変位 $\Delta x+i\Delta y$ そのもの、と区別して使う場合がある。
* 積分 $\int_\gamma f(z)\,dz$ の末尾の $dz$：慣用記法。第8章で「複素値1-form の積分」として読み直す。

> <strong>注</strong>（複素値1-form）  
> 本書では、値が複素数をとる一次形式を<strong>複素値1-form</strong>と呼ぶ（`notation-policy.md`）。短く「複素1-form」と書かない。実1-form $dx,dy$ の複素線形結合として $dz,d\bar z$ を読む。

---

### §4.2 $dz,d\bar z$ の断言 — 本書の看板

#### 4.2.1 行ベクトルとしての定義

　親書で $dx=(1\ 0)$、$dy=(0\ 1)$ と断言したのと同型で、本章では次を<strong>定義</strong>する：

$$
dz:=dx+i\,dy=\begin{pmatrix}1&i\end{pmatrix},
$$

$$
d\bar z:=dx-i\,dy=\begin{pmatrix}1&-i\end{pmatrix}.
$$

　右辺の $(1\ i)$ は、$1\times 2$ の<strong>横ベクトル</strong>（行ベクトル）である。成分は<strong>実数</strong> $1,i$ ではなく、記号 $i$ を<strong>複素数単位</strong>として含む——すなわち、この行ベクトル自体が<strong>複素数値</strong>の並びとして読まれる。第3章で「ベクトルの成分に $i$ が入る」とは何かを説明したのは、この段階のためである。

> <strong>注</strong>（標準文献との対応）  
> 多様体論では、$dz$ は $z$ 座標の余接基底要素である。$\mathbb R^2$ の標準座標 $(x,y)$ から $(z,\bar z)$ への基底変換を行列表現したものが、下の §4.4 の $(1\ i)$, $(1\ -i)$ である。本書は「標準座標に固定して行列として書く」親書の方針を継承する。

> <strong>注</strong>（コンマなしの略記）  
> 親書と同様、横ベクトルの略記 $(1\ i)$ ではコンマを打たない。座標 $(x,y)$ のようにコンマ+スペースを使う書き方は、点の位置の強調用である。

#### 4.2.2 変位を複素数として読む

　変位 $\mathbf{v}=\begin{pmatrix}3\\ 4\end{pmatrix}$ に $dz$ を左から作用させる：

$$
dz(\mathbf{v})
=
\begin{pmatrix}1&i\end{pmatrix}
\begin{pmatrix}3\\ 4\end{pmatrix}
=
3+4i.
$$

　同じ $\mathbf{v}$ に対して

$$
d\bar z(\mathbf{v})=3-4i.
$$

　つまり、

> **`dz` とは、$\mathbb R^2$ の変位を複素数 $\Delta x+i\Delta y$ として読む測定器である。**

> **`d\bar z` とは、共役方向 $\Delta x-i\Delta y$ として読む測定器である。**

　これは $\Delta z=\Delta x+i\Delta y$ と一致する。測定器 $dz$ は、変位ベクトルから<strong>複素変位</strong>を<strong>抜き出す</strong>操作だと読める。

> <strong>注</strong>（実行ベクトルではない）  
> $dz,d\bar z$ は変位そのものではない。$\mathbf{v}$ が実行ベクトル（縦）、$dz,d\bar z$ が測定器（横）である。親書 §1.1.3 の「$dx$ が $\mathbf{v}$ を食べる」と同じ構図だ。

---

### §4.3 具体例 — 測定器の感覚を身体に入れる

#### 4.3.1 東へ3、北へ4

　点 $(0,0)$ から、$x$ 方向に $3$、$y$ 方向に $4$ 動いたとする。変位は $\mathbf{v}=\begin{pmatrix}3\\ 4\end{pmatrix}$ である。

* $dx(\mathbf{v})=3$（東成分）
* $dy(\mathbf{v})=4$（北成分）
* $dz(\mathbf{v})=3+4i$（複素平面での位置ベクトルと同型の読み）
* $d\bar z(\mathbf{v})=3-4i$（共役方向）

　地図アプリで「東3北4」と表示される向量と、$dz(\mathbf{v})=3+4i$ は、<strong>同じ情報の複素表示</strong>だと思えばよい。ただし $dz$ は<strong>任意の</strong>変位に作用する演算子である。

#### 4.3.2 $dz$ と $d\bar z$ は独立ではない

　$dz,d\bar z$ は2つの独立した実測定器ではない。$dx,dy$ から作られた<strong>複素値の束ね</strong>である。逆に、$dx,dy$ は $dz,d\bar z$ から復元できる（次節）。複素解析では、この束ねが「回転構造 $J$」（第3章）と整合する特別な組み合わせである。

---

### §4.4 測定器の基底変換

　実測定器 $(dx,dy)^T$ と複素測定器 $(dz,d\bar z)^T$ の関係を、行列で書く：

$$
\begin{pmatrix}
dz\\
d\bar z
\end{pmatrix}
=
\begin{pmatrix}
1&i\\
1&-i
\end{pmatrix}
\begin{pmatrix}
dx\\
dy
\end{pmatrix}.
$$

　逆変換は

$$
\begin{pmatrix}
dx\\
dy
\end{pmatrix}
=
\frac12
\begin{pmatrix}
1&1\\
-i&i
\end{pmatrix}
\begin{pmatrix}
dz\\
d\bar z
\end{pmatrix}.
$$

　これは座標変換ではなく、<strong>同じ変位に対する測定結果の取り方</strong>を変えている。基底変換行列の係数 $i$ は、第3章の複素構造 $J$ から来ている。

> <strong>注</strong>（可逆性）  
> 行列 $\begin{pmatrix}1&i\\ 1&-i\end{pmatrix}$ の行列式は $-2i\neq 0$ なので、$dx,dy$ と $dz,d\bar z$ は情報を失わず行き来できる。どちらか一方だけを知っていれば、もう一方は線形代数で復元できる。

---

### §4.5 面積形式 — 楔積の符号

　第1章で $dx\wedge dy$ が向き付き面積を測る2-form であることを扱った。複素測定器でも楔積を定義できる。本書の<strong>固定規約</strong>（`sign-conventions.md`）では、証明のチェーンでは

$$
d\bar z\wedge dz=2i\,dx\wedge dy
$$

を優先する。対照として

$$
dz\wedge d\bar z=-2i\,dx\wedge dy
$$

も一度だけ示しておく。第5章以降の Stokes・Cauchy-Green では $d\bar z\wedge dz$ 側を標準とする。

> <strong>注</strong>（楔積の順序）  
> $dz\wedge d\bar z$ と $d\bar z\wedge dz$ は符号が逆である。どちらを「面積」と呼ぶかで Cauchy 公式の符号が変わる。本書内では混在させない。

---

### §4.6 本章のまとめと第5章への問い

　本章で置いたものを、箇条書きで固定する。

* $dz=(1\ i)$, $d\bar z=(1\ -i)$ — 複素値の横ベクトル測定器
* $dz(\mathbf{v})=\Delta x+i\Delta y$, $d\bar z(\mathbf{v})=\Delta x-i\Delta y$
* $(dx,dy)$ との基底変換行列
* 面積形式 $d\bar z\wedge dz=2i\,dx\wedge dy$（規約）

　親書第1章が $dx$ を断言したように、複素解析編は $dz,d\bar z$ を断言した。次章では、関数 $f(x,y)$ の全微分

$$
df=f_x\,dx+f_y\,dy
$$

を、新しい測定器基底で

$$
df=f_z\,dz+f_{\bar z}\,d\bar z
$$

と書き分ける。外微分 $d$ が $\partial$ と $\bar\partial$ に割れる——その準備が整った。

> <strong>次の問い</strong>（第5章への橋）  
> 測定器が $dz,d\bar z$ に分かれたなら、外微分 $d$ も分かれるのか。  
> そして、複素解析が「特別視する関数」とは、$df$ のどちらの成分を持たない関数なのか。

---

<!-- 執筆メタ: project-notes/sign-conventions.md, formula-index.md と同期済み -->
