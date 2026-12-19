---
type: Definition
title: "Голономия (сорт M)"
description: "Голономия координационной звезды ζ(x) на оболочке O_2(3) и плакетный поток B_f = (d_1 A)_f = 512 n_f."
status: stable
tags: [definition, holonomy, flux, star-holonomy, sort-m, dqm]
domain: electrodynamics
sort: M
osn_kind: Definition
entity: "entities/holonomy.md"
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - definitions/gauge-connection-m.md
  - operators/coboundary-operators.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Голономия (сорт $\mathcal{M}$)

**Голономия в сорте $\mathcal{M}$** — локальная калибровочно-инвариантная характеристика фазового набега на решётке $\Lambda_{\mathrm{FCC}}$, выступающая в двух согласованных формах:

1. **Голономия координационной звезды $\zeta(x)$:** для комплексного поля узла $z(x) = \mu(x)e^{i\varphi(x)}$ и $12$-вершинной оболочки $O_2(3)$ ([определение](cuboctahedron-o2-3.md)):

    $$
    \zeta(x) = \sum_{y \in N(x)} z(y)\,z^*(x) = \zeta_{\mathrm{real}}(x) + i\,\zeta_{\mathrm{imag}}(x),
    $$

    где чётный дефицит $\delta\zeta_{\mathrm{real}}(x) = |N|\,\mu^2(x) - \zeta_{\mathrm{real}}(x) \ge 0$ задаёт угловую частоту фазы, а нечётная часть $\zeta_{\mathrm{imag}}(x)$ — дивергенцию антисимметричного рёберного потока $J(x \to y)$.

2. **Плакетная голономия (магнитный поток) $B_f$:** кограница связности $A_e$ ([определение](gauge-connection-m.md)) вдоль границы $\partial f$ ориентированной грани $f \in 8\triangle \cup 6\square$:

    $$
    B_f := (d_1 A)_f = \sum_{e \in \partial f} A_e = 512\,n_f.
    $$

Проекция в сорт макроприбора: [Голономия (сорт $\mathcal{T}$)](holonomy-t.md).
