---
title: 第8章：$f\,dz$ とは何か —— 正則関数が作る複素値1-form
series: complex-nabla
chapter: 8
order: 80
assumes:
  - holomorphicity
  - non_holomorphicity
  - dz_dbarz
introduces:
  fdz:
    from: definition
    to: computation
  d_of_fdz:
    from: definition
    to: computation
previews:
  cauchy_theorem:
    max_level: question
---

# 第8章：$f\,dz$ とは何か —— 正則関数が作る複素値1-form

### §8.0 複素解析の「積分」の正体

　複素解析入門で最初に現れる積分

$$
\int_\gamma f(z)\,dz
$$

は、本書の言葉では<strong>複素値1-form</strong> $\omega=f\,dz$ を曲線 $\gamma$ に沿って積分する操作である。第1章の

$$
\int_\gamma \omega=\int_\gamma(P\,dx+Q\,dy)
$$

の、係数に $i$ が入った版だ。

　本章の中心命題：

> 正則関数 $f$ が作る $f\,dz$ は<strong>閉形式</strong>である。すなわち $d(f\,dz)=0$。

　コーシーの積分定理（第9章）は、この一文のストークス版である。

---

### §8.1 $f\,dz$ の成分表示

　$f=u+iv$（$u,v$ 実）とする。第4章の $dz=dx+i\,dy$ より

$$
f\,dz=(u+iv)(dx+i\,dy)
=(u\,dx-v\,dy)+i(v\,dx+u\,dy).
$$

　したがって、実1-form としての実部・虚部は

$$
\operatorname{Re}(f\,dz)=u\,dx-v\,dy,\qquad
\operatorname{Im}(f\,dz)=v\,dx+u\,dy.
$$

　第1章の $\omega=P\,dx+Q\,dy$ と比べ、$P=u$, $Q=-v$（実部）などと読める。ただし<strong>積分は複素値のまま</strong> $\int f\,dz$ と書くのが本書の主記法である。

> <strong>注</strong>（測定器）  
> $f\,dz$ は「係数 $f$ 付きの $dz$ 測定器」である。$dz=(1\ i)$ が変位から複素変位を読むように、$f\,dz$ はその読み取りを $f$ 倍する。

---

### §8.2 複素線積分

　滑らかな曲線 $\gamma:[a,b]\to\mathbb R^2$、$z(t)=x(t)+iy(t)$ とパラメータ表示する。

$$
\int_\gamma f\,dz
=
\int_a^b f(z(t))\,\dot z(t)\,dt
=
\int_a^b f(z(t))\bigl(\dot x(t)+i\dot y(t)\bigr)\,dt.
$$

　これは $\int_\gamma \omega$ で $\omega=f\,dz$ を代入したものと同じ。向きは $\gamma$ の向き（通常、境界は反時計回り）に従う。

---

### §8.3 $d(f\,dz)$ の計算 — 核心

　外微分の積の法則（第1章）：

$$
d(f\,dz)=df\wedge dz+f\,d(dz).
$$

　$dz=dx+i\,dy$ は 1-form なので $d(dz)=d(dx+i\,dy)=0$（$d^2=0$）。よって

$$
d(f\,dz)=df\wedge dz.
$$

　第5章の $df=f_z\,dz+f_{\bar z}\,d\bar z$ を代入：

$$
d(f\,dz)
=(f_z\,dz+f_{\bar z}\,d\bar z)\wedge dz
=f_{\bar z}\,d\bar z\wedge dz.
$$

（$dz\wedge dz=0$）。符号規約 $d\bar z\wedge dz=2i\,dx\wedge dy$（`project-notes/sign-conventions.md`）より

$$
d(f\,dz)=2i\,f_{\bar z}\,dx\wedge dy
=\bar\partial f\wedge dz.
$$

　最後の等号は $\bar\partial f=f_{\bar z}\,d\bar z$ の定義による。

> <strong>注</strong>（証明の楔積順）  
> 本書のストークス／Cauchy-Green 鎖では $d\bar z\wedge dz$ を用いる。$dz\wedge d\bar z=-d\bar z\wedge dz$ は第5章で対比として一度だけ触れた。

---

### §8.4 正則なら閉形式

　$f_{\bar z}=0$ なら $d(f\,dz)=0$。<strong>正則関数が作る $f\,dz$ は閉じた複素値1-form</strong>である。

　逆に言えば、非正則なら一般に

$$
d(f\,dz)=\bar\partial f\wedge dz\neq 0,
$$

境界積分 $\int_{\partial D}f\,dz$ だけでは内部の情報を失う（第10章）。

---

### §8.5 代表例

#### 8.5.1 $f(z)=z$ — 閉形式

$$
d(z\,dz)=d(z)\wedge dz=\bar\partial z\wedge dz=0.
$$

　（$f_{\bar z}=0$ なので自明。）

#### 8.5.2 $f(z)=z^2$

　正則なので $d(z^2\,dz)=0$。単位円上で $\int_{|z|=1}z^2\,dz=0$（第9章）。

#### 8.5.3 $f(z)=\bar z$ — 非閉

$$
d(\bar z\,dz)=d\bar z\wedge dz=2i\,dx\wedge dy\neq 0.
$$

　単位円盤 $D$ でストークス：

$$
\oint_{|z|=1}\bar z\,dz
=
\iint_D 2i\,dx\,dy
=2i\pi.
$$

　（第10章で再訪。）

#### 8.5.4 $f(z)=|z|^2$

$$
d(|z|^2\,dz)=z\,d\bar z\wedge dz.
$$

　単位円 $|z|=1$ 上では $|z|^2=1$ なので $\oint f\,dz=\oint dz=0$。内部の $\iint z\,d\bar z\wedge dz$ も対称性より $0$。ストークスと一致。

---

### §8.6 正則関数「そのもの」より $f\,dz$

　教科書はしばしば「正則関数 $f$」を主語にする。本書では

> **正則関数が作る複素値1-form $f\,dz$ が閉じる**

ことを主語に据える。理由は明確だ：ストークス（Green）が作用するのは<strong>形式</strong> $\omega$ とその $d\omega$ であり、$f$ の「複素微分可能性」という抽象より、$d(f\,dz)=\bar\partial f\wedge dz$ という<strong>具体的恒等式</strong>の方が、非正則（第10章）への拡張も一本でつながる。

---

### §8.7 本章のまとめ

* $f\,dz=(u\,dx-v\,dy)+i(v\,dx+u\,dy)$
* $d(f\,dz)=df\wedge dz=f_{\bar z}\,d\bar z\wedge dz=\bar\partial f\wedge dz$
* 正則 $\Rightarrow$ $d(f\,dz)=0$（閉形式）
* 非正則 $\Rightarrow$ 一般に $d(f\,dz)\neq 0$

> <strong>次の問い</strong>（第9章への橋）  
> 閉形式 $f\,dz$ にストークスを適用すると何が言えるか。  
> $\int_{\partial D}f\,dz=0$ —— コーシーの定理へ。

---

<!-- examples-index Chapter 8, sign-conventions d(f dz) と同期 -->
