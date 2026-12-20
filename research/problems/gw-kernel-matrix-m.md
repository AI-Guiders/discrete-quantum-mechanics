---
type: Problem
title: "Задача: ядро матрицы связей гравитационной волны Ma = 0"
description: "Найти ранг матрицы M, размерность пространства решений и параметризацию общего решения однородной системы Ma = 0 в свободных координатах (A_11, A_12)."
status: stable
tags: [problem, linear-algebra, kernel, gravitational-waves, dqm]
domain: gravity
sort: T
osn_kind: Problem
depends_on:
  - definitions/gw-polarizations-plus-cross.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T11:30:00Z"
---

# Задача: ядро матрицы связей гравитационной волны $M a = 0$

## Постановка задачи

Для упорядоченного вектора координат $a = (A_{13}, A_{23}, A_{33}, A_{22}, A_{11}, A_{12})^T$ рассмотреть однородную систему линейных уравнений $M a = 0$:

$$
\begin{pmatrix}
1 & 0 & 0 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 & 0 & 0 \\
0 & 0 & 1 & 0 & 0 & 0 \\
0 & 0 & 1 & 1 & 1 & 0
\end{pmatrix}
\begin{pmatrix}
A_{13} \\ A_{23} \\ A_{33} \\ A_{22} \\ A_{11} \\ A_{12}
\end{pmatrix}
=
\begin{pmatrix}
0 \\ 0 \\ 0 \\ 0
\end{pmatrix}.
$$

Найти $\operatorname{rank} M$, размерность ядра $\dim\ker M$ и параметризацию общего решения в свободных координатах $(A_{11}, A_{12})$.

## Решение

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
