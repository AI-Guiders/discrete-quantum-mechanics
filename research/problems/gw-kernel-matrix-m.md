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
  at: "2026-12-20T12:25:00Z"
---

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
