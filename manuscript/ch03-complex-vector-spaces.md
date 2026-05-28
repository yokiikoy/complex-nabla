# 第3章 複素ベクトル空間とは何か — 行列の中に \(i\) を入れるということ

[[manuscript/README|← 原稿]] · [[project-notes/design-report#第3章|構想]] · [[project-notes/index|索引]]

## 核心

\[
\mathbb C^n\cong\mathbb R^{2n},\qquad J^2=-I
\]

複素線形写像（実表示）: \(A_{\mathbb R}J=JA_{\mathbb R}\)。

\[
A=B+iC \quad\Rightarrow\quad
A_{\mathbb R}=\begin{pmatrix}B&-C\\ C&B\end{pmatrix}
\]

複素内積 \(\langle f,g\rangle=\int \bar f g\) は Fourier・量子力学への伏線（本章では副次）。

## 次の問い

> では、`dx,dy` という実の測定器は、複素値測定器としてどう束ねられるのか。

## TODO（執筆）

- [ ] \(J\) の幾何的意味
- [ ] 第4章 \(dz=(1\ i)\) への橋渡し

## See also

- [[manuscript/ch04-dz-dbarz|第4章]]
- [[data/concepts.yaml]] — complex_structure
