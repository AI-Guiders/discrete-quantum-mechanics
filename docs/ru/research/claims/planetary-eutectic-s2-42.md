# Эвтектики планетных ядер и глубинных карбонатов на второй сфере

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `draft` · **Порядок в DAG:** `119/136` · **Язык:** `ru-RU`

## Предпосылки

- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)

Суммарные атомные заряды эвтектических фаз ядра ($\mathrm{FeS}, \mathrm{NiSi}$) и глубинного мантийного карбоната ($\mathrm{MgCO}_3$) совпадают с числом узлов второй координационной сферы ГЦК-решётки:


$$
Z(\mathrm{FeS}) = Z(\mathrm{NiSi}) = Z(\mathrm{MgCO}_3) = N_{\mathrm{shell}}(2) = 42.
$$


*Открытый шаг:* проверена только зарядовая арифметика; динамический вывод устойчивости этих фаз из $g$ и $D(x)$ отсутствует.

## Доказательство (`Machine`): [Формальная верификация эвтектик на второй сфере в Lean 4](../proofs/planetary-eutectic-s2-42-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `planetogenesis_all_planetary_cores_and_mantle_invariants_operator`

## Доказательство (`Text`): [Вывод эвтектик планетных ядер на второй сфере S_2(3) = 42](../proofs/planetary-eutectic-s2-42-text.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

Прямое суммирование атомных номеров даёт $Z(\mathrm{FeS}) = 26 + 16 = 42$, $Z(\mathrm{NiSi}) = 28 + 14 = 42$, $Z(\mathrm{MgCO}_3) = 12 + 6 + 3 \cdot 8 = 42 = 10 \cdot 2^2 + 2 = N_{\mathrm{shell}}(2)$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
