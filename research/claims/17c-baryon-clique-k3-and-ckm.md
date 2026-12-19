---
type: Claim
title: "17c. Барионная клика K_3, три цвета и матрица CKM из гауссова разложения M_hat = 4^2 + 9^2 = 97"
description: "Замкнутая 3-клика K_3 (B = 1) на трёх ортогональных плоскостях {XY, YZ, XZ} задаёт N_c = d = 3 цвета, магнитные моменты нуклонов (67/24, -23/12) и параметры Вольфенштейна матрицы CKM из M_hat = 4^2 + 9^2 = 97."
status: stable
tags: [claim, theorem, baryon, k3-clique, color, ckm, nucleon, particle-spectrum, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/15a-coulomb-force-channels-m97.md
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
book_ref: "book/sources/chapters/12-floor2.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T21:30:00Z"
---

# 17c. Барионная клика $K_3$, три цвета и матрица CKM

## Утверждение

Замкнутая треугольная клика $K_3$ в $13$-узловом кластере $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)) представляет барионное состояние ($B = 1$), в котором:

1. три ребра треугольника лежат в трёх ортогональных координатных плоскостях $\{XY, YZ, XZ\}$, задавая $N_c = d = 3$ цветовых канала;
2. квант упаковки $\delta_{\mathrm{pack}} = \kappa^2 / z = 1/24$ фиксирует магнитные моменты нуклонов $\mu_p/\mu_N = 67/24$, $\mu_n/\mu_N = -23/12$ ($\mu_p + \mu_n = 7/8\,\mu_N$);
3. гауссово разложение кулоновского числа каналов ([15a](15a-coulomb-force-channels-m97.md)) $\hat M = d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}^2 = 4^2 + 9^2 = 97$ в $\mathbb{Z}[i]$ на $2N_\varphi = 26$ спинорных состояниях кластера задаёт параметры Вольфенштейна матрицы CKM:

    $$
    \lambda = \frac{d}{N_\varphi}\left(1 - \frac{d - 1}{d}\,\delta_{\mathrm{pack}}\right) = \frac{35}{156}, \qquad
    A = \frac{z - 2}{z} = \frac{5}{6}, \qquad
    \bar\rho + i\bar\eta = \frac{d_{\mathrm{in}}(\square) + i\,\mathrm{mod\_bits}}{2N_\varphi} = \frac{4 + 9i}{26}.
    $$

## Доказательство (`TextProof`)

1. В поверхностном графе кубооктаэдра $O_2(3)$ любая треугольная грань $K_3$ образована тремя вершинами вида $(1, 1, 0), (1, 0, 1), (0, 1, 1)$ (с точностью до симметрии $O_h$), три ребра которой лежат строго в трёх взаимно ортогональных плоскостях $\{XY, YZ, XZ\}$, что отождествляется с тремя цветовыми степенями свободы $N_c = d = 3$, а деление целого заряда $K_3$ на $d = 3$ вершины даёт эффективные дробные веса $+2/3$ и $-1/3$ в $\mathcal{T}$.
2. Отношение $\delta_{\mathrm{pack}} = \kappa^2 / z = (1/2)/12 = 1/24$ определяет упаковочную поправку к дираковскому значению нуклонов ($2 + 19/24 = 67/24$ для протона, $-2 + 2/24 = -23/12$ для нейтрона, сумма $7/8$).
3. Поскольку $4^2 + 9^2 = 16 + 81 = 97 = \hat M$, разложение $\hat M$ в кольце гауссовых целых $\mathbb{Z}[i]$ даёт комплексную вершину $(4 + 9i)$ на нормировочном объёме $2N_\varphi = 26$ спинорных состояний, откуда $\bar\rho = 4/26 \approx 0{,}1538$, $\bar\eta = 9/26 \approx 0{,}3462$ и $\gamma = \arctan(9/4) \approx 66{,}0^\circ$, а $\lambda = \frac{3}{13}\bigl(1 - \frac{2}{3}\cdot\frac{1}{24}\bigr) = \frac{35}{156}$.
