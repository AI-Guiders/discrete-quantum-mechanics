---
type: Proof
title: "Текстовое доказательство потолка плотности четверть-диска A7"
description: "Ограничение 6-битной мантиссы K_P = 64 и сохранение амплитуд mu_c фиксируют rho_q <= 4096."
status: stable
tags: [proof, text-proof, a7, density-ceiling, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/11a-a7-density-ceiling.md"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T02:40:00Z"
---

# Текстовое доказательство потолка плотности $A_7$

1. Из разбиения $9$-битного регистра ($3 + 6$ бит, [04a](../claims/04a-z512-phase-ring.md)) дробная мантисса амплитуды ограничена $K_P = 2^6 = 64$.
2. По [09b](../claims/09b-a3-unitarity.md) амплитуды $\mu_c$ сохраняются при эволюции, поэтому потолок четверть-диска инвариантен во времени:

    $$
    \rho_q = \mu_0^2 + \mu_1^2 \le K_P^2 = 4096.
    $$
