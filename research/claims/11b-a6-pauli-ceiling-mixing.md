---
type: Claim
title: "11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание"
description: "Направленный фазовый сдвиг на Z_512 ограничен полупериодом Паули |Phi| <= 256, а сверхпороговые шаги вызывают обратимое перемешивание (A6)."
status: stable
tags: [claim, theorem, a6, pauli-ceiling, mixing, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/10-symplectic-verlet-a13.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 11b. Теорема $A_6$: полупериод насыщения $256$ и фазовое перемешивание

## Утверждение

На кольце $\mathbb{Z}_{512}$ направленный фазовый сдвиг ограничен полупериодом $\Phi_{\mathrm{Pauli}}(3) = 256$, выше которого наступает фазовое перемешивание при сохранении обратимости ($A_6$).

## Доказательство (`TextProof`)

1. На циклическом кольце длины $512$ старший бит ($2^8 = 256$) задаёт знак направленного сдвига со знаком:

    $$
    |\Phi| \le \Phi_{\mathrm{Pauli}}(3) = 256.
    $$

2. В связке с обратимым шагом Верле [10](10-symplectic-verlet-a13.md) сверхпороговые сдвиги закручивают фазу по всему кольцу $\mathbb{Z}_{512}$, порождая обратимое фазовое перемешивание без потери информации (`a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41`).
