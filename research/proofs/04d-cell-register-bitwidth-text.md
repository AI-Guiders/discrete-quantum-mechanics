---
type: Proof
title: "Текстовое доказательство разрядности регистра m = 9"
description: "Пошаговый вывод единственности d = 3 из уравнения Каталана 1 + 2^d = d^2 и фиксации m = d^2 = 9 (а также N_ring = 2^9 = 512)."
status: stable
tags: [proof, text-proof, register, bitwidth, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/04d-cell-register-bitwidth.md"
file: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T19:15:00Z"
---

1. По утверждению [02b](../claims/02b-finite-cell-register.md) состояние каждой элементарной ячейки носителя $\mathcal{M}$ хранится в конечном двоичном регистре ширины $m \in \mathbb{N}_+$ бит, что задаёт фазовое кольцо размера $N_{\mathrm{ring}} = 2^m$.
2. По теореме [03](../claims/03-catalan-equation.md) диофантово условие замыкания $1 + 2^d = d^2$ (частный случай уравнения Каталана–Михайлеску) имеет единственное решение в натуральных числах:
   - при $d = 1$: $1 + 2 = 3 \ne 1$;
   - при $d = 2$: $1 + 4 = 5 \ne 4$;
   - при $d = 3$: $1 + 8 = 9 = 3^2$;
   - при $d \ge 4$: показательная функция $2^d$ строго обгоняет $d^2 - 1$ (индукция: при $d = 4$ имеем $17 > 16$, и шаг $2^{d+1} = 2 \cdot 2^d \ge 2 d^2 > (d+1)^2 - 1$ при $d \ge 3$).
3. Связь разрядности с размерностью пространства $m = d^2$ и числом граней кубооктаэдра $1 + |\triangle(d)| = 1 + 2^d$ при $d = 3$ однозначно фиксирует:
   $$m = d^2 = 1 + 2^d = 3^2 = 9, \qquad N_{\mathrm{ring}} = 2^9 = 512.$$
