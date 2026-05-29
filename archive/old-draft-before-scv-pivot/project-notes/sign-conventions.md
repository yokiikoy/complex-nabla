# Sign Conventions

[[project-notes/index|← 索引]] · [[README|リポジトリ]] · 根ノート — [[project-notes/cauchy-green-check|cauchy-green-check]] · [[project-notes/formula-index|formula-index]] がここに依存

## Basic coordinates

\[
z=x+iy,\qquad \bar z=x-iy
\]

\[
dz=dx+i\,dy,\qquad d\bar z=dx-i\,dy
\]

## Matrix-row representation

\[
dx=(1\ 0),\qquad dy=(0\ 1)
\]

\[
dz=(1\ i),\qquad d\bar z=(1\ -i)
\]

## Basis change

\[
\begin{pmatrix}
dz\\
d\bar z
\end{pmatrix}
=
\begin{pmatrix}
1&i\\
1&-i
\end{pmatrix}
\begin{pmatrix}
dx\\
dy
\end{pmatrix}
\]

\[
\begin{pmatrix}
dx\\
dy
\end{pmatrix}
=
\frac12
\begin{pmatrix}
1&1\\
-i&i
\end{pmatrix}
\begin{pmatrix}
dz\\
d\bar z
\end{pmatrix}
\]

## Wirtinger derivatives

\[
f_z=\frac12(f_x-i f_y)
\]

\[
f_{\bar z}=\frac12(f_x+i f_y)
\]

\[
df=f_z\,dz+f_{\bar z}\,d\bar z
\]

\[
\partial f=f_z\,dz,\qquad \bar\partial f=f_{\bar z}\,d\bar z
\]

\[
d=\partial+\bar\partial
\]

## Area form

\[
d\bar z\wedge dz=2i\,dx\wedge dy
\]

\[
dz\wedge d\bar z=-2i\,dx\wedge dy
\]

\[
dx\wedge dy=\frac{i}{2}dz\wedge d\bar z
\]

## Preferred manuscript convention (locked)

- **Proofs and Stokes/Cauchy-Green chain:** use \(d\bar z\wedge dz\) (positive factor \(2i\,dx\wedge dy\)).
- **Contrast only:** \(dz\wedge d\bar z\) appears once in Chapter 5 when the two area forms are introduced side by side.
- **Boundary orientation:** \(\partial D\) is counterclockwise (positive) throughout the manuscript.

## Key identity

Check carefully:

\[
d(f\,dz)=df\wedge dz
\]

\[
df=f_zdz+f_{\bar z}d\bar z
\]

\[
d(f\,dz)=f_{\bar z}d\bar z\wedge dz
\]

Since

\[
d\bar z\wedge dz=2i\,dx\wedge dy
\]

we get

\[
d(f\,dz)=2i f_{\bar z}\,dx\wedge dy
\]

Equivalently,

\[
d(f\,dz)=\bar\partial f\wedge dz
\]

under the convention

\[
\bar\partial f=f_{\bar z}d\bar z
\]

## Status

- [x] Signs checked against Cauchy-Green formula — see `cauchy-green-check.md` (verified with \(f(z)=|z|^2\), \(a=0\)).
- [x] Preferred expression: \(d\bar z\wedge dz\) in proofs; \(dz\wedge d\bar z\) once for contrast in Chapter 5.
- [x] Single convention locked for the manuscript.

## See also

- [[project-notes/notation-policy|notation-policy]] — 表記方針
- [[project-notes/cauchy-green-check|cauchy-green-check]] — Cauchy-Green 検算（本規約で検証済み）
- [[project-notes/formula-index|formula-index]] — 中心公式一覧
- [[project-notes/examples-index|examples-index]] — 第4–5章の代表例
- [[manuscript/ch04-dz-dbarz|第4章骨子]]
- [[project-notes/index|依存関係図]]
