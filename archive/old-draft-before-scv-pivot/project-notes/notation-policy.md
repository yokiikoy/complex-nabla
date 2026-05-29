# Notation Policy

[[project-notes/index|← 索引]] · [[project-notes/sign-conventions|sign-conventions]] に従う

## Locked decisions

- **Wedge order in proofs:** \(d\bar z\wedge dz\). The form \(dz\wedge d\bar z\) appears once for contrast (Chapter 5).
- **Wirtinger subscripts:** \(f_z\), \(f_{\bar z}\) after Chapter 5; avoid \(\frac{\partial f}{\partial \bar z}\) in running text.
- **Japanese first:** 正則 / 非正則; append `(holomorphic)` / `(non-holomorphic)` at first occurrence only.
- **1-form:** always 複素値1-form (never 複素1-form).
- **Cauchy kernel:** Cauchy核 in Japanese; `Cauchy kernel` in parentheses at first use.

## Japanese terms

Use:

- 正則
- 非正則
- 複素値1-form
- 測定器
- 内部ソース
- Cauchy核
- 留数
- 複素構造
- 複素内積

Avoid inconsistent alternatives unless explicitly introduced.

## English terms

Use English in parentheses only when useful:

- holomorphic
- non-holomorphic
- complex-valued 1-form
- Cauchy kernel
- Wirtinger derivative
- complex structure
- Hermitian inner product

## Math notation

Use:

\[
\bar\partial
\]

not:

\[
\overline{\partial}
\]

Use:

\[
d\bar z
\]

not:

\[
d\overline z
\]

Use:

\[
f_{\bar z}
\]

not:

\[
\frac{\partial f}{\partial \bar z}
\]

when compactness is helpful.

## Matrix row notation

Use row-vector forms for 1-forms:

\[
dx=(1\ 0)
\]

\[
dy=(0\ 1)
\]

\[
dz=(1\ i)
\]

\[
d\bar z=(1\ -i)
\]

When necessary, clarify that these are measuring devices, not displacement vectors.

## See also

- [[project-notes/sign-conventions|sign-conventions]]
- [[project-notes/formula-index|formula-index]]
- [[manuscript/ch04-dz-dbarz|第4章骨子]]
- [[scripts/README|check_terms.py]] — 本ポリシーを自動検査
- [[project-notes/index|依存関係図]]
