---
type: Proof
title: "Текстовое доказательство единственности начального вектора IV(3) = 263"
description: "Разложение 263 = 256 + 7, согласованное с полуоборотом Паули Phi_Pauli = 256, 13-узловым ядром и вакуумным квантом mu_vac = 1."
status: stable
tags: [proof, text-proof, a15, iv263, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
proof_kind: TextProof
proves: "claims/08c-a15-iv263-seed.md"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:30:00Z"
---

# Текстовое доказательство единственности $\mathrm{IV}(3) = 263$

1. В $9$-битном пространстве Каталана $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) старший бит задаёт полуоборот Паули $\Phi_{\mathrm{Pauli}} = 256$, а $7$-узловая нечётность границы ($13 - 6 = 7$ или маска октантов $\mathrm{mask}_8 = 7 = \mathtt{00000111}_2$) фиксирует младшую часть.
2. Единственное разложение, согласованное с вакуумным квантом $\mu_{\mathrm{vac}} = 1$ ([04b](../claims/04b-vacuum-quantum-mu-vac.md)) и $13$-узловым ядром ([08b](../claims/08b-a2-locality.md)), даёт нечётный начальный вектор:

    $$
    \mathrm{IV}(3) = 263 = 256 + 7, \qquad 263 \bmod 2 = 1.
    $$
