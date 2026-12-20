---
type: Problem
title: "Задача: отбор объединений орбит Мура по делимости (1 + z) | 520"
description: "Найти все непустые объединения трёх O_h-орбит окрестности Мура O_1(3), O_2(3), O_3(3), для которых (1 + z) делит 520."
status: stable
tags: [problem, combinatorics, divisibility, moore-neighborhood, cuboctahedron, dqm]
domain: lattice-geometry
sort: M
osn_kind: Problem
depends_on:
  - definitions/cuboctahedron-o2-3.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:25:00Z"
---

Окрестность Мура $\{-1, 0, +1\}^3 \setminus \{\mathbf{0}\}$ распадается на три $O_h$-орбиты: $O_1(3)$ ($6$ векторов), $O_2(3)$ ($12$ векторов) и $O_3(3)$ ($8$ векторов).

Для непустого объединения орбит $(b_1, b_2, b_3) \in \{0, 1\}^3 \setminus \{(0, 0, 0)\}$ число соседей равно

$$
z = 6 b_1 + 12 b_2 + 8 b_3.
$$

Найти все комбинации $(b_1, b_2, b_3)$, удовлетворяющие условию равномерного распределения фазового бюджета:

$$
\bigl(512 + (1 + z) + 8\bigr) \equiv 0 \pmod{1 + z}.
$$
