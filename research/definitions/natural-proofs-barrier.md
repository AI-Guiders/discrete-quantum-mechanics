---
type: Definition
title: "Барьер естественных доказательств (Razborov–Rudich)"
description: "Ограничение на нижние оценки сложности: при существовании односторонних функций свойство булевых функций, одновременно частое (largeness) и быстро проверяемое по таблице истинности (constructivity), не даёт суперполиномиальных нижних оценок. В ФМТ односторонность встроена в макропроекцию M -> T (5184^(N^3)) и ветвление Канала 2 (7^T)."
status: stable
tags: [definition, complexity, p-vs-np, natural-proofs, fmt, amt, dqm]
domain: model-theory
sort: M->T
osn_kind: Definition
depends_on:
  - definitions/turing-machine-m.md
  - claims/fmt-linear-dynamics-and-projection-irreversibility.md
  - claims/post-completeness-and-3sat-channel-branching.md
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T17:35:00Z"
---

# Барьер естественных доказательств (Razborov–Rudich, 1997)

- **В классической теории сложности (АМТ):** свойство булевых функций называется *естественным*, если оно (1) выполняется для заметной доли всех случайных функций (*largeness*) и (2) эффективно проверяется по таблице истинности (*constructivity*). При существовании криптографически стойких односторонних функций / псевдослучайных генераторов естественное свойство не может доказать суперполиномиальные нижние оценки.
- **В двусортной модели (ФМТ):** односторонняя проекция $\mathcal{M} \to \mathcal{T}$ (склейка $5184^{N^3}$ микросостояний, [необратимость проекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)) и ветвление прообразов Канала $2$ ($7^T$, [3-SAT и $7^T$](../claims/post-completeness-and-3sat-channel-branching.md)) встроены в саму архитектуру. Следовательно, разделяющее свойство обязано быть *редким и структурным*, а не свойством типичной случайной таблицы.
