# Матричный комплекс когомологий де Рама и обращение нильпотентных матриц

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `72/202` · **Язык:** `ru-RU`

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

1.  **Нильпотентность $D_1 D_0 = 0$ (градиент-ротор):** для любого ориентированного плакета (грани) $f$ с циклом вершин $(v_0 \to v_1 \to \dots \to v_{k-1} \to v_0)$ строка матрицы $D_1 D_0$ на паре $(f, v)$ есть сумма коэффициентов рёбер $e = (v_i \to v_{i+1})$, инцидентных $v$:
    
    - каждая вершина $v_i$ цикла входит ровно в **два** ребра границы — один раз как конец (`+1`) и один раз как начало (`-1`);
    - следовательно, $(D_1 D_0)_{f, v} = (+1) + (-1) = 0$ для всех $(f, v)$, т. е. $D_1 D_0 = 0$.

2.  **Нильпотентность $D_2 D_1 = 0$ (ротор-дивергенция):** для любой ориентированной $3$-клетки $c$ каждое внутреннее $2$-ребро $e$ её замкнутой границы разделяет ровно **две** соседние грани $f_1, f_2 \subset \partial c$ с противоположными индуцированными ориентациями. Сумма вкладов по всем граням $\partial c$ даёт $(D_2 D_1)_{c, e} = (+1) + (-1) = 0$, т. е. $D_2 D_1 = 0$.

3.  **Конечный ряд Неймана в $M_n(\mathbb{Z})$ без деления:** пусть $N_{\mathrm{nil}} \in M_n(\mathbb{Z})$ удовлетворяет $N_{\mathrm{nil}}^3 = 0$. Прямое раскрытие скобок даёт:
    $$(I_n + N_{\mathrm{nil}})(I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2) = I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2 + N_{\mathrm{nil}} - N_{\mathrm{nil}}^2 + N_{\mathrm{nil}}^3 = I_n + 0 = I_n.$$
    Аналогично проверяется умножение слева: $(I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2)(I_n + N_{\mathrm{nil}}) = I_n + N_{\mathrm{nil}}^3 = I_n$. Все коэффициенты лежат в $\mathbb{Z}$, деление не требуется. Машинная проверка: `lean/Constructive/LogicCohomology.lean`.

## Следствия

- [Конструктивная теория меры Жордана — Лебега как 2D-потенциал Стокса на произведении деревьев Штерна — Броко](constructive-jordan-lebesgue-stokes-measure.md)
- [Четырёхканальная голономная томография сред и обращение 4D-нильпотентного томографа без деления](four-channel-nilpotent-holonomy-tomography.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Теория возмущений (квантовая механика)](../theories/perturbation-theory.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
