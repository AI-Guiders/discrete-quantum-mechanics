---
type: Proof
title: "Текстовое доказательство совпадения числа плоскостей O_2(3) с d = 3"
description: "Единственное решение уравнения C(d, 2) = d на натуральных числах d >= 2."
status: stable
tags: [proof, text-proof, so3, cuboctahedron, dqm]
domain: lattice-geometry
sort: M
osn_kind: Proof
proof_kind: TextProof
proves: "claims/06-cuboctahedron-so3-dimension.md"
book_ref: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:30:00Z"
---

# Текстовое доказательство совпадения числа плоскостей $O_2(3)$ с $d = 3$

1. В [определении кубооктаэдра](../definitions/cuboctahedron-o2-3.md) каждая четвёрка вершин $\pm\mathbf{e}_i \pm \mathbf{e}_j$ лежит в одной из $\binom{d}{2}$ координатных плоскостей вращения.
2. Уравнение $\binom{d}{2} = d$ на $\mathbb{N}_{\ge 2}$ имеет единственное решение $d = 3$:

    $$
    \dim\mathrm{SO}(3) = \binom{3}{2} = 3,
    $$

    что позволяет представлять бивектор вращения (ротор) обычным вектором вдоль ортогональной оси без внешней памяти.
