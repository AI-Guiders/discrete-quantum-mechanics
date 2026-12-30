---
type: Proof
title: "Доказательство законов группоида M, необратимости carryInd и скачка степени"
description: "Пошаговый вывод отсутствия левого обратного при коллизии, необратимости переноса Канала 2 и скачка altSum2 с 0 до 1 при композиции с порогом."
status: stable
tags: [proof, text-proof, category, groupoid, carry, constructive]
domain: model-theory
sort: M
osn_kind: Proof
kind: Text
proves: "claims/discrete-morphisms-category.md"
file: "lean/Constructive/DiscreteMorphismsCategory.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

1. Тождества `id_comp`, `comp_id`, `comp_assoc` выполняются по определению композиции; для `Iso` симметрия и композиция проверяются прямой подстановкой `left_inv`/`right_inv`.
2. Если $x \ne y$ и $f(x) = f(y)$, то для любого $h$ из $h \circ f = \mathrm{id}$ следовало бы $x = h(f(x)) = h(f(y)) = y$ — противоречие. Для `carryInd` при любом хвосте `tail` входы `false :: false :: tail` и `true :: false :: tail` различны, но оба дают `0`.
3. Прямое вычисление на `{0, 1}²`:
   - `altSum2 add2 = 0 - 1 - 1 + 2 = 0`;
   - `altSum2 (threshEq2 ∘ add2) = 0 - 0 - 0 + 1 = 1 ≠ 0`.
   То же равенство подтверждается на 4-тактовой лексикографической мировой линии `worldlineAltSum 2`. Машинная проверка: `lean/Constructive/DiscreteMorphismsCategory.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).
