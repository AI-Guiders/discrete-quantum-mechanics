---
type: Definition
title: "Абстрактная машина Тьюринга АМТ (сорт T)"
description: "Классическая абстрактная модель вычислений с бесконечной внешней лентой и произвольной памятью."
status: stable
tags: [definition, turing-machine, amt, atm, sort-t, computation, dqm]
domain: model-theory
sort: T
osn_kind: Definition
entity: "entities/turing-machine.md"
wikidata: "Q163310"
depends_on:
  - definitions/turing-machine-m.md
  - definitions/two-sorted-maltsev-model.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T07:30:00Z"
---

**Абстрактная машина Тьюринга (АМТ)** — классическая континуально-абстрактная модель вычислений на внешнем слое $\mathcal{T}$ с неограниченной внешней лентой и локальной головкой чтения/записи.

На полиномиальных объёмах вычислений клеточный автомат ФМТ и АМТ взаимно моделируют друг друга, однако физическая односторонность макропроекции $\mathcal{M} \to \mathcal{T}$ ($5184^{N^3}$ прообразов) не сводится к открытой задаче $P \ne NP$ для биективных функций на бесконечной ленте АМТ.
