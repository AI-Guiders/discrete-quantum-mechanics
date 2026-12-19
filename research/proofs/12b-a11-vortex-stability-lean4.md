---
type: Proof
title: "Машинное доказательство A11 (HolonomyMaxwell.lean)"
description: "Формальное доказательство shared_edge_charge_conservation сохранения заряда при перебросе общего ребра."
status: stable
tags: [proof, machine-proof, lean4, a11, vortex, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
file: "lean/MtCarrier/HolonomyMaxwell.lean"
theorem: "shared_edge_charge_conservation"
proves: "claims/12b-a11-vortex-stability.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T03:15:00Z"
---

Формальная верификация точного сохранения суммарного заряда $\Delta n_{f_+} + \Delta n_{f_-} = 0$ при перебросе общего ребра $e = f_+ \cap f_-$.
