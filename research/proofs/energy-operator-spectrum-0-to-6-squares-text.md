---
type: Proof
title: "Вывод ограниченного спектра энергии в 6 квадратах"
description: "Оценка floor(|Phi_gate| / 41) <= 6 из потолка Паули |Phi_gate| <= 256 и мёртвой зоны Гейзенберга."
status: stable
tags: [proof, text-proof, quantum-dynamics, energy-spectrum, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/energy-operator-spectrum-0-to-6-squares.md"
file: "lean/MtCarrier/ContinuumPhysics.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:59:00Z"
---

1. Из порогового затвора ворот ($|\Phi_{\mathrm{gate}}| \le \Phi_{\mathrm{Pauli}} = 256$) и делимости $256 / 41 = 6$ с остатком $10$ следует верхняя граница $n_E(\Phi_{\mathrm{gate}}) = \lfloor |\Phi_{\mathrm{gate}}| / 41 \rfloor \le 6 = |\square|$.
2. В силу мёртвой зоны Гейзенберга ([11c](../claims/11c-a8-heisenberg-deadband-41.md)) либо $\Phi_{\mathrm{gate}} = 0$, либо $|\Phi_{\mathrm{gate}}| \ge 41$, откуда $n_E(\Phi_{\mathrm{gate}}) = 0 \iff \Phi_{\mathrm{gate}} = 0$.
