---
type: Proof
title: Эмпирическая сверка фазовых точек воды с NIST / IAPWS
description: "Сравнение энтальпий испарения/плавления и температур плавления, кипения и критической точки воды из E_HB = BE_H / 63 с экспериментом."
tags:
  - proof
  - empirical
  - nist
  - water
  - phase-diagram
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T21:52:00Z"
status: draft
domain: chemistry
sort: "M->T"
osn_kind: Proof
kind: Empirical
proves: next-steps/water-hydrogen-bond-phase-diagram.md
plan: plans/nist-quantum-chemistry-benchmark-plan.md
dataset: NIST Chemistry WebBook / IAPWS-95 (H2O phase points)
uncertainty: "T_melt +1.96%, T_boil -0.50%, T_crit -0.06%"
language: ru-RU
---

| Величина | Формула | Модель | Эксперимент (NIST) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $\Delta H_{\mathrm{vap}}(\mathrm{H}_2\mathrm{O})$ | $2 N_A E_{\mathrm{HB}}$ | $41.67\text{ кДж/моль}$ | $40.66\text{ кДж/моль}$ ($373\text{ К}$) | $+2.5\%$ |
| $\Delta H_{\mathrm{fus}}(\mathrm{H}_2\mathrm{O})$ | $\frac{2}{7} N_A E_{\mathrm{HB}}$ | $5.954\text{ кДж/моль}$ | $6.008\text{ кДж/моль}$ ($273\text{ К}$) | $-0.90\%$ |
| $T_{\mathrm{melt}}$ | $T_{\mathrm{HB}} / 9$ | $278.5\text{ К}$ | $273.15\text{ К}$ | $+1.96\%$ |
| $T_{\mathrm{boil}}$ | $\frac{4}{27}\,T_{\mathrm{HB}}$ | $371.3\text{ К}$ | $373.15\text{ К}$ | $-0.50\%$ |
| $T_{\mathrm{crit}}$ | $\frac{8}{31}\,T_{\mathrm{HB}}$ | $646.7\text{ К}$ | $647.1\text{ К}$ | $-0.06\%$ |
