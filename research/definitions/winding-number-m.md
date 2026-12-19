---
type: Definition
title: "Число намотки (сорт M)"
description: "Целочисленный топологический инвариант n_f = -(d_1 k)_f ∈ Z, равный взятой с обратным знаком когранице частных ветви k_e по границе плакета f."
status: stable
tags: [definition, winding-number, topological-invariant, sort-m, dqm]
domain: electrodynamics
sort: M
osn_kind: Definition
entity: "entities/winding-number.md"
depends_on:
  - definitions/gauge-connection-m.md
  - operators/coboundary-operators.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Число намотки (сорт $\mathcal{M}$)

**Число намотки в сорте $\mathcal{M}$** (`plaquetteWinding`) — целочисленный топологический инвариант $n_f \in \mathbb{Z}$ ориентированного плакета $f \in 8\triangle \cup 6\square$, определяемый через частные ветви $k_e \in \mathbb{Z}$ из разложения связности $(d_0 \varphi)_e = 512\,k_e + A_e$ ([определение](gauge-connection-m.md)):

$$
n_f := -(d_1 k)_f = -\sum_{e \in \partial f} k_e = \frac{(d_1 A)_f}{512} \in \mathbb{Z}.
$$

В силу точности $d_1 \circ d_0 = 0$ и нильпотентности $d_2 \circ d_1 = 0$ число намотки принимает строго целые значения и удовлетворяет дискретному закону Гаусса $\sum_{f \in \partial\mathrm{cube}} n_f \equiv 0$.

Проекция в сорт макроприбора: [Число намотки (сорт $\mathcal{T}$)](winding-number-t.md).
