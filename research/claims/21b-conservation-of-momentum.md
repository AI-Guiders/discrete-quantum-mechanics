---
type: Claim
title: "21b. Закон сохранения импульса"
description: "Трансляционная инвариантность решётки Lambda_FCC и центральная симметрия O_2(3) сохраняют квазиимпульс с точностью до векторов обратной решётки в M и локальный баланс d_t pi_i + d_j sigma_ij = 0 в T."
status: stable
tags: [claim, theorem, conservation-law, momentum, fcc, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/08b-a2-locality.md
  - claims/10-symplectic-verlet-a13.md
  - claims/18a-natural-units-ladder.md
  - claims/14-measurement-commutativity-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T11:00:00Z"
---

# 21b. Закон сохранения импульса

## Утверждение

В силу пространственной однородности ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ и центральной симметрии $-O_2(3) = O_2(3)$ локального ядра $A_2$ ([08b](08b-a2-locality.md)):

1. в сорте $\mathcal{M}$ полный импульс замкнутой системы сохраняется с точностью до векторов обратной решётки (квазиимпульс в первой зоне Бриллюэна $|\mathbf{k}| \le \pi / dh$):

    $$
    \mathbf{p} = n\,\mathbf{p}_0 + \hbar\mathbf{k} \quad (n \in \mathbb{Z}^3), \qquad \Delta_t \mathbf{p} \equiv \mathbf{0} \pmod{\mathbf{G}_{\mathrm{FCC}}};
    $$

2. в макропределе сорта $\mathcal{T}$ ($\chi \ll 1$, без процессов переброса) плотность импульса $\pi_i$ и тензор потока импульса $\sigma_{ij}$ в отсутствие внешних источников удовлетворяют локальному закону сохранения:

    $$
    \partial_t \pi_i + \partial_j \sigma_{ij} = 0.
    $$
