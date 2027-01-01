# Ёмкости атомных подоболочек (s, p, d, f) из инвариантов O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `84/202` · **Язык:** `ru-RU`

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

1.  **Комбинаторные инварианты кубооктаэдра $O_2(3)$** ([определение](../definitions/cuboctahedron-o2-3.md)):
    
    - число вершин: $|O_2(3)| = 12$;
    - число квадратных граней: $|\square| = 6$;
    - число треугольных граней: $|\triangle| = 8$;
    - отношение квадратов скоростей: $(c_0 / c)^2 = 2$ ([18c](../claims/18c-two-speeds-c0-and-c.md)).

2.  **Подстановка для четырёх подоболочек ($\ell = 0, 1, 2, 3$):**
    
    - $s$-подоболочка ($\ell = 0$): $2(2\cdot 0 + 1) = 2 = (c_0 / c)^2$;
    - $p$-подоболочка ($\ell = 1$): $2(2\cdot 1 + 1) = 6 = |\square|$;
    - $d$-подоболочка ($\ell = 2$): $2(2\cdot 2 + 1) = 10 = |O_2(3)| - (c_0 / c)^2 = 12 - 2$;
    - $f$-подоболочка ($\ell = 3$): $2(2\cdot 3 + 1) = 14 = 2(|\triangle| - 1) = 2(8 - 1)$.

3.  **Проверка постоянства шага:** соседние значения отличаются ровно на $4 = d_{\mathrm{in}}(\square)$:
    $$p - s = 6 - 2 = 4, \qquad d - p = 10 - 6 = 4, \qquad f - d = 14 - 10 = 4,$$
    а полная сумма по четырём подоболочкам равна $2 + 6 + 10 + 14 = 32 = 2 \cdot 4^2$. Машинная проверка: `lean/MtCarrier/MendeleevPeriodicTable.lean`.

## Следствия

- [Длины периодов таблицы Менделеева и пороги восьмого периода](madelung-periods-and-eighth-period-thresholds.md)
- [Атомные номера благородных газов из инвариантов O_2(3) и 9-битного регистра](noble-gas-atomic-numbers.md)
- [Ядерные магические оболочки и восьмое замыкание 184 = 2 S_3(3) на кубооктаэдре](nuclear-magic-numbers.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
