---
type: Definition
title: "Барьер релятивизации (Baker–Gill–Solovay)"
description: "Ограничение на методы доказательства P vs NP: аргумент, инвариантный относительно подключения произвольного внешнего оракула, не разделяет P и NP. В ФМТ внешний оракул невыразим (предел Гёделя–Тарского), поэтому доказательство обязано опираться на внутреннюю геометрию O_2(3) и арифметику Z_512."
status: stable
tags: [definition, complexity, p-vs-np, relativization, fmt, amt, dqm]
domain: model-theory
sort: M->T
osn_kind: Definition
depends_on:
  - definitions/turing-machine-m.md
  - claims/godel-tarski-limit-and-external-arbiter.md
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T17:35:00Z"
---

# Барьер релятивизации (Baker–Gill–Solovay, 1975)

- **В классической теории сложности (АМТ):** доказательство называется *релятивизующимся*, если оно сохраняет силу при подключении произвольного чёрного ящика (оракула) $A$. Поскольку существуют оракулы с $P^A = NP^A$ и оракулы с $P^B \ne NP^B$, ни один релятивизующийся аргумент не способен решить проблему $P$ vs $NP$.
- **В двусортной модели (ФМТ):** внутри конечного локального вычислителя на $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ ([ФМТ](turing-machine-m.md)) внешний семантический оракул невыразим ([предел Гёделя–Тарского](../claims/godel-tarski-limit-and-external-arbiter.md)). Любая содержательная нижняя оценка в ФМТ обязана существенно использовать внутреннюю геометрию $O_2(3)$, световой конус $c_0$ и арифметику $\mathbb{Z}_{512}$.
