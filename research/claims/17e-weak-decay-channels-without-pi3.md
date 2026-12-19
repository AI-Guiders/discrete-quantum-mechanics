---
type: Claim
title: "17e. Целочисленные знаменатели слабых распадов без фактора pi^3"
description: "На фазовом кольце Z_512 знаменатели фазового объёма слабых распадов выражаются целыми и рациональными числами кластера: N_open(mu) = 12*(512 - 13) = 5988, N_open(pi^0) = 4*(512 - 16) = 1984 и g_A = 5/4 + 1/39 = 199/156."
status: stable
tags: [claim, theorem, weak-decay, muon, neutron, z512, standard-model, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/17b-electron-rotor-1-1-4-7.md
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
book_ref: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:15:00Z"
---

# 17e. Целочисленные знаменатели слабых распадов без $\pi^3$

## Утверждение

На $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md)) знаменатели фазового объёма слабых и электромагнитных распадов вместо континуальных интегралов с $\pi^3$ задаются точными числами открытых каналов кластера $\mathcal{C}_{13}$:

1. распад мюона: $N_{\mathrm{open}}(\mu) = z\,(N_{\mathrm{ring}} - N_\varphi) = 12 \times 499 = 5988$ ($\tau_\mu \approx 2{,}1957\ \text{мкс}$, PDG $2{,}1970\ \text{мкс}$);
2. двухфотонный распад $\pi^0 \to 2\gamma$: $N_{\mathrm{open}}(\pi^0) = d_{\mathrm{in}}(\square)\,(N_{\mathrm{ring}} - 2|\triangle|) = 4 \times 496 = 1984$;
3. $\beta$-распад нейтрона: $g_A = \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi} = \frac{5}{4} + \frac{1}{39} = \frac{199}{156} \approx 1{,}27564$ и $N_{\mathrm{open}}(n) = 63 \times \frac{11}{12} = 57{,}75$ ($\tau_n \approx 875{,}0\ \text{с}$).

## Вывод (`TextProof`, по `06-si-sm.tex`)

1. Для мюона из $N_{\mathrm{ring}} = 512$ позиций кольца вычитаются $N_\varphi = 13$ секторов ядра по $z = 12$ лучам звезды, давая $12 \times 499 = 5988$; для $\pi^0 \to 2\gamma$ на $d_{\mathrm{in}}(\square) = 4$ каналах вычитаются $2|\triangle| = 16$ бит спинорного заголовка, давая $4 \times 496 = 1984$.
2. Для нейтрона отношение внешних рёберных связей $d_{\mathrm{out}}(E) = 5$ к вершинам квадрата $d_{\mathrm{in}}(\square) = 4$ с осевой поправкой $1/(d\,N_\varphi) = 1/39$ даёт $g_A = 199/156$ (PDG: $1{,}2754 \pm 0{,}0013$), а число открытых слотов амплитудного регистра равно $(2^6 - 1)(z - 1)/z = 63 \times 11/12 = 57{,}75$.
