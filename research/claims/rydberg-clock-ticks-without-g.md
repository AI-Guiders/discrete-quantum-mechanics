---
type: Claim
title: "Атомный эталон времени через период Ридберга водорода без G и цезия-133"
description: "Число тактов автомата dt в одном периоде ридберговской частоты водорода N_Ry = 4 pi E_0 / BE_H задаёт связь времени с атомной спектроскопией без G и 133-Cs (согласие -0.135% с sqrt(2)/t_P)."
status: stable
tags: [claim, theorem, foundations, time-standard, rydberg, cesium-free, dqm]
domain: foundations
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/gravitational-coupling-hierarchy-alpha-g.md
  - claims/hydrogen-rydberg-and-lyman-alpha.md
  - claims/18a-natural-units-ladder.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:35:00Z"
---

Из связи энергии Ридберга водорода $\mathrm{BE}_{\mathrm{H}} = \frac{\alpha_{\mathrm{fs}}^2}{2} m_e c^2$ ([энергия Ридберга](hydrogen-rydberg-and-lyman-alpha.md)), отношения $m_e/m_P$ ([иерархия гравитации](gravitational-coupling-hierarchy-alpha-g.md)) и $E_0 = \frac{\hbar}{2\Delta t}$ ([18a](18a-natural-units-ladder.md)) число тактов автомата $\Delta t$ за один период ридберговской частоты $\nu_{\mathrm{Ry}} := \mathrm{BE}_{\mathrm{H}} / h$ равно:

$$
N_{\mathrm{Ry}} := \frac{1}{\nu_{\mathrm{Ry}}\,\Delta t} = \frac{4\pi\,E_0}{\mathrm{BE}_{\mathrm{H}}} = 8\pi\,\frac{26\sqrt{41}}{\sqrt{512}}\left(1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}\right)^{-1/2}\alpha_{\mathrm{fs}}^{-12} \approx 7{,}9627 \times 10^{27}\text{ тактов},
$$

что определяет тактовую частоту $1/\Delta t = N_{\mathrm{Ry}}\,\nu_{\mathrm{Ry}} \approx 2{,}6196 \times 10^{43}\text{ с}^{-1}$ через спектроскопию водорода без использования $G$ и $^{133}\mathrm{Cs}$.
