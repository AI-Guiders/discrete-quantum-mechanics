---
type: Proof
title: Вывод ядерных магических чисел из полиномиальных ветвей O_2(3)
description: "Прямое вычисление m(m+1)(m+2)/3 для m = 1..3, k(k^2+5)/3 для k = 4..8 и сферического баланса 2*(12 + 42 + 92) - 2*(12 + 42) = 2*92 = 184."
tags:
  - proof
  - text-proof
  - chemistry
  - nuclear-physics
  - magic-numbers
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:40:00Z"
status: stable
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: claims/nuclear-magic-numbers.md
file: lean/MtCarrier/NuclearShells.lean
language: ru-RU
---

Подстановка $m = 1, 2, 3$ в тетраэдрическую ветвь $\frac{m(m+1)(m+2)}{3}$ даёт $\{2, 8, 20\}$, а подстановка $k = 4, 5, 6, 7, 8$ в спин-орбитальную ветвь $\frac{k(k^2 + d_{\mathrm{out}}(E))}{d} = \frac{k(k^2+5)}{3}$ даёт $\{28, 50, 82, 126, 184\}$. Поскольку $S_1(3) = 12$, $S_2(3) = 42$, $S_3(3) = 92$, имеем $S_1 + S_2 = 54$, $S_1 + S_2 + S_3 = 146$ и $2 \cdot 146 - 2 \cdot 54 = 2 \cdot 92 = 184 = M_{\mathrm{magic}}^{(\mathrm{high})}(8)$.
