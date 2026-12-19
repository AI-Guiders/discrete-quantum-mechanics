---
type: Claim
title: "06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3"
description: "В d = 3 число независимых плоскостей вращения кубооктаэдра O_2(3) равно dim SO(3) = C(3,2) = 3, что позволяет представлять ротор вектором."
status: stable
tags: [claim, theorem, so3, rotor, cuboctahedron, dqm]
domain: lattice-geometry
sort: M
osn_kind: Theorem
wikidata: "Q847941"
depends_on:
  - definitions/cuboctahedron-o2-3.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# 06. Число плоскостей вращения $O_2(3)$ и $\dim\mathrm{SO}(3) = 3$

## Утверждение

Только в размерности $d = 3$ число независимых двухосевых плоскостей кубооктаэдра $O_2(3)$ совпадает с самой размерностью пространства: $\dim\mathrm{SO}(3) = 3$.

## Доказательство (`TextProof`)

1. В [определении кубооктаэдра](../definitions/cuboctahedron-o2-3.md) каждая четвёрка вершин $\pm\mathbf{e}_i \pm \mathbf{e}_j$ лежит в одной из $\binom{d}{2}$ координатных плоскостей вращения.
2. Уравнение $\binom{d}{2} = d$ на $\mathbb{N}_{\ge 2}$ имеет единственное решение $d = 3$:

    $$
    \dim\mathrm{SO}(3) = \binom{3}{2} = 3,
    $$

    что позволяет представлять бивектор вращения (ротор) обычным вектором вдоль ортогональной оси без внешней памяти.
