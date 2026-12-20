---
type: Proof
title: "Единственность совпадения числа плоскостей вращения O_2(d) с d = 3"
description: "Алгебраическое решение биномиального уравнения C(d, 2) = d для натуральных d >= 2."
status: stable
tags: [proof, so3, cuboctahedron, dqm]
domain: lattice-geometry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/06-cuboctahedron-so3-dimension.md"
file: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T06:20:00Z"
---

1. В $d$-мерном пространстве ([определение кубооктаэдра](../definitions/cuboctahedron-o2-3.md)) двухосевые вершины $\pm\mathbf{e}_i \pm \mathbf{e}_j$ ($1 \le i < j \le d$) лежат по четвёркам в координатных плоскостях $(e_i, e_j)$. Число таких независимых плоскостей вращения совпадает с размерностью алгебры Ли $\mathfrak{so}(d)$ и равно биномиальному коэффициенту $\binom{d}{2} = \frac{d(d - 1)}{2}$.
2. Условие представимости бивектора вращения (ротора) обычным вектором того же $d$-мерного пространства требует равенства числа плоскостей числу осей:

    $$
    \frac{d(d - 1)}{2} = d \quad\Longleftrightarrow\quad d(d - 3) = 0.
    $$

3. При $d \ge 2$ это уравнение имеет единственное решение $d = 3$, где $\dim\mathrm{SO}(3) = \binom{3}{2} = 3$.
