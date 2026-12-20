---
type: Proof
title: "Вывод полевых плотностей Лагранжиана и Гамильтониана на C_13"
description: "Подстановка S(0) = 0, C(0) = 128 в звезду C_13 и вычисление T_time^(0) = 0 в покое."
status: stable
tags: [proof, text-proof, quantum-dynamics, lagrangian, hamiltonian, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/world-field-lagrangian-hamiltonian.md"
file: "lean/MtCarrier/LagrangianHamiltonian.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:06:00Z"
---

1. Для центрального узла с нулевой разностью фаз $S(0) = 0$ и $C(0) = Q_\square = 128$, откуда $M^2 S(0) = 0$ и $\mathcal{Z}_{\mathrm{imag}}^{\mathcal{C}_{13}} = \mathcal{Z}_{\mathrm{imag}}^{O_2}$, а $\mathcal{Z}_{\mathrm{real}}^{\mathcal{C}_{13}} = 128 M^2 + \mathcal{Z}_{\mathrm{real}}^{O_2}$.
2. При старте из покоя ($\mathcal{T}_{\mathrm{time}}^{(0)} = 0$) определения $\mathcal{L}_{\mathrm{world}} = \mathcal{T}_{\mathrm{time}} - \mathcal{U}_{\mathrm{grad}}$ и $\mathcal{H}_{\mathrm{world}} = \mathcal{T}_{\mathrm{time}} + \mathcal{U}_{\mathrm{grad}}$ дают $\mathcal{H}_{\mathrm{world}}^{(0)} = -\mathcal{L}_{\mathrm{world}}^{(0)} = \mathcal{U}_{\mathrm{grad}}^{(0)}$.
