---
title: 第15章：正則でない物理 —— $\bar\partial f$ が内部源になる
series: complex-nabla
chapter: 15
order: 150
assumes:
  - cauchy_green_stokes_form
  - holomorphic_physics
introduces:
  barpartial_equation:
    from: definition
    to: intuition
  poisson_connection:
    from: intuition
    to: question
previews:
  log_branch:
    max_level: question
---

# 第15章：正則でない物理 —— $\bar\partial f$ が内部源になる

### §15.0 理想化を外す

　第14章：正則な $F$ は典型的な2次元モデルで内部源・渦のない理想場。現実や、より忠実なモデルでは、領域内部に<strong>分布した源・渦・非等角な成分</strong>が残る。

　本書の中心テーゼ（第10章で一度引用、ここで再掲）：

> **複素解析が捨てたものは、非正則な物理では内部ソースとして戻ってくる。**

　数学的には、第8–10章の

$$
d(f\,dz)=\bar\partial f\wedge dz,\qquad
\int_{\partial D}f\,dz=2i\iint_D f_{\bar z}\,dx\,dy
$$

が、その「戻り方」の式である。

> <strong>注</strong>（guardrails）  
> $\bar\partial f$ が常に「渦度」や「源密度」という<strong>固定の物理量</strong>を意味するわけではない。本章でも<strong>どの $f$ を何のポテンシャルとするか</strong>を例ごとに明示する（`project-notes/physical-interpretation-guardrails.md`）。

---

### §15.1 $\bar\partial f=g$ — 非正則性の方程式

　正則性 $\bar\partial f=0$ を外す最も素直な一般化：

$$
\bar\partial f=g
$$

（$g$ は $f_{\bar z}$ に対応する源項として読む——$df$ に $d\bar z$ 成分が残る）。

　$\bar\partial f=g$ は、1次の elliptic 問題の複素1変数版として、Poisson 方程式や $\Delta u=0$ の非斉次版と関連する（詳細証明は専門書へ）。

---

### §15.2 Cauchy-Green — 内部から $f$ を復元

　第10章・第13章の Cauchy-Green 表現：

$$
f(a)
=
\frac{1}{2\pi i}\oint_{\partial D}\frac{f(z)}{z-a}\,dz
-
\frac{1}{\pi}\iint_D\frac{f_{\bar z}(z)}{z-a}\,dx\,dy.
$$

　第1項：境界データ。第2項：<strong>内部の $\bar\partial f$（ここでは $f_{\bar z}$）</strong> による補正。正則なら第2項は消え、Cauchy 積分公式だけが残る。

　物理的読み（典型例）：境界条件だけでは決まらない内部の「源分布」が $f_{\bar z}$ として積分核 $1/(z-a)$ と共に内部を埋める——複素解析が捨てた自由度の復活。

---

### §15.3 Poisson 方程式との接続 — スケッチ

　$f=u+iv$ の実部 $u$ が調和（$\Delta u=0$）でない場合、2次元 Poisson 方程式

$$
\Delta u=\rho
$$

が源 $\rho$ を表す。Cauchy-Riemann の非斉次版は、$\bar\partial f=g$ と $\Delta$ の関係を通じて Poisson 型に接続する（本書では式の対応まで。完全展開は Fourier 法へ）。

　代表例 $|z|^2$（第5章）：$f_{\bar z}=z$。Cauchy-Green 検算で内部項が $f(0)=0$ を補正（`project-notes/cauchy-green-check.md`）。

---

### §15.4 $\bar\partial f=g$ の典型例

#### 15.4.1 定数源 $g\equiv c$

　$\bar\partial f=c$ は $f$ に $\bar z$ 方向の線形増分を課す——$|z|^2$ 型の非正則成分の単純化。

#### 15.4.2 $f(z)=\bar z$ — 反正則

　$f_{\bar z}=1$。第10章：$\oint \bar z\,dz=2\pi i$ は内部項 $2i\iint 1$ と一致。ポテンシャルとしては特異だが、<strong>非正則1-form の最小例</strong>として内部項の読み方を固定する。

---

### §15.5 Fourier 解析・複素 Hilbert 空間への伏線

　$\bar\partial f=g$ を解く一つの標準路は、$\mathbb C$ 上の積分演算子（Cauchy-Green 核）と、<strong>複素 Hilbert 空間</strong> $L^2(\mathbb C)$ 上の $\bar\partial$ 理論である。第3章で触れた Hermitian 内積

$$
\langle f,g\rangle=\int \bar f\,g
$$

は、ここで主役になる——複素解析編では正則性が主役だったが、<strong>関数解析・量子力学</strong>では複素内積と非正則性（$\bar\partial$ 方程式）が主役になる。本書の射程外だが、Project Co-Vector Space の次の枝として記しておく。

---

### §15.6 本章のまとめ

* $\bar\partial f=g$：正則性 $\bar\partial f=0$ の一般化
* Cauchy-Green 第2項：内部の $f_{\bar z}$ が点 $a$ の値を補正
* 典型物理：内部源・渦を分布として戻す（例ごとに $f$ を明示）
* Fourier・複素 Hilbert 空間へ続く

> <strong>次の問い</strong>（第16章への橋）  
> 点源の $\log z$ や $dz/z$ は、局所では $d(\log z)=dz/z$ だが、大域では一価な $\log z$ がない。  
> 枝切りと多価性——$\log z$ へ。

---

<!-- examples-index ch15_poisson と同期 -->
