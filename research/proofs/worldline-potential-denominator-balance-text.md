---
type: Proof
title: "Вывод баланса потенциала и знаменателя ворот"
description: "Сокращение фазозависимых продольных косинусных сумм между градиентным потенциалом U_grad и знаменателем D_raw."
status: stable
tags: [proof, text-proof, quantum-dynamics, lagrangian, worldline, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/worldline-potential-denominator-balance.md"
file: "lean/MtCarrier/LagrangianHamiltonian.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:09:00Z"
---

В каждой точке $x \in \Lambda_{\mathrm{FCC}}$ сумма пространственного градиентного потенциала $\mathcal{U}_{\mathrm{grad}}(x, t) = \sum_{y \in O_2(3)} M(x) M(x+y)\bigl(Q_\square - C(d\varphi_y)\bigr)$ и знаменателя $D_{\mathrm{raw}}(x, t) = \varepsilon(3) + Q_\square M(x)^2 + \sum_{y \in O_2(3)} M(x) M(x+y)\,C(d\varphi_y)$ тождественно сокращает все фазовые проекции $C(d\varphi_y)$, оставляя $Q_\square M(x)\bigl(\Sigma_\mu(x) + M(x)\bigr) + \varepsilon(3)$, не зависящее от такта $t$.
