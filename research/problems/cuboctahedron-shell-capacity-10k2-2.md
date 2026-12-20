---
type: Problem
title: "Задача: число узлов k-й координационной сферы кубооктаэдра 10k^2 + 2"
description: "Найти формулу числа узлов N_shell(k) на k-й концентрической оболочке кубооктаэдра (k >= 1) и вычислить N_shell(3)."
status: stable
tags: [problem, combinatorics, cuboctahedron, shells, geometry, dqm]
domain: lattice-geometry
sort: M
osn_kind: Problem
depends_on:
  - definitions/cuboctahedron-o2-3.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:45:00Z"
---

Поверхность $k$-й концентрической оболочки кубооктаэдра ($k \ge 1$) представляет собой триангулированный многогранник с $12$ вершинами, $24$ рёбрами длины $k$ (содержащими по $k - 1$ внутренних узлов на каждом ребре), $6$ квадратными гранями и $8$ треугольными гранями.

Найти замкнутую формулу для полного числа узлов $N_{\mathrm{shell}}(k)$ на $k$-й оболочке и вычислить $N_{\mathrm{shell}}(3)$.
