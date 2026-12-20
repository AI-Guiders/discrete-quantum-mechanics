---
type: Claim
title: "Корпускулярно-волновой дуализм из сдвинутого деления на 512"
description: "Разложение разности фаз delta = 512 q(delta) + r(delta) с q ∈ {-1, 0, +1} и r ∈ (-256, +256] расщепляет каждое ребро на волновой канал (остаток r) и корпускулярный канал (частное ветви q)."
status: stable
tags: [claim, theorem, quantum-dynamics, wave-particle-duality, quotient-remainder, z512, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - definitions/gauge-connection-m.md
  - operators/holonomy-branch-split-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T05:40:00Z"
---

Для любой разности фаз $\delta = \varphi_y - \varphi_x \in (-512, 512)$ на рёбрах решётки $\Lambda_{\mathrm{FCC}}$ единственное сдвинутое деление с остатком на $N_{\mathrm{ring}} = 512$:

$$
\delta = 512\,q(\delta) + r(\delta), \qquad
q(\delta) \in \{-1, 0, +1\}, \qquad
r(\delta) \in (-256, +256],
$$

расщепляет перенос по ребру на два сопряжённых канала без отдельных постулатов:

1. **Волновой канал ($r(\delta)$):** главный остаток деления, интерферирующий вдоль $12$ направлений $O_2(3)$ через проекции $C(r)$ и $S(r)$.
2. **Корпускулярный канал ($q(\delta)$):** дискретное частное переноса ветви (бит переноса $9$-битного сумматора), порождающее неделимые топологические кванты $n_f \in \mathbb{Z}$.
