---
type: Proof
title: "Вывод ёмкостей подоболочек (s, p, d, f) из инвариантов O_2(3)"
description: "Вычисление (2, 6, 10, 14) через квадратные и треугольные грани кубооктаэдра O_2(3)."
status: stable
tags: [proof, text-proof, chemistry, periodic-table, subshells, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/atomic-subshells-spdf.md"
file: "lean/MtCarrier/MendeleevPeriodicTable.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:40:00Z"
---

В кубооктаэдре $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) число вершин равно $|O_2(3)| = 12$, число квадратных граней $|\square| = 6$, число треугольных граней $|\triangle| = 8$. Подстановка даёт ёмкости подоболочек $2(2\ell+1)$: $s = (c_0/c)^2 = 2$, $p = |\square| = 6$, $d = 12 - 2 = 10$, $f = 2(8 - 1) = 14$.
