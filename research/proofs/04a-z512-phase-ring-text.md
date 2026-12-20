---
type: Proof
title: "Текстовое доказательство разрядности Z_512"
description: "Вывод m = d^2 = 9 и мощности кольца N_ring = 2^9 = 512 из конечности регистра 02b и единственности d = 3 из 03."
status: stable
tags: [proof, text-proof, z512, phase-ring, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/04a-z512-phase-ring.md"
file: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T14:50:00Z"
---

По [02b](../claims/02b-finite-cell-register.md) локальный регистр ячейки имеет конечную разрядность $m$ ($2^m$ состояний) без внешней памяти.

По [03](../claims/03-catalan-equation.md) единственное решение уравнения Каталана $1 + 2^d = d^2$ даёт размерность $d = 3$ и число бит $m = d^2 = 1 + 2^3 = 9$, откуда мощность кольца вычетов равна:

$$
N_{\mathrm{ring}} = 2^{d^2} = 2^9 = 512.
$$
