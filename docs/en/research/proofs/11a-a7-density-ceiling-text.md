# Текстовое доказательство потолка плотности четверть-диска A7

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](../claims/11a-a7-density-ceiling.md)
    - **Proof kind:** `Text`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

Из разбиения $9$-битного регистра ячейки на $3$ старших октантных бита и $6$ младших битов мантиссы ([04a](../claims/04a-z512-phase-ring.md "")) максимальная амплитуда одной компоненты ограничена ёмкостью $6$-битной мантиссы:


$$
K_P = 2^6 = 64, \qquad 1 \le \mu_c \le K_P.
$$


По теореме унитарности $A_3$ ([09b](../claims/09b-a3-unitarity.md "")) сумма квадратов амплитуд сохраняется при каждом такте эволюции. Поскольку две полярные компоненты ячейки удовлетворяют суммарному ограничению четверть-диска $\mu_0^2 + \mu_1^2 \le K_P^2$, получаем инвариантный во времени потолок плотности:


$$
\rho_q = \mu_0^2 + \mu_1^2 \le K_P^2 = 64^2 = 4096.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
