---
type: Proof
title: Вывод мощности трёхсферного шара B_3(3) = 147
description: Суммирование 1 + 12 + 42 + 92 = 147 по координационным сферам ГЦК.
tags:
  - proof
  - text-proof
  - biology
  - nucleosome
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:54:00Z"
status: stable
domain: lattice-geometry
sort: M
osn_kind: Proof
kind: Text
proves: claims/cuboctahedron-ball-147-and-shell-parity-mismatch.md
file: lean/MtCarrier/OntogenyMutagenesis.lean
language: ru-RU
---

По формуле ёмкости координационной сферы ГЦК $S_k(3) = 10k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)) имеем $S_1 = 12$, $S_2 = 42$, $S_3 = 92$. Суммирование центрального узла и первых трёх сфер даёт $B_3(3) = 1 + 12 + 42 + 92 = 147 = 3 \cdot 7^2$.
