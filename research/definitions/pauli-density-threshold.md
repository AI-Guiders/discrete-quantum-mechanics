---
type: Definition
title: "Полупорог плотности состояний Паули P_Pauli(3) = 2048"
description: "Половина потолка плотности четверть-диска P_Pauli(3) = K_P^2 / 2 = 2048 (пороговая амплитуда mu >= 46), при превышении которой включается антиподальный затвор Phi_Pauli = 256."
status: stable
tags: [definition, pauli-threshold, density-ceiling, z512, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Definition
depends_on:
  - claims/11a-a7-density-ceiling.md
  - claims/11b-a6-pauli-ceiling-mixing.md
file:
  - "lean/MtCarrier/HardwarePhotovoltaics.lean"
  - "docs/ru/books/book1-monograph/ch10.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T00:05:00Z"
---

**Полупорог плотности состояний Паули $P_{\mathrm{Pauli}}(3)$** — половина потолка плотности четверть-диска $K_P^2 = 4096$ ([11a](../claims/11a-a7-density-ceiling.md)):

$$
P_{\mathrm{Pauli}}(3) := \frac{K_P(3)^2}{2} = \frac{4096}{2} = 2048,
$$

что для целочисленной амплитуды $\mu \in [1, 64]$ эквивалентно порогу $\mu^2 > 2048 \iff \mu \ge 46$ ($45^2 = 2025 < 2048 < 2116 = 46^2$), при котором активируется антиподальный затвор Паули $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md)).
