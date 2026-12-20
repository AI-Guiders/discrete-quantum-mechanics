---
type: Claim
title: "21a. Закон сохранения энергии"
description: "Симплектический шаг Верле A_13 и однородность такта dt сохраняют дискретную энергию E в E_0 * Z в сорте M и уравнение непрерывности d_t E + div S = 0 в сорте T."
status: stable
tags: [claim, theorem, conservation-law, energy, verlet, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/10-symplectic-verlet-a13.md
  - claims/16a-floor0-energy-ladder-ne.md
  - claims/18a-natural-units-ladder.md
  - claims/14-measurement-commutativity-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T11:00:00Z"
---

# 21a. Закон сохранения энергии

## Утверждение

В однородной по времени $\Delta t$ обратимой динамике автомата $O_2(3) \times \mathbb{Z}_{512}$:

1. в сорте $\mathcal{M}$ суммарная энергия возбуждений замкнутой системы квантуется на лестнице $E_0$ ([16a](16a-floor0-energy-ladder-ne.md), [18a](18a-natural-units-ladder.md)) и сохраняется как точный симплектический инвариант шага Верле $A_{13}$ ([10](10-symplectic-verlet-a13.md)):

    $$
    E = \sum_{x} n_E(x)\,E_0 \in E_0\cdot\mathbb{Z}, \qquad \Delta_t E = 0;
    $$

2. в длинноволновом макропределе сорта $\mathcal{T}$ ($\chi \ll 1$ после осреднения $\mathcal{B}_N$, [14](14-measurement-commutativity-bn.md)) плотность энергии $\mathcal{E}$ и вектор потока энергии $\mathbf{S}$ удовлетворяют локальному закону сохранения:

    $$
    \partial_t \mathcal{E} + \nabla \cdot \mathbf{S} = 0.
    $$
