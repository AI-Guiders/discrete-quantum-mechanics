---
type: Theory
title: "Классическая (ньютоновская) механика"
description: "Нерелятивистский и макроскопический предел DQM в сорте T при v << c, малых деформациях и длинноволновом осреднении B_N: законы Ньютона, сохранение энергии, импульса, момента, теорема Нётер и коридор Гука."
status: stable
tags: [theory, classical-mechanics, newton, continuum, hoare-triple, dqm]
domain: quantum-dynamics
sort: T
osn_kind: Theory
wikidata: "Q11397"
hoare_pre: "Макроосреднение B_N (N >> 1), скорости v << c, амплитуды ниже потолка rho_q << 4096 и малые сдвиги в коридоре Гука (< 41)"
hoare_post: "Законы динамики Ньютона, сохранение энергии, импульса, углового момента (теорема Нётер) и линейная упругость Гука"
depends_on:
  - claims/21a-conservation-of-energy.md
  - claims/21b-conservation-of-momentum.md
  - claims/21c-conservation-of-angular-momentum.md
  - claims/21d-discrete-noether-theorem.md
  - claims/hooke-lossless-corridor-41.md
  - claims/world-field-lagrangian-hamiltonian.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T11:00:00Z"
---

Классическая ньютоновская механика (включая аналитическую механику Лагранжа–Гамильтона и линейную упругость Гука) является низкоскоростным макроскопическим пределом [DQM](dqm.md) в сорте $\mathcal{T}$:

- **Где работает:** законы сохранения энергии ($21a$), импульса ($21b$), углового момента ($21c$), дискретная теорема Нётер ($21d$), полевые плотности Лагранжиана/Гамильтониана и линейный коридор упругости Гука ($0 \le d\varphi < 41$).
- **Где ломается (границы $\mathcal{M}$):** при релятивистских скоростях $v \to c$, в неупругом и пост-пиковом режимах упругости ($d\varphi \ge 41$ до предела Паули $256$) и в квантовом подпороговом/интерференционном секторе.
