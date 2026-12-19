---
type: Proof
title: "Текстовое доказательство второй пары Максвелла на решётке"
description: "Подстановка разложения связности (d_0 phi)_e = 512 k_e + A_e и потока B_f = 512 n_f в сопряжённые операторы d_0^dagger и d_1^dagger."
status: stable
tags: [proof, text-proof, maxwell, ampere, gauss, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/12f-discrete-ampere-gauss-electric.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T03:30:00Z"
---

1. Из разложения связности $(d_0\varphi)_e = 512\,k_e + A_e$ ([определение](../definitions/gauge-connection-m.md)) следует $E_e = -\Delta_t A_e = -(d_0\,\Delta_t\varphi)_e + 512\,\Delta_t k_e$; применение линейного оператора $d_0^\dagger$ даёт первое тождество (дискретный закон Гаусса для $E_e$).
2. Подстановка $B_f = 512\,n_f$ ([12a](../claims/12a-a10-flux-quantization.md)) и $\Delta_t E_e = -\Delta_t^2 A_e$ в $d_1^\dagger B - \Delta_t E$ немедленно даёт $512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e$: в областях без вихрей ($n_f = 0$) правая волновая часть свободна от источников, а при $n_f \ne 0$ ротор $512\,(d_1^\dagger n)_e$ выступает источником тока.
