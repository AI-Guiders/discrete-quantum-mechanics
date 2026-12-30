# Первичный гелий BBN (Y_p = 51/208) и температура рекомбинации (3/160)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](../claims/17a-c13-clique-atlas-k4-k5.md)
- [Целочисленные знаменатели слабых распадов без фактора pi^3](../claims/17e-weak-decay-channels-without-pi3.md)

В космологическом секторе $\mathcal{T}$ массовая доля первичного гелия-4 (BBN) и отношение температуры отцепления реликтового излучения к энергии Ридберга сопоставляются рациональным дробям от инвариантов $O_2(3)$:

$$
Y_p^{(0)} = \frac{1}{d_{\mathrm{in}}(\square)} = \frac{1}{4}, \qquad
Y_p = \frac{d_{\mathrm{in}}(\square)\,N_\varphi - 1}{d_{\mathrm{in}}(\square)^2\,N_\varphi} = \frac{51}{208} \approx 0{,}24519, \qquad
\frac{\Theta_{\mathrm{rec}}}{E_{\mathrm{Ry}}} = \frac{d}{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\,|\triangle|} = \frac{3}{160} = 0{,}01875.
$$

## Открытый шаг и проверка по уравнению Саха (причина статуса `draft`)

1.  Алгебраически $Y_p^{(0)} = \frac{2(n/p)}{1 + n/p} = \frac{1}{4}$ эквивалентно $n/p = \frac{1}{7}$, однако само отношение заморозки $n/p = e^{-\Delta m_{np}/T_f} \approx 1/7$ и поправка распада свободных нейтронов до дейтериевого окна ($51/208$) требуют кинетического вывода из слабых скоростей $\Gamma_{n\leftrightarrow p}(T)$ и темпа расширения пузыря.
2.  Численное решение уравнения ионизационного равновесия Саха при $\eta_B = \frac{45}{208}\alpha_{\mathrm{fs}}^4 = 6{,}135 \times 10^{-10}$ даёт $\Theta/\mathrm{BE}_{\mathrm{H}} = 0{,}02383$ ($3762\text{ К}$) при $x_e = 0{,}5$, $0{,}02178$ ($3439\text{ К}$) при $x_e = 0{,}1$ и остаточную ионизацию $x_e \approx 2{,}87 \times 10^{-3}$ при $\Theta/\mathrm{BE}_{\mathrm{H}} = 3/160$ ($2960\text{ К}$, поверхность последнего рассеяния Пиблса с задержкой Лайман-$\alpha$). При этом логарифмический энтропийный делитель $\frac{5}{2}\ln(1/\eta_B) \approx 53{,}030$ близок к $\frac{160}{3} \approx 53{,}333$ с точностью $0{,}57\%$, но содержит трансцендентный логарифм $\ln(1/\alpha_{\mathrm{fs}})$, поэтому рациональная дробь $3/160$ является алгебраической аппроксимацией, а не точным тождеством равновесия Саха.

## Доказательство (`Machine`): [Формальная верификация BBN-гелия и рекомбинации в Lean 4](../proofs/23d-bbn-helium-and-recombination-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `sm_and_cosmology_closed_rational_operators`

## Доказательство (`Text`): [Вывод первичного гелия Y_p = 51/208 и рекомбинации 3/160](../proofs/23d-bbn-helium-and-recombination-text.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)

На однотактовом кластере $\mathcal{C}_{13}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) с $d = 3$, $d_{\mathrm{in}}(\square) = 4$, $d_{\mathrm{out}}(E) = 5$, $|\triangle| = 8$ и $N_\varphi = 13$ нулевое приближение массовой доли гелия-4 ($2n / (2n + 14p)$ при отношении $n/p \to 1/7$) равно $Y_p^{(0)} = 1 / d_{\mathrm{in}}(\square) = 1/4 = 52/208$.

Учёт поправки на одно состояние в полном квадратно-кластерном объёме $d_{\mathrm{in}}(\square)^2 N_\varphi = 16 \cdot 13 = 208$ даёт несократимую дробь:

$$
Y_p = \frac{4 \cdot 13 - 1}{16 \cdot 13} = \frac{51}{208} \approx 0{,}24519 \quad (\text{PDG/Planck: } 0{,}245 \pm 0{,}003).
$$

Отношение температуры рекомбинации $\Theta_{\mathrm{rec}}$ к энергии Ридберга $E_{\mathrm{Ry}}$ выражается как $d$ к числу каналов $d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\,|\triangle| = 4 \cdot 5 \cdot 8 = 160$:

$$
\frac{\Theta_{\mathrm{rec}}}{E_{\mathrm{Ry}}} = \frac{3}{160} = 0{,}01875.
$$

## Следствия

- [Аудит CE-C-04: перепись намоток Эпохи II {61, 11, 1} — конфигурационно-зависимая выборка, а не инвариант 86](ce-c-04-epoch2-census-audit.md)
- [Сверхтонкая линия водорода 21 см, реликтовый квант и лунные радиореперы](../predictions/hydrogen-hyperfine-21cm-radio-markers.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
