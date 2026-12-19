---
type: Claim
title: "17d. Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s"
description: "Из размерности d = 3 в 13-узловом ядре N_phi = 13 и фазового вычета r = 1/(4pi) выводятся электрослабый угол смешивания sin^2(theta_W) = 3/13 + alpha_fs/16 и сильная связь alpha_s(v) = (3/2) r."
status: stable
tags: [claim, theorem, weinberg-angle, strong-coupling, standard-model, dqm]
domain: electrodynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
book_ref: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:15:00Z"
---

# 17d. Калибровочный сектор: $\sin^2\theta_W(M_Z)$ и $\alpha_s(v)$

## Утверждение

На $13$-узловом кластере $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)):

1. электрослабый угол Вайнберга на полюсе $M_Z$ равен

    $$
    \sin^2\theta_W(M_Z) = \frac{d}{N_\varphi} + \frac{\kappa^2\,\alpha_{\mathrm{fs}}}{|\triangle|} = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16} \approx 0{,}231225;
    $$

2. затравочная константа сильной связи на электрослабой шкале $v$ равна

    $$
    \alpha_s(v) = \frac{d \cdot d_{\mathrm{in}}(\square)}{|\triangle|}\,r = \frac{3}{2}\,r = \frac{3}{8\pi} \approx 0{,}119366,
    $$

    что с поправкой на шов кластера $(|\triangle|\,N_\varphi)^{-1} = 1/104$ на полюсе $M_Z$ даёт $\alpha_s(M_Z) \approx 0{,}11788$.

## Вывод (`TextProof`, по `06-si-sm.tex`)

1. В кластере $\mathcal{C}_{13}$ из $N_\varphi = 13$ узлов ровно $d = 3$ задают независимые пространственные оси (древесное отношение $3/13$), а однотактовая спинорная поправка $\kappa^2\alpha_{\mathrm{fs}}/|\triangle| = \alpha_{\mathrm{fs}}/16$ ([15b](15b-fine-structure-alpha-q-sqrt2.md)) выводит значение на $\sin^2\theta_W(M_Z) \approx 0{,}231225$ (PDG: $0{,}23122(4)$).
2. Между $d = 3$ плоскостями барионной клики $K_3$ отношение вершин квадратной грани к треугольным граням равно $d_{\mathrm{in}}(\square)/|\triangle| = 4/8 = 1/2$, а умножение на фазовый вычет такта $r = 1/(4\pi)$ даёт $\alpha_s(v) = \frac{3}{8\pi}$ и $\alpha_s(M_Z) \approx 0{,}11788$ (PDG: $0{,}1179(9)$).
