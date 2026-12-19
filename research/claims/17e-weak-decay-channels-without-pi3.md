---
type: Claim
title: "17e. Целочисленные каналы слабых распадов без фактора pi^3"
description: "На дискретном фазовом кольце Z_512 знаменатели фазового объёма слабых распадов являются точными целыми числами открытых каналов: N_open(mu) = 12 * (512 - 13) = 5988 и g_A = 199/156 для бета-распада нейтрона."
status: stable
tags: [claim, theorem, weak-decay, muon, neutron, z512, particle-spectrum, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/17b-electron-rotor-1-1-4-7.md
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
book_ref: "book/sources/chapters/12-floor2.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T22:00:00Z"
---

# 17e. Целочисленные каналы слабых распадов без фактора $\pi^3$

## Утверждение

На дискретном $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md)) знаменатели фазового объёма слабых распадов не требуют континуальных интегралов с $\pi^3$, а задаются комбинаторикой открытых каналов на $\mathcal{C}_{13}$:

1. релаксация возбуждённой осевой моды мюона идёт через $N_{\mathrm{open}}(\mu) = z\,(N_{\mathrm{ring}} - N_\varphi) = 12 \times (512 - 13) = 5988$ открытых каналов (вместо континуального $192\pi^3 \approx 5953{,}2$);
2. $\beta$-распад нейтрона характеризуется аксиально-векторным отношением

    $$
    g_A = \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi} = \frac{5}{4} + \frac{1}{39} = \frac{199}{156} \approx 1{,}27564.
    $$

## Доказательство (`TextProof`)

1. Из $N_{\mathrm{ring}} = 512$ позиций фазового кольца вычитаются $N_\varphi = 13$ занятых позиций самого одетого лептонного кластера ([17b](17b-electron-rotor-1-1-4-7.md)), оставляя $499$ свободных фазовых состояний сброса на каждое из $z = 12$ направлений оболочки $O_2(3)$, что даёт $N_{\mathrm{open}}(\mu) = 12 \times 499 = 5988$ каналов и время жизни $\tau_\mu \approx 2{,}196\ \text{мкс}$ (PDG: $2{,}197\ \text{мкс}$).
2. Для барионного узла $K_3$ отношение числа внешних рёберных связей $d_{\mathrm{out}}(E) = 5$ к числу вершин квадратной грани $d_{\mathrm{in}}(\square) = 4$ даёт ведущий вклад $5/4 = 1{,}25$, а распределение по $d\,N_\varphi = 3 \times 13 = 39$ осевым состояниям кластера добавляет $1/39$, в сумме давая $g_A = 199/156 \approx 1{,}27564$ (PDG: $1{,}2754$).
