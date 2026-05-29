---
title: 第14章：正則な物理 —— 源と渦を外へ追い出した理想場
series: complex-nabla
chapter: 14
order: 140
assumes:
  - holomorphicity
  - residue
introduces:
  complex_potential:
    from: intuition
    to: computation
  holomorphic_physics:
    from: intuition
    to: computation
previews:
  non_holomorphic_physics:
    max_level: question
---

# 第14章：正則な物理 —— 源と渦を外へ追い出した理想場

### §14.0 第IV部 — 捨てたものがどこで戻るか

　第I–III部で、複素解析を「複素値1-form と正則性」の言葉で組み立てた。第IV部は、その理想化が<strong>どこで現実とずれ、どこで大域構造（枝・無限遠・$i$ の幾何）と接続するか</strong>を見る。

　本章は<strong>正則</strong>（holomorphic）な複素ポテンシャル $F(z)$ の典型的な2次元物理——ポテンシャル流・静電場——への当てはめである。第6章の $\bar\partial F=0$ は、典型的な文脈では「領域内部に分布した源・渦を持たない理想場」として読める（`project-notes/physical-interpretation-guardrails.md`）。

> <strong>注</strong>（主語の明示）  
> 以下では $F$ を<strong>複素ポテンシャル</strong>、$W=F'(z)$ を<strong>複素速度</strong>（または電場の複素表示）として読む。別の $f$ の取り方では意味が変わる——例ごとに何を表しているかを固定する。

---

### §14.1 複素ポテンシャル $F= \phi + i\psi$

　2次元の定常・非圧縮性・無渦（または2次元静電）の典型モデルでは、実関数 $\phi,\psi$ と正則関数

$$
F(z)=\phi(x,y)+i\,\psi(x,y)
$$

が置かれる。$\phi$ は速度ポテンシャル（または電位）、$\psi$ はストリーム関数（または力線関数）として図示される。

　正則性 $F_{\bar z}=0$ は、Cauchy-Riemann 方程式

$$
\phi_x=\psi_y,\qquad \phi_y=-\psi_x
$$

すなわち $\nabla\phi\cdot\nabla\psi=0$——等位線とストリーム線が直交する——という幾何を与える。

---

### §14.2 複素速度 $W=F'(z)$

　本書の固定規約（一例として）：

$$
W(z):=F'(z)=u-i\,v.
$$

　$u,v$ は $x,y$ 方向の速度成分（静電なら $E_x,E_y$ の符号を物理定義に合わせて読み替える）。$F$ が正則なら $W$ も正則——<strong>複素速度場も $f_{\bar z}=0$</strong>である。

#### 14.2.1 一様流 — $F=Uz$（$U>0$ 実）

$$
W=F'(z)=U.
$$

　$u=U$, $v=0$：$x$ 方向の一様流（`examples-index` ch14 代表例）。$\bar\partial F=0$、内部に源も渦もない。

---

### §14.3 $1/z$ — 点源・点渦

　原点を除き正則な

$$
F(z)=\frac{Q}{2\pi}\log z
\qquad\text{または}\qquad
F(z)=\frac{i\,\Gamma}{2\pi}\log z
$$

が、2次元の<strong>点源</strong>（source）・<strong>点渦</strong>（vortex）の複素ポテンシャルとして使われる（枝は第16章）。

$$
W=F'(z)=\frac{Q}{2\pi z}
\qquad\text{または}\qquad
W=\frac{i\,\Gamma}{2\pi z}.
$$

　第11章：$dz/z=d(\log r)+i\,d\theta$。第12章：$1/z$ の留数は $1$（原点）。閉曲線積分

$$
\oint_{\partial D} W\,dz
$$

は、$D$ 内の特異点の留数（源強度・渦度の離散データ）を読む——正則領域の外に「源・渦」を追いやった結果、<strong>特異点に留数として集約</strong>される、という読み方ができる。

> <strong>注</strong>（理想化）  
> 「正則性はすべての源を消す」わけではない。領域<strong>内部</strong>の分布源・渦を $\bar\partial F=0$ で消し、点源・点渦は<strong>領域の外または特異点</strong>に置く——複素解析の標準的な理想化である。

---

### §14.4 複素値1-form として読む

　速度（または場）と $dz$ の関係：線積分

$$
\int_\gamma W\,dz
$$

は、$\gamma$ に沿った<strong>複素仕事</strong>や通量の一部として現れる。正則な $W$ なら、単連結領域で $\oint W\,dz=0$（第9章）。

　$F\,dz$ 自身：$d(F\,dz)=\bar\partial F\wedge dz=0$。ポテンシャル $F$ が正則なら、$F\,dz$ は閉形式——第8章の言葉が物理モデルにそのまま落ちる。

---

### §14.5 円柱障害物・対称性 — スケッチ

　$|z|=R$ の円周上で $\operatorname{Re}F=0$（等位線が円に沿う）などの境界条件を課すと、正則 $F$ は内部で一意に定まる（Dirichlet 問題の複素版）。詳細は専門書に委ねるが、<strong>正則性＋境界</strong>だけで流線全体が決まる——第13章の Cauchy 型の「境界 $\to$ 内部」と同型の強さである。

---

### §14.6 本章のまとめ

* 典型的な2次元流・静電：正則 $F=\phi+i\psi$、$W=F'$
* $\bar\partial F=0$：内部の分布源・渦を持たない理想場（典型文脈）
* $\log z$, $1/z$：点源・点渦；留数＝強度
* $F\,dz$ 閉形式＝正則ポテンシャル

> <strong>次の問い</strong>（第15章への橋）  
> 内部に源・渦・非理想な歪みがあるとき、$\bar\partial F\neq 0$ として何が起きるか。  
> Cauchy-Green の内部項——非正則な物理へ。

---

<!-- examples-index ch14_uniform_flow と同期 -->
