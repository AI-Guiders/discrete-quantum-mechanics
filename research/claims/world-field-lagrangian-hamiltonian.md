---
type: Claim
title: "Полевые плотности Лагранжиана и Гамильтониана на решётке FCC"
description: "В 13-узловой звезде C_13 нечётный числитель не зависит от центра, чётный знаменатель выделяет 128 M^2 + eps(3), а полевые плотности L_world = T_time - U_grad и H_world = T_time + U_grad удовлетворяют H^(0) = -L^(0) = U_grad^(0)."
status: stable
tags: [claim, theorem, quantum-dynamics, lagrangian, hamiltonian, c13, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/worldline-potential-denominator-balance.md
  - definitions/fcc-lattice.md
  - operators/verlet-lagrangian-hamiltonian-operators.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:05:00Z"
---

Для трёхмерного поля на решётке $\Lambda_{\mathrm{FCC}}$ в $13$-узловой звезде $\mathcal{C}_{13} = \{0\} \cup O_2(3)$:

1. включение центрального узла не меняет нечётный числитель ($\mathcal{Z}_{\mathrm{imag}}^{\mathcal{C}_{13}} \equiv \mathcal{Z}_{\mathrm{imag}}^{O_2}$) и выделяет в чётном знаменателе квадратичный вклад амплитуды:

$$
D_{\mathrm{raw}}(\mathbf{x}) \equiv 128\,M(\mathbf{x})^2 + \mathcal{Z}_{\mathrm{real}}^{O_2}(\mathbf{x}) + \varepsilon(3);
$$

2. плотности полевого Лагранжиана $\mathcal{L}_{\mathrm{world}} := \mathcal{T}_{\mathrm{time}} - \mathcal{U}_{\mathrm{grad}}$ и Гамильтониана $\mathcal{H}_{\mathrm{world}} := \mathcal{T}_{\mathrm{time}} + \mathcal{U}_{\mathrm{grad}}$ в начальном состоянии покоя ($t = 0$) удовлетворяют

$$
\mathcal{H}_{\mathrm{world}}^{(0)}(\mathbf{x}) = -\mathcal{L}_{\mathrm{world}}^{(0)}(\mathbf{x}) = \mathcal{U}_{\mathrm{grad}}^{(0)}(\mathbf{x}).
$$
