---
type: Definition
title: "Мировая линия (сорт T)"
description: "Гладкая времениподобная или светоподобная кривая x(t) в пространстве-времени с ||dx/dt||_2 <= c_0, образ дискретной мировой трубки при проекции M -> T."
status: stable
tags: [definition, world-line, trajectory, sort-t, dqm]
domain: quantum-dynamics
sort: T
osn_kind: Definition
entity: "entities/world-line.md"
wikidata: "Q856292"
depends_on:
  - definitions/world-line-m.md
  - definitions/light-cone-t.md
  - definitions/two-sorted-maltsev-model.md
  - operators/measurement-operator-bn.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Мировая линия (сорт $\mathcal{T}$)

**Мировая линия в сорте $\mathcal{T}$** — кривая $\mathbf{x}(t)$ в пространстве-времени макроприбора, описывающая историю положения объекта и в каждой точке лежащая внутри [светового конуса ($\mathcal{T}$)](light-cone-t.md) со скоростью $\|\dot{\mathbf{x}}(t)\|_2 \le c_0$ и интервалом $\mathrm{d}s^2 \ge 0$.

Возникает как макрообраз дискретной мировой трубки под действием оператора измерения $\mathcal{B}_N$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)).

Прообраз в дискретном сорте $\mathcal{M}$: [Мировая линия (сорт $\mathcal{M}$)](world-line-m.md).
