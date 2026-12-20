---
type: Claim
title: "Атомный эталон времени через период Ридберга водорода без G и цезия-133"
description: "Число тактов автомата dt в одном периоде ридберговской частоты водорода N_Ry = 4 pi E_0 / BE_H = 8 pi * (26 sqrt(41) / sqrt(512)) alpha_fs^(-12) задаёт связь времени с атомной спектроскопией без G и 133-Cs."
status: draft
tags: [claim, prediction, foundations, time-standard, rydberg, cesium-free, dqm]
domain: foundations
sort: M->T
osn_kind: Prediction
depends_on:
  - claims/gravitational-coupling-hierarchy-alpha-g.md
  - claims/18a-natural-units-ladder.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T02:40:00Z"
---

Из связи энергии Ридберга водорода с квантом энергии лестницы $\frac{\mathrm{BE}_{\mathrm{H}}}{E_0} = \frac{\alpha_{\mathrm{fs}}^2}{2}\frac{m_e c^2}{E_0} = \frac{\sqrt{512/41}}{52}\,\alpha_{\mathrm{fs}}^{12}$ и определения $E_0 = \frac{\hbar}{2\Delta t}$ ([18a](18a-natural-units-ladder.md)) число тактов автомата $\Delta t$ за один период ридберговской частоты $\nu_{\mathrm{Ry}} := \mathrm{BE}_{\mathrm{H}} / h$ равно:

$$
N_{\mathrm{Ry}} := \frac{1}{\nu_{\mathrm{Ry}}\,\Delta t} = \frac{4\pi\,E_0}{\mathrm{BE}_{\mathrm{H}}} = 8\pi\,\frac{26\sqrt{41}}{\sqrt{512}}\,\alpha_{\mathrm{fs}}^{-12} \approx 8{,}109 \times 10^{27}\text{ тактов},
$$

что привязывает тактовую частоту $1/\Delta t = N_{\mathrm{Ry}}\,\nu_{\mathrm{Ry}}$ к спектроскопии атома водорода без использования гравитационной постоянной $G$ и атома цезия-$133$.

*Открытый шаг:* зависит от вывода $\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$ и одевающей поправки к затравочному $m_H^{(\mathrm{bare})}/v = 1/2$ ([иерархия гравитации](gravitational-coupling-hierarchy-alpha-g.md)).
