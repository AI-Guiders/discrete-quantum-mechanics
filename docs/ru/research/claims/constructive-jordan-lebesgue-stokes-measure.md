# Конструктивная теория меры Жордана — Лебега как 2D-потенциал Стокса на произведении деревьев Штерна — Броко

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `96/199` · **Язык:** `ru-RU`

## Предпосылки

- [Конструктивное построение R и C через дерево Штерна–Броко и теорема Мальцева](29c-constructive-reals-stern-brocot-and-malcev.md)
- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)
- [Матричный комплекс когомологий де Рама и обращение нильпотентных матриц](26g-de-rham-cohomology-and-nilpotent-inversion.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)

Классическая теория меры Бореля — Лебега в сорте $\mathcal{T}$ существенно опирается на актуальный континуум $\mathbb{R}$, счётную аддитивность на $\sigma$-алгебрах и неконструктивную аксиому выбора (`Classical.choice`). На конструктивном ядре (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`, [`Constructive/StokesJordanLebesgueMeasure.lean`](../../lean/Constructive/StokesJordanLebesgueMeasure.lean)) вся двумерная площадь подграфика $G_f$ строится над произведением деревьев Штерна — Броко $\mathrm{SL}_2(\mathbb{Z}) \times \mathrm{SL}_2(\mathbb{Z})$ ([конструктивные поля и дерево Штерна — Броко](29c-constructive-reals-stern-brocot-and-malcev.md)), где каждый шаг медиантного измельчения сохраняет унимодулярный интервальный вронскиан $\Delta(p_L, q_L, p_R, q_R) = p_R q_L - p_L q_R \equiv 1$, так что ширина элементарного интервала имеет единичный числитель $\Delta x_i = \frac{1}{q_{L,i}\,q_{R,i}}$.

## 1. Глобальная дискретная формула Грина — Стокса и аддитивность Штерна — Броко

Двумерная форма площади элементарного плакета $dS = \Delta x \wedge \Delta y$ ([комплекс де Рама](26g-de-rham-cohomology-and-nilpotent-inversion.md), [кограничные операторы](../operators/coboundary-operators.md)) представляется двумя калибровочно-эквивалентными дискретными $1$-формами потенциала, отличающимися на точный дифференциал $\alpha_2 - \alpha_1 = d(xy)$:

- **Вертикальный потенциал Римана ($\alpha_1 = -y\,dx$):** глобальное суммирование по частям (`thm_global_discrete_green_stokes`) на произвольной сетке $m \times n$ сокращает все внутренние горизонтальные рёбра с $M_{i,j} = M_{i,j-1}$ и сводит двойную сумму площади `riemannColumnSum` к граничной циркуляции.
- **Горизонтальный потенциал слоёв Лебега ($\alpha_2 = x\,dy$):** аналогично сокращаются все внутренние вертикальные рёбра с $M_{i-1,j} = M_{i,j}$, и `lebesgueLayerSum` сводится к граничной циркуляции того же контура; обе граничные суммы тождественно равны (`thm_fubini_riemann_lebesgue_duality`, `thm_subgraph_layer_cake_duality`).
- На произвольной замкнутой ломаной в $\mathbb{Z}^2$ удвоенная разность $2 d(xy) = (x_1 + x_2)(y_2 - y_1) + (y_1 + y_2)(x_2 - x_1)$ телескопируется в $0$ (`thm_stokes_gauge_coboundary_exact`).
- Четырёхплакетное медиантное разбиение Штерна — Броко точно сохраняет площадь без деления (`thm_stern_brocot_plaquette_subdivision_additivity`).

## 2. Два разных класса бесконечности: неограниченное время vs конечное пространство

В этой конструктивной модели принципиально разделены два разных класса бесконечности:

- **По времени (потенциальная бесконечность — без ограничения):** глубина уточнения, горизонт покрытия $K \in \mathbb{N}$, длина слова шагов $w : \mathrm{List}\,\mathbb{Z}$, индекс перечисления узлов `calkinWilf k` и масштаб поиска $Q$ могут расти неограниченно — можно совершать сколько угодно тактов уточнения.

- **По пространству (жёсткая конечная ограниченность):** на каждом такте объект остаётся конечным, а его пространственная мера, суммарная ширина покрытия и зазор вилки **равномерно ограничены сверху** независимо от числа тактов:
    
    - `dyadicCoverSum K < 2 ^ K` (`dyadic_cover_lt_inv`): при любом горизонте времени $K \in \mathbb{N}$ суммарная ширина покрывающих интервалов для $\mathbb{Q}_+$ строго меньше $1/N$;
    - `bracketFoldU - bracketFoldL ≤ u0 - l0` (`thm_jordan_bilateral_bracket_enclosure` через `ModelTheoreticLimit.thm17`): при любом числе шагов уточнения в `w` зазор вилки Жордана не выходит за пределы исходного конечного объёма.

Именно это разделение позволяет обходиться без актуально-бесконечных контейнеров, $\sigma$-алгебр и аксиомы выбора.

## 3. Доказанные и верифицированные теоремы (`0 Classical.choice`, `0 sorryAx`)

1.  **Глобальный дискретный Грин — Стокс и плакеты Штерна — Броко:** `thm_fubini_riemann_lebesgue_duality`, `thm_subgraph_layer_cake_duality`, `thm_global_discrete_green_stokes`, `thm_stokes_gauge_coboundary_exact`, `thm_stern_brocot_plaquette_subdivision_additivity`.

2.  **Конечная мера Жордана и градуированная «мера ноль» для $\mathbb{Q}_+$:**
    
    - двусторонняя вилка `bracketFoldL` / `bracketFoldU` (`thm_jordan_bilateral_bracket_enclosure`, редукция к `ModelTheoreticLimit.thm17`);
    - диадическое сжатие (`dyadic_cover_lt_inv`) и сохранение унимодулярного вронскиана при сдвиге в $\mathrm{SL}_2(\mathbb{Z})$ (`sl2_neighbor_shift_preserves_wronskian`);
    - конкретное перечисление Калкина — Уилфа `calkinWilf` ($p_k, q_k > 0$, $\gcd(p_k, q_k) = 1$) с попаданием каждого узла в вилку $I_k(N)$ и суммарной шириной $< 1/N$ (`thm_calkin_wilf_rationals_graded_measure_zero`).

3.  **Бескорневые интегральные неравенства над $\mathbb{Z}$:**
    
    - общее взвешенное тождество Коши — Бине (`thm_weighted_cauchy_binet_identity`), из которого как частные случаи следуют тождества Лагранжа — Коши — Буняковского (`thm_weighted_lagrange_cauchy_schwarz_identity`, остаток $\sum_{i<j} w_i w_j (a_i b_j - a_j b_i)^2 \ge 0$) и Чебышёва (`thm_weighted_chebyshev_identity`, остаток $\sum_{i<j} w_i w_j (a_i - a_j)(b_i - b_j)$);
    - бескорневое неравенство Минковского для $L^2$ (`thm_root_free_minkowski_l2`);
    - целочисленное неравенство Юнга — Лежандра $(m+k) a^m b^k \le m a^{m+k} + k b^{m+k}$ (`thm_integer_young_inequality`), вариационная форма Гёльдера — Юнга (`thm_variational_holder_young_inequality`) и **полная мультипликативная форма Гёльдера** (`thm_multiplicative_holder_inequality`) для всех $m, k, n \in \mathbb{N}$ и $w_i, a_i, b_i \ge 0$.

4.  **Сшивка с `MathlibBridge` (`lean/MathlibBridge/MathlibBridge/StokesJordanLebesgueBridge.lean`):**
    
    - `Measure.count` на `Fin m × Fin n` (`riemann_lebesgue_eq_bochner_count_integral`);
    - непрерывная мера Лебега `MeasureTheory.volume` на $\mathbb{R} \times \mathbb{R}$ для произвольных монотонных вещественных и рациональных сеток Грина — Стокса (`plaquette_volume_eq_real_area`, `real_grid_green_stokes_eq_lebesgue_bochner_integral`, `rational_grid_green_stokes_eq_lebesgue_bochner_integral`);
    - обобщённое неравенство Юнга для любых $a, b \in \mathbb{Q}_{\ge 0}$ (`rational_young_real_bridge`) и подъём Вейерштрасса на $S^1 \subset \mathbb{C}$ (`weierstrass_lift_unit_circle_complex_real`, `weierstrass_lift_unit_circle_complex`).

5.  **Численная проверка (`python-mathematics/verify_stokes_jordan_lebesgue.py`):** точная арифметика `int`/`Fraction` (`0 float`).

*Границы применимости (вне настоящего утверждения):* неравенство Минковского в конструктивном ядре доказано для $L^2$ (обобщение на произвольные рациональные $p = (m+k)/m$ — отдельная задача); конкретная пара шагов уточнения `stepL`/`stepU` для заданного класса функций в Lean 4 пока не инстанцирована (проверена общая теорема об инварианте вилки и численный пример $x^2$ на $[0, 1]$ в Python).

## Доказательство (`Machine`): [Конструктивное доказательство меры Жордана — Лебега в Lean 4 (StokesJordanLebesgueMeasure.lean)](../proofs/constructive-jordan-lebesgue-stokes-measure-lean4.md)

*Lean 4:* [`lean/Constructive/StokesJordanLebesgueMeasure.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/StokesJordanLebesgueMeasure.lean) · `thm_global_discrete_green_stokes, thm_calkin_wilf_rationals_graded_measure_zero, thm_weighted_cauchy_binet_identity, thm_integer_young_inequality, thm_multiplicative_holder_inequality, thm42_constructive_jordan_lebesgue_stokes_measure`

