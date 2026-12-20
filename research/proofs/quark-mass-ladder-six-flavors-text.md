---
type: Proof
title: "Вывод лестницы масс шести ароматов кварков"
description: "Гауссова факторизация M_hat = 97 = 4^2 + 9^2 и отношения каналов O_2(3) для s, c, b, t кварков."
status: stable
tags: [proof, text-proof, quantum-dynamics, quark-masses, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/quark-mass-ladder-six-flavors.md"
file: "lean/MtCarrier/ParticleSpectrum.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T08:32:00Z"
---

1. Гауссов модуль кулоновских каналов силы $\hat{M}(3) = 97$ ([15a](../claims/15a-coulomb-force-channels-m97.md)) однозначно раскладывается в сумму двух квадратов в $\mathbb{Z}[i]$: $97 = 4^2 + 9^2 = d_{\mathrm{in}}(\square)^2 + m^2$, фиксируя $m_u/m_e = 4$ и $m_d/m_e = 9$.
2. Отношения комбинаторных индексов $O_2(3)$ ($|O_2(3)| - 2 = 10$, $d_{\mathrm{in}}(\square)/d = 4/3$, $d_{\mathrm{out}}(V)/d = 7/3$ и $\kappa^2 = 1/2$ из [Этажа 2](../claims/electroweak-scale-and-higgs-mass-ladder.md)) задают ступени $m_s$, $m_c$, $m_b$ и $m_t^{(\mathrm{bare})}$.
