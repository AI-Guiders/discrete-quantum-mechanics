# Пороговый затвор Гейзенберга–Паули Phi_gate и оператор энергии n_E

!!! info "OKF / OSN Passport"
    - **Type:** `Operator` (`Operator`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Signature:** `Z -> [-256, 256] -> {0, ..., 6}`
    - **Files:** [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

## Prerequisites

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](../claims/11b-a6-pauli-ceiling-mixing.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](../claims/11c-a8-heisenberg-deadband-41.md)

**Пороговый фазовый затвор $\Phi_{\mathrm{gate}}$** и **оператор энергетического кванта $n_E$** (`energyQuantumOperator`) преобразуют необработанный голономный отклик ячейки $\Phi_{\mathrm{raw}} \in \mathbb{Z}$ на кольце $\mathbb{Z}/512\mathbb{Z}$ ([04a](../claims/04a-z512-phase-ring.md)) в физический импульс фазового сдвига и целое квантовое число энергии возбуждения.

## Правило действия

1.  **Мёртвая зона Гейзенберга ($\Delta\varphi_{\mathrm{disc}} = 41$) и насыщение Паули ($\Phi_{\mathrm{Pauli}} = 256$):** в силу [11b](../claims/11b-a6-pauli-ceiling-mixing.md) и [11c](../claims/11c-a8-heisenberg-deadband-41.md) все подпороговые возмущения $|\Phi_{\mathrm{raw}}| < 41$ обнуляются без диссипации ($81 = 3^4$ инерциальных состояний), а амплитуда отклика ограничена полупериодом кольца:
    
    $$
    \Phi_{\mathrm{gate}}(\Phi_{\mathrm{raw}}) =
    \begin{cases}
    0, & |\Phi_{\mathrm{raw}}| < 41, \\
    \operatorname{clamp}_{[-256,\,256]}(\Phi_{\mathrm{raw}}), & |\Phi_{\mathrm{raw}}| \ge 41.
    \end{cases}
    $$

2.  **Дискретный оператор энергии $n_E : [-256, 256] \to \{0, 1, 2, 3, 4, 5, 6\}$:** измеряет число полных порогов дискретности в отклике затвора и ограничен числом квадратных граней кубооктаэдра $|\square| = 6$:
    
    $$
    n_E(\Phi_{\mathrm{gate}}) := \left\lfloor \frac{|\Phi_{\mathrm{gate}}|}{41} \right\rfloor \in \{0, \dots, 6\}, \qquad
    E = n_E(\Phi_{\mathrm{gate}})\,E_0.
    $$

## Dependents

- [Открытие каталитических ворот в инкапсулированном 3D-автомате](../claims/encapsulated-3d-catalytic-gate.md)
- [Ограниченный спектр оператора энергии в 6 квадратах](../claims/energy-operator-spectrum-0-to-6-squares.md)
- [Дискретный аналог критерия Лоусона из одного такта g (счёт 81/512 в M и переход к T)](../next-steps/discrete-lawson-criterion-on-m-from-g.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
