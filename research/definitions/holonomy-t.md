---
type: Definition
title: "Голономия (сорт T)"
description: "Мера нетривиальности параллельного переноса по замкнутому контуру — циркуляция калибровочного потенциала ∮ A · dl и фазовый фактор эффекта Ааронова — Бома."
status: stable
tags: [definition, holonomy, flux, sort-t, dqm]
domain: electrodynamics
sort: T
osn_kind: Definition
entity: "entities/holonomy.md"
wikidata: "Q907926"
depends_on:
  - definitions/holonomy-m.md
  - definitions/gauge-connection-t.md
  - definitions/two-sorted-maltsev-model.md
  - operators/measurement-operator-bn.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Голономия (сорт $\mathcal{T}$)

**Голономия в сорте $\mathcal{T}$** — элемент калибровочной группы (или фазовый набег), возникающий при параллельном переносе состояния вдоль замкнутого контура $\gamma = \partial\Sigma$:

$$
\Phi_B(\Sigma) = \oint_{\partial\Sigma} \mathbf{A}\cdot d\mathbf{l} = \iint_\Sigma \mathbf{B}\cdot d\mathbf{S},
$$

а соответствующий фазовый фактор $e^{i\Phi_B/\Phi_0}$ воспроизводит калибровочно-инвариантный эффект Ааронова — Бома.

Прообраз в дискретном сорте $\mathcal{M}$: [Голономия (сорт $\mathcal{M}$)](holonomy-m.md) при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$.
