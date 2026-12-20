---
type: Solution
title: "Перебор 7 объединений орбит Мура по делимости 520"
description: "Факторизация 520 = 2^3 * 5 * 13 и проверка всех 7 непустых комбинаций орбит O_1, O_2, O_3."
status: stable
tags: [solution, combinatorics, divisibility, cuboctahedron, dqm]
domain: lattice-geometry
sort: M
osn_kind: Solution
kind: Text
solves: "problems/moore-orbits-isotropy-divisibility.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:25:00Z"
---

Поскольку $(1 + z) \equiv 0 \pmod{1 + z}$, условие делимости сводится к

$$
(1 + z) \mid (512 + 8) = 520.
$$

Разложим $520$ на простые множители:

$$
520 = 2^3 \cdot 5 \cdot 13.
$$

Перечислим все $7$ непустых объединений орбит и значения $1 + z$:

1. $O_1$: $z = 6 \implies 1 + z = 7$ ($7 \nmid 520$);
2. $O_3$: $z = 8 \implies 1 + z = 9$ ($9 \nmid 520$);
3. $O_2$: $z = 12 \implies 1 + z = 13$ ($13 \mid 520$, $520 / 13 = 40$);
4. $O_1 \cup O_3$: $z = 14 \implies 1 + z = 15$ ($15 \nmid 520$);
5. $O_1 \cup O_2$: $z = 18 \implies 1 + z = 19$ ($19 \nmid 520$);
6. $O_2 \cup O_3$: $z = 20 \implies 1 + z = 21$ ($21 \nmid 520$);
7. $O_1 \cup O_2 \cup O_3$: $z = 26 \implies 1 + z = 27$ ($27 \nmid 520$).

Единственное решение — орбита кубооктаэдра $O_2(3)$ ($z = 12$, $1 + z = 13$).
