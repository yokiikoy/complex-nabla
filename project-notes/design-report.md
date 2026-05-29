# 複素解析編 構想レポート

> **⚠️ 2026 SCV ピボット:** 本ファイルは **旧18章構成** の設計文書である。  
> **現行 canonical:** [[project-notes/concept|concept.md]]  
> 本文・旧稿: `archive/old-draft-before-scv-pivot/project-notes/design-report.md`（同一内容のスナップショット）

[[project-notes/index|← 索引]] · [[README|リポジトリ]] · [[project-notes/concept|新コンセプト]]

---

## 1. 基本方針

本書を単に「複素解析を微分形式で書き直す本」にしてしまうと弱い。  
それでは、標準的な複素解析の定理を `dz`, `d\bar z`, `\partial`, `\bar\partial` で再表記しただけになり、本編『ナブラ解体新書』が持っていた「ペインの解体」には届かない。

したがって、複素解析編の中心ペインは次のように設定する。

> **複素解析は、正則な場のみを扱うことで何を捨てているのか。  
> そして、捨てたものは物理では何として戻ってくるのか。**

本書の中心命題は次である。

\[
df=f_z\,dz+f_{\bar z}\,d\bar z
\]

正則性とは、

\[
f_{\bar z}=0
\]

すなわち、

\[
\bar\partial f=0
\]

である。

これは単に「Cauchy-Riemann 方程式を満たす」という条件ではなく、

> **`df` の `d\bar z` 成分を消すこと**

である。

つまり、複素解析は一般の二次元場を扱っているのではなく、`d\bar z` 側の成分を捨てた特殊な理想場を扱っている。

関連: [[project-notes/sign-conventions|sign-conventions]] · [[project-notes/physical-interpretation-guardrails|physical-interpretation-guardrails]]

---

## 2. 本書の立場

本書は、通常の複素解析の本とは主語が違う。

通常の複素解析の主語はおおむね「正則関数」である。

本書の主語は、

> **行列表示された複素値微分形式**

である。

特に重要な対象は次である。

\[
dz=(1\ i),\qquad d\bar z=(1\ -i)
\]

\[
d=\partial+\bar\partial,\qquad f\,dz,\qquad \frac{dz}{z},\qquad \frac{dz}{z-a}
\]

したがって、本書は次のような本になる。

> **`dz` を複素値の行ベクトルとして読み、  
> 正則性を `d\bar z` 成分の消失として読み、  
> Cauchy 理論を閉じた複素値1-formの理論として読み、  
> 留数を穴に残る `dz/(z-a)` 成分として読む本。**

---

## 3. 本編との対応

本編は、

\[
dx=(1\ 0\ 0)
\]

から始まり、微分形式、外微分、Hodge star、ナブラ、Maxwell 方程式へ進んだ。

複素解析編は、

\[
dx=(1\ 0),\qquad dy=(0\ 1)
\]

から始まり、

\[
dz=(1\ i),\qquad d\bar z=(1\ -i)
\]

へ進む。

本編の中心ペインが、

> `dx` とは何か。  
> ナブラとは何か。  
> ベクトル解析は何を隠しているのか。

だったとすれば、複素解析編の中心ペインは、

> `dz` とは何か。  
> 正則とは何を捨てることか。  
> 複素解析は、何を扱わないことで強くなったのか。

である。

---

## 4. ペイン駆動の全体構成案

### 序章：複素解析は何を捨てたのか

**原稿:** [[manuscript/ch00-prologue|ch00-prologue]]

#### 正則性という強すぎる理想化

冒頭では、次のような標準的な美しい式を提示する。

\[
\int_{\partial D} f(z)\,dz=0
\]

\[
f(a)=\frac{1}{2\pi i}\int_{\partial D}\frac{f(z)}{z-a}\,dz
\]

\[
\int_\gamma f(z)\,dz=2\pi i\sum \operatorname{Res}(f,a_k)
\]

そして問う。

> なぜ、境界を一周するだけで内部の値が分かるのか。  
> なぜ、閉曲線積分が特異点の係数だけを読むのか。  
> 普通の二変数関数ではありえないことが、なぜ複素解析では起きるのか。

その答えを、

\[
\bar\partial f=0
\]

すなわち `d\bar z` 成分の消失として追う。

---

# 第I部　行列表示の複素値微分形式

## 第1章：\(\mathbb R^2\) の微分形式とは何か

**原稿:** [[manuscript/ch01-r2-differential-forms|ch01]]

### まず何も捨てない二次元の測定器

\[
dx=(1\ 0),\qquad dy=(0\ 1)
\]

\[
\omega=P\,dx+Q\,dy,\qquad d\omega=(Q_x-P_y)\,dx\wedge dy
\]

\[
\int_{\partial D}\omega=\iint_D d\omega
\]

この章の役割は、複素解析に入る前に、一般の二次元微分形式が何を扱えるのかを確認することである。ここではまだ何も捨てていない。

