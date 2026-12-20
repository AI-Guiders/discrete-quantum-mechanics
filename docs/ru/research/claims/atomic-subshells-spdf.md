# Ёмкости атомных подоболочек (s, p, d, f) из инвариантов O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `85/136` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

На решётке кубооктаэдра $O_2(3)$ ёмкости атомных подоболочек $(s, p, d, f) = 2(2\ell + 1)$ ($\ell = 0, 1, 2, 3$) совпадают с геометрическими инвариантами:


$$
s = \left(\frac{c_0}{c}\right)^2 = 2, \qquad
p = |\square| = 6, \qquad
d = |O_2(3)| - 2 = 10, \qquad
f = 2\bigl(|\triangle| - 1\bigr) = 14.
$$

## Доказательство (`Machine`): [Формальная верификация подоболочек (s, p, d, f) в Lean 4](../proofs/atomic-subshells-spdf-lean4.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · `generative_periodic_table_feynman_core_limits_and_end_to_end_dna_genesis`

## Доказательство (`Text`): [Вывод ёмкостей подоболочек (s, p, d, f) из инвариантов O_2(3)](../proofs/atomic-subshells-spdf-text.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

В кубооктаэдре $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")) число вершин равно $|O_2(3)| = 12$, число квадратных граней $|\square| = 6$, число треугольных граней $|\triangle| = 8$. Подстановка даёт ёмкости подоболочек $2(2\ell+1)$: $s = (c_0/c)^2 = 2$, $p = |\square| = 6$, $d = 12 - 2 = 10$, $f = 2(8 - 1) = 14$.

## Следствия

- [Длины периодов таблицы Менделеева и пороги восьмого периода](madelung-periods-and-eighth-period-thresholds.md)
- [Атомные номера благородных газов из инвариантов O_2(3) и 9-битного регистра](noble-gas-atomic-numbers.md)
- [Ядерные магические оболочки на кубооктаэдрическом носителе](nuclear-magic-numbers.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
