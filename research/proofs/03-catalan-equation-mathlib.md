---
type: Proof
title: "Доказательство через Mathlib в Lean 4 (CatalanBridge.lean)"
description: "Независимая проверка в контуре MathlibBridge: теоремы catalan_pow_eq_iff и catalanLock_iff_three через индуктивную оценку роста 2^d > d^2 при d >= 6."
status: stable
tags: [proof, lean4, mathlib, catalan, d3, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4 (Mathlib)"
proves: "claims/03-catalan-equation.md"
file: "lean/MathlibBridge/MathlibBridge/CatalanBridge.lean"
theorem: "catalan_pow_eq_iff, catalanLock_iff_three"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:50:00Z"
---

# Доказательство через Mathlib (`CatalanBridge.lean`)

Во втором контуре (`lean/MathlibBridge/MathlibBridge/CatalanBridge.lean`) выполнена независимая проверка стандартной библиотекой `Mathlib`:

- `catalan_pow_eq_iff (d : Nat) : 1 + 2 ^ d = d * d ↔ d = 3` — перебор случаев $d < 6$ (`interval_cases d`) и индуктивная оценка `(k + 6)^2 < 1 + 2^(k + 6)` (`nlinarith`) для $d \ge 6$;
- `catalanLock_iff_three (d : Nat) : MtCarrier.CatalanLock d ↔ d = 3` — мост к определению первого контура `MtCarrier.CatalanLock`.
