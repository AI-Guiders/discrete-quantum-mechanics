---
type: Proof
title: "Текстовое доказательство дискретной унитарности A3"
description: "Сохранение полярных амплитуд и квадратичной нормы при действии одного 9-битного слова на Z_512."
status: stable
tags: [proof, text-proof, a3, unitarity, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/09b-a3-unitarity.md"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T02:00:00Z"
---

# Текстовое доказательство дискретной унитарности $A_3$

1. По замку Каталана $1 + 2^3 = 3^2 = 9$ динамический канал ячейки за один такт переносит одно групповое слово $\Phi \in \mathbb{Z}_{512}$.
2. Групповой сдвиг на $\mathbb{Z}_{512}$ при вакуумном поле [09a](../claims/09a-a5-vacuum-floor.md) оставляет амплитуды $\mu_0, \mu_1$ инвариантными ($\mu_0' = \mu_0,\ \mu_1' = \mu_1$), откуда:

    $$
    \mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2.
    $$
