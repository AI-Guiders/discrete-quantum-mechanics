---
type: Proof
title: "Текстовое доказательство обнуления Lambda_M и оценки кривизны пузыря"
description: "Относительная деформация eps_e = 0 в однородном океане и вычисление eta_surf * |square| / N_today^2."
status: stable
tags: [proof, text-proof, gravity, cosmological-constant, dqm]
domain: gravity
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T05:10:00Z"
---

1. Гравитационная деформация определяется относительным отклонением плотности $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}})/\rho_{\mathrm{vac}}$ ([20a](../claims/20a-gravity-elastic-regge-einstein.md)), а не абсолютным значением $\rho_{\mathrm{vac}}$. В однородном фоне $\rho_e \equiv \rho_{\mathrm{vac}}$, поэтому $\varepsilon_e \equiv 0$ и угловой дефицит Редже $\delta_c \equiv 0$, что даёт $\Lambda_{\mathcal{M}} \equiv 0$.
2. В $d = 3$ фактор поверхности кубооктаэдра $\eta_{\mathrm{surf}} = \frac{\pi}{3 + \sqrt{3}} = \frac{(3 - \sqrt{3})\pi}{6}$ при умножении на $|\square| = 6$ даёт $\frac{3 - \sqrt{3}}{2}\cdot 2\pi \approx 3{,}983$, а деление на $N_{\mathrm{today}}^2 \approx (1{,}141 \times 10^{61})^2$ даёт $\Lambda_{\mathrm{bubble}}\,\ell_P^2 \approx 3{,}06 \times 10^{-122}$ (Planck 2018: $\Lambda_{\mathrm{obs}}\,\ell_P^2 \approx 2{,}89 \times 10^{-122}$).
