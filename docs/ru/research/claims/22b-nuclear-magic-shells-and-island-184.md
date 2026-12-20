# 22b. Ядерные магические оболочки и остров стабильности N = 184

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [22a. Подоболочки (s, p, d, f) и благородные газы из инвариантов O_2(3)](22a-periodic-shells-and-noble-gases.md)

## Утверждение

1. Низшие ($m = 1, 2, 3$) и высшие ($k = 4, 5, 6, 7$) ядерные магические числа задаются двумя полиномиальными ветвями носителя $O_2(3)$:

    $$
    M_{\mathrm{magic}}^{(\mathrm{low})}(m) = \frac{m(m + 1)(m + 2)}{3} \in \{2, 8, 20\}, \qquad
    M_{\mathrm{magic}}^{(\mathrm{high})}(k) = \frac{k(k^2 + 5)}{3} \in \{28, 50, 82, 126\}.
    $$

2. В ядре $^{238}_{92}\mathrm{U}_{146}$ число протонов равно ёмкости третьей координационной сферы кубооктаэдра $Z(\mathrm{U}) = S_3(3) = 92$, а число нейтронов — сумме первых трёх сфер $N(^{238}\mathrm{U}) = S_1 + S_2 + S_3 = 12 + 42 + 92 = 146$. При двухсферном слиянии $^{238}_{92}\mathrm{U}_{146} + {}^{238}_{92}\mathrm{U}_{146}$ сброс внутренних сфер $2(S_1 + S_2) = 108$ оставляет удвоенную третью сферу — магическое число нейтронов острова стабильности:

    $$
    N_{\mathrm{island}} = 2\,N(^{238}\mathrm{U}) - 2\,(S_1 + S_2) = 2\,S_3(3) = 184.
    $$

## Доказательство (`Machine`): [Формальная верификация ядерных оболочек и острова стабильности N = 184 в Lean 4](../proofs/22b-nuclear-magic-shells-and-island-184-lean4.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean) · `superheavy_synthesis_recipes_and_uranium_shell_transfer_to_island_184`



## Доказательство (`Text`): [Вывод ядерных магических чисел и острова стабильности N = 184](../proofs/22b-nuclear-magic-shells-and-island-184-text.md)

*Источник:* [`book/sources/chapters/course/05-stage5-chemistry.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/05-stage5-chemistry.tex)

Вычисление полиномиальных ветвей в $d = 3$ даёт стандартный ряд ядерных магических чисел:

$$
\frac{m(m + 1)(m + 2)}{3}\Big|_{m = 1, 2, 3} = \{2, 8, 20\}, \qquad
\frac{k(k^2 + 5)}{3}\Big|_{k = 4, 5, 6, 7} = \{28, 50, 82, 126\}.
$$

По решению задачи [числа узлов координационной сферы кубооктаэдра](../problems/cuboctahedron-shell-capacity-10k2-2.md) первые три сферы имеют ёмкости $S_1 = 12$, $S_2 = 42$, $S_3 = 92$. В ядре $^{238}_{92}\mathrm{U}_{146}$ число протонов равно $S_3 = 92$, а число нейтронов равно сумме первых трёх сфер $N(^{238}\mathrm{U}) = 12 + 42 + 92 = 146$.

При двухсферном слиянии двух ядер $^{238}_{92}\mathrm{U}_{146}$ сброс двух внутренних нейтронных сфер $2(S_1 + S_2) = 2(12 + 42) = 108$ оставляет:

$$
N_{\mathrm{island}} = 2 \cdot 146 - 108 = 292 - 108 = 184 = 2\,S_3(3).
$$

## Следствия (где используется)

- [24b. Автономный отбор шести биометаллов в тетрапиррольной клетке N_4](24b-tetrapyrrole-biometal-selection.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [22a. Подоболочки (s, p, d, f) и благородные газы из инвариантов O_2(3)](22a-periodic-shells-and-noble-gases.md) | [22c. Следствие: фиксация изотопа золота 197_79 Au_118 тождествами Безу на Z_512](22c-gold-197-bezout-lock.md) →
