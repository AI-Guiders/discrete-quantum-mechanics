---
type: Claim
title: "20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря"
description: "В однородном кипящем океане (rho_e = rho_vac) деформация eps_e и дефицит угла Редже тождественно равны нулю (Lambda_M = 0), а наблюдаемая Lambda_bubble * l_P^2 ≈ 3.06e-122 задаётся конечным радиусом каузального пузыря."
status: stable
tags: [claim, theorem, gravity, cosmological-constant, vacuum-catastrophe, dqm]
domain: gravity
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/20a-gravity-elastic-regge-einstein.md
  - claims/09a-a5-vacuum-floor.md
book_ref: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:35:00Z"
---

# 20d. Отсутствие вакуумной катастрофы и горизонтная кривизна пузыря

## Утверждение

1. **Тождественный ноль вакуумной кривизны в $\mathcal{M}$:** однородная фоновая плотность кипящего океана ($A_5$, [09a](09a-a5-vacuum-floor.md)) создаёт строго нулевую космологическую постоянную $\Lambda_{\mathcal{M}} \equiv 0$ (проблема $10^{122}$-кратной вакуумной катастрофы отсутствует).
2. **Горизонтная кривизна каузального пузыря:** наблюдаемая малая кривизна определяется конечным радиусом горизонта $R_H = \kappa\,N_{\mathrm{today}}\,\ell_P$ ($N_{\mathrm{today}} \approx 1{,}141 \times 10^{61}$ тактов) и отношением площади вписанной сферы к площади граней кубооктаэдра $\eta_{\mathrm{surf}} = \pi / (d + \sqrt{d})$:

    $$
    \Lambda_{\mathrm{bubble}}\,\ell_P^2 = \eta_{\mathrm{surf}}\,\frac{|\square|}{N_{\mathrm{today}}^2} = \frac{3 - \sqrt{3}}{2}\,\frac{2\pi}{N_{\mathrm{today}}^2} \approx 3{,}06 \times 10^{-122}.
    $$

## Доказательство (`TextProof`)

1. Гравитационная деформация определяется относительным отклонением плотности $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}})/\rho_{\mathrm{vac}}$ ([20a](20a-gravity-elastic-regge-einstein.md)), а не абсолютным значением $\rho_{\mathrm{vac}}$. В однородном фоне $\rho_e \equiv \rho_{\mathrm{vac}}$, поэтому $\varepsilon_e \equiv 0$ и угловой дефицит Редже $\delta_c \equiv 0$, что даёт $\Lambda_{\mathcal{M}} \equiv 0$.
2. В $d = 3$ фактор поверхности кубооктаэдра $\eta_{\mathrm{surf}} = \frac{\pi}{3 + \sqrt{3}} = \frac{(3 - \sqrt{3})\pi}{6}$ при умножении на $|\square| = 6$ даёт $\frac{3 - \sqrt{3}}{2}\cdot 2\pi \approx 3{,}983$, а деление на $N_{\mathrm{today}}^2 \approx (1{,}141 \times 10^{61})^2$ даёт $\Lambda_{\mathrm{bubble}}\,\ell_P^2 \approx 3{,}06 \times 10^{-122}$ (Planck 2018: $\Lambda_{\mathrm{obs}}\,\ell_P^2 \approx 2{,}89 \times 10^{-122}$).