## Доказательство (`Machine`): [Сшивка конструктивной меры Жордана — Лебега с Mathlib (StokesJordanLebesgueBridge.lean)](../proofs/constructive-jordan-lebesgue-stokes-measure-mathlib.md)

*Lean 4 (Mathlib):* [`lean/MathlibBridge/MathlibBridge/StokesJordanLebesgueBridge.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MathlibBridge/MathlibBridge/StokesJordanLebesgueBridge.lean) · `riemann_lebesgue_eq_bochner_count_integral, rational_young_real_bridge, plaquette_volume_eq_real_area, real_grid_green_stokes_eq_lebesgue_bochner_integral, rational_grid_green_stokes_eq_lebesgue_bochner_integral, weierstrass_lift_unit_circle_complex_real, dyadicCoverSum_real_lt_inv, calkinWilf_real_mem_cover`

## Доказательство (`Text`): [Текстовое доказательство конструктивной меры Жордана — Лебега как 2D-потенциала Стокса](../proofs/constructive-jordan-lebesgue-stokes-measure-text.md)

*Lean 4:* [`lean/Constructive/StokesJordanLebesgueMeasure.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/StokesJordanLebesgueMeasure.lean)

Конструктивное ядро доказательства реализовано над $\mathbb{Z}$ и $\mathbb{N}$ без актуального континуума $\mathbb{R}$, $\sigma$-алгебр, деления, корней и аксиомы выбора (`0 Classical.choice`, `0 sorryAx`, `0 Mathlib`) в `lean/Constructive/StokesJordanLebesgueMeasure.lean`; сшивка с классическим интегралом Бохнера — в `lean/MathlibBridge/MathlibBridge/StokesJordanLebesgueBridge.lean`; точная численная проверка на `int`/`Fraction` — в `python-mathematics/verify_stokes_jordan_lebesgue.py`.

