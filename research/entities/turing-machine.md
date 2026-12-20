---
type: Entity
title: "Машина Тьюринга (ФМТ | АМТ)"
description: "Единая вычислительная модель в двух реализациях: Физическая машина Тьюринга (ФМТ) на конечном 72-битном регистре O_2(3) x Z/512Z без внешней ленты и Абстрактная машина Тьюринга (АМТ) с бесконечной лентой."
status: stable
tags: [entity, turing-machine, fmt, amt, computation, model-theory, dqm]
domain: model-theory
osn_kind: Entity
kind: Object
wikidata: "Q163310"
sort_m: "claims/post-completeness-and-3sat-channel-branching.md"
sort_t: "claims/fmt-linear-dynamics-and-projection-irreversibility.md"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - claims/02a-no-external-memory.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T07:10:00Z"
---

**Машина Тьюринга** в двусортной системе $\langle \mathcal{M}, \mathcal{T} \rangle$ выступает в двух формах:

1. **Физическая машина Тьюринга (ФМТ, сорт $\mathcal{M}$):** конечный локальный вычислитель на $72$-битных ячейках $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ без внешней памяти и без бесконечной ленты, обладающий функциональной полнотой Поста и линейной прямой динамикой $O(V \cdot N)$.
2. **Абстрактная машина Тьюринга (АМТ, сорт $\mathcal{T}$):** классическая идеализация с бесконечной внешней лентой и произвольной адресацией, отделённая от ФМТ односторонностью макропроекции и пределами Гёделя–Тарского.
