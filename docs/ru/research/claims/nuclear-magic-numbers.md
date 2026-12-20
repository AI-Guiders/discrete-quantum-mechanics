# Ядерные магические оболочки и восьмое замыкание 184 = 2 S_3(3) на кубооктаэдре

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `125/171` · **Язык:** `ru-RU`

## Предпосылки

- [Ёмкости атомных подоболочек (s, p, d, f) из инвариантов O_2(3)](atomic-subshells-spdf.md)
- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

Низшие ($m = 1, 2, 3$) и высшие ($k = 4, 5, 6, 7, 8$) ядерные магические числа задаются двумя полиномиальными ветвями носителя $O_2(3)$ (Книга 1, ф-лы `(195)`–`(196)`):

$$
M_{\mathrm{magic}}^{(\mathrm{low})}(m) = \frac{m(m + 1)(m + 2)}{3} \in \{2, 8, 20\}, \qquad
M_{\mathrm{magic}}^{(\mathrm{high})}(k) = \frac{k(k^2 + 5)}{3} \in \{28, 50, 82, 126, 184\}.
$$

На восьмой оболочке $k = |\triangle(3)| = 8$ полином высшей ветви совпадает с удвоенной мощностью третьей координационной сферы кубооктаэдра $S_3(3) = 92$ ([07b](07b-cuboctahedron-spheres-and-surface.md)) и с разностью удвоенного трёхсферного шара без центра $S_1(3) + S_2(3) + S_3(3) = 12 + 42 + 92 = 146$ и двух внутренних сфер $S_1(3) + S_2(3) = 54$:

$$
N_{\mathrm{island}}(3) = M_{\mathrm{magic}}^{(\mathrm{high})}(8) = \frac{8(8^2 + 5)}{3} = 184 = 2\,S_3(3) = 2(146) - 2(54).
$$

## Доказательство (`Machine`): [Формальная верификация ядерных магических чисел в Lean 4](../proofs/nuclear-magic-numbers-lean4.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean) · `superheavy_synthesis_recipes_and_uranium_shell_transfer_to_island_184`

## Доказательство (`Text`): [Вывод ядерных магических чисел из полиномиальных ветвей O_2(3)](../proofs/nuclear-magic-numbers-text.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

Подстановка $m = 1, 2, 3$ в тетраэдрическую ветвь $\frac{m(m+1)(m+2)}{3}$ даёт $\{2, 8, 20\}$, а подстановка $k = 4, 5, 6, 7, 8$ в спин-орбитальную ветвь $\frac{k(k^2 + d_{\mathrm{out}}(E))}{d} = \frac{k(k^2+5)}{3}$ даёт $\{28, 50, 82, 126, 184\}$. Поскольку $S_1(3) = 12$, $S_2(3) = 42$, $S_3(3) = 92$, имеем $S_1 + S_2 = 54$, $S_1 + S_2 + S_3 = 146$ и $2 \cdot 146 - 2 \cdot 54 = 2 \cdot 92 = 184 = M_{\mathrm{magic}}^{(\mathrm{high})}(8)$.

## Следствия

- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Автономный отбор шести биометаллов в тетрапиррольной клетке N_4](../next-steps/24b-tetrapyrrole-biometal-selection.md)
- [Предсказание синтеза сверхтяжёлых ядер острова стабильности N = 184 в двухсферном канале U-238 + U-238](../predictions/island-of-stability-184.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
