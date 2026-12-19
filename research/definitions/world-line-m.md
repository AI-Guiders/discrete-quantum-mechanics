---
type: Definition
title: "Мировая линия (сорт M)"
description: "Дискретная орбита Psi^t = g^t(Psi^0) и локализованная мировая трубка вихря n_f(x, t) != 0, лежащая внутри дискретного светового конуса."
status: stable
tags: [definition, world-line, trajectory, sort-m, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Definition
entity: "entities/world-line.md"
depends_on:
  - definitions/light-cone-m.md
  - operators/evolution-law-g.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Мировая линия (сорт $\mathcal{M}$)

**Мировая линия в сорте $\mathcal{M}$** — дискретная последовательность состояний конфигурации или локализованного носителя заряда во времени $t \in \mathbb{Z}$, каузально ограниченная [световым конусом ($\mathcal{M}$)](light-cone-m.md):

1. **Глобальная орбита:** последовательность конфигураций, порождённая оператором эволюции $g$ ([оператор $g$](../operators/evolution-law-g.md)):

    $$
    \mathcal{O}(\Psi^0) = \bigl\{\, \Psi^t = g^t(\Psi^0) \;\big|\; t \in \mathbb{Z} \,\bigr\}.
    $$

2. **Локализованная мировая трубка:** траектория носителя топологического заряда $n_f(x, t) \ne 0$ на плакетах решётки $\Lambda_{\mathrm{FCC}}$, шаг центра которой за такт удовлетворяет $d_{\mathrm{FCC}}(x_{t+1}, x_t) \le 1$.

Проекция в сорт макроприбора: [Мировая линия (сорт $\mathcal{T}$)](world-line-t.md).
