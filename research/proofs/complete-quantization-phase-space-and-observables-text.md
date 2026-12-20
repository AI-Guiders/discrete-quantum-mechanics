---
type: Proof
title: "Вывод полного квантования фазового пространства и наблюдаемых"
description: "Подсчёт битовых бюджетов B_1 = 36 и B_2 = 72, биекции Вейля–Швингера 512 = 8 * 64 и границ наблюдаемых."
status: stable
tags: [proof, text-proof, quantum-dynamics, quantization, weyl-schwinger, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/complete-quantization-phase-space-and-observables.md"
file: "lean/MtCarrier/ParticleSpectrum.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T05:02:00Z"
---

1. Спинорное состояние ячейки состоит из $d_{\mathrm{in}}(\square) = 4$ регистров по $m = 9$ бит, что даёт $B_1 = 4 \cdot 9 = 36 = |\square|^2$ бит, а двухтактовое состояние $(\Psi_t, \Psi_{t-1})$ занимает $B_2 = 2 B_1 = 72 = |\triangle|\cdot m$ бит.
2. Деление с остатком $\varphi = 64\,q + r$ ($q \in [0, 8)$, $r \in [0, 64)$) задаёт биекцию $\mathbb{Z}/512\mathbb{Z} \leftrightarrow \mathbb{Z}_8 \times \mathbb{Z}_{64}$.
3. Ограниченность $n_E \in \{0,\dots,6\}$ следует из [спектра энергии](../claims/energy-operator-spectrum-0-to-6-squares.md), $B_f \in 512\mathbb{Z}$ — из [A10](../claims/12a-a10-flux-quantization.md), $D \ge 8192$ — из [теоремы о поле знаменателя](../claims/nonsingular-pauli-black-hole-core.md), а $k_e \in \{-1, 0, +1\}$ — из сдвинутого деления на $512$.
