---
type: Proof
title: "Текстовое доказательство разрядности регистра m = 9"
description: "Подстановка единственного решения d = 3 уравнения Каталана в формулу разрядности m = d^2."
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
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T15:30:00Z"
---

По [02b](../claims/02b-finite-cell-register.md) регистр ячейки конечен, а по [03](../claims/03-catalan-equation.md) единственное решение уравнения Каталана $1 + 2^d = d^2$ фиксирует $d = 3$, откуда:

$$
m = d^2 = 3^2 = 9.
$$
