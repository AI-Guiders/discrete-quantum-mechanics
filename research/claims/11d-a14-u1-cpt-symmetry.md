---
type: Claim
title: "11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия"
description: "Глобальный фазовый сдвиг сохраняет разности фаз, а чётность C(a), нечётность S(a) и инволюция Верле обеспечивают C/P/T-симметрию (A14)."
status: stable
tags: [claim, theorem, a14, u1, cpt, symmetry, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
wikidata: "Q260060"
depends_on:
  - claims/09c-a4-spinor-coherence.md
  - claims/10-symplectic-verlet-a13.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 11d. Теорема $A_{14}$: калибровочная $U(1)$-инвариантность и $C/P/T$-симметрия

## Утверждение

Динамика на $O_2(3) \times \mathbb{Z}_{512}$ обладает глобальной калибровочной $U(1)$-инвариантностью и дискретной $C/P/T$-симметрией ($A_{14}$).

## Доказательство (`TextProof`)

1. Глобальный сдвиг фаз $\varphi \mapsto \varphi + c \pmod{512}$ оставляет разности фаз инвариантными (`a14_u1_global_phase_shift_invariance`), задавая $U(1)$-симметрию.
2. Чётность и нечётность проекций грани $C(-a) = C(a)$, $S(-a) = -S(a)$ (`projC_even_projS_odd_interior`) вместе с точной обратимостью закона Верле [10](10-symplectic-verlet-a13.md) обеспечивают $C/P/T$-симметрию.
