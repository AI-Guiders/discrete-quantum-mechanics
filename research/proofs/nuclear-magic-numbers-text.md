---
type: Proof
title: "Вывод ядерных магических чисел из полиномиальных ветвей O_2(3)"
description: "Прямое вычисление m(m+1)(m+2)/3 для m = 1..3 и k(k^2+5)/3 для k = 4..7."
status: stable
tags: [proof, text-proof, chemistry, nuclear-physics, magic-numbers, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/nuclear-magic-numbers.md"
file: "lean/MtCarrier/NuclearShells.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:40:00Z"
---

Подстановка $m = 1, 2, 3$ в тетраэдрическую ветвь $\frac{m(m+1)(m+2)}{3}$ даёт $\{2, 8, 20\}$, а подстановка $k = 4, 5, 6, 7$ в спин-орбитальную кубооктаэдрическую ветвь $\frac{k(k^2+5)}{3}$ даёт $\{28, 50, 82, 126\}$.
