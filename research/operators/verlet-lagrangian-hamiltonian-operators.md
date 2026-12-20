---
type: Operator
title: "Симплектический шаг Верле и полевые операторы Лагранжа и Гамильтона (L_world, H_world)"
description: "Двухшаговый симплектический оператор перехода Верле phi_{t+1} = 2 phi_t - phi_{t-1} + F_t и локальные целочисленные плотности полевого Лагранжиана L_world = T_time - U_grad и Гамильтониана H_world = T_time + U_grad на 13-узловой звезде C_13."
status: stable
tags: [operator, verlet, lagrangian, hamiltonian, symplectic, c13, dqm]
domain: quantum-dynamics
sort: M|T
osn_kind: Operator
signature: "C x C -> Z^{Lambda_FCC}"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - definitions/fcc-lattice.md
  - claims/10-symplectic-verlet-a13.md
  - operators/evolution-law-g.md
file:
  - "lean/MtCarrier/LagrangianHamiltonian.lean"
  - "lean/MtCarrier/PolarVerletParabola.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Симплектический шаг Верле и операторы $\mathcal{L}_{\mathrm{world}}, \mathcal{H}_{\mathrm{world}}$

Вдоль траекторий глобального оператора эволюции $g$ ([оператор $g$](evolution-law-g.md)) локальная динамика фазы и распределение энергии на $13$-узловой звезде $\mathcal{C}_{13} = \{0\} \cup O_2(3)$ решётки $\Lambda_{\mathrm{FCC}}$ задаются тройкой связанных целочисленных операторов (`verletStepOp`, `fieldLagrangianDensityOp`, `fieldHamiltonianDensityOp`).

## Определение операторов

1. **Симплектический оператор перехода Верле ([10](../claims/10-symplectic-verlet-a13.md)):**

    $$
    \mathcal{V}(\varphi_{t-1}, \varphi_t; F_t) := 2\varphi_t - \varphi_{t-1} + F_t, \qquad
    (D_t^2 \varphi)_t = \varphi_{t+1} - 2\varphi_t + \varphi_{t-1} = F_t,
    $$

    сохраняющий ориентированный фазовый объём ($\det = 1$) и точно обратимый перестановкой $(\varphi_{t-1}, \varphi_t) \leftrightarrow (\varphi_{t+1}, \varphi_t)$.

2. **Кинетический и градиентно-потенциальный операторы ячейки:** при амплитудной массе $M(x)$, текущем и предыдущем фазовых полях $P(x), Q(x)$ и чётной голономии звезды $\mathcal{Z}_{\mathrm{real}}^{O_2}(x)$:

    $$
    \mathcal{T}_{\mathrm{time}}(x) := M(x)^2 \Bigl(128 - C\bigl((P(x) - Q(x)) \bmod 512\bigr)\Bigr) \ge 0,
    $$

    $$
    \mathcal{U}_{\mathrm{grad}}(x) := 128\,M(x)\,\Sigma_\mu(x) - \mathcal{Z}_{\mathrm{real}}^{O_2}(x) \ge 0.
    $$

3. **Плотности полевого Лагранжиана и Гамильтониана:**

    $$
    \mathcal{L}_{\mathrm{world}}(x) := \mathcal{T}_{\mathrm{time}}(x) - \mathcal{U}_{\mathrm{grad}}(x), \qquad
    \mathcal{H}_{\mathrm{world}}(x) := \mathcal{T}_{\mathrm{time}}(x) + \mathcal{U}_{\mathrm{grad}}(x).
    $$

В сорте макроприбора $\mathcal{T}$ ([двусортная модель](../definitions/two-sorted-maltsev-model.md)) операторы $(\mathcal{L}_{\mathrm{world}}, \mathcal{H}_{\mathrm{world}})$ переходят в непрерывные полевые плотности Лагранжиана и Гамильтониана.
