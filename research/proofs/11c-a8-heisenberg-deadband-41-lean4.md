---
type: Proof
title: "Машинное доказательство A8 и единственности делимости 41 в Lean 4"
description: "Теоремы heisenberg_divisibility_lock_unique_d3_up_to_8 (Spec.lean) и a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41 (WorldTrajectory.lean)."
status: stable
tags: [proof, machine-proof, lean4, a8, deadband-41, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
proves: "claims/11c-a8-heisenberg-deadband-41.md"
file: "lean/MtCarrier/WorldTrajectory.lean"
theorem: "a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T02:40:00Z"
---

# Машинное доказательство $A_8$ в Lean 4

- `heisenberg_divisibility_d3` и `heisenberg_divisibility_lock_unique_d3_up_to_8` (`lean/MtCarrier/Spec.lean`) — доказательство того, что целочисленная делимость `(2^(1+2^d) + (1+2d(d-1)) + 2^d) mod (1+2d(d-1)) = 0` однозначно выделяет $d = 3$ и даёт $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
- `a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41` (`lean/MtCarrier/WorldTrajectory.lean`) — формализация затвора $|\Phi| < 41 \implies \widehat{n}_E = 0$.
