---
type: Claim
title: "11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга"
description: "Фазовый бюджет 13-узлового ядра (533 = 13 * 41) задаёт порог дискретности 41, ниже которого эволюция бездиссипативна (A8)."
status: stable
tags: [claim, theorem, a8, heisenberg, deadband-41, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/11b-a6-pauli-ceiling-mixing.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 11c. Теорема $A_8$: порог дискретности $41$ и мёртвая зона Гейзенберга

## Утверждение

Полный фазовый бюджет $13$-узлового ядра $B_1(3)$ задаёт целочисленный порог дискретности $\Delta\varphi_{\mathrm{disc}}(3) = 41$: движение с $|\Phi| < 41$ бездиссипативно, а при $|\Phi| \ge 41$ реализуется линейный макропредел ($A_8$).

## Доказательство (`TextProof`)

1. Сумма ёмкости кольца, размера локального ядра и октантного веса ($512 + 13 + 8 = 533$) делится на $N_\phi(3) = 13$ без остатка (`a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41`):

    $$
    \Delta\varphi_{\mathrm{disc}}(3) = \frac{533}{13} = 41, \qquad \Phi = 0 \;\lor\; |\Phi| \ge 41.
    $$

2. Подпороговые флуктуации ($|\Phi| < 41$) не пересекают затвор дискретности ($\widehat{n}_E = 0$), обеспечивая бездиссипативную мёртвую зону, тогда как сверхпороговые сдвиги дают линейную макродинамику.
