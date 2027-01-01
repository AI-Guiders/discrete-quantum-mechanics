# Дифференциация железного ядра и силикатной мантии планет

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](../claims/17a-c13-clique-atlas-k4-k5.md)

Зарядовые инварианты металлического ядра и силикатно-алюминиевой мантии планет земной группы связаны точным балансом:

$$
Z(\mathrm{Fe}) = 2\,N_\varphi = 26 = Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 2\,Z(\mathrm{Al}), \qquad
Z(\mathrm{Ni}) = 4 \cdot 7 = 28.
$$

*Открытый шаг:* проверена только зарядовая арифметика `clusterChargeSumOp`; термодинамический и кинетический вывод расслоения ядра и мантии из $g$ отсутствует.

## Доказательство (`Machine`): [Формальная верификация дифференциации ядра и мантии планет в Lean 4](../proofs/planetary-iron-mantle-differentiation-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `planetogenesis_all_planetary_cores_and_mantle_invariants_operator`

## Доказательство (`Text`): [Вывод баланса дифференциации ядра и мантии планет](../proofs/planetary-iron-mantle-differentiation-text.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

1.  **Исходные инварианты носителя:** число узлов ядра кубооктаэдра $N_\phi = 1 + |O_2(3)| = 1 + 12 = 13$ ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md)), а удвоенное ядро равно $2 N_\phi = 26$.

2.  **Атомные номера основных породообразующих элементов (ядро и мантия):**
    
    - железо: $Z(\mathrm{Fe}) = 26 = 2 N_\phi$;
    
    - магний и кремний (силикаты мантии): $Z(\mathrm{Mg}) = 12$, $Z(\mathrm{Si}) = 14$, их сумма:
        $$Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 12 + 14 = 26 = Z(\mathrm{Fe});$$
    
    - алюминий: $Z(\mathrm{Al}) = 13 = N_\phi$, откуда $2\,Z(\mathrm{Al}) = 26 = Z(\mathrm{Mg}) + Z(\mathrm{Si}) = Z(\mathrm{Fe})$;
    
    - никель (второй компонент железного ядра): $Z(\mathrm{Ni}) = 28 = 26 + 2 = 4 \cdot 7$.

3.  **Статус (`draft`):** арифметические равенства точны и проверены в `lean/MtCarrier/PlanetogenesisAllometry.lean`; геофизический механизм, связывающий эти зарядовые равенства с гравитационной дифференциацией ядра и мантии (расплавление и плотность под давлением), в данной карточке не выведен и остаётся открытым шагом.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
