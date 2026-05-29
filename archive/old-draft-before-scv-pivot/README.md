# Archive: 18-chapter draft (before SCV pivot)

**退避日:** 2026-05-28  
**Git ブランチ:** `backup-before-scv-pivot`（コミット `804d909`）

## 内容

| パス | 説明 |
|---|---|
| `manuscript/` | 旧18章構成の原稿（第I–IV部、ch00–ch18） |
| `project-notes/` | 旧 `design-report.md` ほか設計ノート一式 |
| `data/` | 旧章番号向け YAML インデックス |
| `README.md`, `TODO.md` | ピボット直前のリポジトリメタ |

## 新方針との関係

2026 年の SCV ピボット以降、本書の中心ペインは

> 一変数複素解析 → 多変数複素解析への文法的橋渡し

に移った。canonical 設計文書は `project-notes/concept.md` を参照。

旧稿のうち**再利用候補**（符号規約・検算・一変数章の段落）は、新12章へ写す際にこのアーカイブを参照する。削除ではなく退避。

## 旧18章 → 新12章（対応の目安）

| 旧 | 新（目安） |
|---|---|
| ch02–05, 一部 ch01 | 新 ch01（複素数と $dz$） |
| ch06–07 | 新 ch02（正則） |
| ch08 | 新 ch03（複素積分） |
| ch09–10 | 新 ch04, ch11（Cauchy / Cauchy-Green） |
| ch11–12, ch16 | 新 ch05（穴と留数） |
| ch13 | 新 ch06（Cauchy核） |
| ch14–15, ch18 | 新 ch11–12 |
| ch17 | 新 ch10 または ch12（無限遠・大域） |
| ch01（$\mathbb R^2$ 全章） | 本編参照；新 ch01 冒頭で短く接続 |
