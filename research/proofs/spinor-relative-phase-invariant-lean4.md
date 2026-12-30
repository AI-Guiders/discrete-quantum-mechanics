---
type: Proof
title: "Машинное доказательство инварианта относительной спинорной фазы (SpinorRelativePhaseInvariant.lean)"
description: "Формальное конструктивное доказательство в Lean 4 (0 Mathlib, 0 Classical.choice, 0 sorryAx) 6 теорем в lean/MtCarrier/SpinorRelativePhaseInvariant.lean."
status: stable
tags: [proof, lean4, invariant, spinor, pauli-gate, verlet, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Lean4
proves: "claims/spinor-relative-phase-invariant.md"
file: "lean/MtCarrier/SpinorRelativePhaseInvariant.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T15:30:00Z"
---

# Машинное доказательство в Lean 4 (`MtCarrier/SpinorRelativePhaseInvariant.lean`)

Файл: `lean/MtCarrier/SpinorRelativePhaseInvariant.lean` (зарегистрирован в `lean/MtCarrier.lean`, чистый контур 1B: `0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

Сборка: `lake -d lean build MtCarrier.SpinorRelativePhaseInvariant` — **`Build completed successfully (3 jobs)`**, 0 предупреждений.

| Теорема | Что доказывает | Аксиомы |
|---|---|---|
| `verlet_gate_cancels_int` | `relP (stepPair s g) = 2 * relP s - relQ s` | `[propext, Quot.sound]` |
| `relVel_conserved` | `relVel (stepPair s g) = relVel s` | `[propext, Quot.sound]` |
| `relPhase_constant_velocity` | `Δφ(t) = Δφ(0) + t * v₀` для любой последовательности `gs` | `[propext, Quot.sound]` |
| `relPhase_frozen_of_v0_zero` | `v₀ = 0 ⇒ Δφ(t) = Δφ(0)` | `[propext, Quot.sound]` |
| `relPhase_constant_velocity_mod` | точное сравнение `mod M` (в т. ч. `M = 512`) | `[propext, Quot.sound]` |
| `pauli_firing_invariant_zero_v0` | строгая инвариантность предиката Паули при `v₀ = 0` | `[propext, Quot.sound]` |
