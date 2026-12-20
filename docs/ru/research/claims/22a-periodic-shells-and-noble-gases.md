# Подоболочки (s, p, d, f) и благородные газы из инвариантов O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `66/120` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

## Утверждение

На решётке кубооктаэдра $O_2(3) \times \mathbb{Z}_{512}$:


1.  ёмкости атомных подоболочек $(s, p, d, f) = 2(2\ell + 1)$ ($\ell = 0, 1, 2, 3$) совпадают с геометрическими инвариантами:
   
       $$
       s = \left(\frac{c_0}{c}\right)^2 = 2, \qquad
       p = |\square| = 6, \qquad
       d = |O_2(3)| - 2 = 10, \qquad
       f = 2\bigl(|\triangle| - 1\bigr) = 14;
       $$
2.  атомные номера благородных газов периодов $1$–$7$ выражаются замкнутыми комбинациями граней, вершин и разрядности регистра:
   
       $$
       \mathrm{He} = 2, \quad
       \mathrm{Ne} = 10, \quad
       \mathrm{Ar} = |O_2(3)| + |\square| = 18, \quad
       \mathrm{Kr} = |\square|^2 = 36, \quad
       \mathrm{Xe} = |\square|\cdot m = 54, \quad
       \mathrm{Rn} = |\square|\,N_\varphi + |\triangle| = 86, \quad
       \mathrm{Og} = 118.
       $$

## Доказательство (`Machine`): [Формальная верификация периодической таблицы в Lean 4 (MendeleevPeriodicTable.lean)](../proofs/22a-periodic-shells-and-noble-gases-lean4.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · `generative_periodic_table_feynman_core_limits_and_end_to_end_dna_genesis`

## Доказательство (`Text`): [Вывод ёмкостей подоболочек и атомных номеров благородных газов](../proofs/22a-periodic-shells-and-noble-gases-text.md)

*Источник:* [`book/sources/chapters/course/05-stage5-chemistry.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/05-stage5-chemistry.tex)

В кубооктаэдре $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")) число вершин равно $|O_2(3)| = 12$, число квадратных граней $|\square| = 6$, число треугольных граней $|\triangle| = 8$, мощность одетого ядра $N_\varphi = 13$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")), а разрядность регистра $m = 9$ ([04d](../claims/04d-cell-register-bitwidth.md "")).


Прямая подстановка даёт ёмкости подоболочек $2(2\ell + 1)$ ($\ell = 0, 1, 2, 3$):


$$
s = 2, \qquad p = |\square| = 6, \qquad d = 12 - 2 = 10, \qquad f = 2(8 - 1) = 14.
$$


Последовательное замыкание периодов $(2, 8, 8, 18, 18, 32, 32)$ даёт атомные номера благородных газов, выражающиеся через те же инварианты:


$$
\mathrm{He} = 2, \quad
\mathrm{Ne} = 2 + 8 = 10, \quad
\mathrm{Ar} = 12 + 6 = 18, \quad
\mathrm{Kr} = 6^2 = 36, \quad
\mathrm{Xe} = 6 \cdot 9 = 54, \quad
\mathrm{Rn} = 6 \cdot 13 + 8 = 86, \quad
\mathrm{Og} = 86 + 32 = 118.
$$

## Следствия

- [Ядерные магические оболочки и остров стабильности N = 184](22b-nuclear-magic-shells-and-island-184.md)
- [Куперовское 2e-спаривание и оболочечные замыкания сверхпроводников](cooper-pairing-superconductor-shells.md)
- [Длины периодов таблицы Менделеева и пороги восьмого периода](madelung-periods-and-eighth-period-thresholds.md)
- [Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов](node-screening-zeff-and-ionization.md)
- [Оболочечные инварианты ядер и мантий планет](planetary-core-mantle-shell-invariants.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
