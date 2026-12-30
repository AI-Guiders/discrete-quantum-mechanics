# Машинное доказательство инварианта относительной спинорной фазы (SpinorRelativePhaseInvariant.lean)

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Инвариант относительной спинорной фазы Δφ = φ₁ − φ₀ и заморозка срабатываний Паули](../claims/spinor-relative-phase-invariant.md)
    - **Proof kind:** `Lean4`
    - **File:** [`lean/MtCarrier/SpinorRelativePhaseInvariant.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SpinorRelativePhaseInvariant.lean)

Файл: `lean/MtCarrier/SpinorRelativePhaseInvariant.lean` (зарегистрирован в `lean/MtCarrier.lean`, чистый контур 1B: `0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

Сборка: `lake -d lean build MtCarrier.SpinorRelativePhaseInvariant` — **`Build completed successfully (3 jobs)`**, 0 предупреждений.

| Теорема | Что доказывает | Аксиомы |
| --- | --- | --- |
| `verlet_gate_cancels_int` | `relP (stepPair s g) = 2 * relP s - relQ s` | `[propext, Quot.sound]` |
| `relVel_conserved` | `relVel (stepPair s g) = relVel s` | `[propext, Quot.sound]` |
| `relPhase_constant_velocity` | `Δφ(t) = Δφ(0) + t * v₀` для любой последовательности `gs` | `[propext, Quot.sound]` |
| `relPhase_frozen_of_v0_zero` | `v₀ = 0 ⇒ Δφ(t) = Δφ(0)` | `[propext, Quot.sound]` |
| `relPhase_constant_velocity_mod` | точное сравнение `mod M` (в т. ч. `M = 512`) | `[propext, Quot.sound]` |
| `pauli_firing_invariant_zero_v0` | строгая инвариантность предиката Паули при `v₀ = 0` | `[propext, Quot.sound]` |

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
