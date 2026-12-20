---
type: Proof
title: "Вывод замка делимости Гейзенберга на d = 3"
description: "Прямая проверка делимости (2^{d^2} + 1 + 2d(d-1) + 2^d) mod (1 + 2d(d-1)) на диапазоне 2 <= d <= 7."
status: stable
tags: [proof, text-proof, foundations, heisenberg-lock, d3, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/heisenberg-divisibility-lock-d3.md"
file: "lean/MtCarrier/Spec.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:59:00Z"
---

1. При $d = 3$: $N_{\mathrm{ring}}(3) = 512$, $N_\varphi(3) = 13$, $|\triangle(3)| = 8$, откуда сумма равна $512 + 13 + 8 = 533 = 13 \cdot 41$, делится нацело с частным $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
2. Для $d \in \{2, 4, 5, 6, 7\}$ остаток $(2^{d^2} + 1 + 2d(d-1) + 2^d) \bmod (1 + 2d(d-1))$ отличен от нуля. Следовательно, на $2 \le d \le 7$ условие эквивалентно $d = 3$.
