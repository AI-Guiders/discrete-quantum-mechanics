---
type: Definition
title: "Кубооктаэдр O_2(3) как координационная оболочка 12 соседей"
description: "В d = 3 множество ближайших двухосевых переходов +-e_i +- e_j образует 12-вершинный кубооктаэдр O_2(3) (6 квадратов + 8 треугольников) с длиной ребра sqrt(2)."
status: stable
tags: [definition, cuboctahedron, o2-3, fcc, lattice-geometry, dqm]
domain: lattice-geometry
sort: M
osn_kind: Definition
wikidata: "Q847941"
depends_on:
  - claims/03-catalan-equation.md
  - claims/05-nearest-edge-step.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# Кубооктаэдр $O_2(3)$ как координационная оболочка $12$ соседей

Для размерности $d = 3$ ([03](../claims/03-catalan-equation.md)) и шага эволюции строго по ближайшему двухосевому ребру ([05](../claims/05-nearest-edge-step.md)) координационная оболочка ячейки определяется множеством векторов:

$$
O_2(3) = \bigl\{\, \pm\mathbf{e}_i \pm \mathbf{e}_j \;\big|\; 1 \le i < j \le 3 \,\bigr\}.
$$

## Геометрические свойства

1. По $4$ вершины квадрата лежат в каждой из трёх взаимно ортогональных координатных плоскостей ($xy$, $xz$, $yz$), что даёт координационное число:

    $$
    |O_2(3)| = \binom{3}{2} \cdot 2^2 = 12.
    $$

2. Это серединные точки $12$ рёбер куба вокруг центра $(0,0,0)$ — архимедов многогранник **кубооктаэдр** ($6$ квадратных граней и $8$ равносторонних треугольных граней), порождающий ГЦК-решётку $\Lambda_{\mathrm{FCC}}$.
3. Расстояние от центра до всех $12$ вершин и между любыми соседними вершинами оболочки одинаково и равно $\sqrt{2}$.
