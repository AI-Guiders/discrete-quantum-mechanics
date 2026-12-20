---
type: Proof
title: Алгебраический вывод сокращения массы в длительности кадра восприятия tau_frame
description: "Сокращение системного шага dx_sys = hbar / (M c) в произведении I_max * dt_sys и переход к межвидовому отношению при общей скорости синаптической синхронизации."
tags:
  - proof
  - text-proof
  - biology
  - observer
  - perception-frame
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:13:00Z"
status: draft
domain: biology
sort: "M->T"
osn_kind: Proof
kind: Text
proves: next-steps/observer-perception-frame-mass-cancellation.md
file: docs/ru/making-of/vol4-observer/ch01.md
language: ru-RU
---

1. Подставляя $\Delta x_{\mathrm{sys}} = \frac{\hbar}{Mc}$ и $\Delta t_{\mathrm{sys}} = \frac{\Delta x_{\mathrm{sys}}}{c_0}$ в $I_{\max} = B_V \frac{R_{\mathrm{eff}}}{\Delta x_{\mathrm{sys}}}$ при $c = \kappa c_0$ ([18c](../claims/18c-two-speeds-c0-and-c.md)), получаем $\tau_{\mathrm{frame}} = I_{\max}\Delta t_{\mathrm{sys}} = B_V \frac{R_{\mathrm{eff}}}{c_0} = B_V \kappa \frac{R_{\mathrm{eff}}}{c}$, где $M$ и $\hbar$ сократились тождественно.
2. В ионно-мембранной сети нервной ткани при общей водной среде эффективная скорость волны синаптической синхронизации сокращается в межвидовом отношении двух нервных доменов, оставляя $\tau_{\mathrm{frame}}^{(1)} / \tau_{\mathrm{frame}}^{(2)} \approx R_{\mathrm{eff}}^{(1)} / R_{\mathrm{eff}}^{(2)}$ и $f_{\mathrm{CFF}} \propto R_{\mathrm{eff}}^{-1}$ (`Теорема 7.4(4)` в `book1-monograph/ch07.md` и `vol4-observer/ch01.md`–`ch02.md`).
