---
type: Claim
title: "11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096"
description: "Из 6-битной мантиссы K_P = 64 и сохранения полярных амплитуд следует потолок плотности rho_q = mu_0^2 + mu_1^2 <= 4096 (A7)."
status: stable
tags: [claim, theorem, a7, density-ceiling, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/09b-a3-unitarity.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 11a. Теорема $A_7$: потолок плотности четверть-диска

## Утверждение

Полярная плотность состояния в ячейке ограничена сверху потолком четверть-диска $\rho_q \le K_P^2 = 4096$ ($A_7$).

## Доказательство (`TextProof`)

1. Из разбиения $9$-битного регистра ($3 + 6$ бит, [04](04a-z512-phase-ring.md)) дробная мантисса амплитуды ограничена $K_P = 2^6 = 64$.
2. По [09b](09b-a3-unitarity.md) амплитуды $\mu_c$ сохраняются при эволюции, поэтому потолок четверть-диска инвариантен во времени:

    $$
    \rho_q = \mu_0^2 + \mu_1^2 \le K_P^2 = 4096.
    $$
