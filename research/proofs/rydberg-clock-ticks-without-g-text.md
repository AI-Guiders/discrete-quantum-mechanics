---
type: Proof
title: "Вывод числа тактов в периоде Ридберга водорода без G"
description: "Подстановка E_0 = hbar / (2 dt) и BE_H / E_0 в определение частоты Ридберга nu_Ry = BE_H / (2 pi hbar)."
status: draft
tags: [proof, text-proof, foundations, time-standard, rydberg, dqm]
domain: foundations
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/rydberg-clock-ticks-without-g.md"
file: "docs/ru/books/book1-monograph/ch05.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T02:40:00Z"
---

1. Из [18a](../claims/18a-natural-units-ladder.md) элементарный квант энергии равен $E_0 = \frac{\hbar}{2\Delta t}$, а период ридберговской частоты водорода $\nu_{\mathrm{Ry}} = \frac{\mathrm{BE}_{\mathrm{H}}}{2\pi\hbar}$ даёт число тактов:

$$
N_{\mathrm{Ry}} = \frac{1}{\nu_{\mathrm{Ry}}\,\Delta t} = \frac{2\pi\hbar}{\mathrm{BE}_{\mathrm{H}}\,\Delta t} = \frac{4\pi\,E_0}{\mathrm{BE}_{\mathrm{H}}}.
$$

2. Подставляя $\frac{\mathrm{BE}_{\mathrm{H}}}{E_0} = \frac{\alpha_{\mathrm{fs}}^2}{2}\cdot\frac{m_e c^2}{E_0}$ и $\frac{m_e c^2}{E_0} = \frac{\sqrt{512/41}}{26}\,\alpha_{\mathrm{fs}}^{10}$ ([иерархия гравитации](../claims/gravitational-coupling-hierarchy-alpha-g.md)), получаем без участия $G$:

$$
N_{\mathrm{Ry}} = 8\pi\,\frac{26\sqrt{41}}{\sqrt{512}}\,\alpha_{\mathrm{fs}}^{-12}.
$$
