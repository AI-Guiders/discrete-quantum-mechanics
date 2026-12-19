---
type: Claim
title: "17c. Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2"
description: "В гауссовом кольце Z[i] кулоновское число каналов M_hat = 4^2 + 9^2 = 97 на 2 N_phi = 26 спинорных состояниях задаёт параметры матрицы CKM, а квант упаковки delta_pack = 1/24 фиксирует магнитные моменты нуклонов (67/24, -23/12)."
status: stable
tags: [claim, theorem, baryon, k3-clique, ckm, nucleon, standard-model, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/15a-coulomb-force-channels-m97.md
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
book_ref: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:15:00Z"
---

# 17c. Барионная клика $K_3$, моменты нуклонов и матрица CKM

## Утверждение

Для замкнутой барионной клики $K_3$ ($B = 1$) на кластере $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)):

1. гауссова факторизация числа каналов силы ([15a](15a-coulomb-force-channels-m97.md)) $\hat M = d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}^2 = 4^2 + 9^2 = 97$ в $\mathbb{Z}[i]$ на $2 N_\varphi = 26$ спинорных состояниях задаёт параметры Вольфенштейна матрицы CKM:

    $$
    \bar\rho + i\bar\eta = \frac{4 + 9i}{26}, \qquad
    \lambda = \frac{d}{N_\varphi}\left(1 - \frac{d - 1}{d}\,\delta_{\mathrm{pack}}\right) = \frac{35}{156}, \qquad
    A = \frac{z - 2}{z} = \frac{5}{6};
    $$

2. квант упаковки $\delta_{\mathrm{pack}} = \kappa^2 / z = 1/24$ фиксирует магнитные моменты протона и нейтрона $\mu_p/\mu_N = 67/24$, $\mu_n/\mu_N = -23/12$ ($\mu_p + \mu_n = 7/8\,\mu_N$).

## Вывод (`TextProof`, по `06-si-sm.tex`)

1. В гауссовом кольце спинора $\mathbb{Z}[i]$ число $\hat M = 97$ раскладывается на сумму квадратов внутреннего ветвления квадратной грани $d_{\mathrm{in}}(\square) = 4$ и разрядности регистра $\mathrm{mod\_bits} = 9$, откуда комплексная координата вершины треугольника унитарности равна $(4 + 9i)/(2N_\varphi) = (4 + 9i)/26$ ($\bar\rho = 2/13 \approx 0{,}1538$, $\bar\eta = 9/26 \approx 0{,}3462$, $\gamma = \arctan(9/4) \approx 66{,}04^\circ$).
2. Три ребра треугольника $K_3$ лежат в ортогональных плоскостях $\{XY, YZ, XZ\}$ ($N_c = d = 3$); учёт упаковочной поправки $\delta_{\mathrm{pack}} = \kappa^2 / z = 1/24$ даёт $\lambda = \frac{3}{13}\bigl(1 - \frac{2}{3}\cdot\frac{1}{24}\bigr) = \frac{35}{156}$, $A = \frac{10}{12} = \frac{5}{6}$ и нуклонные моменты $67/24$ и $-23/12$ (согласующиеся с PDG).
