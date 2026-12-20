---
type: Entity
title: "Уравнения Максвелла"
description: "Классическая система электродинамики: дискретный комплекс де Рама со сдвинутым делением на 512 в сорте M и непрерывные уравнения Максвелла в сорте T."
status: stable
tags: [entity, equation, maxwell, electromagnetism, de-rham, dqm]
domain: electrodynamics
osn_kind: Entity
kind: Equation
wikidata: "Q51501"
sort_m: "operators/coboundary-operators.md"
sort_t: "claims/12f-discrete-ampere-gauss-electric.md"
depends_on:
  - definitions/two-sorted-maltsev-model.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T01:10:00Z"
---

**Уравнения Максвелла** — фундаментальные уравнения электромагнитного поля, которые в сорте $\mathcal{M}$ реализуются как точные тождества коцепного комплекса де Рама ($d_1 d_0 = 0$, $d_2 d_1 = 0$) на $\Lambda_{\mathrm{FCC}}$ со сдвинутым делением на $512$ ([закон Фарадея](../claims/12e-discrete-faraday-law.md), [вторая пара](../claims/12f-discrete-ampere-gauss-electric.md)), а в сорте $\mathcal{T}$ проецируются в непрерывные уравнения $\nabla\cdot\mathbf{B}=0$, $\nabla\times\mathbf{E}=-\partial_t\mathbf{B}$ и уравнения Ампера–Гаусса.
