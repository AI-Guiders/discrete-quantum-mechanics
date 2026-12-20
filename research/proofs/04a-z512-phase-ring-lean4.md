---
type: Proof
title: "Формальное доказательство канонических констант Z_512 в Lean 4 (Spec.lean)"
description: "Теорема canonical_d3_constants связывает операторные тождества регистра для любого d : Nat через CatalanLaw, а eq_three_of_catalan_lock фиксирует d = 3."
status: stable
tags: [proof, lean4, z512, catalan, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
file: "lean/MtCarrier/Spec.lean"
theorem: "canonical_d3_constants"
proves: "claims/04a-z512-phase-ring.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T14:15:00Z"
---

В `Spec.lean` (строки 237–250) теорема `canonical_d3_constants (d : Nat)` доказывает для произвольного `d : Nat` эквивалентность `CatalanLaw` с системой операторных тождеств:

- `modBits d = d * d`
- `nRing d = dInSquare * qSquare d`
- `nRing d = 2 * phiPauli d`
- `2 ^ (nNeighbors d) = (kP d) ^ 2`
- `epsDenom d = kP d * qSquare d`

В сочетании с `eq_three_of_catalan_lock : CatalanLock d → d = 3` (строка 253) при `d = 3` это даёт `modBits 3 = 9`, `nRing 3 = 512`, `phiPauli 3 = 256`, `qSquare 3 = 128`, `kP 3 = 64` (конструктивно, без `Classical.choice` и `sorryAx`).
