---
title: 第9章：コーシーの定理とは何か —— 閉じた $f\,dz$ に対するストークス
series: complex-nabla
chapter: 9
order: 90
assumes:
  - fdz
  - exterior_derivative_2d
  - holomorphicity
introduces:
  cauchy_integral_theorem:
    from: definition
    to: computation
previews:
  cauchy_green:
    max_level: question
---

# 第9章：コーシーの定理とは何か —— 閉じた $f\,dz$ に対するストークス

### §9.0 境界だけで足りるとき

　第8章で、正則な $f$ に対し $d(f\,dz)=0$ であることを示した。第1章のストークス（Green の公式）をそのまま適用すれば、

> **コーシーの積分定理は、閉じた複素値1-form $f\,dz$ に対するストークスの定理である。**

　本章はこの一文を定理として固定し、代表例で確認する。非正則な場合（内部項が残る）は第10章。

---

### §9.1 ストークスからコーシーへ

　有界領域 $D\subset\mathbb C$ と、その境界 $\partial D$（<strong>反時計回り</strong>、第1章・`sign-conventions.md` と同じ）を考える。$f\,dz$ を $D$ 上で滑らかとする。

　第1章：

$$
\int_{\partial D}\omega=\iint_D d\omega.
$$

　$\omega=f\,dz$、$f$ が $D$ 上で正則（$f_{\bar z}=0$）なら第8章より $d\omega=0$。よって

$$
\boxed{
\int_{\partial D} f\,dz = 0
}
$$

　これが<strong>コーシーの積分定理</strong>（Cauchy integral theorem）である。証明の本体は $d(f\,dz)=\bar\partial f\wedge dz$ と $f_{\bar z}=0$ だけ——複素解析独自の魔法は、正則性という<strong>仮定</strong>にすでに押し込まれている。

> <strong>注</strong>（領域の仮定）  
> 厳密には $D$ が単連結、または $f$ が $D$ の少なくとも一つ広い領域で正則、などの条件が要る。本章では「$D$ 上で正則な $f$」と「$\partial D$ は反時計回り」を仮定する。穴や枝切りは第11–16章。

---

### §9.2 経路独立

　$D$ 内の任意の2つの滑らかな曲線 $\gamma_0,\gamma_1$ が同じ端点を結び、それらが張る有界領域 $D_0\subset D$ に $f$ が正則なら、

$$
\int_{\gamma_0} f\,dz=\int_{\gamma_1} f\,dz.
$$

　証明：$\gamma_0$ と $-\gamma_1$ をつないで閉曲線 $\Gamma$ を作り、張る領域 $D'$ に対し $\int_\Gamma f\,dz=0$。

　正則な $f\,dz$ は<strong>保存形式</strong>（closed form）であり、単連結な領域では<strong>潜在関数</strong> $F$ が存在して $f\,dz=dF$（局所）——すなわち $F_z=f$, $F_{\bar z}=0$。これは第13章の Cauchy 核・Taylor 展開へつながる。

---

### §9.3 具体例

#### 9.3.1 $\oint_{|z|=1} z^n\,dz$（$n\in\mathbb Z$, $n\neq -1$）

　$z^n$ は $z\neq 0$ で正則。$n\ge 0$ なら全平面で正則。単位円 $\partial D$ で

$$
\oint_{|z|=1} z^n\,dz=0.
$$

　パラメータ $z=e^{it}$ でも確認：$dz=ie^{it}dt$,

$$
\int_0^{2\pi} e^{int}\,ie^{it}\,dt
=i\int_0^{2\pi} e^{i(n+1)t}\,dt=0
\quad(n\neq -1).
$$

#### 9.3.2 $\oint_{|z|=1} e^z\,dz=0$

　$e^z$ は全平面正則。

#### 9.3.3 $\oint_{|z|=1} \bar z\,dz=2\pi i\neq 0$

　$f=\bar z$ は<strong>非正則</strong>。$d(\bar z\,dz)\neq 0$ なのでコーシー定理は<strong>適用できない</strong>。実際内部項 $\iint_D 2i\,dx\,dy=2\pi i$ が残る（第10章）。

> <strong>注</strong>（対照）  
> 正則／非正則の境界積分の差は、$\bar\partial f$ の有無がストークスで可視化される。

#### 9.3.4 長方形の境界

　$R=[a,b]\times[c,d]$、$f$ が $R$ の近傍で正則なら

$$
\oint_{\partial R} f\,dz=0.
$$

　実部・虚部に分ければ、CR 方程式から Green 公式が回収できる——古典的な証明経路である。本書では $d(f\,dz)=0$ 一行が優先。

---

### §9.4 なぜ「普通の二変数関数」では起きないか

　一般の $P\,dx+Q\,dy$ に対し $d\omega=0$ は $Q_x=P_y$ を要求する——1つの実条件。正則性 $f_{\bar z}=0$ は CR 方程式 $u_x=v_y$, $u_y=-v_x$、すなわち<strong>2つの実条件</strong>（実際には $f_z$ の存在と整合）を課す。

　それでも得られる報酬は大きい：閉曲線積分が零、経路独立、のちに Cauchy 積分公式・留数（第11–13章）。複素解析は、この理想場クラスに<strong>限定</strong>することで、一般の $\mathbb R^2$ 上の1-form 理論より強い定理を得ている——第6章の「何を捨てたか」の帰結である。

---

### §9.5 本章のまとめ

* 正則 $\Rightarrow$ $d(f\,dz)=0$
* ストークス $\Rightarrow$ $\displaystyle\int_{\partial D}f\,dz=0$（コーシーの積分定理）
* 非正則（例：$\bar z$）では定理は使えず、内部項が残る
* コーシー定理＝閉じた $f\,dz$ への Green／ストークス

> <strong>次の問い</strong>（第10章への橋）  
> $f_{\bar z}\neq 0$ のとき、ストークスは何を言うか。  
> $\bar\partial f$ が内部項として境界積分を補正する——Cauchy-Green へ。

---

<!-- examples-index Chapter 9, standard-topics cauchy_integral_theorem と同期 -->
