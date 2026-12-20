# Атомные номера благородных газов из инвариантов O_2(3) и 9-битного регистра

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `110/136` · **Язык:** `ru-RU`

## Предпосылки

- [Ёмкости атомных подоболочек (s, p, d, f) из инвариантов O_2(3)](atomic-subshells-spdf.md)
- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

Атомные номера благородных газов периодов $1$–$7$ выражаются замкнутыми комбинациями граней, вершин $O_2(3)$, ядра $N_\varphi = 13$ и разрядности регистра $m = 9$:


$$
\mathrm{He} = 2, \quad
\mathrm{Ne} = 10, \quad
\mathrm{Ar} = |O_2(3)| + |\square| = 18, \quad
\mathrm{Kr} = |\square|^2 = 36, \quad
\mathrm{Xe} = |\square|\cdot m = 54, \quad
\mathrm{Rn} = |\square|\,N_\varphi + |\triangle| = 86, \quad
\mathrm{Og} = 118.
$$

## Доказательство (`Machine`): [Формальная верификация атомных номеров благородных газов в Lean 4](../proofs/noble-gas-atomic-numbers-lean4.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · `generative_periodic_table_feynman_core_limits_and_end_to_end_dna_genesis`

## Доказательство (`Text`): [Вывод атомных номеров благородных газов из инвариантов O_2(3)](../proofs/noble-gas-atomic-numbers-text.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

Последовательное замыкание периодов $(2, 8, 8, 18, 18, 32, 32)$ из [теоремы о подоболочках](../claims/atomic-subshells-spdf.md "") даёт номера благородных газов через инварианты $|O_2(3)| = 12$, $|\square| = 6$, $|\triangle| = 8$, $N_\varphi = 13$ и $m = 9$: $\mathrm{He} = 2$, $\mathrm{Ne} = 10$, $\mathrm{Ar} = 12+6 = 18$, $\mathrm{Kr} = 6^2 = 36$, $\mathrm{Xe} = 6\cdot 9 = 54$, $\mathrm{Rn} = 6\cdot 13 + 8 = 86$, $\mathrm{Og} = 86 + 32 = 118$.

## Следствия

- [Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов](node-screening-zeff-and-ionization.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
