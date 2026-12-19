---
type: Proof
title: "Текстовое доказательство разрядности Z_512 и трёх разложений"
description: "Вывод N_ring = 2^(d^2) = 512 при d = 3 и согласованных разбиений 1+8, 3+6 и 2+7."
status: stable
tags: [proof, text-proof, z512, phase-ring, dqm]
domain: foundations
sort: M
osn_kind: Proof
proof_kind: TextProof
proves: "claims/04a-z512-phase-ring.md"
book_ref: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:05:00Z"
---

# Текстовое доказательство разрядности $\mathbb{Z}_{512}$

1. Из [02b](../claims/02b-finite-cell-register.md) локальный регистр ячейки конечен ($2^m$ состояний).
2. Из [03](../claims/03-catalan-equation.md) число независимых бит в базисе осевых переходов при $d = 3$ равно $m = d^2 = 1 + 2^3 = 9$, откуда мощность кольца вычетов:

    $$
    N_{\mathrm{ring}} = 2^{d^2} = 2^9 = 512.
    $$

3. В $9$-битном регистре Каталана работают три согласованных разложения:
    - по занятости и октантам ($1 + 8$): $1$ старший бит собственной занятости центра ($\Phi_{\mathrm{Pauli}} = 256$) и $8$ битовых уровней октантов;
    - по осям и мантиссе ($3 + 6$): $d = 3$ старших бита октантного уровня и $9 - 3 = 6$ младших бит дробной мантиссы ($K_P = 2^6 = 64$);
    - по квадрантам грани ($2 + 7$): $2$ бита квадранта ($4$ четверти) и $7$-битная мантисса внутри четверти $Q_\square = 128$.
