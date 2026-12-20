---
type: Proof
title: "Формальное доказательство канонических констант Z_512 в Lean 4 (Spec.lean)"
description: "Теорема canonical_d3_constants в lean/MtCarrier/Spec.lean фиксирует nRing = 512, phiPauli = 256, kP = 64, qSquare = 128 и modBits = 9."
status: stable
tags: [proof, lean4, z512, canonical-constants, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
proves: "claims/04a-z512-phase-ring.md"
file: "lean/MtCarrier/Spec.lean"
theorem: "canonical_d3_constants"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:05:00Z"
---

# Формальное доказательство констант $\mathbb{Z}_{512}$ в Lean 4 (`Spec.lean`)

В `lean/MtCarrier/Spec.lean` теорема `canonical_d3_constants (d : Nat)` по цепному закону `CatalanLaw` фиксирует точные значения параметров $9$-битного регистра: `modBits = 9`, `nRing = 512`, `phiPauli = 256`, `qSquare = 128` и `kP = 64`.