次の問い：

> では、複素解析はこの一般性に何を足し、何を捨てるのか。

---

## 第2章：複素数とは何か

**原稿:** [[manuscript/ch02-complex-numbers|ch02]]

### \(\mathbb R^2\) に入った回転・拡大・共役

\[
a+bi \leftrightarrow \begin{pmatrix} a&-b\\ b&a \end{pmatrix}
\]

複素数の掛け算は、回転と拡大の合成。共役は向きの反転。割り算は逆行列。

次の問い：

> 複素数が分かったとして、行列やベクトルの成分に `i` が入るとはどういうことか。

---

## 第3章：複素ベクトル空間とは何か

**原稿:** [[manuscript/ch03-complex-vector-spaces|ch03]]

### 行列の中に `i` を入れるということ

\[
\mathbb C^n\cong\mathbb R^{2n},\qquad J^2=-I
\]

複素線形写像: \(A_{\mathbb R}J=JA_{\mathbb R}\)。複素行列 \(A=B+iC\) の実表示。

複素内積は複素解析では主役ではないが、Fourier・量子力学への伏線。

次の問い：

> では、`dx,dy` という実の測定器は、複素値測定器としてどう束ねられるのか。

---

## 第4章：`dz,d\bar z` とは何か

**原稿:** [[manuscript/ch04-dz-dbarz|ch04]]

看板概念。詳細は [[project-notes/sign-conventions|sign-conventions]] と [[manuscript/ch04-dz-dbarz|骨子]]。

\[
dz=dx+i\,dy=(1\ i),\qquad d\bar z=dx-i\,dy=(1\ -i)
\]

> **`dz` とは、\(\mathbb R^2\) の変位を複素数として読む測定器である。**

---

## 第5章：\(\partial,\bar\partial\) とは何か

**原稿:** [[manuscript/ch05-partial-barpartial|ch05]]

\[
df=f_z\,dz+f_{\bar z}\,d\bar z,\qquad d=\partial+\bar\partial
\]

> \(\partial,\bar\partial\) とは、外微分 `d` を `dz` 側と `d\bar z` 側に分解したものである。

---

# 第II部　正則性とは何を捨てることか

## 第6章：正則とは何か

**原稿:** [[manuscript/ch06-holomorphic|ch06]]

### \(\bar\partial f=0\) という片側の沈黙

\(f=u+iv\) を実写像 \(F(x,y)=(u,v)\) として読む。正則性 \(\Leftrightarrow DFJ=JDF\) \(\Leftrightarrow\) Cauchy-Riemann \(\Leftrightarrow f_{\bar z}=0\).

> **正則とは、`df` の `d\bar z` 成分を消すことである。**

次の問い：消された `d\bar z` 成分は、何を意味していたのか。

---

## 第7章：正則でないとは何か

**原稿:** [[manuscript/ch07-non-holomorphic|ch07]]

### 捨てた `d\bar z` 成分が戻ってくる

\(\bar\partial f\neq0\)。一般の複素値1-form \(\omega=A\,dz+B\,d\bar z\)。通常の主役 \(f\,dz\) は \(d\bar z\) 側を捨てた特殊形。

> **\(\bar\partial f\) は、複素解析が見ないことにした内部の物理である。**

---

## 第8章：`f dz` とは何か

**原稿:** [[manuscript/ch08-fdz|ch08]]

\(f\,dz=(u\,dx-v\,dy)+i(v\,dx+u\,dy)\)。\(d(f\,dz)=\bar\partial f\wedge dz\)。正則なら \(d(f\,dz)=0\).

> 正則関数そのものが偉いのではなく、正則関数が作る複素値1-form `f dz` が閉じることが重要である。

---

## 第9章：コーシーの定理とは何か

**原稿:** [[manuscript/ch09-cauchy-theorem|ch09]]

正則なら \(d(f\,dz)=0\) → Stokes → \(\int_{\partial D}f\,dz=0\).

> **コーシーの積分定理は、閉じた複素値1-form `f dz` に対するストークスの定理である。**

---

## 第10章：非正則な場では何が起きるのか

**原稿:** [[manuscript/ch10-cauchy-green|ch10]]

\[
\int_{\partial D}f\,dz=\iint_D\bar\partial f\wedge dz
\]

Cauchy-Green：正則なら境界だけで決まる；非正則なら \(\bar\partial f\) が補正項。

> 複素解析が捨てたものは、非正則な場では内部項として戻ってくる。

[[project-notes/cauchy-green-check|cauchy-green-check]] · [[project-notes/physical-interpretation-guardrails|guardrails]]

---

# 第III部　穴・留数・Cauchy核

## 第11章：`dz/z` とは何か — [[manuscript/ch11-dz-over-z|ch11]]

\(dz/z=d\log r+i\,d\theta\)。原点除き閉じるが \(\oint dz/z=2\pi i\).

> 穴とは、外微分では見えないが、積分では見えるものである。

