---
type: Operator
title: "Сопряжённые кограничные операторы d_0^dagger, d_1^dagger (кодифференциалы)"
description: "Дискретные кодифференциалы на рёбрах и гранях ГЦК-решётки (d_0^dagger d_1^dagger = 0), задающие электрическую дивергенцию, ротор магнитного поля и сохранение заряда во второй паре Максвелла."
status: stable
tags: [operator, codifferential, maxwell, divergence, curl, electrodynamics, dqm]
domain: electrodynamics
sort: M|T
osn_kind: Operator
signature: "C^{k+1} -> C^k (k = 0, 1)"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - definitions/cuboctahedron-o2-3.md
  - operators/coboundary-operators.md
file:
  - "lean/MtCarrier/HolonomyMaxwell.lean"
  - "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Сопряжённые кограничные операторы $d_0^\dagger, d_1^\dagger$

**Сопряжённые кограничные операторы (кодифференциалы) $d_k^\dagger : C^{k+1}(\Lambda_{\mathrm{FCC}}) \to C^k(\Lambda_{\mathrm{FCC}})$** — линейные целочисленные операторы, формально сопряжённые к кограницам $d_0, d_1$ ([операторы $d_k$](coboundary-operators.md)) относительно стандартного $\ell^2$-скалярного произведения коцепей на решётке $\Lambda_{\mathrm{FCC}}$.

## Определение по размерностям

1. **$d_0^\dagger : C^1 \to C^0$ (дискретная минус-дивергенция по звезде узла):** для $1$-коцепи $E_e$ на ориентированных рёбрах и вершины $x \in \Lambda_{\mathrm{FCC}}$:

    $$
    (d_0^\dagger E)_x = -\operatorname{div}_{\mathrm{disc}}(E)_x = \sum_{e=(y \to x)} E_e - \sum_{e=(x \to y)} E_e.
    $$

2. **$d_1^\dagger : C^2 \to C^1$ (дискретный сопряжённый ротор по когранице ребра):** для $2$-коцепи потока $B_f$ на плакетах и ориентированного ребра $e$:

    $$
    (d_1^\dagger B)_e = \operatorname{curl}_{\mathrm{disc}}(B)_e = \sum_{f \,:\, e \in \partial f} \sigma(f, e)\, B_f,
    $$

    где $\sigma(f, e) \in \{-1, +1\}$ — индекс согласования ориентации ребра $e$ с границей плакета $\partial f$.

3. **Тождественная нильпотентность:** двойственность к $d_1 \circ d_0 = 0$ порождает точное тождество сохранения заряда на любой конфигурации без дополнительных уравнений связи:

    $$
    d_0^\dagger \circ d_1^\dagger = 0.
    $$

В сорте макроприбора $\mathcal{T}$ ([двусортная модель](../definitions/two-sorted-maltsev-model.md)) пара $(d_0^\dagger, d_1^\dagger)$ переходит в континуальные операторы $(-\nabla\cdot, \nabla\times)$ второй пары уравнений Максвелла.
