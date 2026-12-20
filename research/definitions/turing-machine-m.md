---
type: Definition
title: "Физическая машина Тьюринга ФМТ (сорт M)"
description: "Конечный локальный вычислитель на 72-битных ячейках B_2(3) решётки O_2(3) x Z/512Z без внешней памяти и без бесконечной ленты."
status: stable
tags: [definition, turing-machine, fmt, ptm, sort-m, computation, dqm]
domain: model-theory
sort: M
osn_kind: Definition
entity: "entities/turing-machine.md"
depends_on:
  - claims/02a-no-external-memory.md
  - claims/post-completeness-and-3sat-channel-branching.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T07:30:00Z"
---

**Физическая машина Тьюринга (ФМТ)** — внутренний вычислитель сорта $\mathcal{M}$ на конечных $72$-битных двухтактовых ячейках $B_2(3)$ решётки $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ без внешней ленты и без произвольной адресации памяти:

- обладает функциональной полнотой Поста на булевых полюсах $\{0, 256\}$;
- реализует прямую и обратную эволюцию за линейное время $T_{\mathrm{sim}}(V, N) = O(V \cdot N)$;
- подчинена теоремам Гёделя–Тарского о невыразимости внешнего оракула.
