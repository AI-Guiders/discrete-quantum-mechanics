---
type: Claim
title: "Ограниченный спектр оператора энергии в 6 квадратах"
description: "Квантовое число энергии отклика ворот ограничено числом квадратных граней |square| = 6 и обращается в нуль тогда и только тогда, когда фазовый отклик равен нулю."
status: stable
tags: [claim, theorem, quantum-dynamics, energy-spectrum, gate-phase, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/11b-a6-pauli-ceiling-mixing.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/16a-floor0-energy-ladder-ne.md
  - operators/heisenberg-pauli-gate-and-energy-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:55:00Z"
---

Для фазового отклика ворот $\Phi_{\mathrm{gate}}$ на $\mathbb{Z}/512\mathbb{Z}$ дискретное энергетическое число $n_E(\Phi_{\mathrm{gate}}) = \lfloor |\Phi_{\mathrm{gate}}| / \Delta\varphi_{\mathrm{disc}} \rfloor$ удовлетворяет:

$$
0 \le n_E(\Phi_{\mathrm{gate}}) \le |\square| = 6, \qquad
n_E(\Phi_{\mathrm{gate}}) = 0 \iff \Phi_{\mathrm{gate}} = 0.
$$
