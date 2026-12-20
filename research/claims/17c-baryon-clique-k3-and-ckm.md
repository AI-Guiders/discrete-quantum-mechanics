---
type: Claim
title: "Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2"
description: "В гауссовом кольце Z[i] кулоновское число каналов M_hat = 4^2 + 9^2 = 97 на 2 N_phi = 26 спинорных состояниях задаёт параметры матрицы CKM, а квант упаковки delta_pack = 1/24 фиксирует магнитные моменты нуклонов (67/24, -23/12)."
status: draft
tags: [claim, theorem, baryon, k3-clique, ckm, nucleon, standard-model, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/15a-coulomb-force-channels-m97.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:15:00Z"
---

# Барионная клика $K_3$, моменты нуклонов и матрица CKM

## Утверждение

Для замкнутой барионной клики $K_3$ ($B = 1$) на кластере $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)):

1. гауссова факторизация числа каналов силы ([15a](15a-coulomb-force-channels-m97.md)) $\hat M = d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}^2 = 4^2 + 9^2 = 97$ в $\mathbb{Z}[i]$ на $2 N_\varphi = 26$ спинорных состояниях задаёт параметры Вольфенштейна матрицы CKM:

    $$
    \bar\rho + i\bar\eta = \frac{4 + 9i}{26}, \qquad
    \lambda = \frac{d}{N_\varphi}\left(1 - \frac{d - 1}{d}\,\delta_{\mathrm{pack}}\right) = \frac{35}{156}, \qquad
    A = \frac{z - 2}{z} = \frac{5}{6};
    $$

2. квант упаковки $\delta_{\mathrm{pack}} = \kappa^2 / z = 1/24$ фиксирует магнитные моменты протона и нейтрона $\mu_p/\mu_N = 67/24$, $\mu_n/\mu_N = -23/12$ ($\mu_p + \mu_n = 7/8\,\mu_N$).

*Открытый шаг:* требуется вывод амплитуд смешивания CKM и магнитных моментов нуклонов из динамики клики $K_3$ в операторе $g$, а не только из комбинаторных дробей.
