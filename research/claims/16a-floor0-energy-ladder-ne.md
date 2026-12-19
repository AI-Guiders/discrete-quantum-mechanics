---
type: Claim
title: "16a. Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)"
description: "У одиночной занятой ячейки (b = 1) действуют два связанных регистра (фазовое кольцо Z_512 и спинор SU(2)), а энергия возбуждения квантуется лестницей n_E = floor(|Phi| / 41) * E_0."
status: stable
tags: [claim, theorem, binary-occupancy, energy-ladder, quantization, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - definitions/binary-occupancy.md
  - definitions/spinor-m.md
  - claims/11c-a8-heisenberg-deadband-41.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T21:15:00Z"
---

# 16a. Два внутренних регистра занятой ячейки ($b = 1$) и лестница энергии $n_E$

## Утверждение

В одиночной [занятой ячейке](../definitions/binary-occupancy.md) ($b = 1$) состояние задаётся двумя связанными внутренними регистрами — $9$-битным фазовым кольцом $\Phi \in \mathbb{Z}_{512}$ и [спинором ($\mathcal{M}$)](../definitions/spinor-m.md) — а энергия возбуждения квантуется дискретной лестницей $E = n_E\,E_0$:

$$
n_E = \left\lfloor \frac{|\Phi|}{\Delta\varphi_{\mathrm{disc}}} \right\rfloor \in \mathbb{Z}_{\ge 0}, \qquad \Delta\varphi_{\mathrm{disc}} = 41.
$$
