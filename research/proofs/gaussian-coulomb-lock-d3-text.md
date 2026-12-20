---
type: Proof
title: "Вывод кулоновского замка размерности d = 3"
description: "Перебор d < 6 и экспоненциальная оценка 2^d (2^d + 2) > 2^d * 2d(d-1) - 4(d-1)^2 при d >= 6."
status: stable
tags: [proof, text-proof, foundations, coulomb-lock, d3, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/gaussian-coulomb-lock-d3.md"
file: "lean/MtCarrier/Spec.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:59:00Z"
---

1. При $d = 3$: левая часть равна $2^3 \cdot 2 \cdot 3 \cdot 2 = 8 \cdot 12 = 96$, правая часть равна $4 \cdot 4 + 8 \cdot 10 = 16 + 80 = 96$.
2. При $d \in \{0, 1, 2, 4, 5\}$ прямая подстановка даёт неравенство левой и правой частей.
3. При $d \ge 6$ выполняется $2^d > 2d(d-1)$, поэтому $2^d(2^d + 2) + 4(d-1)^2 > 2^d \cdot 2d(d-1)$, и решений нет. Следовательно, уравнение эквивалентно $1 + 2^d = d^2$ ($d = 3$).
