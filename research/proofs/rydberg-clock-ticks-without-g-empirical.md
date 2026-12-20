---
type: Proof
title: "Сверка водородного эталона времени N_Ry * nu_Ry с sqrt(2) / t_P"
description: "Численное сравнение 1 / dt из частоты Ридберга водорода (CODATA-2022) со значением sqrt(2) / t_P (-0.135%)."
status: stable
tags: [proof, benchmark, codata, foundations, time-standard, rydberg, dqm]
domain: foundations
sort: M->T
osn_kind: Proof
kind: Benchmark
proves: "claims/rydberg-clock-ticks-without-g.md"
dataset: "CODATA-2022 (nu_Ry = c R_inf = 3.2898419602508e15 Hz, t_P = 5.391247e-44 s)"
uncertainty: "-0.135% relative to sqrt(2) / t_P"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:35:00Z"
---

При $\alpha_{\mathrm{fs}}^{-1} = 137{,}035999187$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md)) и $\nu_{\mathrm{Ry}} = c R_\infty = 3{,}289842 \times 10^{15}\text{ Гц}$:

- число тактов на один период Ридберга водорода: $N_{\mathrm{Ry}} \approx 7{,}96274 \times 10^{27}$;
- тактовая частота без $G$: $N_{\mathrm{Ry}}\,\nu_{\mathrm{Ry}} \approx 2{,}61961 \times 10^{43}\text{ с}^{-1}$ (против $\sqrt{2}/t_P \approx 2{,}62317 \times 10^{43}\text{ с}^{-1}$, отклонение **$-0{,}135\%$**).
