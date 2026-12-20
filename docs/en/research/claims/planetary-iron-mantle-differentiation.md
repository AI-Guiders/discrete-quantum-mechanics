# Дифференциация железного ядра и силикатной мантии планет

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `cosmology` · **Sort:** `M` · **Status:** `draft` · **DAG order:** `121/136` · **Language:** `ru-RU`

## Prerequisites

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

Зарядовые инварианты металлического ядра и силикатно-алюминиевой мантии планет земной группы связаны точным балансом:


$$
Z(\mathrm{Fe}) = 2\,N_\varphi = 26 = Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 2\,Z(\mathrm{Al}), \qquad
Z(\mathrm{Ni}) = 4 \cdot 7 = 28.
$$


*Открытый шаг:* проверена только зарядовая арифметика `clusterChargeSumOp`; термодинамический и кинетический вывод расслоения ядра и мантии из $g$ отсутствует.

## Proof (`Machine`): [Формальная верификация дифференциации ядра и мантии планет в Lean 4](../proofs/planetary-iron-mantle-differentiation-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `planetogenesis_all_planetary_cores_and_mantle_invariants_operator`

## Proof (`Text`): [Вывод баланса дифференциации ядра и мантии планет](../proofs/planetary-iron-mantle-differentiation-text.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

Прямая подстановка атомных номеров даёт $Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 12 + 14 = 26 = 2 \cdot 13 = Z(\mathrm{Fe}) = 2\,Z(\mathrm{Al})$ и $Z(\mathrm{Ni}) = 28 = 4 \cdot 7$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
