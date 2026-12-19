---
type: Claim
title: "02b. Неделимость ячейки и конечность локального регистра Z_{2^m}"
description: "Из неделимости элементарного объёма S_cell (постулат) и отсутствия внешней памяти следует невозможность бесконечной вещественной разрядности и конечность регистра Z_{2^m}."
status: stable
tags: [claim, theorem, finite-register, indivisibility, dqm]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/02a-no-external-memory.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# 02b. Неделимость ячейки и конечность локального регистра $\mathbb{Z}_{2^m}$

**Постулат неделимости элементарного объёма:** элементарная ячейка $\mathcal{S}_{\mathrm{cell}}$ физически неделима — возбуждение занимает её целиком и не может размещаться в бесконечной иерархии вложенных подъячеек.

## Утверждение

Состояние элементарной ячейки на каждом такте не может кодироваться вещественным числом $x \in \mathbb{R}$ бесконечной разрядности, а хранится в конечном двоичном слове на циклическом кольце вычетов $\mathbb{Z}_{2^m}$.
