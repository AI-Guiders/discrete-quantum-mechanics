---
type: Proof
title: "Текстовое доказательство мощности фазовой группы N_ring = 512"
description: "Вычисление мощности циклической группы сдвигов N_ring = 2^m = 2^9 = 512 для 9-битного регистра 04d."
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
  at: "2026-12-20T15:30:00Z"
---

Для двоичного регистра разрядности $m = 9$ бит ([04d](../claims/04d-cell-register-bitwidth.md)) число различных состояний равно:

$$
N_{\mathrm{ring}} = 2^m = 2^9 = 512.
$$

Локальная эволюция использует только аддитивные сдвиги по модулю $512$ (структуру циклической группы $\mathbb{Z}/512\mathbb{Z}$), без введения кольцевого умножения на самом регистре.
