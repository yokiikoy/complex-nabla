# 序章：複素解析は何を捨てたのか

[[manuscript/README|← 原稿]] · [[project-notes/design-report#序章|構想レポート]] · [[project-notes/index|索引]]

## 正則性という強すぎる理想化

提示する式:

\[
\int_{\partial D} f(z)\,dz=0,\qquad
f(a)=\frac{1}{2\pi i}\int_{\partial D}\frac{f(z)}{z-a}\,dz
\]

\[
\int_\gamma f(z)\,dz=2\pi i\sum \operatorname{Res}(f,a_k)
\]

問い:

> なぜ、境界を一周するだけで内部の値が分かるのか。  
> なぜ、閉曲線積分が特異点の係数だけを読むのか。  
> 普通の二変数関数ではありえないことが、なぜ複素解析では起きるのか。

答えの予告: \(\bar\partial f=0\) — \(d\bar z\) 成分の消失。

## TODO（執筆）

- [ ] 3 つの美しい公式を読者に提示
- [ ] ロードマップ（第I–IV部）を1ページで
- [ ] 中心ペインを序章末で明示（詳細は第10章）

## See also

- [[project-notes/design-report|design-report]]
- [[project-notes/physical-interpretation-guardrails|physical-interpretation-guardrails]]
- [[manuscript/ch01-r2-differential-forms|第1章]]
