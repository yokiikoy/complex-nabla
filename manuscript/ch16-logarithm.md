---
title: 第16章：$\log z$ とは何か —— 枝切りと多価性
series: complex-nabla
chapter: 16
order: 160
assumes:
  - dz_over_z
introduces:
  complex_logarithm:
    from: definition
    to: computation
  branch_cut:
    from: intuition
    to: computation
previews:
  infinity:
    max_level: question
---

# 第16章：$\log z$ とは何か —— 枝切りと多価性

### §16.0 $dz/z$ の原函数

　第11章：$z\neq 0$ で

$$
\frac{dz}{z}=d(\log r)+i\,d\theta,\qquad d\!\left(\frac{dz}{z}\right)=0.
$$

　自然な原函数候補は

$$
\log z=\log r+i\,\theta
$$

である。しかし $\theta$ は $2\pi$ の整数倍だけ異なる値を取りうる——<strong>一価関数ではない</strong>。本章は、この多価性を正面から扱う。

---

### §16.1 極形式での $\log z$

　$z=re^{i\theta}$（$r>0$）で

$$
\log z=\log r+i\,\theta.
$$

　実部 $\log r$ は一価。虚部 $\theta$ は<strong>引数</strong>（argument）$\arg z$ と同一視されるが、$\arg z$ 自体が多価：

$$
\arg z=\theta+2\pi k,\qquad k\in\mathbb Z.
$$

　したがって $\log z$ も

$$
\log z=\log r+i(\theta+2\pi k)
$$

の無数の枝（branch）を持つ。

---

### §16.2 枝切り（branch cut）

　平面から半直線（典型：負の実軸 $(-\infty,0]$）を除いた開領域 $U$ 上で、$\theta\in(-\pi,\pi]$ と<strong>連続的に</strong>選べば、$\log z$ は $U$ 上で単値正則な関数になる——<strong>主値枝</strong>（principal branch）。

　枝切り上では $\log z$ は不連続（ジャンプ）。原点を除く閉曲線が枝切りを横切ると、$\log z$ の値は $2\pi i$ の整数倍だけ変化しうる。

> <strong>注</strong>（第14章との接続）  
> 点源ポテンシャル $F=\dfrac{Q}{2\pi}\log z$ は、枝を選ばないと一値にならない。物理では枝切りを「障害物の後ろ」などに置いて流れを定義する。

---

### §16.3 一周で $\theta$ が $2\pi$ 増える

　単位円 $|z|=1$ を反時計回りに一周。連続な $\theta(t)$ は $0\to 2\pi$ となる。$\log z$ の虚部は $2\pi i$ 増加——第11章の

$$
\oint_{|z|=1}\frac{dz}{z}=2\pi i
$$

と一致：原函数 $\log z$ が一週で $2\pi i$ だけ増えるから、閉路積分 $=\Delta(\log z)$ が非零になる。

　言い換え：<strong>局所</strong>では $dz/z=d(\log z)$ だが、<strong>大域</strong>では単値な $\log z$ が存在しない領域（穴付き）がある——第11章「閉じているが完全でない」の原函数版である。

---

### §16.4 複素べき $z^\alpha$ の予告

　$z^\alpha=e^{\alpha\log z}$ も枝に依存する。非整数 $\alpha$ では枝切りが必要。本書では詳細を割愛するが、多価性の構造は $\log z$ と同型である。

---

### §16.5 本章のまとめ

* $\log z=\log r+i\theta$（多価）
* 枝切りで単値正則枝を選ぶ
* 一周 $\Rightarrow$ $\log z$ は $2\pi i$ 増加 $\Leftrightarrow$ $\oint dz/z=2\pi i$
* 第14章の $\log z$ ポテンシャルは大域的には枝の選択が要る

> <strong>次の問い</strong>（第17章への橋）  
> 原点の「穴」は、逆写像 $w=1/z$ で<strong>無限遠</strong>に移る。  
> リーマン球・コンパクト化へ。

---

<!-- examples-index ch16_log_branch と同期 -->
