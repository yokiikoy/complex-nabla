# ノート索引（Vault Map）

[[project-notes/design-report|構想レポート]] · [[project-notes/operations|運用ガイド]] · [[README|← リポジトリ概要]] · [[TODO|TODO]]

**日常の回し方:** [[project-notes/operations|operations]] · **設計:** [[project-notes/concept|concept]]

機械可読データ: `data/concepts.yaml`, `data/formulas.yaml`, `data/examples.yaml`, `data/standard-topics.yaml`

---

## 依存関係（全体）

```mermaid
flowchart TB
  README["README.md"]
  TODO["TODO.md"]

  subgraph notes["project-notes/"]
    IDX["index.md"]
    SIGN["sign-conventions.md"]
    NOTA["notation-policy.md"]
    CG["cauchy-green-check.md"]
    PHYS["physical-interpretation-guardrails.md"]
    FORM["formula-index.md"]
    EXAM["examples-index.md"]
    COV["standard-complex-analysis-coverage.md"]
    MCP["mcp-plan.md"]
    CONCEPT["concept.md"]
    DESIGN["design-report.md (legacy)"]
    MCPST["mcp-status.md"]
    OPS["operations.md"]
  end

  subgraph ms["manuscript/"]
    MSREADME["README.md"]
    CH04["ch04-dz-dbarz.md"]
  end

  subgraph scr["scripts/"]
    SCRREADME["README.md"]
  end

  README --> IDX
  README --> OPS
  README --> TODO
  TODO --> OPS
  README --> DESIGN
  IDX --> DESIGN
  DESIGN --> MSREADME
  README --> SCRREADME

  TODO --> SIGN
  TODO --> CG
  TODO --> SCRREADME

  IDX --> SIGN
  IDX --> OPS
  IDX --> NOTA
  IDX --> CG
  IDX --> PHYS
  IDX --> FORM
  IDX --> EXAM
  IDX --> COV
  IDX --> MCP
  IDX --> MCPST
  MCP --> MCPST

  SIGN --> CG
  SIGN --> FORM
  SIGN --> NOTA
  SIGN --> PHYS
  SIGN --> CH04

  NOTA --> CH04
  CG --> PHYS
  CG --> FORM
  FORM --> EXAM
  COV --> EXAM
  COV --> MSREADME
  EXAM --> CH04
  OPS --> IDX
  OPS --> SCRREADME
  MCP --> SCRREADME

  MSREADME --> CH04
  SCRREADME --> NOTA
  SCRREADME --> SIGN
  SCRREADME --> FORM
```

---

## 依存関係（project-notes 詳細）

符号・表記の **根** は [[project-notes/sign-conventions|sign-conventions]]。そこから Cauchy-Green・公式索引・物理解釈へ枝分かれする。

```mermaid
flowchart LR
  SIGN["sign-conventions"]

  SIGN --> NOTA["notation-policy"]
  SIGN --> CG["cauchy-green-check"]
  SIGN --> FORM["formula-index"]

  CG --> PHYS["physical-interpretation-guardrails"]
  CG --> FORM

  FORM --> EXAM["examples-index"]
  COV["standard-complex-analysis-coverage"] --> EXAM

  NOTA -.->|表記チェック| SCR["scripts/check_terms.py"]
  FORM -.->|公式出現| SCR2["scripts/check_formulas.py"]
  SIGN -.->|LaTeX| SCR3["scripts/check_latex_delimiters.py"]
```

---

## 執筆フロー（推奨順）

```mermaid
flowchart TD
  A["1. sign-conventions"] --> B["2. notation-policy"]
  B --> C["3. formula-index / examples-index"]
  A --> D["4. cauchy-green-check"]
  D --> E["5. physical-interpretation-guardrails"]
  C --> F["6. manuscript 章執筆"]
  E --> F
  COV["standard-complex-analysis-coverage"] --> F
  F --> G["7. scripts で検査"]
  G --> H["8. build_preview.sh"]
```

---

## ノート一覧

| ノート | 役割 |
|---|---|
| [[project-notes/design-report]] | **構想レポート**（canonical 設計） |
| [[project-notes/operations]] | **運用ガイド** |
| [[project-notes/sign-conventions]] | 符号規約（根） |
| [[project-notes/notation-policy]] | 表記方針 |
| [[project-notes/cauchy-green-check]] | Cauchy-Green 検算 |
| [[project-notes/physical-interpretation-guardrails]] | 物理解釈ガードレール |
| [[project-notes/formula-index]] | 中心公式索引 |
| [[project-notes/examples-index]] | 章別代表例 |
| [[project-notes/standard-complex-analysis-coverage]] | 標準複素解析との対応表 |
| [[project-notes/mcp-plan]] | MCP 導入計画 |
| [[project-notes/mcp-status]] | **MCP 現状（Status）** |
| [[manuscript/ch04-dz-dbarz]] | 第4章骨子 |
| [[scripts/README]] | チェックスクリプト |

---

## See also

- [[project-notes/operations|運用ガイド]]
- [[README]]
- [[TODO]]
- [[manuscript/README|manuscript]]