## 1. Глобальная дискретная формула Грина — Стокса и аддитивность Штерна — Броко

Пусть задана произвольная конечная сетка с координатами $x_0, \dots, x_m \in \mathbb{Z}$, $y_0, \dots, y_n \in \mathbb{Z}$, шагами $w^x_i = x_{i+1} - x_i$, $w^y_j = y_{j+1} - y_j$ и произвольной матрицей индикаторов/весов $M_{i,j} \in \mathbb{Z}$ (в частности, матрицей подграфика $M_{i,j} = \mathbf{1}_{j < h(i)}$).

1.  **Перестановка конечных сумм (`thm_fubini_riemann_lebesgue_duality`).** Индукцией по $m$ и линейностью `sumFin` доказывается точное равенство вертикальной суммы столбцов Римана и горизонтальной суммы слоёв уровня Лебега:

$$
\sum_{i=0}^{m-1} w^x_i \sum_{j=0}^{n-1} M_{i,j} w^y_j
\;=\;
\sum_{j=0}^{n-1} w^y_j \sum_{i=0}^{m-1} M_{i,j} w^x_i.
$$

2.  **Дискретное суммирование по частям (`thm_global_discrete_green_stokes`).** Для любой последовательности $f_j$ и координат $y_j$ индукцией по $n$ верно тождество Абеля:

