---
type: Operator
title: "Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)"
description: "Дискретные кограничные операторы на вершинах, рёбрах, плакетах и ячейках ГЦК-решётки (d_1 d_0 = 0, d_2 d_1 = 0), проецируемые в grad, curl и div в сорте T."
status: stable
tags: [operator, coboundary, de-rham, electromagnetism, dqm]
domain: electrodynamics
sort: M|T
osn_kind: Operator
signature: "C^k -> C^{k+1} (k = 0, 1, 2)"
wikidata: "Q78322695"
depends_on:
  - claims/01-no-external-observer.md
  - definitions/two-sorted-maltsev-model.md
  - definitions/cuboctahedron-o2-3.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:10:00Z"
---

# Кограничные операторы $d_0, d_1, d_2$

**Кограничные операторы $d_k : C^k(\Lambda_{\mathrm{FCC}}) \to C^{k+1}(\Lambda_{\mathrm{FCC}})$** — линейные целочисленные разностные операторы на коцепном комплексе решётки $\Lambda_{\mathrm{FCC}}$, образующие дискретный комплекс де Рама.

## Определение по размерностям

1. **$d_0 : C^0 \to C^1$ (дискретный градиент на рёбрах):** для скалярного поля фазы $\varphi$ на вершинах и ориентированного ребра $e = (x \to y)$ с $y - x \in O_2(3)$:

    $$
    (d_0 \varphi)_{xy} = \varphi(y) - \varphi(x).
    $$

2. **$d_1 : C^1 \to C^2$ (дискретный ротор на гранях-плакетах):** для $1$-коцепи $A_e$ на рёбрах и ориентированного плакета $f$ с границей $\partial f$:

    $$
    (d_1 A)_f = \sum_{e \in \partial f} A_e.
    $$

3. **$d_2 : C^2 \to C^3$ (дискретная дивергенция $\operatorname{div}_{\mathrm{cube}}$ на ячейках):** сумма потоков по границе элементарного объёма, удовлетворяющая тождествам нильпотентности:

    $$
    d_1 \circ d_0 = 0, \qquad d_2 \circ d_1 = 0.
    $$

В сорте макроприбора $\mathcal{T}$ при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ ([определение](../definitions/two-sorted-maltsev-model.md)) тройка $(d_0, d_1, d_2)$ переходит в $(\nabla, \nabla\times, \nabla\cdot)$.
