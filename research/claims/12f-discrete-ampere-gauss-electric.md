---
type: Claim
title: "12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f"
description: "Сопряжённые операторы d_0^dagger и d_1^dagger раскладывают электрическую дивергенцию и ротор магнитного поля на гладкую волновую часть и целочисленные скачки ветви k_e и n_f."
status: stable
tags: [claim, theorem, maxwell, ampere, gauss, electrodynamics, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/12a-a10-flux-quantization.md
  - definitions/gauge-connection-m.md
  - operators/coboundary-operators.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T23:15:00Z"
---

# 12f. Вторая пара Максвелла как тождество скачков ветви $k_e$ и $n_f$

## Утверждение

При сопряжённых кограничных операторах $d_0^\dagger = -\operatorname{div}_{\mathrm{disc}}$ (сумма по звезде узла) и $d_1^\dagger = \operatorname{curl}_{\mathrm{disc}}$ (сумма по граням, примыкающим к ребру) поля $E_e = -\Delta_t A_e$ и $B_f = (d_1 A)_f = 512\,n_f$ удовлетворяют тождествам второй пары Максвелла, где роль источников играют скачки целого частного $k_e$ и числа намотки $n_f$:

$$
(d_0^\dagger E)_x = -(d_0^\dagger d_0\,\Delta_t\varphi)_x + 512\,\Delta_t(d_0^\dagger k)_x, \qquad
(d_1^\dagger B - \Delta_t E)_e = 512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e.
$$

## Доказательство (`TextProof`)

1. Из разложения связности $(d_0\varphi)_e = 512\,k_e + A_e$ ([определение](../definitions/gauge-connection-m.md)) следует $E_e = -\Delta_t A_e = -(d_0\,\Delta_t\varphi)_e + 512\,\Delta_t k_e$; применение линейного оператора $d_0^\dagger$ даёт первое тождество (дискретный закон Гаусса для $E_e$).
2. Подстановка $B_f = 512\,n_f$ ([12a](12a-a10-flux-quantization.md)) и $\Delta_t E_e = -\Delta_t^2 A_e$ в $d_1^\dagger B - \Delta_t E$ немедленно даёт $512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e$: в областях без вихрей ($n_f = 0$) правая волновая часть свободна от источников, а при $n_f \ne 0$ ротор $512\,(d_1^\dagger n)_e$ выступает источником тока.
