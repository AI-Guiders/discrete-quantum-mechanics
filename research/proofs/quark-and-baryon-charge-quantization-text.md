---
type: Proof
title: "Вывод квантования заряда кварков и барионов на клике K_3"
description: "Суммирование зарядов в единицах e/3 по триплетам (q_1, q_2, q_3) в клике K_3."
status: stable
tags: [proof, text-proof, quantum-dynamics, quark-charge, baryon, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/quark-and-baryon-charge-quantization.md"
file: "lean/MtCarrier/ParticleSpectrum.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T05:02:00Z"
---

В единицах $e/d = e/3$ верхний кварк несёт заряд $+(c_0/c)^2 = +2$, а нижний $-\mu_{\mathrm{vac}} = -1$. Суммирование по трём вершинам клики $K_3$ даёт $2+2-1 = 3$ ($+1e$ для протона $uud$), $2-1-1 = 0$ (нейтрон $udd$), $2+2+2 = 6$ ($+2e$ для $\Delta^{++}$) и $-1-1-1 = -3$ ($-1e$ для $\Delta^-$).
