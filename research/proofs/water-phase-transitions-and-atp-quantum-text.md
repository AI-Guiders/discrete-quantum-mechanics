---
type: Proof
title: "Вывод кванта АТФ, теплот фазовых переходов и температурных точек воды из N_HB = 63"
description: "Деление BE_H на 63 на 21 спиновой паре второй сферы S_2(3) = 42 и баланс разрыва тетраэдрической сетки водородных связей."
status: stable
tags: [proof, text-proof, biology, water, atp, hydrogen-bond, dqm]
domain: biology
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/water-phase-transitions-and-atp-quantum.md"
file: "docs/ru/books/book1-monograph/ch07.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:00:00Z"
---

1. Вторая координационная сфера $S_2(3) = 42$ вмещает $21$ спиновую пару Паули, откуда $N_{\mathrm{HB}}(3) = d \cdot (S_2(3)/2) = 63$ ([24a](../claims/24a-hydrogen-bond-and-life-windows.md)), $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63 \approx 0{,}21596\text{ эВ}$ ($20{,}837\text{ кДж/моль}$) и удвоенный квант гидролиза терминальной фосфатной связи АТФ равен $2 E_{\mathrm{HB}} \approx 41{,}67\text{ кДж/моль}$.
2. В тетраэдрической сетке льда и воды на одну молекулу приходится $4/2 = 2$ водородные связи: полный разрыв обеих связей при парообразовании даёт $\Delta H_{\mathrm{vap}} = 2 N_A E_{\mathrm{HB}}$, а частичное ослабление доли мягкой грани $(c_0/c)^2 / d_{\mathrm{out}}(V) = 2/7$ при плавлении даёт $\Delta H_{\mathrm{fus}} = \frac{2}{7} N_A E_{\mathrm{HB}}$.
3. Отношение $k_{\mathrm{B}}T / E_{\mathrm{HB}}$ на пороге размораживания $9$-битного регистра равно $1/9$, на границе кипения по $d_{\mathrm{in}}(\square) = 4$ каналам куба $d^3 = 27$ равно $4/27$, а в критической точке на $|\triangle| = 8$ гранях из $4 \cdot 8 - 1 = 31$ непустых состояний квартета граней равно $8/31$ (`Теорема 7.1(1)` в `book1-monograph/ch07.md`).
