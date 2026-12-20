---
type: Claim
title: Квант водородной связи и фазовая диаграмма воды
description: "Из кванта водородной связи E_HB = BE_H / 63 выводятся энтальпии испарения и плавления воды и её три критические температуры (плавление, кипение, критическая точка)."
tags:
  - claim
  - hypothesis
  - chemistry
  - water
  - hydrogen-bond
  - phase-diagram
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T21:30:00Z"
status: draft
domain: chemistry
sort: "M->T"
osn_kind: Hypothesis
formula_id: g06-003
depends_on:
  - next-steps/24a-hydrogen-bond-and-life-windows.md
language: ru-RU
---

При делителе водородной связи $N_{\mathrm{HB}} = 63$, кванте $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63$ и мягкой степени выхода $d_{\mathrm{out}}(V) = 7$ (температурный масштаб $T_{\mathrm{HB}} := E_{\mathrm{HB}} / k_{\mathrm{B}}$):

1. мольные энтальпии фазовых переходов воды $\mathrm{H}_2\mathrm{O}$ равны

$$
\Delta H_{\mathrm{vap}}(\mathrm{H}_2\mathrm{O}) = 2 N_A E_{\mathrm{HB}}, \qquad
\Delta H_{\mathrm{fus}}(\mathrm{H}_2\mathrm{O}) = \frac{2}{7} N_A E_{\mathrm{HB}};
$$

2. температуры плавления, кипения и критической точки воды задаются рациональными дробями от $T_{\mathrm{HB}}$:

$$
T_{\mathrm{melt}} = \frac{T_{\mathrm{HB}}}{9}, \qquad
T_{\mathrm{boil}} = \frac{4}{27}\,T_{\mathrm{HB}}, \qquad
T_{\mathrm{crit}} = \frac{8}{31}\,T_{\mathrm{HB}}.
$$

## Открытый шаг (причина статуса `draft`)

Точка кипения воды ($373{,}15\text{ К}$) зависит от внешнего давления ($P = 1\text{ атм}$ не является фундаментальной константой носителя), а рациональные множители $1/9$, $4/27$ и $8/31$ перед $T_{\mathrm{HB}} = E_{\mathrm{HB}}/k_{\mathrm{B}}$ пока не выведены из статсуммы тетраэдрической сетки водородных связей $\mathrm{H_2O}$ и уравнения сосуществования фаз Клапейрона–Клаузиуса.
