---
type: Definition
title: "Число намотки (сорт T)"
description: "Степень гладкого отображения контура в фазовую окружность n = (1 / 2π) ∮ d(arg z) ∈ Z, интерпретируемая как квантованный топологический заряд."
status: stable
tags: [definition, winding-number, topological-invariant, sort-t, dqm]
domain: electrodynamics
sort: T
osn_kind: Definition
wikidata: "Q576728"
entity: "entities/winding-number.md"
depends_on:
  - definitions/winding-number-m.md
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

# Число намотки (сорт $\mathcal{T}$)

**Число намотки в сорте $\mathcal{T}$** — целочисленный топологический инвариант $n \in \mathbb{Z}$, равный степени гладкого отображения замкнутого контура в фазовую окружность $\gamma : S^1 \to S^1$:

$$
n = \frac{1}{2\pi} \oint_{\gamma} d(\arg z) \in \mathbb{Z}.
$$

В макроописании интерпретируется как квантованный топологический (в частности, электрический) заряд $Q = n\,e_0$, охваченный контуром $\gamma$.

Прообраз в дискретном сорте $\mathcal{M}$: [Число намотки (сорт $\mathcal{M}$)](winding-number-m.md).
