---
type: Proof
title: "Вывод квадратуры Верле с треугольным ядром, периода 1024 и тетраэдрального действия"
description: "Двукратное суммирование разностного уравнения второго порядка и делимость t(t+1) на 1024."
status: stable
tags: [proof, text-proof, quantum-dynamics, verlet, parabola, period-1024, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/verlet-parabola-period-1024-and-action.md"
file: "lean/MtCarrier/LagrangianHamiltonian.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:06:00Z"
---

1. Суммирование скорости $v_+(\tau) = \sum_{s=0}^{\tau} \Phi_{\mathrm{field}}^{(s)}$ по $\tau = 0\dots t-1$ и перестановка порядка суммирования даёт треугольное ядро $(t - \tau)\,\Phi_{\mathrm{field}}^{(\tau)}$.
2. При постоянном $\Phi_0$ имеем $\sum_{\tau=0}^{t-1}(t-\tau) = \frac{t(t+1)}{2}$, суммирование по $t$ даёт тетраэдральное число $\frac{t(t+1)(t+2)}{6}$, а делимость $512 \mid \frac{t(t+1)}{2}$ эквивалентна $1024 \mid t(t+1)$ — наименьшее положительное решение $t = 1023$ (первый возврат фазы) и $t = 1024$ (полный возврат пары состояний).
