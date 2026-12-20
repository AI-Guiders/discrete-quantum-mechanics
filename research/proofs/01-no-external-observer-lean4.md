---
type: Proof
title: "Формальное доказательство в Lean 4 (Spec.lean / HardwarePhotovoltaics.lean)"
description: "Машинная проверка замкнутости внутреннего наблюдателя в HardwarePhotovoltaics.lean и нильпотентности кограниц в HolonomyMaxwell.lean."
status: stable
tags: [proof, lean4, observer, foundation, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
proves: "claims/01-no-external-observer.md"
file: "lean/MtCarrier/HardwarePhotovoltaics.lean"
theorem: "internal_observer_no_outside_lattice_and_sat_semantic_isomorphism_operator"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:05:00Z"
---

# Формальное доказательство в Lean 4

- `internal_observer_no_outside_lattice_and_sat_semantic_isomorphism_operator` (`lean/MtCarrier/HardwarePhotovoltaics.lean`) — формализация невозможности внешнего наблюдателя вне решётки в рамках конструктивного контура `MtCarrier`.
- `d1_d0_zero` и `discrete_gauss_law_cube_zero` (`lean/MtCarrier/HolonomyMaxwell.lean`) — машинная проверка точной нильпотентности кограничных операторов $d_1 \circ d_0 = 0$ и $d_2 \circ d_1 = 0$.
