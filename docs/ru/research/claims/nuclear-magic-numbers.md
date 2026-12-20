# Ядерные магические оболочки на кубооктаэдрическом носителе

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `112/136` · **Язык:** `ru-RU`

## Предпосылки

- [Ёмкости атомных подоболочек (s, p, d, f) из инвариантов O_2(3)](atomic-subshells-spdf.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

Низшие ($m = 1, 2, 3$) и высшие ($k = 4, 5, 6, 7$) ядерные магические числа задаются двумя полиномиальными ветвями носителя $O_2(3)$:


$$
M_{\mathrm{magic}}^{(\mathrm{low})}(m) = \frac{m(m + 1)(m + 2)}{3} \in \{2, 8, 20\}, \qquad
M_{\mathrm{magic}}^{(\mathrm{high})}(k) = \frac{k(k^2 + 5)}{3} \in \{28, 50, 82, 126\}.
$$

## Доказательство (`Machine`): [Формальная верификация ядерных магических чисел в Lean 4](../proofs/nuclear-magic-numbers-lean4.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean) · `superheavy_synthesis_recipes_and_uranium_shell_transfer_to_island_184`

## Доказательство (`Text`): [Вывод ядерных магических чисел из полиномиальных ветвей O_2(3)](../proofs/nuclear-magic-numbers-text.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

Подстановка $m = 1, 2, 3$ в тетраэдрическую ветвь $\frac{m(m+1)(m+2)}{3}$ даёт $\{2, 8, 20\}$, а подстановка $k = 4, 5, 6, 7$ в спин-орбитальную кубооктаэдрическую ветвь $\frac{k(k^2+5)}{3}$ даёт $\{28, 50, 82, 126\}$.

## Следствия

- [Автономный отбор шести биометаллов в тетрапиррольной клетке N_4](24b-tetrapyrrole-biometal-selection.md)
- [Остров стабильности N_island = 184 из двухсферного уранового переноса](island-of-stability-184.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
