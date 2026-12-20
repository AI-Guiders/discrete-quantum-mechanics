---
type: Proof
title: "CE-M-00 / CE-M-01: две скорости (c_0 = sqrt(2) c) и макросветовой конус"
description: "Численная и метрическая верификация отношения c_0 / c = sqrt(2) (Kappa_bottom_up) и изотропного предела скорости сигнала c после B_N (suite t_macro)."
status: stable
tags: [proof, experimental, critical-experiment, ce-m-00, ce-m-01, two-speeds, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: ComputationalProof
kind: Computational
proves: "claims/18c-two-speeds-c0-and-c.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
run_parameters: "suites: Kappa_bottom_up, t_macro; B_N (N >= 1)"
falsification: "Обнаружение сверхсветовой групповой сигнализации v > c в макронаблюдаемых сорта T после осреднения B_N либо отклонение c_0 / c от sqrt(2) при сшивке с СИ."
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T20:00:00Z"
---

1. **CE-M-00 (`Kappa_bottom_up`):** независимая сшивка такта $dt = t_P / \sqrt{2}$ и шага $dh = \ell_P$ воспроизводит скорость света $c = \kappa\,c_0 = c_0 / \sqrt{2}$ без кругового ввода констант СИ.
2. **CE-M-01 (suite `t_macro`):** прогон волновых пакетов в 3D-автомате после пространственного осреднения $\mathcal{B}_N$ ($N \ge 1$) подтверждает изотропный фронт со скоростью $c$ без превышения светового конуса.
