---
type: Claim
title: "12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор"
description: "На квадратной грани O_2(3) выполняются точное l1-тождество |C(A)| + |S(A)| = 128 и целочисленный пифагоров ротатор (A9)."
status: stable
tags: [claim, theorem, a9, cauchy-riemann, holonomy, dqm]
domain: electrodynamics
sort: M|T
osn_kind: Theorem
wikidata: "Q622741"
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/12a-a10-flux-quantization.md
lean_ref: "lean/MtCarrier/FaceAlgebra.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 12c. Теорема $A_9$: дискретные условия Коши–Римана

## Утверждение

На квадратной грани оболочки $O_2(3)$ со стороной квадранта $Q_\square = 128$ выполняются дискретные соотношения Коши–Римана в виде точного целочисленного ротатора ($A_9$).

## Доказательство (`TextProof`)

1. В `FaceAlgebra.lean` для всех целочисленных фаз $A \in \mathbb{Z}$ без тригонометрических приближений выполняются $\ell_1$-тождество грани и постоянство пифагоровой нормы:

    $$
    |C(A)| + |S(A)| = 128, \qquad C(A)^2 + S(A)^2 = \text{const}.
    $$

2. Сопряжённые компоненты $(C, S)$ удовлетворяют дискретным разностным тождествам на решётке граней $O_2(3)$, переходящим в классические условия Коши–Римана в макропределе.
