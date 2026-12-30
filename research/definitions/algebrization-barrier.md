---
type: Definition
title: "Барьер алгебризации (Aaronson–Wigderson)"
description: "Ограничение на методы доказательства P vs NP: аргумент, переносящийся с булевых функций на их гладкие полиномиальные расширения, не разделяет P и NP. В ФМТ Канал 1 и слой T линейны/полиномиальны (алгебризуются), а Канал 2 (деление на 512, пороги 41 и 256) реализует негладкий перенос разряда в M."
status: stable
tags: [definition, complexity, p-vs-np, algebrization, fmt, amt, dqm]
domain: model-theory
sort: M->T
osn_kind: Definition
depends_on:
  - definitions/turing-machine-m.md
  - claims/post-completeness-and-3sat-channel-branching.md
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T17:35:00Z"
---

# Барьер алгебризации (Aaronson–Wigderson, 2008)

- **В классической теории сложности (АМТ):** доказательство *алгебризуется*, если оно сохраняет силу при замене булевых функций (и оракулов) их гладкими полиномиальными расширениями над конечным полем. Показано, что ни один алгебризующийся аргумент не способен доказать ни $P \ne NP$, ни $P = NP$.
- **В двусортной модели (ФМТ):** Канал $1$ (сложение фаз `NOT`, `XOR`) и макропредел $\mathcal{T}$ линейны/полиномиальны и алгебризуются, тогда как Канал $2$ (усечённое деление $\lfloor\cdot/512\rfloor$, порог Гейзенберга `41`, потолок Паули `256`, [3-SAT и $7^T$](../claims/post-completeness-and-3sat-channel-branching.md)) реализует жёстко негладкий целочисленный перенос разряда в сорте $\mathcal{M}$. Доказательство, теряющее перенос разряда при переходе $\mathcal{M} \to \mathcal{T}$, попадает под барьер алгебризации.
