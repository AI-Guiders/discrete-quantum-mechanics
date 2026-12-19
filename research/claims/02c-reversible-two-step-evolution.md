---
type: Claim
title: "02c. Обратимость и двухтактовость локальной эволюции"
description: "На конечном регистре без внешнего резервуара сброса закон эволюции обязан быть биективным (обратимым во времени) и локально двухтактовым."
status: stable
tags: [claim, theorem, reversibility, two-step, dqm]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/02a-no-external-memory.md
  - claims/02b-finite-cell-register.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# 02c. Обратимость и двухтактовость локальной эволюции

## Утверждение

Локальный закон эволюции на конечном регистре $\mathbb{Z}_{2^m}$ без внешнего стока информации обязан быть взаимно-однозначным (обратимым во времени) и двухтактовым (второго порядка).
