---
type: Claim
title: "22b. Ядерные магические оболочки и остров стабильности N = 184"
description: "Магические числа ядра задаются тетраэдрической и спин-орбитальной кубооктаэдрической ветвями, а двухсферный урановый переход даёт N_island = 2 * S_3(3) = 184."
status: stable
tags: [claim, theorem, chemistry, nuclear-physics, magic-numbers, island-of-stability, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/04b-vacuum-quantum-mu-vac.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/22a-periodic-shells-and-noble-gases.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T16:00:00Z"
---

# 22b. Ядерные магические оболочки и остров стабильности $N_{\mathrm{island}} = 184$

## Утверждение

1. Низшие ($m = 1, 2, 3$) и высшие ($k = 4, 5, 6, 7$) ядерные магические числа задаются двумя полиномиальными ветвями носителя $O_2(3)$:

    $$
    M_{\mathrm{magic}}^{(\mathrm{low})}(m) = \frac{m(m + 1)(m + 2)}{3} \in \{2, 8, 20\}, \qquad
    M_{\mathrm{magic}}^{(\mathrm{high})}(k) = \frac{k(k^2 + 5)}{3} \in \{28, 50, 82, 126\}.
    $$

2. В ядре $^{238}_{92}\mathrm{U}_{146}$ число протонов равно ёмкости третьей координационной сферы кубооктаэдра $Z(\mathrm{U}) = S_3(3) = 92$, а число нейтронов — сумме первых трёх сфер $N(^{238}\mathrm{U}) = S_1 + S_2 + S_3 = 12 + 42 + 92 = 146$. При двухсферном слиянии $^{238}_{92}\mathrm{U}_{146} + {}^{238}_{92}\mathrm{U}_{146}$ сброс внутренних сфер $2(S_1 + S_2) = 108$ оставляет удвоенную третью сферу — магическое число нейтронов острова стабильности:

    $$
    N_{\mathrm{island}} = 2\,N(^{238}\mathrm{U}) - 2\,(S_1 + S_2) = 2\,S_3(3) = 184.
    $$
