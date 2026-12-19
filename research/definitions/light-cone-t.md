---
type: Definition
title: "Световой конус (сорт T)"
description: "Гиперповерхность и область причинного влияния события в пространстве-времени Минковского (||x - x_0||_2 <= c_0 |t - t_0|), образ дискретного светового конуса при проекции M -> T."
status: stable
tags: [definition, light-cone, causality, sort-t, dqm]
domain: quantum-dynamics
sort: T
osn_kind: Definition
entity: "entities/light-cone.md"
wikidata: "Q1137903"
depends_on:
  - definitions/light-cone-m.md
  - definitions/two-sorted-maltsev-model.md
  - operators/measurement-operator-bn.md
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Световой конус (сорт $\mathcal{T}$)

**Световой конус в сорте $\mathcal{T}$** — гиперповерхность и область причинного влияния события $(\mathbf{x}_0, t_0)$ в пространстве-времени макроприбора с предельной скоростью света $c_0 = \Delta x / \Delta t$:

$$
\mathcal{C}^\pm_{\mathcal{T}}(\mathbf{x}_0, t_0) = \bigl\{\, (\mathbf{x}, t) \in \mathcal{T} \;\big|\; \pm(t - t_0) \ge 0,\;\; \|\mathbf{x} - \mathbf{x}_0\|_2 \le c_0\,|t - t_0| \,\bigr\},
$$

с квадратом интервала $\mathrm{d}s^2 = c_0^2\,\mathrm{d}t^2 - \|\mathrm{d}\mathbf{x}\|^2$: светоподобная граница ($\mathrm{d}s^2 = 0$), внутренность конуса ($\mathrm{d}s^2 > 0$) и внешняя область ($\mathrm{d}s^2 < 0$).

Прообраз в дискретном сорте $\mathcal{M}$: [Световой конус (сорт $\mathcal{M}$)](light-cone-m.md) при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$.
