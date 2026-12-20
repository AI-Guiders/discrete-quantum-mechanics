# Первичный гелий BBN (Y_p = 51/208) и температура рекомбинации (3/160)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `65/183` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Целочисленные знаменатели слабых распадов без фактора pi^3](17e-weak-decay-channels-without-pi3.md)

## Утверждение

В космологическом секторе $\mathcal{T}$ безразмерная массовая доля первичного гелия-4 (BBN) и отношение температуры рекомбинации к энергии Ридберга задаются замкнутыми несократимыми дробями от инвариантов $O_2(3)$:


$$
Y_p^{(0)} = \frac{1}{d_{\mathrm{in}}(\square)} = \frac{1}{4}, \qquad
Y_p = \frac{d_{\mathrm{in}}(\square)\,N_\varphi - 1}{d_{\mathrm{in}}(\square)^2\,N_\varphi} = \frac{51}{208} \approx 0{,}24519, \qquad
\frac{\Theta_{\mathrm{rec}}}{E_{\mathrm{Ry}}} = \frac{d}{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\,|\triangle|} = \frac{3}{160} = 0{,}01875.
$$


*Открытый шаг:* требуется кинетический вывод $Y_p$ и $\Theta_{\mathrm{rec}}/E_{\mathrm{Ry}}$ из уравнений заморозки $n/p$ и равновесия Саха на дискретном носителе.

## Доказательство (`Machine`): [Формальная верификация BBN-гелия и рекомбинации в Lean 4](../proofs/23d-bbn-helium-and-recombination-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `sm_and_cosmology_closed_rational_operators`

## Доказательство (`Text`): [Вывод первичного гелия Y_p = 51/208 и рекомбинации 3/160](../proofs/23d-bbn-helium-and-recombination-text.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)

На однотактовом кластере $\mathcal{C}_{13}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")) с $d = 3$, $d_{\mathrm{in}}(\square) = 4$, $d_{\mathrm{out}}(E) = 5$, $|\triangle| = 8$ и $N_\varphi = 13$ нулевое приближение массовой доли гелия-4 ($2n / (2n + 14p)$ при отношении $n/p \to 1/7$) равно $Y_p^{(0)} = 1 / d_{\mathrm{in}}(\square) = 1/4 = 52/208$.


Учёт поправки на одно состояние в полном квадратно-кластерном объёме $d_{\mathrm{in}}(\square)^2 N_\varphi = 16 \cdot 13 = 208$ даёт несократимую дробь:


$$
Y_p = \frac{4 \cdot 13 - 1}{16 \cdot 13} = \frac{51}{208} \approx 0{,}24519 \quad (\text{PDG/Planck: } 0{,}245 \pm 0{,}003).
$$


Отношение температуры рекомбинации $\Theta_{\mathrm{rec}}$ к энергии Ридберга $E_{\mathrm{Ry}}$ выражается как $d$ к числу каналов $d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\,|\triangle| = 4 \cdot 5 \cdot 8 = 160$:


$$
\frac{\Theta_{\mathrm{rec}}}{E_{\mathrm{Ry}}} = \frac{3}{160} = 0{,}01875.
$$

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
