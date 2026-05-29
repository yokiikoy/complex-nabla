# Physical Interpretation Guardrails

[[project-notes/index|← 索引]] · 依存: [[project-notes/sign-conventions|sign-conventions]] · [[project-notes/cauchy-green-check|cauchy-green-check]]

## Core idea

本書では、正則性を

\[
\bar\partial f=0
\]

すなわち \(df\) の \(d\bar z\) 成分を消すこととして読む。

物理的には、典型的な文脈において、これは領域内部に分布した源・渦・非等角な歪みを持たない理想場として読める。

## Important caution

ただし、これはすべての物理系において

\[
\bar\partial f
\]

がそのまま「源」「渦」「歪み」のいずれか一つを意味する、という主張ではない。

どの量を複素関数 \(f\) として表すか、どの1-formを積分するかによって、物理的意味は変わる。

## Safe phrasing

使ってよい表現：

- 「典型的な2次元ポテンシャル流や静電場では、そのように読める」
- 「領域内部のソース項を消した理想化として読める」
- 「正則性は、場の局所的な自由度を大きく制限する」
- 「非正則性は、内部項として戻ってくる」

避けるべき表現：

- 「正則性はすべての源を消す」
- 「\(\bar\partial f\) は常に渦度である」
- 「非正則性とは物理的に必ず散逸である」
- 「現実の物理はすべて非正則である」

## Preferred thesis

\[
d(fdz)=\bar\partial f\wedge dz
\]

したがって、正則なら \(f dz\) は閉じる。

非正則なら、\(\bar\partial f\) が境界積分に対する内部項として現れる。

これを本書では、

> 複素解析が捨てたものは、非正則な物理では内部ソースとして戻ってくる。

と表現する。

## Placement (locked)

| 場所 | 言い方 |
|---|---|
| 第6–9章 | Safe phrasing のみ（「典型的な2次元ポテンシャル流・静電場では…」） |
| 第10章末 | Preferred thesis の引用ブロックを1回 |
| 第14–15章 | 例ごとに \(f\) の取り方を明示；キャッチコピーは第15章冒頭で再掲可 |
| 本文一般 | 「\(\bar\partial f\)＝渦度」「正則性はすべての源を消す」は使わない |

## See also

- [[project-notes/design-report|構想レポート]]
- [[project-notes/sign-conventions|sign-conventions]] — \(d(f\,dz)=\bar\partial f\wedge dz\)
- [[project-notes/cauchy-green-check|cauchy-green-check]] — 内部項の式
- [[project-notes/formula-index|formula-index]]
- [[project-notes/examples-index|examples-index]] — 第14–15章の物理例
- [[project-notes/standard-complex-analysis-coverage|standard-complex-analysis-coverage]] — 第14–15章
- [[project-notes/index|依存関係図]]
