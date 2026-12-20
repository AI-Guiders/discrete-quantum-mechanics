---
type: Claim
title: "Квадратура с треугольным ядром Грина, парабола Верле с периодом 1024 и тетраэдральное действие"
description: "Повторное суммирование шага Верле даёт замкнутую квадратуру с треугольным ядром, параболу с возвратом фазы на такте 1023 и полным спинорным периодом 1024, а суммарное действие равно тетраэдральному числу."
status: stable
tags: [claim, theorem, quantum-dynamics, verlet, parabola, period-1024, action, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/10-symplectic-verlet-a13.md
  - claims/04a-z512-phase-ring.md
  - operators/verlet-lagrangian-hamiltonian-operators.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:05:00Z"
---

Для двухтактовой схемы Верле на кольце $\mathbb{Z}/512\mathbb{Z}$ при старте из состояния покоя:

1. фаза на такте $t$ выражается замкнутой квадратурой с треугольным ядром Грина:

$$
\varphi^{(t)}(\mathbf{x}) = \left(\varphi^{(0)}(\mathbf{x}) + \sum_{\tau=0}^{t-1}(t - \tau)\,\Phi_{\mathrm{field}}^{(\tau)}(\mathbf{x})\right) \bmod 512;
$$

2. при постоянном нечётном импульсе ворот $\Phi_0$ траектория сворачивается в параболу $\varphi(t) = \bigl(\varphi(0) + \frac{t(t+1)}{2}\Phi_0\bigr) \bmod 512$ с сохранением гамильтониана $T(t) + U(t) = 0$, первым возвратом фазы на такте $1023$ и полным двухтактовым периодом состояния $T_{\mathrm{spinor}} = 2 N_{\mathrm{ring}}(3) = 1024$, а интеграл действия пропорционален тетраэдральному числу $\frac{t(t+1)(t+2)}{6}$.
