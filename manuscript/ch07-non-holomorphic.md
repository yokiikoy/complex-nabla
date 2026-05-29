---
title: 第7章：非正則とは何か —— 捨てた $d\bar z$ 成分が戻る
series: complex-nabla
chapter: 7
order: 70
assumes:
  - holomorphicity
  - complex_valued_one_form
introduces:
  non_holomorphicity:
    from: definition
    to: computation
  general_complex_one_form:
    from: definition
    to: computation
previews:
  fdz_as_special_case:
    max_level: question
---

# 第7章：非正則とは何か —— 捨てた $d\bar z$ 成分が戻る

### §7.0 沈黙が終わる

　第6章で、正則性は $\bar\partial f=0$、すなわち $df$ の $d\bar z$ 成分の消失と定義した。本章はその<strong>裏側</strong>を見る。

　滑らかな $f$ が<strong>非正則</strong>（non-holomorphic）であるとは、ある開領域の点で

$$
f_{\bar z}\neq 0
\quad\text{すなわち}\quad
\bar\partial f\neq 0
$$

であることだ。第6章で「消した」と言った $d\bar z$ 側の情報が、ここで<strong>戻ってくる</strong>。

> **$\bar\partial f$ は、複素解析が見ないことにした内部の自由度である。**

　複素解析の教科書はしばしば非正則関数を「例外的」「応用の端」として扱う。本書では、非正則性こそが<strong>一般の二次元場</strong>に戻る入口であり、第10章の Cauchy-Green 内部項の源泉である。

---

### §7.1 $\bar\partial f$ の意味 — 分解の片方

　第5章の

$$
df=\partial f+\bar\partial f=f_z\,dz+f_{\bar z}\,d\bar z
$$

において、$\bar\partial f=f_{\bar z}\,d\bar z$ は

> 「$d\bar z$ 方向に、どれだけ変化するか」

を測る複素値1-form である。正則ならこの項は零。非正則なら零でない。

　$df$ を $dx,dy$ 基底で書けば $f_x,f_y$ の両方が入る。$dz,d\bar z$ 基底では $f_z,f_{\bar z}$ に分かれる。<strong>非正則性は $f_{\bar z}$ が非零</strong>という、座標に依存しない（Wirtinger 規約下の）宣言である。

---

### §7.2 一般の複素値1-form — $A\,dz+B\,d\bar z$

　第1章では任意の1-form $\omega=P\,dx+Q\,dy$ を扱った。第4章で $dz,d\bar z$ 基底に移すと、一般の<strong>複素値1-form</strong>は

$$
\omega=A\,dz+B\,d\bar z
$$

と書ける（$A,B$ は複素値関数）。正則関数 $f$ から作る

$$
df=f_z\,dz+f_{\bar z}\,d\bar z
$$

はその特殊例である。

　分類の目安：

| 形 | $f_z$ | $f_{\bar z}$ | 呼び方の例 |
|---|---|---|---|
| $f_z\,dz$ のみ | $\neq 0$ 可 | $=0$ | 正則（全純） |
| $f_{\bar z}\,d\bar z$ のみ | $=0$ | $\neq 0$ | 反正則（anti-holomorphic） |
| 両方 | $\neq 0$ | $\neq 0$ | 一般（例：$|z|^2$） |

　複素解析の主役は上段だけ。中・下段は「捨てなかった一般性」である。

---

### §7.3 $f\,dz$ — 見かけは $dz$ だけ

　関数 $f$ から

$$
f\,dz=(u+iv)(dx+i\,dy)
$$

という複素値1-form を作る（第8章の主役）。$dz,d\bar z$ 基底に展開するのは $df$ の方である。$f\,dz$ は「係数 $f$ 付きの $dz$ 測定器」として積分記号

$$
\int_\gamma f\,dz
$$

で扱われる——正則な $f$ なら $d(f\,dz)=0$（第8章）となり、特別な性質を持つ。

> <strong>注</strong>（第8章への橋）  
> 「正則関数 $f$ そのもの」より「正則関数が作る $f\,dz$ が閉じる」ことが、コーシーの定理の本体になる（第8–9章）。

---

### §7.4 代表例

#### 7.4.1 $f(z)=\bar z$ — 反正則

$$
f_z=0,\qquad f_{\bar z}=1,\qquad \bar\partial f=d\bar z.
$$

　$df=d\bar z$ だけ。$dz$ 側は完全に沈黙している。

#### 7.4.2 $f(z)=|z|^2=z\bar z$

$$
f_z=\bar z,\qquad f_{\bar z}=z.
$$

　両成分非零。原点での値は $0$ だが、内部の $\bar\partial f=z\,d\bar z$ は領域全体で非零（$z\neq 0$ では）。

#### 7.4.3 $f(z)=\bar z^2$

　$\bar z$ の多項式。$f_{\bar z}=2\bar z$, $f_z=0$。反正則。

#### 7.4.4 正則関数の共役 $\overline{g(z)}$

　$g$ が正則でも $\bar g$ は一般に非正則（$z$ への依存が $\bar z$ 経由に見える）。例：$g(z)=z$ なら $\bar g=\bar z$。

---

### §7.5 内部項としての $\bar\partial f$ — 予告

　第1章のストークス（Green）：

$$
\int_{\partial D}\omega=\iint_D d\omega
$$

は、閉形式 ($d\omega=0$) なら境界積分が零になる。正則な $f$ に対する $f\,dz$ は第8章で $d(f\,dz)=0$ となり、第9章のコーシー定理 $\int_{\partial D}f\,dz=0$ へつながる。

　非正則なら

$$
d(f\,dz)=\bar\partial f\wedge dz\neq 0
$$

（一般に）であり、境界積分だけでは内部を決められない。<strong>内部項</strong>として $\bar\partial f$ が現れる——第10章。

> <strong>注</strong>（物理・安全な言い方）  
> 典型的な2次元ポテンシャル流や静電場では、領域内部のソース項を消した理想化として正則性を読める。非正則性は、その理想化を外したとき<strong>内部項として戻る</strong>自由度と読める。どの物理量を $f$ とするかで意味は変わる（`project-notes/physical-interpretation-guardrails.md`）。

---

### §7.6 本章のまとめ

* 非正則 $\Leftrightarrow$ $\bar\partial f\neq 0$ $\Leftrightarrow$ $f_{\bar z}\neq 0$
* 一般の複素値1-form は $A\,dz+B\,d\bar z$
* $|z|^2$, $\bar z$, $\overline{g(z)}$ は非正則の代表
* 捨てた $d\bar z$ 成分は、$d(f\,dz)$ とストークスを通じて内部項になる

> <strong>次の問い</strong>（第8章への橋）  
> 正則関数が作る $f\,dz$ とは、$dx,dy$ の言葉で何か。  
> なぜ正則なら $d(f\,dz)=0$ なのか。

---

<!-- examples-index Chapter 7 と同期 -->