$$
\sum_{j=0}^{n-1} f_j (y_{j+1} - y_j)
\;=\;
f_{n-1} y_n - \sum_{j=0}^{n-1} (f_j - f_{j-1})\,y_j \qquad (f_{-1} := 0).
$$

Применяя его к каждому столбцу $i$ по $j$, получаем равенство двойной суммы площади граничной циркуляции $1$-формы $\alpha_1 = -y\,dx$: все внутренние горизонтальные рёбра с $M_{i,j} = M_{i,j-1}$ дают нулевой скачок и сокращаются. Аналогично по строкам $j$ двойная сумма площади равна граничной циркуляции $\alpha_2 = x\,dy$, где сокращаются все внутренние вертикальные рёбра с $M_{i-1,j} = M_{i,j}$. По п. 1 обе граничные циркуляции равны между собой.

3.  **Точная кограница на замкнутой ломаной (`thm_stokes_gauge_coboundary_exact`).** Удвоенная разность $\alpha_2 - \alpha_1 = d(xy)$ на ребре $(x_1, y_1) \to (x_2, y_2)$ записывается без деления как

$$
(x_1 + x_2)(y_2 - y_1) + (y_1 + y_2)(x_2 - x_1) \;=\; 2(x_2 y_2 - x_1 y_1).
$$

Вдоль любой конечной замкнутой ломаной сумма этих реберных членов телескопируется в $0$.

4.  **Аддитивность медиантного дробления Штерна — Броко (`thm_stern_brocot_plaquette_subdivision_additivity`).** По теореме 41 из `ModelTheoreticLimit.lean` медианты $(p_M, q_M) = (p_L + p_R, q_L + q_R)$ и $(r_M, s_M) = (r_L + r_R, s_L + s_R)$ сохраняют интервальные вронскианы $\Delta_x$ и $\Delta_y$. Умножение на общий знаменатель даёт точное сохранение площади при разбиении плакета на $4$ подплакета:

$$
\Delta_{x,L}\Delta_{y,L} q_R s_R + \Delta_{x,L}\Delta_{y,R} q_R s_L + \Delta_{x,R}\Delta_{y,L} q_L s_R + \Delta_{x,R}\Delta_{y,R} q_L s_L
\;=\;
\Delta_x \Delta_y q_M s_M.
$$

Одномерная аддитивность $\Delta_{x,L} q_R + \Delta_{x,R} q_L = \Delta_x q_M$ получается как частный случай при $(r_L, s_L, r_R, s_R) = (0, 1, 1, 1)$ и сокращении на $2$.

## 2. Конечная мера Жордана и градуированная «мера ноль» для $\mathbb{Q}_+$

1.  **Двусторонняя вилка Жордана (`thm_jordan_bilateral_bracket_enclosure`).** Сводится напрямую к ветке монотонной двусторонней вилки `bracketFoldL` / `bracketFoldU` в теореме 17 (`ModelTheoreticLimit.lean`): если каждый шаг уточнения сохраняет $l \le l' \le A \le u' \le u$, то на любом конечном слове уточнений $w$ выполнено $l_0 \le L_w \le A \le U_w \le u_0$, $0 \le U_w - L_w \le u_0 - l_0$, а при $U_w - L_w = 0$ имеем $L_w = U_w = A$.

2.  **Диадический модуль сжатия (`dyadic_cover_lt_inv`) и сдвиг в $\mathrm{SL}_2(\mathbb{Z})$ (`sl2_neighbor_shift_preserves_wronskian`).** Определим $S_0 = 0$, $S_{K+1} = 2 S_K + 1$. Индукцией по $K$ получаем $S_K + 1 = 2^K$, откуда для всякого $N > 0$ и всякого конечного горизонта $K$:

$$
N \cdot S_K \;<\; N \cdot 2^K,
\qquad\text{т. е.}\qquad
\sum_{k=0}^{K-1} \frac{1}{N \cdot 2^{k+1}} = \frac{S_K}{N \cdot 2^K} < \frac{1}{N}.
$$

Независимо, сдвиг левого соседа $(p_0, q_0) \mapsto (p_0 + m p, q_0 + m q)$ сохраняет вронскиан $\Delta(p_0, q_0, p, q)$ и при $q > 0$, $q_0 \ge 0$ обеспечивает рост знаменателя $m q^2 \le q(q_0 + m q)$.

