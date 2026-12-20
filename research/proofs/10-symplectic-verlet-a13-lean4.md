---
type: Proof
title: "Машинное доказательство единственности шага Верле A13 в Lean 4"
description: "Теоремы verlet_coefficients_uniqueness_from_a13 и a13_verlet_from_clock_shift_and_unit_symplectic_det в PolarVerletParabola.lean."
status: stable
tags: [proof, machine-proof, lean4, a13, verlet, symplectic, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
proves: "claims/10-symplectic-verlet-a13.md"
file: "lean/MtCarrier/PolarVerletParabola.lean"
theorem: "verlet_coefficients_uniqueness_from_a13, a13_verlet_from_clock_shift_and_unit_symplectic_det"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T02:00:00Z"
---

# Машинное доказательство шага Верле $A_{13}$ в Lean 4 (`PolarVerletParabola.lean`)

В `lean/MtCarrier/PolarVerletParabola.lean` доказаны:
- `verlet_coefficients_uniqueness_from_a13` — единственность $(\alpha, \beta) = (2, -1)$ из $\alpha + \beta = 1$ и $-\beta = 1$;
- `a13_verlet_from_clock_shift_and_unit_symplectic_det` — точная обратимость шага Верле в целых числах без вещественных вычислений.
