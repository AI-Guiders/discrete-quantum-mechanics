---
type: Claim
title: "Инвариантный баланс потенциала и знаменателя ворот вдоль эволюции поля"
description: "В каждой точке 3D-поля сумма пространственного потенциала U_grad(x, t) и сырого знаменателя ворот D_raw(x, t) равна Q_□ M(x)(Sigma_mu(x) + M(x)) + eps(3) и не зависит от шага эволюции."
status: stable
tags: [claim, theorem, quantum-dynamics, lagrangian, worldline, potential-balance, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/10-symplectic-verlet-a13.md
  - claims/multibody-holonomy-bilinear-operators.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:05:00Z"
---

В каждой точке $x \in \Lambda_{\mathrm{FCC}}$ и на каждом такте эволюции $t$ сумма пространственного градиентного потенциала $\mathcal{U}_{\mathrm{grad}}(x, t)$ и сырого знаменателя ворот $D_{\mathrm{raw}}(x, t)$ определяется только амплитудами $M(x)$ и $\Sigma_\mu(x)$:

$$
\mathcal{U}_{\mathrm{grad}}(x, t) + D_{\mathrm{raw}}(x, t) \equiv Q_\square\, M(x)\,\bigl(\Sigma_\mu(x) + M(x)\bigr) + \varepsilon(3),
$$

и сохраняется инвариантной при фазовой эволюции поля ($t = 0 \to 1 \to 2$).
