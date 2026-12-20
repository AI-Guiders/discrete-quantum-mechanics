---
type: Proof
title: "Текстовое доказательство второй пары Максвелла как тождества ветвей"
description: "Разложение E_e = -d_0(Delta_t phi)_e + 512 Delta_t k_e под действием d_0^dagger и связь d_1^dagger B - Delta_t E с d_1^dagger n и Delta_t^2 A."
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
  at: "2026-12-20T07:50:00Z"
---

1. **Электрический закон Гаусса ($d_0^\dagger E$):** из расщепления кограницы фазы $(d_0\varphi)_e = 512\,k_e + A_e$ ([12a](../claims/12a-a10-flux-quantization.md)) выражаем связность $A_e = (d_0\varphi)_e - 512\,k_e$. Применяя временну́ю разность $-\Delta_t$ и пользуясь перестановочностью $\Delta_t$ с пространственной кограницей $d_0$:

    $$
    E_e = -\Delta_t A_e = -\Delta_t(d_0\varphi)_e + 512\,\Delta_t k_e = -(d_0\,\Delta_t\varphi)_e + 512\,\Delta_t k_e.
    $$

    Действие линейного сопряжённого оператора $d_0^\dagger = -\operatorname{div}_{\mathrm{disc}}$ (суммирование по звезде узла $x$) даёт первое тождество:

    $$
    (d_0^\dagger E)_x = -(d_0^\dagger d_0\,\Delta_t\varphi)_x + 512\,\Delta_t(d_0^\dagger k)_x.
    $$

2. **Дискретный закон Ампера–Максвелла ($d_1^\dagger B - \Delta_t E$):** по [12a](../claims/12a-a10-flux-quantization.md) на каждой грани $B_f = (d_1 A)_f = 512\,n_f$, откуда действие сопряжённого оператора $d_1^\dagger = \operatorname{curl}_{\mathrm{disc}}$ на ребро $e$ даёт:

    $$
    (d_1^\dagger B)_e = 512\,(d_1^\dagger n)_e.
    $$

    С другой стороны, из $E_e = -\Delta_t A_e$ следует $-(\Delta_t E)_e = (\Delta_t^2 A)_e$. Складывая оба выражения, получаем второе тождество:

    $$
    (d_1^\dagger B - \Delta_t E)_e = 512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e.
    $$
