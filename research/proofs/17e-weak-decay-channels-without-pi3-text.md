---
type: Proof
title: "Текстовый вывод целочисленных знаменателей слабых распадов"
description: "Прямой подсчёт открытых каналов N_open(mu) = 5988, N_open(pi^0) = 1984, аксиального заряда g_A = 199/156 и слотов нейтрона 57.75."
status: stable
tags: [proof, text-proof, weak-decay, muon, neutron, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/17e-weak-decay-channels-without-pi3.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T09:15:00Z"
---

1. **Распад мюона ($N_{\mathrm{open}}(\mu) = 5988$):** на фазовом кольце $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) из $N_{\mathrm{ring}} = 512$ позиций в каждом из $z = 12$ лучей звезды $O_2(3)$ заняты $N_\varphi = 13$ позиций центрального ядра ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)), оставляя:

    $$
    N_{\mathrm{open}}(\mu) = z\,(N_{\mathrm{ring}} - N_\varphi) = 12 \cdot (512 - 13) = 12 \cdot 499 = 5988.
    $$

2. **Двухфотонный распад $\pi^0 \to 2\gamma$ ($N_{\mathrm{open}}(\pi^0) = 1984$):** по $d_{\mathrm{in}}(\square) = 4$ каналам квадратной грани из $N_{\mathrm{ring}} = 512$ позиций вычитаются $2|\triangle| = 16$ бит спинорного заголовка:

    $$
    N_{\mathrm{open}}(\pi^0) = d_{\mathrm{in}}(\square)\,(N_{\mathrm{ring}} - 2|\triangle|) = 4 \cdot (512 - 16) = 4 \cdot 496 = 1984.
    $$

3. **Аксиальный заряд $g_A = 199/156$ и открытые слоты нейтрона ($57{,}75$):** отношение внешних рёберных связей $d_{\mathrm{out}}(E) = 5$ к внутреннему ветвлению квадрата $d_{\mathrm{in}}(\square) = 4$ с осевой поправкой кластера $(d\,N_\varphi)^{-1} = 1/39$ даёт:

    $$
    g_A = \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi} = \frac{5}{4} + \frac{1}{39} = \frac{195 + 4}{156} = \frac{199}{156} \approx 1{,}27564 \quad (\text{PDG: } 1{,}2754(13)),
    $$

    а число открытых слотов $6$-битного амплитудного регистра за вычетом нуля и одного занятого луча из $z = 12$ равно:

    $$
    N_{\mathrm{open}}(n) = (2^6 - 1)\,\frac{z - 1}{z} = 63 \cdot \frac{11}{12} = \frac{231}{4} = 57{,}75.
    $$
