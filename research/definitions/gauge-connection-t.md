---
type: Definition
title: "Калибровочная связность (сорт T)"
description: "Калибровочный 4-потенциал A_μ(x) электромагнитного поля в пространстве-времени макроприбора — образ 1-коцепи A_e при проекции M -> T."
status: stable
tags: [definition, gauge-connection, vector-potential, sort-t, dqm]
domain: electrodynamics
sort: T
osn_kind: Definition
wikidata: "Q521126"
entity: "entities/gauge-connection.md"
depends_on:
  - definitions/gauge-connection-m.md
  - definitions/two-sorted-maltsev-model.md
  - operators/measurement-operator-bn.md
file:
  - "lean/MtCarrier/HolonomyMaxwell.lean"
  - "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Калибровочная связность (сорт $\mathcal{T}$)

**Калибровочная связность в сорте $\mathcal{T}$** — $1$-форма (калибровочный $4$-потенциал) $A_\mu(x)$ в $\mathrm{U}(1)$-калибровочной теории, задающая правило параллельного переноса фазы при локальном преобразовании $A_\mu \mapsto A_\mu + \partial_\mu \chi$.

Является макрообразом рёберной $1$-коцепи $A_e$ при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ с оператором усреднения $\mathcal{B}_N$: временная разность $-\Delta_t A_e$ даёт электрическое поле $\mathbf{E}$, а внешняя производная $\mathrm{d}A$ — магнитное поле $\mathbf{B} = \nabla \times \mathbf{A}$.

Прообраз в дискретном сорте $\mathcal{M}$: [Калибровочная связность (сорт $\mathcal{M}$)](gauge-connection-m.md).
