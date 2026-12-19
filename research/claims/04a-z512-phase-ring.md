---
type: Claim
title: "04a. Девятибитный регистр Z_512 и три его разложения"
description: "При d = 3 однооборотный локальный регистр имеет разрядность d^2 = 9 бит (Z_512) и допускает три согласованных разложения: 1+8, 3+6 и 2+7."
status: stable
tags: [claim, theorem, z512, phase-ring, dqm]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/02b-finite-cell-register.md
  - claims/03-catalan-equation.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# 04a. Девятибитный регистр $\mathbb{Z}_{512}$ и три его разложения

## Утверждение

При $d = 3$ однооборотный локальный регистр ячейки имеет разрядность $m = d^2 = 9$ бит, то есть образует кольцо вычетов $\mathbb{Z}_{512}$, не содержащее ни одного стерильного бита.
