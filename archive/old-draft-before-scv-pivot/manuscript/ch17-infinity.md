---
title: 第17章：無限遠点とは何か —— リーマン球と Möbius 変換
series: complex-nabla
chapter: 17
order: 170
assumes:
  - complex_logarithm
  - residue
introduces:
  riemann_sphere:
    from: intuition
    to: computation
  mobius_transform:
    from: intuition
    to: computation
previews:
  geometric_algebra:
    max_level: question
---

# 第17章：無限遠点とは何か —— リーマン球と Möbius 変換

### §17.0 穴の向こう — コンパクト化

　第11章：原点を除く平面では $dz/z$ が完全でない。第16章：$\log z$ は枝が要る。これらは「有限の特異点」周りの現象である。複素解析では、さらに<strong>無限遠点</strong> $\infty$ を1点として付加加え、平面をコンパクト化する——<strong>リーマン球面</strong> $\mathbb C\cup\{\infty\}$ である。

---

### §17.1 逆写像 $w=1/z$

　$z\neq 0$ で $w=1/z$。微分：

$$
dz=-\frac{1}{w^2}\,dw.
$$

　$|z|\to\infty$ は $|w|\to 0$——無限遠は $w$ 平面の原点に写る。特異点 $z=0$ と $\infty$ は逆写像で入れ替わる。

> <strong>注</strong>（測定器）  
> $dz=(1\ i)$ を $dw=(-1/w^2)$ 倍で変換する。複素値1-form は座標変換で係数が変わる——第1章の1-form の座標変換と同型（詳細計算は割愛）。

---

### §17.2 リーマン球面

　$\mathbb C$ に点 $\infty$ を1つ加えた $\hat{\mathbb C}=\mathbb C\cup\{\infty\}$ を、2次元球面 $S^2$ と同胚なコンパクト空間としてモデル化する（立体射影）。任意の正則関数 $f$（有理関数を除く）は、適切に拡張すれば $\infty$ での挙動（極または消去可能特異）も議論できる。

　第12章の留数：$z=a$ だけでなく、$z=\infty$ における留数も定義でき、

$$
\sum_{\text{finite poles}}\operatorname{Res} f+\operatorname{Res}_{z=\infty} f=0
$$

（適切な条件下）——閉曲線積分の大域的バランス。

---

### §17.3 $dz/z$ と無限遠

　$w=1/z$ で

$$
\frac{dz}{z}=-\frac{dw}{w}.
$$

　$z$ 平面の原点周りの積分 $2\pi i$ は、$w$ 平面の原点周りの $-2\pi i$——向きと符号に注意——と同値。穴と無限遠は、逆写像の下で同じ「ホール」の別表現である。

---

### §17.4 Möbius 変換

　一次分数変換

$$
T(z)=\frac{az+b}{cz+d},\qquad ad-bc\neq 0
$$

は $\hat{\mathbb C}\to\hat{\mathbb C}$ の全射自己同型（双正則）。直線・円を直線・円に写す。複素解析の対称性の最大の源の一つ。

　例：$T(z)=1/z$ は $0\leftrightarrow\infty$ を入れ替える inversion。

---

### §17.5 本章のまとめ

* $w=1/z$、$dz=-w^{-2}dw$
* $\hat{\mathbb C}=\mathbb C\cup\{\infty\}$ — リーマン球
* 有限特異点と $\infty$ は逆写像で対
* Möbius 変換 — $\hat{\mathbb C}$ の対称性

> <strong>次の問い</strong>（第18章への橋）  
> 本書は $i$ を「$i^2=-1$ の記号」から始めた。第2–3章で回転行列、第4章で $dz=dx+i\,dy$ と来た。  
> $i$ の幾何学的な正体は何か——幾何代数へ。

---

<!-- examples-index ch17_inversion と同期 -->
