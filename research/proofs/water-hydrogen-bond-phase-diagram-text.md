---
type: Proof
title: Вывод энтальпий и фазовых точек воды из кванта водородной связи
description: "Расчёт ΔH_vap, ΔH_fus и температур плавления, кипения и критической точки воды из E_HB = BE_H / 63."
tags:
  - proof
  - text-proof
  - chemistry
  - water
  - hydrogen-bond
  - phase-diagram
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T21:45:00Z"
status: draft
domain: chemistry
sort: "M->T"
osn_kind: Proof
kind: Text
proves: next-steps/water-hydrogen-bond-phase-diagram.md
file: docs/ru/making-of/vol5-chemistry/ch05.md
language: ru-RU
---

1. По [теореме о делителе водородной связи](../next-steps/24a-hydrogen-bond-and-life-windows.md) делитель равен $N_{\mathrm{HB}} = 63$, откуда квант водородной связи равен $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}}/63 \approx 0{,}21596\text{ эВ} \approx 20{,}84\text{ кДж/моль}$, а характерная температура равна $T_{\mathrm{HB}} = E_{\mathrm{HB}}/k_{\mathrm{B}} \approx 2506{,}1\text{ К}$.
2. При испарении молекулы воды разрываются $2$ эквивалентные водородные связи на молекулу ($\Delta H_{\mathrm{vap}} = 2 N_A E_{\mathrm{HB}} \approx 41{,}67\text{ кДж/моль}$), а при плавлении льда освобождается одна мягкая степень свободы канала $V$ с $d_{\mathrm{out}}(V) = 7$: $\Delta H_{\mathrm{fus}} = \frac{2}{7} N_A E_{\mathrm{HB}} \approx 5{,}954\text{ кДж/моль}$.
3. Пороги фазовых переходов задаются рациональными долями $T_{\mathrm{HB}}$:
   - плавление: $T_{\mathrm{melt}} = \frac{1}{d^2} T_{\mathrm{HB}} = \frac{T_{\mathrm{HB}}}{9} \approx 278{,}5\text{ К}$;
   - кипение: $T_{\mathrm{boil}} = \frac{4}{3 d^2} T_{\mathrm{HB}} = \frac{4}{27} T_{\mathrm{HB}} \approx 371{,}3\text{ К}$;
   - критическая точка: $T_{\mathrm{crit}} = \frac{|\triangle|}{2^5 - 1} T_{\mathrm{HB}} = \frac{8}{31} T_{\mathrm{HB}} \approx 646{,}7\text{ К}$.
