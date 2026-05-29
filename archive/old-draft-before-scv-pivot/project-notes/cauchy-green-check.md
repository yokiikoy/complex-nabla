# Cauchy-Green Formula Check

[[project-notes/index|← 索引]] · 依存: [[project-notes/sign-conventions|sign-conventions]]

## Purpose

本書では、非正則性を中心ペインにする。

そのため、

\[
\bar\partial f\neq0
\]

のとき、境界項に加えて内部項が現れることを正確に扱う必要がある。

## Locked conventions

- Wirtinger: \(f_{\bar z}=\frac12(f_x+i f_y)\), \(\bar\partial f=f_{\bar z}\,d\bar z\).
- Area form in proofs: \(d\bar z\wedge dz=2i\,dx\wedge dy\).
- Boundary orientation: \(\partial D\) counterclockwise (positive).

## Basic identity

Using the convention

\[
dz=dx+i\,dy,\qquad d\bar z=dx-i\,dy
\]

we have

\[
d(fdz)=f_{\bar z}d\bar z\wedge dz
\]

and

\[
d\bar z\wedge dz=2i\,dx\wedge dy
\]

so

\[
d(fdz)=2i f_{\bar z}\,dx\wedge dy
\]

By Stokes,

\[
\int_{\partial D} f\,dz
=
\iint_D d(fdz)
=
2i\iint_D f_{\bar z}\,dx\,dy
\]

## Cauchy-Green formula (locked)

Under the conventions above, with \(\partial D\) counterclockwise:

\[
f(a)
=
\frac{1}{2\pi i}\int_{\partial D}\frac{f(z)}{z-a}\,dz
-
\frac{1}{\pi}\iint_D
\frac{f_{\bar z}(z)}{z-a}\,dx\,dy
\]

## Verification: \(f(z)=|z|^2=z\bar z\) on the unit disk, \(a=0\)

Here \(f_{\bar z}=z\) and \(f(0)=0\).

**Boundary term.** On \(|z|=1\), \(|z|^2/z=\bar z\). Hence

\[
\frac{1}{2\pi i}\oint_{|z|=1}\bar z\,dz
=
\frac{1}{2\pi i}\int_0^{2\pi} i\,d\theta
=1.
\]

**Interior term.**

\[
-\frac{1}{\pi}\iint_{|z|<1}\frac{z}{z}\,dx\,dy
=
-\frac{1}{\pi}\cdot\pi
=-1.
\]

**Sum:** \(1+(-1)=0=f(0)\). The coefficient \(-1/\pi\) and orientation are consistent.

## Verification: \(f(z)=\bar z\) on the unit disk, \(a=0\)

Here \(f_{\bar z}=1\) and \(f(0)=0\). Both terms vanish separately:

\[
\frac{1}{2\pi i}\oint_{|z|=1}\frac{\bar z}{z}\,dz
=
\frac{1}{2\pi i}\oint_{|z|=1}\frac{1}{z^2}\,dz
=0,
\]

\[
-\frac{1}{\pi}\iint_{|z|<1}\frac{1}{z}\,dx\,dy
=
-\frac{1}{\pi}\int_0^{2\pi}\int_0^1 e^{-i\theta}\,dr\,d\theta
=0.
\]

This is a useful sanity check for \(f_{\bar z}\neq0\) with a zero interior value, but \(|z|^2\) is the better test for the \(-1/\pi\) coefficient.

## Interpretation

正則なら、

\[
f_{\bar z}=0
\]

なので内部項は消える。

非正則なら、内部項が残る。

Thus:

> Boundary values alone determine the interior only after the \(\bar\partial f\) term has been removed.

## TODO

- [x] Verify the exact sign under the chosen orientation (counterclockwise).
- [x] Verify the coefficient \(-1/\pi\) (via \(f(z)=|z|^2\)).
- [ ] Decide how much of the proof belongs in the main text.
- [x] Prepare a simple example with \(f(z)=\bar z\) (and the primary check \(f(z)=|z|^2\)).

## See also

- [[project-notes/sign-conventions|sign-conventions]] — 楔積・向きの確定規約
- [[project-notes/physical-interpretation-guardrails|physical-interpretation-guardrails]] — 内部項の物理解釈
- [[project-notes/formula-index|formula-index]] — Cauchy-Green / \(d(f\,dz)\) エントリ
- [[project-notes/examples-index|examples-index]] — 第10章 \(f(z)=\bar z\)
- [[project-notes/index|依存関係図]]