3.  **Конкретное покрытие дерева Калкина — Уилфа (`thm_calkin_wilf_rationals_graded_measure_zero`).** Определим `calkinWilf 0 = (1, 1)`, левый потомок $(p, p+q)$, правый $(p+q, q)$. Сильной индукцией доказываются строгая положительность $p_k, q_k > 0$ и взаимная простота $\gcd(p_k, q_k) = 1$. Покрывая каждый $k$-й узел симметричным интервалом

$$
I_k(N) = \left[\frac{p_k \cdot N \cdot 2^{k+2} - q_k}{q_k \cdot N \cdot 2^{k+2}},\; \frac{p_k \cdot N \cdot 2^{k+2} + q_k}{q_k \cdot N \cdot 2^{k+2}}\right]
$$

ширины $\frac{1}{N \cdot 2^{k+1}}$, получаем кросс-умноженную принадлежность $p_k / q_k \in I_k(N)$ (сводится к $-q_k^2 \le 0 \le q_k^2$) и суммарную ширину $< 1/N$ на любом конечном горизонте $K$.

## 3. Бескорневые интегральные неравенства над $\mathbb{Z}$

1.  **Взвешенное тождество Коши — Бине (`thm_weighted_cauchy_binet_identity`).** Индукцией по $n$ для любых $w, u, v, x, y : \mathbb{N} \to \mathbb{Z}$ доказывается:

$$
\left(\sum_{i=0}^{n-1} w_i u_i x_i\right)\left(\sum_{j=0}^{n-1} w_j v_j y_j\right)
-
\left(\sum_{i=0}^{n-1} w_i u_i y_i\right)\left(\sum_{j=0}^{n-1} w_j v_j x_j\right)
\;=\;
\sum_{0 \le i < j < n} w_i w_j (u_i v_j - u_j v_i)(x_i y_j - x_j y_i).
$$

- Подстановка $(u, v) = (x, y) = (a, b)$ даёт **тождество Лагранжа — Коши — Буняковского** (`thm_weighted_lagrange_cauchy_schwarz_identity`) с остатком $\sum_{i<j} w_i w_j (a_i b_j - a_j b_i)^2 \ge 0$ при $w_i \ge 0$ (`thm_weighted_cauchy_schwarz_nonneg`).
- Подстановка $(u, v) = (1, a)$, $(x, y) = (1, b)$ даёт **тождество Чебышёва** (`thm_weighted_chebyshev_identity`) с остатком $\sum_{i<j} w_i w_j (a_i - a_j)(b_i - b_j) \ge 0$ при согласованной монотонности (`thm_weighted_chebyshev_nonneg`).
- Из Коши — Буняковского раскрытием $(a_i + b_i)^2$ выводится бескорневое **неравенство Минковского для $L^2$** (`thm_root_free_minkowski_l2`): $(S_{a+b} - S_{aa} - S_{bb})^2 \le 4 S_{aa} S_{bb}$.

2.  **Целочисленное неравенство Юнга — Лежандра (`thm_integer_young_inequality`).** Для всех $m, k \in \mathbb{N}$ и $a, b \ge 0$:

$$
(m + k)\, a^m b^k \;\le\; m\, a^{m+k} + k\, b^{m+k}.
$$

По симметрии $(a, m) \leftrightarrow (b, k)$ достаточно рассмотреть случай $b \le a$. Используя геометрическую сумму $G_d(a, b) = \sum_{r=0}^{d-1} a^r b^{d-1-r}$, для которой $(a - b) G_d = a^d - b^d$, $d b^{d-1} \le G_d \le d a^{d-1}$, получаем:

$$
m a^{m+k} + k b^{m+k} - (m + k) a^m b^k
\;=\;
(a - b)\bigl(m a^m G_k - k b^k G_m\bigr) \;\ge\; 0,
$$

так как $m a^m G_k \ge m k a^m b^{k-1} \ge m k a^{m-1} b^k \ge k b^k G_m$. Почленное суммирование с весами $w_i \ge 0$ и масштабами $u, v \ge 0$ даёт вариационную форму **Гёльдера — Юнга** (`thm_variational_holder_young_inequality`) для любых рациональных сопряжённых показателей $p = (m+k)/m$, $q = (m+k)/k$.

## 4. Сшивка с `MathlibBridge`, численная проверка и честные границы

