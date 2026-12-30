---
type: Claim
title: "Конструктивная теория меры Жордана — Лебега как 2D-потенциал Стокса на произведении деревьев Штерна — Броко"
description: "Построение двумерной меры и интеграла без актуального континуума R, сигма-алгебр Бореля — Лебега и аксиомы выбора (0 Classical.choice, 0 sorryAx): глобальная дискретная формула Грина — Стокса на произвольной сетке m x n, аддитивность медиантных плакетов Штерна — Броко, вилка Жордана, градуированная мера ноль для дерева Калкина — Уилфа, взвешенное тождество Коши — Бине (Лагранж — Коши — Буняковский и Чебышёв), L^2-Минковский, целочисленный Юнг — Лежандр и полный мультипликативный Гёльдер с непрерывной сшивкой с мерой Лебега volume на R^2 и подъёмом Вейерштрасса на S^1 in C."
tags:
  - theorem
  - measure-theory
  - stern-brocot
  - stokes-theorem
  - constructive-math
  - calkin-wilf
  - dqm
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T13:00:00Z"
status: stable
domain: foundations
sort: "M->T"
osn_kind: Theorem
depends_on:
  - claims/29c-constructive-reals-stern-brocot-and-malcev.md
  - claims/26a-constant-wronskian-and-newton-leibniz.md
  - claims/26g-de-rham-cohomology-and-nilpotent-inversion.md
  - claims/12a-a10-flux-quantization.md
  - operators/coboundary-operators.md
language: ru-RU
---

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

1. **Глобальный дискретный Грин — Стокс и плакеты Штерна — Броко:** `thm_fubini_riemann_lebesgue_duality`, `thm_subgraph_layer_cake_duality`, `thm_global_discrete_green_stokes`, `thm_stokes_gauge_coboundary_exact`, `thm_stern_brocot_plaquette_subdivision_additivity`.
2. **Конечная мера Жордана и градуированная «мера ноль» для $\mathbb{Q}_+$:**
   - двусторонняя вилка `bracketFoldL` / `bracketFoldU` (`thm_jordan_bilateral_bracket_enclosure`, редукция к `ModelTheoreticLimit.thm17`);
   - диадическое сжатие (`dyadic_cover_lt_inv`) и сохранение унимодулярного вронскиана при сдвиге в $\mathrm{SL}_2(\mathbb{Z})$ (`sl2_neighbor_shift_preserves_wronskian`);
   - конкретное перечисление Калкина — Уилфа `calkinWilf` ($p_k, q_k > 0$, $\gcd(p_k, q_k) = 1$) с попаданием каждого узла в вилку $I_k(N)$ и суммарной шириной $< 1/N$ (`thm_calkin_wilf_rationals_graded_measure_zero`).
3. **Бескорневые интегральные неравенства над $\mathbb{Z}$:**
   - общее взвешенное тождество Коши — Бине (`thm_weighted_cauchy_binet_identity`), из которого как частные случаи следуют тождества Лагранжа — Коши — Буняковского (`thm_weighted_lagrange_cauchy_schwarz_identity`, остаток $\sum_{i<j} w_i w_j (a_i b_j - a_j b_i)^2 \ge 0$) и Чебышёва (`thm_weighted_chebyshev_identity`, остаток $\sum_{i<j} w_i w_j (a_i - a_j)(b_i - b_j)$);
   - бескорневое неравенство Минковского для $L^2$ (`thm_root_free_minkowski_l2`);
   - целочисленное неравенство Юнга — Лежандра $(m+k) a^m b^k \le m a^{m+k} + k b^{m+k}$ (`thm_integer_young_inequality`), вариационная форма Гёльдера — Юнга (`thm_variational_holder_young_inequality`) и **полная мультипликативная форма Гёльдера** (`thm_multiplicative_holder_inequality`) для всех $m, k, n \in \mathbb{N}$ и $w_i, a_i, b_i \ge 0$.
4. **Сшивка с `MathlibBridge` (`lean/MathlibBridge/MathlibBridge/StokesJordanLebesgueBridge.lean`):**
   - `Measure.count` на `Fin m × Fin n` (`riemann_lebesgue_eq_bochner_count_integral`);
   - непрерывная мера Лебега `MeasureTheory.volume` на $\mathbb{R} \times \mathbb{R}$ для произвольных монотонных вещественных и рациональных сеток Грина — Стокса (`plaquette_volume_eq_real_area`, `real_grid_green_stokes_eq_lebesgue_bochner_integral`, `rational_grid_green_stokes_eq_lebesgue_bochner_integral`);
   - обобщённое неравенство Юнга для любых $a, b \in \mathbb{Q}_{\ge 0}$ (`rational_young_real_bridge`) и подъём Вейерштрасса на $S^1 \subset \mathbb{C}$ (`weierstrass_lift_unit_circle_complex_real`, `weierstrass_lift_unit_circle_complex`).
5. **Численная проверка (`python-mathematics/verify_stokes_jordan_lebesgue.py`):** точная арифметика `int`/`Fraction` (`0 float`).

*Границы применимости (вне настоящего утверждения):* неравенство Минковского в конструктивном ядре доказано для $L^2$ (обобщение на произвольные рациональные $p = (m+k)/m$ — отдельная задача); конкретная пара шагов уточнения `stepL`/`stepU` для заданного класса функций в Lean 4 пока не инстанцирована (проверена общая теорема об инварианте вилки и численный пример $x^2$ на $[0, 1]$ в Python).
