---
title: 第11章：$dz/z$ とは何か —— 閉じているが完全ではない
series: complex-nabla
chapter: 11
order: 110
assumes:
  - cauchy_integral_theorem
  - fdz
introduces:
  dz_over_z:
    from: definition
    to: computation
  punctured_domain:
    from: intuition
    to: computation
previews:
  residue:
    max_level: question
---

# 第11章：$dz/z$ とは何か —— 閉じているが完全ではない

### §11.0 第III部の問い

　第II部まで：正則な $f$ なら $d(f\,dz)=0$、単連結領域では $\int_{\partial D}f\,dz=0$。しかし第10章末の問いは、

$$
\oint_{|z|=1}\frac{dz}{z}=2\pi i\neq 0
$$

であった。被積分関数 $1/z$ は $z\neq 0$ で<strong>正則</strong>なのに、閉曲線積分は零にならない。

　第III部「穴・留数・Cauchy核」は、この<strong>穴</strong>（puncture）を正面から扱う。本章の主役は

$$
\frac{dz}{z}
$$

である。

> **穴とは、外微分では見えないが、積分では見えるものである。**

---

### §11.1 極座標で $dz/z$ を読む

　$z\neq 0$ で $z=re^{i\theta}$（$r>0$）と書く。微分（形式計算）：

$$
dz=e^{i\theta}\,dr+i\,re^{i\theta}\,d\theta,
\qquad
\frac{dz}{z}=\frac{dr}{r}+i\,d\theta.
$$

　右辺は

$$
d(\log r)+i\,d\theta
$$

と読める——実部は $\log r$ の微分、虚部は角度 $\theta$ の微分である。

> <strong>注</strong>（$\log z$ の予告）  
> 複素対数 $\log z=\log r+i\theta$ は<strong>枝</strong>（branch）の選択が要る（第16章）。本章では $z\neq 0$ の開領域で、$\theta$ を連続に取れる範囲に限って $d(\log z)=dz/z$ と書く。

---

### §11.2 局所では閉形式

　$r>0$ で滑らかな範囲では $d(d\theta)=0$, $d(dr/r)=0$ なので

$$
d\left(\frac{dz}{z}\right)=0.
$$

　すなわち $dz/z$ は<strong>原点を除く任意の開領域で閉形式</strong>（closed form）である。第8章の言葉：ある複素値1-form $\omega=dz/z$ について $d\omega=0$（$z\neq 0$）。

　コーシー定理（第9章）は「$D$ 上で正則な $f$」に対し $\int_{\partial D}f\,dz=0$ を言う。$f=1/z$ は $D$ が原点を含むと $D$ 上で正則<strong>ではない</strong>——定理の前提を満たさない。

---

### §11.3 単位円での積分 — $2\pi i$

　$|z|=1$ を $z=e^{it}$（$t\in[0,2\pi]$）でパラメータ：

$$
\oint_{|z|=1}\frac{dz}{z}
=
\int_0^{2\pi}\frac{ie^{it}}{e^{it}}\,dt
=\int_0^{2\pi} i\,dt
=2\pi i.
$$

　反時計回り（`sign-conventions.md`）で $2\pi i$。時計回りなら $-2\pi i$。

　解釈：$dz/z=i\,d\theta$ なので、原点を一周すると $\theta$ が $2\pi$ 増える——積分は「角度の増分 $\times i$」として読める。

---

### §11.4 完全形式か？ — 穴のある領域

　閉形式 $d\omega=0$ でも、<strong>必ずしも</strong> $\omega=dF$ とは限らない。$D^\*=D\setminus\{0\}$（原点に穴）では、

$$
\frac{dz}{z}\neq dF
$$

が<strong>大域的</strong>に成り立つ——さもなくば $\oint_{\partial D} dF=0$ だが、実際 $2\pi i\neq 0$ である。

　第1章のストークスは「$D$ 上で $\omega$ と $d\omega$ が定義される」ことを要する。穴の周りのループは、原点を囲む<strong>非自明な1-サイクル</strong>（homology）を代表する。

> <strong>注</strong>（単連結）  
> 第9章の「単連結」は、任意の閉曲線が点に縮退できること。原点を除いた平面 $\mathbb C\setminus\{0\}$ は単連結<strong>ではない</strong>（穴がある）。

---

### §11.5 $dz/(z-a)$ — 一般の穴

　$z=a$ での極（simple pole）：

$$
\frac{dz}{z-a}
$$

も同型である。$z-a=re^{i\theta}$ と置けば $dz/(z-a)=d(\log r)+i\,d\theta$。小さな円 $|z-a|=\varepsilon$ について

$$
\oint_{|z-a|=\varepsilon}\frac{dz}{z-a}=2\pi i.
$$

　係数 $1$ が、第12章の<strong>留数</strong>の最も単純な例になる。

---

### §11.6 第II部との対照

| 対象 | $z\neq 0$ で $d\omega=0$？ | 原点周りの積分 |
|---|---|---|
| 正則 $f\,dz$（単連結 $D$） | はい | $0$ |
| $dz/z$ | はい（$z\neq 0$） | $2\pi i$ |

　正則性と閉形式は<strong>別概念</strong>である。$1/z$ は正則だが領域に穴がある；$dz/z$ は閉じるが大域的には完全でない——複素解析の「特異点」は、この積分論の言葉で読む。

---

### §11.7 本章のまとめ

* $dz/z=d(\log r)+i\,d\theta$（$z\neq 0$）
* $d(dz/z)=0$ だが $\oint dz/z=2\pi i$
* 穴：外微分では見えず、積分で見える
* $dz/(z-a)$ も同様に留数 $1$

> <strong>次の問い</strong>（第12章への橋）  
> 一般の特異1-form $f\,dz$ を $z=a$ のまわりで展開すると、積分に残るのはどの係数か。  
> $dz/(z-a)$ 成分——留数へ。

---

<!-- examples-index ch11_dz_over_z_circle と同期 -->
