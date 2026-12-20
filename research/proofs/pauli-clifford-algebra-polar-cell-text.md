---
type: Proof
title: "Вывод алгебры Клиффорда–Паули на полярной ячейке"
description: "Покомпонентная проверка инволюций sigma_1, sigma_3, R_pi и сохранения квадратичной нормы и потолка A7."
status: stable
tags: [proof, text-proof, quantum-dynamics, pauli-algebra, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/pauli-clifford-algebra-polar-cell.md"
file: "lean/MtCarrier/ContinuumPhysics.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:59:00Z"
---

На нормированной полярной ячейке $(\mu_0, \varphi_0, \mu_1, \varphi_1)$:
1. оператор $\sigma_1$ переставляет спинорные компоненты $(\mu_0, \varphi_0) \leftrightarrow (\mu_1, \varphi_1)$, откуда $\sigma_1^2 = I$ и $\mu_0^2 + \mu_1^2$ инвариантно;
2. оператор $\sigma_3$ сдвигает фазу второй компоненты на $\Phi_{\mathrm{Pauli}} = 256 \pmod{512}$, а $R_\pi$ — обе компоненты на $256 \pmod{512}$, откуда $\sigma_3^2 = I$, $R_\pi^2 = I$ и $\sigma_1 \sigma_3 = R_\pi \sigma_3 \sigma_1$;
3. поскольку амплитуды $|\mu_0|, |\mu_1|$ и фазовые остатки сохраняются в пределах четверть-диска, предикат потолка $A_7$ инвариантен под действием $\sigma_1, \sigma_2, \sigma_3$.
