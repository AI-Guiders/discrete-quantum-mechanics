---
type: Proof
title: "Машинное доказательство A10 (HolonomyMaxwell.lean)"
description: "Формальное доказательство plaquette_flux_eq_512_mul_winding и discrete_gauss_cube_divergence_zero."
status: stable
tags: [proof, machine-proof, lean4, a10, quantization, maxwell, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
file: "lean/MtCarrier/HolonomyMaxwell.lean"
theorem: "plaquette_flux_eq_512_mul_winding, discrete_gauss_cube_divergence_zero"
proves: "claims/12a-a10-flux-quantization.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T03:15:00Z"
---

Формальная верификация тождества $(d_1 A)_f = 512\,n_f$ и дискретного закона Гаусса $\operatorname{div}_{\mathrm{cube}} n_f = 0$ в целых числах (без вещественных чисел и `sorry`).
