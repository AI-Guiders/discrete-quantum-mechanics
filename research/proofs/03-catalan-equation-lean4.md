---
type: Proof
title: "Конструктивное доказательство единственности d = 3 в Lean 4 (MtCarrier/Spec.lean)"
description: "Машинная формализация без аксиомы выбора и sorry: теоремы catalan_lock_eq_branching_axis_cardinalities, catalan_lock_iff_d3 и eq_three_of_catalan_lock."
status: stable
tags: [proof, lean4, constructive, catalan, d3, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
proves: "claims/03-catalan-equation.md"
file: "lean/MtCarrier/Spec.lean"
theorem: "catalan_lock_iff_d3, eq_three_of_catalan_lock"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:50:00Z"
---

# Конструктивное доказательство в Lean 4 (`MtCarrier/Spec.lean`)

В первом контуре (`lean/MtCarrier/Spec.lean`, без `Classical.choice` и без `sorry`, под аудитом `AxiomGuard.lean`) уравнение Каталана формализовано через мощности бинарных состояний ветвления и переходов осей:

- `catalan_lock_eq_branching_axis_cardinalities (d : Nat)` — равенство мощностей множеств ветвления и осевых переходов эквивалентно `CatalanLock d` (`1 + 2^d = d * d`);
- `catalan_lock_iff_d3 (d : Nat)` и `eq_three_of_catalan_lock (d : Nat)` — конструктивное доказательство импликации `CatalanLock d → d = 3` для всех натуральных $d \in \mathbb{N}$ и цепного правила `CatalanLaw`.
