# Examples Index

[[project-notes/index|← 索引]] · [[project-notes/design-report|構想]] · 章対応: [[project-notes/standard-complex-analysis-coverage|coverage]] · 公式: [[project-notes/formula-index|formula-index]]

## 序章

Example prompts: \(\int_{\partial D} f\,dz=0\), Cauchy 公式, 留数定理 — 動機として提示。

## Chapter 1: \(\mathbb R^2\) differential forms

Example:
\[
dx=(1\ 0),\qquad dy=(0\ 1),\qquad \omega=P\,dx+Q\,dy
\]
\[
\int_{\partial D}\omega=\iint_D(Q_x-P_y)\,dx\wedge dy
\]

## Chapter 2: Complex numbers as matrices

Example:
\[
1+i \leftrightarrow \begin{pmatrix}1&-1\\1&1\end{pmatrix}
\]
\[
e^{i\theta}=\cos\theta+i\sin\theta
\]

## Chapter 3: Complex vector spaces

Example:
\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad J^2=-I
\]

## Chapter 4: \(dz,d\bar z\)

Example:
\[
v=\begin{pmatrix}3\\4\end{pmatrix}
\]

\[
dz(v)=3+4i
\]

\[
d\bar z(v)=3-4i
\]

## Chapter 5: \(\partial,\bar\partial\)

Examples:

\[
f(z)=z
\]

\[
f_z=1,\qquad f_{\bar z}=0
\]

\[
f(z)=\bar z
\]

\[
f_z=0,\qquad f_{\bar z}=1
\]

\[
f(z)=|z|^2=z\bar z
\]

\[
f_z=\bar z,\qquad f_{\bar z}=z
\]

## Chapter 7: Non-holomorphicity

Example:
\[
f(z)=\bar z
\]

This is maximally anti-holomorphic.

## Chapter 8: \(f dz\)

Example:
\[
f(z)=z
\]

\[
z\,dz=(x+iy)(dx+i\,dy)
\]

Expand into real and imaginary 1-forms.

## Chapter 10: Non-holomorphic fields

Example:
\[
f(z)=\bar z
\]

Compute:

\[
d(\bar z\,dz)
\]

and show the interior term is nonzero.

## Chapter 11: \(dz/z\)

Example:
\[
\frac{dz}{z}=d\log r+i\,d\theta
\]

Compute integral over \(|z|=1\).

## Chapter 12: Residue

Examples:

\[
\frac{dz}{z-a}
\]

\[
\frac{z^2+1}{z(z-1)}dz
\]

## Chapter 13: Cauchy kernel

Example:
\[
f(a)=\frac{1}{2\pi i}\int_{\partial D}\frac{f(z)}{z-a}dz
\]

Use \(f(z)=z^2\) and a circle.

## Chapter 14: Holomorphic physics

Examples:

- Uniform flow
- Point source
- Point vortex
- Complex potential

## Chapter 15: Non-holomorphic physics

Examples:

- Distributed vorticity
- Poisson equation
- Heat source
- \(\bar\partial f=g\)

## Chapter 16: Logarithm

Example:
\[
\log z=\log r+i\theta
\]

One turn changes \(\theta\) by \(2\pi\).

## Chapter 17: Infinity

Example:
\[
w=1/z
\]

\[
dz=-\frac{1}{w^2}dw
\]

## Chapter 18: \(i\)

Example:
\[
I=e_1e_2,\qquad I^2=-1
\]

## See also

- [[project-notes/formula-index|formula-index]]
- [[project-notes/sign-conventions|sign-conventions]]
- [[project-notes/physical-interpretation-guardrails|physical-interpretation-guardrails]] — 第14–15章
- [[project-notes/cauchy-green-check|cauchy-green-check]] — 第10章
- [[manuscript/ch04-dz-dbarz|第4章骨子]]
- [[project-notes/index|依存関係図]]
