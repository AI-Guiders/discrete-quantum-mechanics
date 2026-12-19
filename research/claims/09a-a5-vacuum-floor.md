---
type: Claim
title: "09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца"
description: "На квадратной грани с полупериодом Q = 128 норма 128*mu не вырождается в ноль тогда и только тогда, когда mu >= 1 (A5)."
status: stable
tags: [claim, theorem, a5, vacuum-floor, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/04b-vacuum-quantum-mu-vac.md
  - definitions/cuboctahedron-o2-3.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 09a. Теорема $A_5$: вакуумный пол $\mu \ge 1$

## Утверждение

На квадратной грани со стороной квадранта $Q_\square = 128$ $512$ фаз кольца $\mathbb{Z}_{512}$ не схлопываются в ноль тогда и только тогда, когда амплитуда удовлетворяет условию вакуумного пола $\mu \ge 1$ ($A_5$).

## Доказательство (`TextProof`)

1. На квадратной грани выполняется точное $\ell_1$-тождество $|C(\varphi)| + |S(\varphi)| = 128$.
2. Следовательно, $\ell_1$-норма вектора грани равна $\mu\bigl(|C(\varphi)| + |S(\varphi)|\bigr) = 128\mu$, что строго положительно в $\mathbb{Z}_{\ge 0}$ тогда и только тогда, когда (`a5_vacuum_floor_from_ring_visibility_and_iv263`):

    $$
    \mu \ge 1.
    $$
