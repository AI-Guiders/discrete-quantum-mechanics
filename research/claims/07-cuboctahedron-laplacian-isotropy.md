---
type: Claim
title: "07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)"
description: "Среди орбит окрестности Мура (6 фон Неймана, 12 O_2(3), 8 угловых) только 12-вершинный кубооктаэдр O_2(3) обеспечивает изотропный тензор 2-го момента и ненулевое межосевое сцепление 4-го момента для непрерывного лапласиана."
status: stable
tags: [claim, theorem, isotropy, laplacian, cuboctahedron, dqm]
domain: lattice-geometry
sort: M
osn_kind: Theorem
wikidata: "Q451881"
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/06-cuboctahedron-so3-dimension.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T13:30:00Z"
---

# 07. Изотропия лапласиана на кубооктаэдре $O_2(3)$

## Утверждение

Среди всех орбит окрестности Мура $\{-1,0,+1\}^3 \setminus \{\mathbf{0}\}$ ($O_1(3)$ — $6$ соседей окрестности фон Неймана, $O_2(3)$ — $12$ вершин кубооктаэдра, $O_3(3)$ — $8$ угловых соседей) только $O_2(3)$ обладает скалярным изотропным тензором второго момента $\propto I_3$ и ненулевым межосевым сцеплением четвёртого момента, точно воспроизводящим непрерывный оператор Лапласа $\Delta$.
