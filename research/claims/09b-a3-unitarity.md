---
type: Claim
title: "09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)"
description: "Действие одного 9-битного слова Phi в Z_512 сохраняет полярные амплитуды и квадратичную норму mu_0^2 + mu_1^2 (A3)."
status: stable
tags: [claim, theorem, a3, unitarity, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/09a-a5-vacuum-floor.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 09b. Теорема $A_3$: дискретная унитарность

## Утверждение

Действие одного $9$-битного слова $\Phi \in \mathbb{Z}_{512}$ на полярное состояние ячейки сохраняет квадратичную норму $\mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2$ ($A_3$).

## Доказательство (`TextProof`)

1. По замку Каталана $1 + 2^3 = 3^2 = 9$ динамический канал ячейки за один такт переносит одно групповое слово $\Phi \in \mathbb{Z}_{512}$ (`a3_a4_from_single_9bit_catalan_word_action`).
2. Групповой сдвиг на $\mathbb{Z}_{512}$ при вакуумном поле [09a](09a-a5-vacuum-floor.md) оставляет амплитуды $\mu_0, \mu_1$ инвариантными ($\mu_0' = \mu_0,\ \mu_1' = \mu_1$), откуда:

    $$
    \mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2.
    $$
