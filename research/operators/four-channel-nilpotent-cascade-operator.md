---
type: Operator
title: "Четырёхканальный нильпотентный каскадный оператор M_chan = I_4 + N_nil"
description: "Верхнетреугольный унипотентный оператор межсферного переноса по четырём каналам кубооктаэдра (V, E, square, triangle) с индексом нильпотентности N_nil^3 = 0 и точным полиномиальным обращением M_chan^(-m)."
status: stable
tags: [operator, nilpotent, four-channels, cuboctahedron, tomography, lattice-geometry, dqm]
domain: lattice-geometry
sort: M
osn_kind: Operator
signature: "Q^4 -> Q^4 (N_nil^3 = 0)"
depends_on:
  - definitions/fcc-lattice.md
  - definitions/cuboctahedron-o2-3.md
file:
  - "lean/MtCarrier/HardwarePhotovoltaics.lean"
  - "lean/Constructive/LogicCohomology.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Четырёхканальный каскадный оператор $M_{\mathrm{chan}} = I_4 + N_{\mathrm{nil}}$

**Каскадный оператор межсферного переноса $M_{\mathrm{chan}}$** отображает вектор заселённостей четырёх симметрийных каналов $\mathbf{n}_k = (n_V, n_E, n_\square, n_\triangle)$ на $k$-й координационной сфере $S_k$ решётки $\Lambda_{\mathrm{FCC}}$ ([определение $O_2(3)$](../definitions/cuboctahedron-o2-3.md)) в вектор $\mathbf{n}_{k+1} = \mathbf{n}_k M_{\mathrm{chan}}$ на сфере $S_{k+1}$.

## Нильпотентное разложение и точное обращение

1. **Строго верхнетреугольный генератор $N_{\mathrm{nil}} := M_{\mathrm{chan}} - I_4$:** нормировка целочисленной матрицы ветвления $T_{\mathrm{cascade}}$ на входные степени $d_{\mathrm{in}} = (1, 2, 4, 3)$ ($\det T_{\mathrm{cascade}} = 24$) выделяет нильпотентную матрицу индекса $d = 3$ с правилом запрета прямого перехода $V \to \triangle$ ($(N_{\mathrm{nil}})_{V,\triangle} = 0$):

    $$
    N_{\mathrm{nil}} =
    \begin{pmatrix}
    0 & 2 & \tfrac{1}{2} & 0 \\
    0 & 0 & \tfrac{1}{2} & \tfrac{1}{3} \\
    0 & 0 & 0 & 0 \\
    0 & 0 & 0 & 0
    \end{pmatrix}, \qquad
    N_{\mathrm{nil}}^2 =
    \begin{pmatrix}
    0 & 0 & 1 & \tfrac{2}{3} \\
    0 & 0 & 0 & 0 \\
    0 & 0 & 0 & 0 \\
    0 & 0 & 0 & 0
    \end{pmatrix}, \qquad
    N_{\mathrm{nil}}^3 = 0.
    $$

2. **Точная прямая и обратная эволюция на $m$ сфер:** обрыв биномиального ряда на квадратичном слагаемом даёт замкнутые полиномиальные формулы прямого переноса и томографического восстановления источника (`nilpotentTomographInverse24xOp`) без численного обращения матриц:

    $$
    M_{\mathrm{chan}}^{m} = I_4 + m\,N_{\mathrm{nil}} + \frac{m(m - 1)}{2}\,N_{\mathrm{nil}}^2, \qquad
    M_{\mathrm{chan}}^{-m} = I_4 - m\,N_{\mathrm{nil}} + \frac{m(m + 1)}{2}\,N_{\mathrm{nil}}^2.
    $$
