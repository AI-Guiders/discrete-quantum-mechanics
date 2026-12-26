# Матричный комплекс когомологий де Рама и обращение нильпотентных матриц

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `71/187` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
- [Четырёхканальный нильпотентный каскадный оператор M_chan = I_4 + N_nil](../operators/four-channel-nilpotent-cascade-operator.md)

Граничные матрицы инцидентности $D_0$ (рёбра), $D_1$ (грани) и $D_2$ (трёхмерные ячейки) удовлетворяют условиям комплекса де Рама, а любая унипотентная матрица с нильпотентной добавкой третьей степени обращается в кольце $M_n(\mathbb{Z})$ без деления:

$$
D_1 D_0 = 0, \qquad
D_2 D_1 = 0, \qquad
(I_n + N_{\mathrm{nil}})^{-1} = I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2 \quad (N_{\mathrm{nil}}^3 = 0).
$$

## Доказательство (`Machine`): [Формальное доказательство комплекса де Рама в Lean 4](../proofs/26g-de-rham-cohomology-and-nilpotent-inversion-lean4.md)

*Lean 4:* [`lean/Constructive/LogicCohomology.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/LogicCohomology.lean) · `thm5_constructive_de_rham_cohomology_nilpotent_algebra_and_banach_tarski_free_measure`

## Доказательство (`Text`): [Доказательство комплекса де Рама и обращения нильпотентных матриц](../proofs/26g-de-rham-cohomology-and-nilpotent-inversion-text.md)

*Источник:* [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Равенства $D_1 D_0 = 0$ и $D_2 D_1 = 0$ выражают согласованность ориентаций границы (сумма инцидентных ориентированных пар противоположна). Для нильпотентной матрицы $N_{\mathrm{nil}}^3 = 0$ прямое умножение в $M_n(\mathbb{Z})$ даёт:

$$
(I_n + N_{\mathrm{nil}})(I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2) = I_n + N_{\mathrm{nil}}^3 = I_n.
$$

## Следствия

- [Четырёхканальная голономная томография сред и обращение 4D-нильпотентного томографа без деления](four-channel-nilpotent-holonomy-tomography.md)
- [Конструктивная теория меры Жордана — Лебега как 2D-потенциал Стокса на произведении деревьев Штерна — Броко](../next-steps/constructive-jordan-lebesgue-stokes-measure.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Теория возмущений (квантовая механика)](../theories/perturbation-theory.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
