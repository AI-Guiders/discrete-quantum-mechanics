---
type: Claim
title: "Вывод энергии Ферми и предела вырождения из запрета Паули A16 и потолка A7"
description: "Гипотеза: энергия Ферми E_F, давление вырождения P_deg и переход к паулиевскому ядру на потолке A_7 выводятся из спинорного регистра SU(2), запрета Паули A_16 и полупорога P_Pauli(3) = 2048."
status: draft
tags: [next-steps, hypothesis, fermi-energy, degeneracy-pressure, pauli-exclusion, chandrasekhar, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Hypothesis
depends_on:
  - claims/09c-a4-spinor-coherence.md
  - claims/11a-a7-density-ceiling.md
  - claims/11e-a16-pauli-exclusion.md
  - claims/18b-planck-si-bridge.md
  - claims/nonsingular-pauli-black-hole-core.md
  - definitions/pauli-density-threshold.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T00:15:00Z"
---

## Имеющиеся кирпичи в модели

1. Двухкомпонентный спинорный регистр $U(1) \times SU(2)$ ([09c](../claims/09c-a4-spinor-coherence.md)), задающий двукратное вырождение моды.
2. Стационарный фермионный запрет Паули $A_{16}$ ([11e](../claims/11e-a16-pauli-exclusion.md)) с полуоборотом $\Phi_{\mathrm{Pauli}} = 256$.
3. Потолок плотности ячейки $\rho_q \le K_P^2 = 4096$ ([11a](../claims/11a-a7-density-ceiling.md)), полупорог $P_{\mathrm{Pauli}}(3) = 2048$ ([определение](../definitions/pauli-density-threshold.md)) и несингулярное паулиевское ядро при $\mu = K_P = 64$ ([ядро чёрной дыры](../claims/nonsingular-pauli-black-hole-core.md)).

## Ожидаемый вывод и открытые шаги

1. **Энергия Ферми в длинноволновом пределе сорта $\mathcal{T}$ ($n\,\Delta x^3 \ll 1$):** заполнение состояний в первой зоне Бриллюэна обратной решётки $\mathbf{G}_{\mathrm{FCC}}$ с двукратным спиновым вырождением даёт:

$$
k_F = (3\pi^2 n)^{1/3}, \qquad
E_F = \frac{\hbar^2}{2 m_{\mathrm{eff}}}\,(3\pi^2 n)^{2/3}, \qquad
P_{\mathrm{deg}} = \frac{2}{5}\,n\,E_F \propto n^{5/3}.
$$

2. **Открытый шаг (вывод из динамики $g$):** вывести распределение заполнения мод без постулирования непрерывной статистики Ферми–Дирака, а также проследить точный переход от релятивистского давления вырождения $P \propto n^{4/3}$ (предел Чандрасекара) к насыщению на полупороге $P_{\mathrm{Pauli}}(3) = 2048$ ($\mu \ge 46$) и паулиевскому полу $D_{\min} = \varepsilon(3) = 8192$ при $\mu \to K_P = 64$.
