# Вывод энергии Ферми и предела вырождения из запрета Паули A16 и потолка A7

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Hypothesis`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `draft` · **Language:** `ru-RU`

## Prerequisites

- [Теорема A4: спинорная когерентность U(1) x SU(2)](../claims/09c-a4-spinor-coherence.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](../claims/11a-a7-density-ceiling.md)
- [Теорема A16: стационарность фермионного запрета Паули](../claims/11e-a16-pauli-exclusion.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](../claims/18b-planck-si-bridge.md)
- [Несингулярное паулиевское ядро чёрной дыры и фактор сжатия 833](../claims/nonsingular-pauli-black-hole-core.md)
- [Полупорог плотности Паули P_Pauli(3) = 2048](../definitions/pauli-density-threshold.md)

## Имеющиеся кирпичи в модели

1.  Двухкомпонентный спинорный регистр $U(1) \times SU(2)$ ([09c](../claims/09c-a4-spinor-coherence.md "")), задающий двукратное вырождение моды.
2.  Стационарный фермионный запрет Паули $A_{16}$ ([11e](../claims/11e-a16-pauli-exclusion.md "")) с полуоборотом $\Phi_{\mathrm{Pauli}} = 256$.
3.  Потолок плотности ячейки $\rho_q \le K_P^2 = 4096$ ([11a](../claims/11a-a7-density-ceiling.md "")), полупорог $P_{\mathrm{Pauli}}(3) = 2048$ ([определение](../definitions/pauli-density-threshold.md "")) и несингулярное паулиевское ядро при $\mu = K_P = 64$ ([ядро чёрной дыры](../claims/nonsingular-pauli-black-hole-core.md "")).


## Ожидаемый вывод и открытые шаги

1.  **Энергия Ферми в длинноволновом пределе сорта $\mathcal{T}$ ($n\,\Delta x^3 \ll 1$):** заполнение состояний в первой зоне Бриллюэна обратной решётки $\mathbf{G}_{\mathrm{FCC}}$ с двукратным спиновым вырождением даёт:


$$
k_F = (3\pi^2 n)^{1/3}, \qquad
E_F = \frac{\hbar^2}{2 m_{\mathrm{eff}}}\,(3\pi^2 n)^{2/3}, \qquad
P_{\mathrm{deg}} = \frac{2}{5}\,n\,E_F \propto n^{5/3}.
$$


2.  **Открытый шаг (вывод из динамики $g$):** вывести распределение заполнения мод без постулирования непрерывной статистики Ферми–Дирака, а также проследить точный переход от релятивистского давления вырождения $P \propto n^{4/3}$ (предел Чандрасекара) к насыщению на полупороге $P_{\mathrm{Pauli}}(3) = 2048$ ($\mu \ge 46$) и паулиевскому полу $D_{\min} = \varepsilon(3) = 8192$ при $\mu \to K_P = 64$.
