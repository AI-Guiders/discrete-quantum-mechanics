---
type: Proof
title: "Текстовое доказательство полупериода Паули A6 (256 тиков)"
description: "Ограничение направленного сдвига старшим битом Z_512 (|Phi| <= 256) и обратимое перемешивание с шагом Верле."
status: stable
tags: [proof, text-proof, a6, pauli-ceiling, mixing, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/11b-a6-pauli-ceiling-mixing.md"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T02:40:00Z"
---

# Текстовое доказательство полупериода Паули $A_6$

1. На циклическом кольце длины $512$ старший бит ($2^8 = 256$) задаёт границу направленного сдвига со знаком:

    $$
    |\Phi| \le \Phi_{\mathrm{Pauli}}(3) = 256.
    $$

2. В связке с обратимым шагом Верле [10](../claims/10-symplectic-verlet-a13.md) сверхпороговые сдвиги закручивают фазу по всему кольцу $\mathbb{Z}_{512}$, порождая обратимое фазовое перемешивание без потери информации.
