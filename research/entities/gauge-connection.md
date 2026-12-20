---
type: Entity
title: "Калибровочная связность"
description: "Единая сущность объекта параллельного переноса фазы между соседними узлами/точками при локальной калибровочной симметрии (представления M и T)."
status: stable
tags: [entity, gauge-connection, vector-potential, dqm]
domain: electrodynamics
sort: M|T
osn_kind: Entity
kind: Field
wikidata: "Q521126"
sort_m: "definitions/gauge-connection-m.md"
sort_t: "definitions/gauge-connection-t.md"
depends_on:
  - definitions/two-sorted-maltsev-model.md
file:
  - "lean/MtCarrier/HolonomyMaxwell.lean"
  - "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:30:00Z"
---

# Калибровочная связность

**Калибровочная связность** — геометрический объект (коцепь или дифференциальная форма), задающий правило параллельного переноса фазы поля при локальной калибровочной симметрии.
