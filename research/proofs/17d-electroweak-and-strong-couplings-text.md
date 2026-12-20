---
type: Proof
title: "Текстовый вывод угла Вайнберга и сильной связи alpha_s"
description: "Отношение d/N_phi = 3/13 со спинорной поправкой alpha_fs/16, вывод alpha_s(v) = 3/(8 pi) и поправки 103/104 на полюсе M_Z."
status: stable
tags: [proof, text-proof, weinberg-angle, strong-coupling, dqm]
domain: electrodynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/17d-electroweak-and-strong-couplings.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T09:15:00Z"
---

1. **Электрослабый угол Вайнберга $\sin^2\theta_W(M_Z)$:** в $13$-узловом ядре $\mathcal{C}_{13}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) ровно $d = 3$ из $N_\varphi = 13$ узлов задают независимые пространственные оси, что фиксирует древесное отношение $\sin^2\theta_W^{(0)} = 3/13 \approx 0{,}230769$. Учёт однотактовой спинорной поправки через $\kappa^2 = 1/2$, $|\triangle| = 8$ и $\alpha_{\mathrm{fs}} \approx 1/137{,}035999$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md)) даёт:

    $$
    \sin^2\theta_W(M_Z) = \frac{3}{13} + \frac{\kappa^2\,\alpha_{\mathrm{fs}}}{|\triangle|} = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16} \approx 0{,}230769 + 0{,}000456 = 0{,}231225 \quad (\text{PDG: } 0{,}23122(4)).
    $$

2. **Константа сильной связи $\alpha_s(v)$ и $\alpha_s(M_Z)$:** в барионной клике $K_3$ отношение вершин квадратной грани к числу треугольных граней равно $d_{\mathrm{in}}(\square) / |\triangle| = 4/8 = 1/2$, а умножение на $d = 3$ и фазовый вычет такта $r = 1/(4\pi)$ даёт на шкале $v$:

    $$
    \alpha_s(v) = \frac{d \cdot d_{\mathrm{in}}(\square)}{|\triangle|}\,r = \frac{3}{2}\cdot\frac{1}{4\pi} = \frac{3}{8\pi} \approx 0{,}119366.
    $$

    Учёт поправки на шов кластера $(|\triangle|\,N_\varphi)^{-1} = 1/104$ на полюсе $M_Z$ даёт:

    $$
    \alpha_s(M_Z) = \frac{3}{8\pi}\left(1 - \frac{1}{|\triangle|\,N_\varphi}\right) = \frac{3}{8\pi}\cdot\frac{103}{104} \approx 0{,}118218 \quad (\text{PDG: } 0{,}1179(9)).
    $$
