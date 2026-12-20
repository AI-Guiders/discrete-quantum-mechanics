---
type: Operator
title: "Пороговый затвор Гейзенберга–Паули Phi_gate и оператор энергии n_E"
description: "Нелинейный целочисленный фазовый затвор с мёртвой зоной инерции |Phi_raw| < 41, потолком Паули |Phi_gate| <= 256 и дискретным оператором энергетического спектра n_E in {0, ..., 6}."
status: stable
tags: [operator, heisenberg-deadband, pauli-ceiling, energy-spectrum, gate, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Operator
signature: "Z -> [-256, 256] -> {0, ..., 6}"
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/11b-a6-pauli-ceiling-mixing.md
  - claims/11c-a8-heisenberg-deadband-41.md
file:
  - "lean/MtCarrier/ContinuumPhysics.lean"
  - "lean/MtCarrier/Spec.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Пороговый затвор Гейзенберга–Паули $\Phi_{\mathrm{gate}}$ и оператор энергии $n_E$

**Пороговый фазовый затвор $\Phi_{\mathrm{gate}}$** и **оператор энергетического кванта $n_E$** (`energyQuantumOperator`) преобразуют необработанный голономный отклик ячейки $\Phi_{\mathrm{raw}} \in \mathbb{Z}$ на кольце $\mathbb{Z}/512\mathbb{Z}$ ([04a](../claims/04a-z512-phase-ring.md)) в физический импульс фазового сдвига и целое квантовое число энергии возбуждения.

## Правило действия

1. **Мёртвая зона Гейзенберга ($\Delta\varphi_{\mathrm{disc}} = 41$) и насыщение Паули ($\Phi_{\mathrm{Pauli}} = 256$):** в силу [11b](../claims/11b-a6-pauli-ceiling-mixing.md) и [11c](../claims/11c-a8-heisenberg-deadband-41.md) все подпороговые возмущения $|\Phi_{\mathrm{raw}}| < 41$ обнуляются без диссипации ($81 = 3^4$ инерциальных состояний), а амплитуда отклика ограничена полупериодом кольца:

    $$
    \Phi_{\mathrm{gate}}(\Phi_{\mathrm{raw}}) =
    \begin{cases}
    0, & |\Phi_{\mathrm{raw}}| < 41, \\
    \operatorname{clamp}_{[-256,\,256]}(\Phi_{\mathrm{raw}}), & |\Phi_{\mathrm{raw}}| \ge 41.
    \end{cases}
    $$

2. **Дискретный оператор энергии $n_E : [-256, 256] \to \{0, 1, 2, 3, 4, 5, 6\}$:** измеряет число полных порогов дискретности в отклике затвора и ограничен числом квадратных граней кубооктаэдра $|\square| = 6$:

    $$
    n_E(\Phi_{\mathrm{gate}}) := \left\lfloor \frac{|\Phi_{\mathrm{gate}}|}{41} \right\rfloor \in \{0, \dots, 6\}, \qquad
    E = n_E(\Phi_{\mathrm{gate}})\,E_0.
    $$
