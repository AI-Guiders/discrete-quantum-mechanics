---
type: Note
title: "2026-12-20: Масса без Хиггса, клики C_13 и Стандартная модель без пи^3"
description: "Как инерция свелась к внутреннему зигзагу в ячейке, облако заряда зафиксировало радиус одевания, а 13-узловое ядро выдало CKM, PMNS, sin^2(theta_W) и распады без континуальных интегралов."
status: stable
tags: [diary, research-diary, mass, c13, standard-model, ckm, pmns, dqm]
osn_kind: Observation
depends_on:
  - claims/16-zigzag-mass-mechanism.md
  - claims/16b-floor1-dressing-radius-and-cloud.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/17c-baryon-clique-k3-and-ckm.md
  - claims/17e-weak-decay-channels-without-pi3.md
book_ref: "book/sources/chapters/06-si-sm.tex"
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T19:00:00Z"
---

# Масса без Хиггса, клики $\mathcal{C}_{13}$ и Стандартная модель без $\pi^3$

После $\alpha_{\mathrm{fs}}$ главным вопросом оставалось происхождение массы покоя и спектра частиц. В стандартной схеме для этого вводят отдельное скалярное поле Хиггса и девятнадцать свободных констант. На дискретном носителе выяснилось, что инерция появляется сама как внутреннее запирание энергии при многократном отражении фазового потока внутри занятой ячейки ($b = 1$) — «зигзаг» на пороге $41$ тик ([16](../claims/16-zigzag-mass-mechanism.md), [16a](../claims/16a-floor0-energy-ladder-ne.md)), а бозон Хиггса оказывается вторичным макрорезонансом на восьмой ступени $\alpha_{\mathrm{fs}}^8$.

На следующем этаже обнаружилось, что одиночный заряд $Q = \pm 1$ геометрически не может уместиться в одной ячейке: поскольку $2\pi / 12 > 1/2$, его фазовый хвост неизбежно накрывает всю $12$-вершинную звезду $O_2(3)$ ([16b](../claims/16b-floor1-dressing-radius-and-cloud.md)). Так сформировалось одетое $13$-узловое ядро $\mathcal{C}_{13}$ с вектором клик $(13, 36, 32, 8)$ и отсутствием поверхностных $4$-клик ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)), а слоевое разбиение $1 + 1 + 4 + 7 = 13$ ([17b](../claims/17b-electron-rotor-1-1-4-7.md)) вместе с гауссовой факторизацией $\hat M = 4^2 + 9^2 = 97$ напрямую зафиксировало параметры матриц CKM и PMNS, угол Вайнберга $3/13 + \alpha_{\mathrm{fs}}/16$, сильную связь $3/(8\pi)$ и целые знаменатели слабых распадов без факторов $\pi^3$ ([17c](../claims/17c-baryon-clique-k3-and-ckm.md)–[17f](../claims/17f-pmns-and-koide-from-c13.md)).
