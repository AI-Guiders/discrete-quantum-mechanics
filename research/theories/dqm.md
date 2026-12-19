---
type: Theory
title: "Discrete Quantum Mechanics (DQM): Единое естествознание"
description: "Единая дискретная модель <M, T> на решётке O_2(3) x Z_512 с тройкой Хоара {P} T {Q}; все домены естествознания выводятся из одного Claim Graph."
status: stable
tags: [theory, osn, dqm, unified-natural-science]
osn_kind: Theory
carrier: Discrete
lean_ref: "lean/MtCarrier/Spec.lean"
hoare_pre: "U замкнута по взаимодействиям (нет внешнего наблюдателя и внешней памяти); элементарный объём ячейки S_cell неделим"
hoare_post: "d = 3 (1 + 2^d = d^2), конечный 9-битный регистр Z_512, решётка O_2(3) (12 соседей), обратимая двухтактовая локальная эволюция"
depends_on:
  - claims/01-no-external-observer.md
  - claims/02-no-external-memory-and-finite-register.md
  - claims/02a-two-sorted-maltsev-model.md
  - claims/03-catalan-equation.md
  - claims/04-z512-phase-ring.md
  - claims/05-nearest-edge-step.md
  - claims/06-cuboctahedron-o2-3.md
  - claims/07-cuboctahedron-laplacian-isotropy.md
  - claims/08-causal-lattice-a1-a2-a15.md
  - claims/09-vacuum-floor-unitarity-spinor-a3-a4-a5.md
  - claims/10-symplectic-verlet-a13.md
  - claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md
  - claims/12-topological-cr-holonomy-a9-a10-a11-a12.md
  - claims/z4-base-register-and-rumer-octets.md
  - claims/splicing-branch-window-12-42.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:15:00Z"
---

# Discrete Quantum Mechanics (DQM): Единое естествознание

Одна теория с двусортной математической моделью $\langle\mathcal{M}, \mathcal{T}\rangle$ на решётке $O_2(3) \times \mathbb{Z}_{512}$: утверждения, зависимости (`depends_on`) и порядок вывода задаются единым графом в метаданных.
