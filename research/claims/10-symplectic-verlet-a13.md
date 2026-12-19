---
type: Claim
title: "10. Теорема A13: единственность двухшагового симплектического закона Верле"
description: "Сдвиговая инвариантность циферблата Z_512 (alpha + beta = 1) и сохранение фазового объёма на Z_512^2 (det = -beta = 1) однозначно фиксируют коэффициенты (alpha, beta) = (2, -1) и обратимость шага (A13)."
status: stable
tags: [claim, theorem, a13, verlet, symplectic, reversibility, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
wikidata: "Q2984997"
depends_on:
  - claims/02c-reversible-two-step-evolution.md
  - claims/04a-z512-phase-ring.md
  - claims/09a-a5-vacuum-floor.md
  - claims/09b-a3-unitarity.md
  - claims/09c-a4-spinor-coherence.md
lean_ref: "lean/MtCarrier/PolarVerletParabola.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:00:00Z"
---

# 10. Теорема $A_{13}$: единственность шага Верле

## Утверждение

Двухтактовая рекурсия $(q, p) \mapsto (\alpha q + \beta p + \Phi, q)$ на $\mathbb{Z}_{512}^2$ обратима и сохраняет фазовый объём тогда и только тогда, когда $(\alpha, \beta) = (2, -1)$ ($A_{13}$).
