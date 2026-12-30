---
type: Claim
title: "Конструктивная эргодическая оценка Чезаро на конечном окне и запрет глобальной транзитивности"
description: "Без теории меры и квантора 'почти всех': для любой периодической орбиты (длина P) оценка скорости сходимости |P*S(T) - T*S(P)| <= 2*P*r*M, критерий совпадения двух орбит под прибором и запрет глобальной транзитивности при наличии инварианта."
status: stable
tags: [claim, theorem, ergodic, cesaro, birkhoff, invariant, constructive]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - definitions/axial-infinity-t.md
file: "lean/Constructive/FiniteErgodicCesaro.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

Для любой периодической последовательности наблюдаемых `orbit : List Int` (периода $P = |\text{orbit}|$, амплитудной границы $M = \max |o_i|$) и любого окна $T = k P + r$:

1. **Точное периодическое среднее:** при $r = 0$ выполнено $S(kP) = k \cdot S(P)$.
2. **Конструктивная скорость $O(1/T)$:**
   $$\bigl|P \cdot S(T) - T \cdot S(P)\bigr| \le 2 P r M.$$
3. **Приборное совпадение двух орбит:** если две периодические орбиты $o_1, o_2$ имеют равные точные средние по циклу ($P_2 S_1 = P_1 S_2$), то на любом общем окне $T = k_1 P_1 + r_1 = k_2 P_2 + r_2$:
   $$\bigl|P_1 P_2 \bigl(S_T(o_1) - S_T(o_2)\bigr)\bigr| \le 2 P_1 P_2 (r_1 M_1 + r_2 M_2).$$
4. **Препятствие глобальной транзитивности:** для любого сохраняемого инварианта $I(g(z)) = I(z)$ из $I(x) \ne I(y)$ следует $g^t(x) \ne y$ для всех $t \in \mathbb{N}$.
