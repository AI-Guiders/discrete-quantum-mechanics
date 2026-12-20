---
type: Solution
title: "Блочное решение системы Ma = 0 и параметризация ядра"
description: "Разбиение M = (T K) с треугольным блоком T (det T = 1), нахождение rank M = 4, dim ker M = 2 и выражение a_dep = -T^-1 K a_free."
status: stable
tags: [solution, linear-algebra, kernel, gravitational-waves, dqm]
domain: gravity
sort: T
osn_kind: Solution
kind: Text
solves: "problems/gw-kernel-matrix-m.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:25:00Z"
---

Разобьём матрицу $M = \begin{pmatrix} T & K \end{pmatrix}$ и вектор $a = \begin{pmatrix} a_{\mathrm{dep}} \\ a_{\mathrm{free}} \end{pmatrix}$ на блоки для зависимых координат $a_{\mathrm{dep}} = (A_{13}, A_{23}, A_{33}, A_{22})^T$ и свободных координат $a_{\mathrm{free}} = (A_{11}, A_{12})^T$:

$$
T a_{\mathrm{dep}} + K a_{\mathrm{free}} = 0, \qquad
T = \begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 1 & 1
\end{pmatrix}, \qquad
K = \begin{pmatrix}
0 & 0 \\
0 & 0 \\
0 & 0 \\
1 & 0
\end{pmatrix}.
$$

Нижнетреугольная $4\times 4$ матрица $T$ имеет единицы на главной диагонали, поэтому

$$
\det T = 1 \ne 0.
$$

Следовательно, строки $M$ линейно независимы ($\operatorname{rank} M = 4$), а размерность пространства решений по теореме о ранге и дефекте равна:

$$
\dim\ker M = 6 - \operatorname{rank} M = 6 - 4 = 2.
$$

Поскольку $T$ обратима, зависимые координаты однозначно выражаются через свободные по формуле $a_{\mathrm{dep}} = -T^{-1} K a_{\mathrm{free}}$:

$$
A_{13} = 0, \qquad A_{23} = 0, \qquad A_{33} = 0, \qquad A_{22} = -A_{11},
$$

что в [поляризационном базисе ($e^+, e^\times$)](../definitions/gw-polarizations-plus-cross.md) даёт параметризацию $A = A_{11}\,e^+ + A_{12}\,e^\times$.