## 第12章：留数とは何か — [[manuscript/ch12-residue|ch12]]

Laurent 展開；積分に残るのは \(a_{-1}dz/(z-a)\) のみ。

> **留数とは、特異1-form に残る `dz/(z-a)` 成分の係数である。**

## 第13章：コーシー核とは何か — [[manuscript/ch13-cauchy-kernel|ch13]]

Cauchy 核 \(dz/(z-a)\) で点の値・微分を境界から取り出す。Taylor・一致定理・最大値・Liouville・代基本定理を回収。

---

# 第IV部　正則な物理・正則でない物理・その先

## 第14章：正則な物理 — [[manuscript/ch14-holomorphic-physics|ch14]]

2次元静電場・ポテンシャル流・点源・点渦・複素ポテンシャル。\(1/z\) と留数。

## 第15章：正則でない物理 — [[manuscript/ch15-non-holomorphic-physics|ch15]]

\(\bar\partial f=g\)、Poisson、分布源・渦度。Fourier 解析・複素 Hilbert 空間への接続。

## 第16章：`log z` — [[manuscript/ch16-logarithm|ch16]]

枝・多価性。\(dz/z\) は局所完全だが大域的には完全でない。

## 第17章：無限遠点 — [[manuscript/ch17-infinity|ch17]]

\(w=1/z\)、\(dz=-w^{-2}dw\)。リーマン球・Möbius。

## 第18章：`i` の正体 — [[manuscript/ch18-geometric-algebra|ch18]]

四元数の非可換性。幾何代数 \(I=e_1e_2\), \(I^2=-1\). 総括：

> `dz=dx+i dy` は測定器の束ね；正則性は \(d\bar z\) 成分を捨てること；捨てたものは物理と大域構造で戻る。

---

## 5. 標準的な複素解析との対応

| 標準項目 | 本書での位置づけ |
|---|---|
| 序章（動機） | [[manuscript/ch00-prologue]] |
| \(\mathbb R^2\) 上の1-form・Stokes | 第1章 |
| 複素数・共役・絶対値・割り算 | 第2章 |
| 複素ベクトル空間 | 第3章 |
| `dz,d\bar z` | 第4章 |
| `\partial,\bar\partial` | 第5章 |
| Cauchy-Riemann 方程式 | 第6章 |
| 正則性 | 第6章 |
| 非正則性 | 第7章・第10章 |
| 複素線積分 | 第8章 |
| Cauchy の積分定理 | 第9章 |
| Cauchy-Green 公式 | 第10章 |
| `dz/z` | 第11章 |
| Laurent展開 | 第12章 |
| 孤立特異点分類 | 第12章 |
| 留数定理 | 第12章 |
| Cauchy積分公式 | 第13章 |
| Taylor展開 | 第13章 |
| 一致の定理・最大値原理・Liouville | 第13章 |
| 2次元物理 | 第14章・第15章 |
| 枝・対数・多価性 | 第16章 |
| 無限遠点・リーマン球面・Möbius変換 | 第17章 |
| 幾何代数・四元数 | 第18章 |

機械可読版: [[project-notes/standard-complex-analysis-coverage|standard-complex-analysis-coverage]] · `data/standard-topics.yaml`

---

## 6. 本書の中心フレーズ

> **`dz` は、複素値の行ベクトルである。**

> **正則とは、`df` の `d\bar z` 成分を消すことである。**

> **複素解析は、`\bar\partial f` を捨てたから強い。**

> **`\bar\partial f` は、非正則な物理では内部ソースとして戻ってくる。**

> **コーシーの定理は、閉じた複素値1-form `f dz` に対するストークスである。**

> **留数とは、穴に残る `dz/(z-a)` 成分である。**

> **Cauchy核とは、点の値を取り出す特異な測定器である。**

> **複素解析では複素構造が主役であり、Fourier解析以降では複素内積が主役になる。**

表記: [[project-notes/notation-policy|notation-policy]]

---

## 7. 企画としての評価

> **正則性という理想化が何を捨て、何を可能にし、捨てたものがどこで戻るのかを追う本**

本編が「ベクトル解析が隠していたものを暴く本」なら、複素解析編は

> **複素解析が捨てたものを暴く本**

Project Co-Vector Space 上の役割:

- 本編から \(\mathbb R^2\) へ降りる枝
- `dz,d\bar z,\partial,\bar\partial` を導入する枝
- 正則性によって内部項を捨てる枝
- 非正則性を残すことで Green関数・Fourier解析へ接続する枝
- 複素ベクトル空間を通して関数解析・量子力学へ接続する枝
- 最後に `i` を幾何代数の面積要素として回収する枝

---

## See also

- [[project-notes/standard-complex-analysis-coverage|coverage 表]]
- [[project-notes/examples-index|examples-index]]
- [[project-notes/formula-index|formula-index]]
- [[manuscript/README|manuscript 一覧]]
- [[TODO|TODO]]