- **Мост в `Mathlib` (`lean/MathlibBridge/MathlibBridge/StokesJordanLebesgueBridge.lean`):**
    
    - `riemannColumnSum` и `lebesgueLayerSum` совпадают с интегралом Бохнера по счётной мере `Measure.count` на `Fin m × Fin n` (`riemann_lebesgue_eq_bochner_count_integral`);
    - для произвольной монотонной **вещественной** (и, как следствие, **рациональной** / Штерна — Броко) сетки интеграл Бохнера ступенчатой функции по **непрерывной мере Лебега `volume` на `ℝ × ℝ`** точно равен обеим граничным циркуляциям Грина — Стокса `α₁ = -y dx` и `α₂ = x dy` (`real_grid_green_stokes_eq_lebesgue_bochner_integral`, `rational_grid_green_stokes_eq_lebesgue_bochner_integral`, `plaquette_volume_eq_real_area`);
    - неравенство Юнга — Лежандра поднято на **произвольные неотрицательные рациональные** $a, b \in \mathbb{Q}$ (`rational_young_real_bridge`, откуда `integer_young_real_bridge` — частный случай);
    - подъём Вейерштрасса $(C, S) \mapsto (C^2 - S^2, 2CS)/(C^2 + S^2)$ попадает на единичную окружность $S^1 \subset \mathbb{C}$ (`Complex.normSq z = 1`) для произвольных $C, S \in \mathbb{R}$ с $C^2 + S^2 > 0$ (`weierstrass_lift_unit_circle_complex_real`, с целочисленным следствием `weierstrass_lift_unit_circle_complex` от `thm41`);
    - `dyadicCoverSum K / (N · 2^K) < 1/N` в $\mathbb{R}$; узлы Калкина — Уилфа принадлежат `Set.Icc`.

- **Численная проверка (`python-mathematics/verify_stokes_jordan_lebesgue.py`):** 13 сеток Грина — Стокса (58 обнулённых внутренних рёбер), 25 случайных замкнутых многоугольников, 256 унимодулярных плакетов Штерна — Броко (точная площадь $1$), 60 узлов Калкина — Уилфа для $N \in \{1, 10, 1000\}$ (плюс контраст с единственным интервалом на $[0, 1]$ с зазором $0{,}9091$), 30 испытаний Коши — Бине / Лагранжа / Чебышёва / Минковского, 8100 точек сетки Юнга — Лежандра, 20 испытаний Гёльдера — Юнга и вилка Жордана для $x^2$ на $[0, 1]$ ($n = 128$, зазор $1/128$). Все проверки выполнены в точной арифметике `int`/`Fraction`.

- **Два разных класса бесконечности (потенциальное время vs конечное пространство):** во всех конструктивных теоремах глубина уточнения, горизонт $K$, длина слова $w$ и масштаб $Q$ не ограничены (потенциальная бесконечность по времени), тогда как пространственная мера, суммарная ширина покрытия (`dyadicCoverSum K < 2 ^ K`) и зазор вилки (`bracketFoldU - bracketFoldL ≤ u0 - l0`) равномерно ограничены сверху независимо от числа тактов.

- **Границы применимости (вне настоящего утверждения):**
    
    1.  Неравенство Минковского доказано для $L^2$ (обобщение на произвольные рациональные $p = (m+k)/m$ оставлено отдельным шагом).
    2.  Конкретная пара шагов уточнения `stepL`/`stepU` для заданного класса функций в Lean 4 пока не инстанцирована (проверена общая теорема об инварианте вилки из `thm17`, численный пример $x^2$ выполнен в Python).

- **Полная мультипликативная форма Гёльдера (`thm_multiplicative_holder_inequality`) доказана конструктивно (`0 Classical.choice`, `0 sorryAx`):**
    из вариационной формы с параметрами $(u, v) = (p, Q)$, где $p = \mathrm{findMaxNatLe}$ удовлетворяет $S_A p^d \le S_B Q^d < S_A (p+1)^d$ ($d = m + k$), получается $p^D S_{ab}^d < (p+1)^D S_A^m S_B^k$ ($D = m d$). При $Q = (D(Y+1) + 1) S_A$ конструктивное неравенство Бернулли $(x - D) x^D \le x (x - 1)^D$ (`int_bernoulli_ratio_bound`) исключает возможность $Y + 1 \le S_{ab}^d$.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
