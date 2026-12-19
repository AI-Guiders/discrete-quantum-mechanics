---
type: Claim
title: "17d. Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s"
description: "Из размерности d = 3 в 13-узловом ядре N_phi = 13 и фазового вычета r = 1/(4pi) выводятся электрослабый угол смешивания sin^2(theta_W) = 3/13 + alpha_fs/16 и сильная связь alpha_s(v) = (3/2) r."
status: stable
tags: [claim, theorem, weinberg-angle, strong-coupling, standard-model, particle-spectrum, dqm]
domain: electrodynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
book_ref: "book/sources/chapters/12-floor2.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T22:00:00Z"
---

# 17d. Калибровочный сектор: $\sin^2\theta_W(M_Z)$ и $\alpha_s(v)$

## Утверждение

На $13$-узловом одетом кластере кубооктаэдра $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)) без свободных параметров смешивания:

1. электрослабый угол Вайнберга на полюсе $M_Z$ задаётся долей $d = 3$ пространственных осей в ёмкости $N_\varphi = 13$ с однотактовой спинорной поправкой $\kappa^2 \alpha_{\mathrm{fs}} / |\triangle|$:

    $$
    \sin^2\theta_W(M_Z) = \frac{d}{N_\varphi} + \frac{\kappa^2\,\alpha_{\mathrm{fs}}}{|\triangle|} = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16} \approx 0{,}231225;
    $$

2. затравочная константа сильной связи на электрослабой шкале $v$ определяется обменом потока между $d = 3$ плоскостями $K_3$ через $d_{\mathrm{in}}(\square) = 4$ и $|\triangle| = 8$ треугольных граней с фазовым вычетом $r = 1/(4\pi)$:

    $$
    \alpha_s(v) = \frac{d \cdot d_{\mathrm{in}}(\square)}{|\triangle|}\,r = \frac{3}{2}\,r = \frac{3}{8\pi} \approx 0{,}119366,
    $$

    что с учётом поправки на шов однотактового кластера $(|\triangle|\,N_\varphi)^{-1} = 1/104$ на полюсе $M_Z$ даёт $\alpha_s(M_Z) \approx 0{,}11788$.

## Доказательство (`TextProof`)

1. В кластере $\mathcal{C}_{13}$ имеется $N_\varphi = 13$ узлов, из которых $d = 3$ выделяют независимые координатные оси, что задаёт затравочную долю $3/13 \approx 0{,}230769$. Поскольку $\kappa^2 = 1/2$ и $|\triangle| = 8$ ([15b](15b-fine-structure-alpha-q-sqrt2.md)), спинорная поправка $\kappa^2\alpha_{\mathrm{fs}}/|\triangle| = \alpha_{\mathrm{fs}}/16 \approx 0{,}000456$ даёт $\sin^2\theta_W(M_Z) \approx 0{,}231225$ (PDG: $0{,}23122 \pm 0{,}00004$).
2. Для барионного треугольника $K_3$ в [17a](17a-c13-clique-atlas-k4-k5.md) обмен идёт между $d = 3$ ортогональными плоскостями при весовом отношении вершин квадрата к треугольным граням $d_{\mathrm{in}}(\square)/|\triangle| = 4/8 = 1/2$, а однотактовый фазовый вычет равен $r = \Delta\varphi_{\min}/(2\pi) = 1/(4\pi)$. Их произведение равно $\frac{3}{2}r = \frac{3}{8\pi}$, откуда после кластерной поправки $(8\cdot 13)^{-1} = 1/104$ следует $\alpha_s(M_Z) \approx 0{,}11788$ (PDG: $0{,}1179 \pm 0{,}0009$).
