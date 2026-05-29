# Formula Index

[[project-notes/index|← 索引]] · 依存: [[project-notes/sign-conventions|sign-conventions]] · 章対応: [[project-notes/standard-complex-analysis-coverage|coverage]]

## \(dz=(1\ i)\)

Formula:
\[
dz=dx+i\,dy=(1\ i)
\]

Meaning:
\(\mathbb R^2\) の変位を複素数として読む測定器。

First used in:
Chapter 4.

Risk:
複素行ベクトルであり、実行ベクトルではない。Chapter 3 の複素ベクトル空間の説明が必要。

---

## \(d\bar z=(1\ -i)\)

Formula:
\[
d\bar z=dx-i\,dy=(1\ -i)
\]

Meaning:
共役座標方向の複素値1-form。

First used in:
Chapter 4.

Risk:
\(dz\) との符号対称性を崩さないこと。

---

## \(f_z=\frac12(f_x-i f_y)\)

Formula:
\[
f_z=\frac12(f_x-i f_y),\qquad f_{\bar z}=\frac12(f_x+i f_y)
\]

Meaning:
Wirtinger 微分。\(df=f_z dz+f_{\bar z}d\bar z\) の係数。

First used in:
Chapter 5.

Risk:
\(f_x,f_y\) との符号。教科書によって \(\partial/\bar\partial\) の定義が逆の文献あり。

---

## \(d=\partial+\bar\partial\)

Formula:
\[
\partial f=f_z\,dz,\qquad \bar\partial f=f_{\bar z}\,d\bar z,\qquad d=\partial+\bar\partial
\]

Meaning:
外微分を複素座標の \(dz,d\bar z\) 成分に分割。

First used in:
Chapter 5.

Risk:
\(\partial\) を holomorphic derivative だけに使う文献との混同。

---

## \(d\bar z\wedge dz=2i\,dx\wedge dy\)

Formula:
\[
d\bar z\wedge dz=2i\,dx\wedge dy,\qquad dz\wedge d\bar z=-2i\,dx\wedge dy
\]

Meaning:
面積形式と複素2-form の対応。

First used in:
Chapter 5–6.

Risk:
楔積の順序で符号が反転。本文ではどちらか一方を優先表記に固定する。

---

## \(d(fdz)=\bar\partial f\wedge dz\)

Formula:
\[
d(f\,dz)=\bar\partial f\wedge dz
\]

Meaning:
正則性が \(f dz\) の閉性を生む中心式。

First used in:
Chapter 8.

Risk:
符号規約に注意。

---

## Cauchy-Green interior term

Formula:
\[
f(a)=\frac{1}{2\pi i}\int_{\partial D}\frac{f(z)}{z-a}\,dz-\frac{1}{\pi}\iint_D\frac{f_{\bar z}(z)}{z-a}\,dx\,dy
\]

Meaning:
非正則性 \(\bar\partial f\neq0\) のとき、境界値だけでは内部が決まらない補正項。

First used in:
Chapter 10.

Risk:
向き・定数 \(-1/\pi\)・核 \((z-a)^{-1}\) の規約を `cauchy-green-check.md` と一致させる。

---

## \(dz/z=d\log r+i\,d\theta\)

Formula:
\[
\frac{dz}{z}=d\log r+i\,d\theta
\]

Meaning:
原点まわりの閉形式だが大域的には正確な原関数を持たない。

First used in:
Chapter 11.

Risk:
\(\theta\) の枝。単位円積分で \(2\pi i\) になる向きの確認。

---

## Residue as coefficient of \(dz/(z-a)\)

Formula:
\[
\operatorname{Res}_{z=a}\omega=\text{coefficient of }\frac{dz}{z-a}\text{ in local expansion}
\]

Meaning:
特異1-form の局所展開から留数を読む。

First used in:
Chapter 12.

Risk:
\(dz/(z-a)\) と \((z-a)^{-1}dz\) の表記統一。

---

## Cauchy kernel

Formula:
\[
K_a(z)=\frac{1}{2\pi i}\frac{dz}{z-a}
\]

Meaning:
正則関数の再現核。Taylor 展開・剛性定理の起点。

First used in:
Chapter 13.

Risk:
\(2\pi i\) の位置。物理章との定数整合。

## See also

- [[project-notes/sign-conventions|sign-conventions]]
- [[project-notes/cauchy-green-check|cauchy-green-check]]
- [[project-notes/examples-index|examples-index]]
- [[project-notes/notation-policy|notation-policy]]
- [[manuscript/ch04-dz-dbarz|第4章骨子]]
- [[project-notes/index|依存関係図]]
