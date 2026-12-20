---
type: Solution
title: "Подсчёт узлов по вершинам, рёбрам и граням кубооктаэдра"
description: "Суммирование вкладов 12 вершин, 24*(k-1) внутренних точек рёбер, 6*(k-1)^2 на квадратах и 8*(k-1)(k-2)/2 на треугольниках даёт 10k^2 + 2."
status: stable
tags: [solution, combinatorics, cuboctahedron, shells, geometry, dqm]
domain: lattice-geometry
sort: M
osn_kind: Solution
kind: Text
solves: "problems/cuboctahedron-shell-capacity-10k2-2.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:45:00Z"
---

Разобьём узлы $k$-й оболочки кубооктаэдра на четыре непересекающихся класса:

1. $12$ угловых вершин;
2. по $(k - 1)$ внутренних узлов на каждом из $24$ рёбер: $24(k - 1)$;
3. по $(k - 1)^2$ строго внутренних узлов на каждой из $6$ квадратных граней: $6(k - 1)^2$;
4. по $\binom{k - 1}{2} = \frac{(k - 1)(k - 2)}{2}$ строго внутренних узлов на каждой из $8$ треугольных граней: $4(k - 1)(k - 2)$.

Суммируя все четыре вклада, получаем:

$$
N_{\mathrm{shell}}(k) = 12 + 24(k - 1) + 6(k - 1)^2 + 4(k - 1)(k - 2) = 10k^2 + 2.
$$

Для первых трёх оболочек имеем:

$$
N_{\mathrm{shell}}(1) = 12, \qquad N_{\mathrm{shell}}(2) = 42, \qquad N_{\mathrm{shell}}(3) = 10\cdot 9 + 2 = 92.
$$
