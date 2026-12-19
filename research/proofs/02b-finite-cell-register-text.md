---
type: Proof
title: "Текстовое доказательство конечности локального регистра Z_{2^m}"
description: "Доказательство от противного: бесконечная двоичная запись вещественного числа требует либо бесконечной вложенности внутри S_cell, либо внешней памяти."
status: stable
tags: [proof, text-proof, finite-register, indivisibility, dqm]
domain: foundations
sort: M
osn_kind: Proof
proof_kind: TextProof
proves: "claims/02b-finite-cell-register.md"
book_ref: "books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:05:00Z"
---

# Текстовое доказательство конечности локального регистра $\mathbb{Z}_{2^m}$

1. Запись произвольного $x \in \mathbb{R}$ требует актуально бесконечной последовательности независимых двоичных разрядов $\{b_k\}_{k=1}^\infty$.
2. Хранение и обновление этого бесконечного хвоста разрядов требовало бы либо (а) бесконечной матрёшки физически независимых подъячеек внутри $\mathcal{S}_{\mathrm{cell}}$, либо (б) выноса разрядов во внешнее хранилище за пределами $\mathfrak{U}$.
3. Вариант (а) исключён постулатом неделимости $\mathcal{S}_{\mathrm{cell}}$; вариант (б) исключён теоремой [02a](../claims/02a-no-external-memory.md). Следовательно, регистр ячейки конечен ($N = 2^m$ состояний на $\mathbb{Z}_{2^m}$).
