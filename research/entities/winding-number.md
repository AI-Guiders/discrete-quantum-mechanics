---
type: Entity
title: "Число намотки"
description: "Единая сущность целочисленного топологического инварианта числа оборотов фазы вдоль замкнутого контура (представления M и T)."
status: stable
tags: [entity, winding-number, topological-invariant, dqm]
domain: electrodynamics
sort: M|T
osn_kind: Entity
kind: Invariant
wikidata: "Q576728"
sort_m: "definitions/winding-number-m.md"
sort_t: "definitions/winding-number-t.md"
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

# Число намотки

**Число намотки** — целочисленный топологический инвариант $n \in \mathbb{Z}$, подсчитывающий алгебраическое число полных ориентированных оборотов фазы при обходе замкнутого контура.
