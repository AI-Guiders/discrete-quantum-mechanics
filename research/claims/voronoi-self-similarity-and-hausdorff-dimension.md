---
type: Claim
title: "Самоподобие ячеек Вороного на ГЦК и целая размерность Хаусдорфа D_H = 3"
description: "Число элементарных ячеек в ромбододекаэдрической ячейке Вигнера–Зейтца этажа K равно K^d, мультипликативно при композиции этажей и задаёт объёмную размерность Хаусдорфа D_H = 3."
status: stable
tags: [claim, theorem, lattice-geometry, voronoi, hausdorff-dimension, self-similarity, dqm]
domain: lattice-geometry
sort: M
osn_kind: Theorem
depends_on:
  - definitions/fcc-lattice.md
  - claims/scale-invariance-action-and-cuboctahedron.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T03:40:00Z"
---

Для ромбододекаэдрической ячейки Вигнера–Зейтца (Вороного) на ГЦК-решётке $\Lambda_{\mathrm{FCC}}$ число элементарных ячеек на когерентном этаже масштаба $K \in \mathbb{N}_+$ удовлетворяет закону мультипликативного самоподобия с целой объёмной размерностью Хаусдорфа $D_H^{(\mathrm{bulk})} = 3$:

$$
N_{\mathrm{pack}}(d, K) = K^d, \qquad
N_{\mathrm{pack}}(d, K_1 K_2) = N_{\mathrm{pack}}(d, K_1)\,N_{\mathrm{pack}}(d, K_2), \qquad
D_H^{(\mathrm{bulk})} = \frac{\ln(K^3)}{\ln K} = 3.
$$
