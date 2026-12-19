---
type: Definition
title: "Калибровочная связность (сорт M)"
description: "Целочисленная 1-коцепь A_e ∈ (-256, +256] на ориентированных рёбрах ГЦК-решётки, задаваемая сдвинутым остатком деления (d_0 φ)_e на 512."
status: stable
tags: [definition, gauge-connection, z512, sort-m, dqm]
domain: electrodynamics
sort: M
osn_kind: Definition
entity: "entities/gauge-connection.md"
depends_on:
  - claims/04a-z512-phase-ring.md
  - operators/coboundary-operators.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Калибровочная связность (сорт $\mathcal{M}$)

**Калибровочная связность в сорте $\mathcal{M}$** — целочисленная $1$-коцепь $A_e \in (-256, +256] \subset \mathbb{Z}$ (`edgeConnection`) на ориентированных рёбрах $e = (x \to y)$ решётки $\Lambda_{\mathrm{FCC}}$, определяемая сдвинутым евклидовым делением кограницы $(d_0 \varphi)_e = \varphi(y) - \varphi(x)$ на $N_{\mathrm{ring}} = 512$:

$$
(d_0 \varphi)_e = 512\,k_e + A_e, \qquad k_e = \left\lfloor \frac{(d_0 \varphi)_e + 255}{512} \right\rfloor \in \mathbb{Z}, \qquad A_{-e} = -A_e.
$$

Величина $A_e$ задаёт кратчайшую ориентированную дугу фазового переноса на циферблате $\mathbb{Z}_{512}$ и инвариантна относительно глобального сдвига $\varphi \mapsto \varphi + c$, а неполное частное $k_e$ фиксирует число переходов через разрез ветви $|A_e| = 256$.

Проекция в сорт макроприбора: [Калибровочная связность (сорт $\mathcal{T}$)](gauge-connection-t.md).
