---
type: Claim
title: Ядерные магические оболочки и восьмое замыкание 184 = 2 S_3(3) на кубооктаэдре
description: "Низшие (2, 8, 20) и высшие (28, 50, 82, 126, 184) ядерные магические числа задаются двумя полиномиальными ветвями O_2(3), причём восьмое замыкание 184 совпадает с удвоенной третьей сферой 2 S_3(3) = 2(S_1 + S_2 + S_3) - 2(S_1 + S_2)."
tags:
  - claim
  - theorem
  - chemistry
  - nuclear-physics
  - magic-numbers
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:35:00Z"
status: stable
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/atomic-subshells-spdf.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - claims/17a-c13-clique-atlas-k4-k5.md
language: ru-RU
---

Низшие ($m = 1, 2, 3$) и высшие ($k = 4, 5, 6, 7, 8$) ядерные магические числа задаются двумя полиномиальными ветвями носителя $O_2(3)$ (Книга 1, ф-лы `(195)`–`(196)`):

$$
M_{\mathrm{magic}}^{(\mathrm{low})}(m) = \frac{m(m + 1)(m + 2)}{3} \in \{2, 8, 20\}, \qquad
M_{\mathrm{magic}}^{(\mathrm{high})}(k) = \frac{k(k^2 + 5)}{3} \in \{28, 50, 82, 126, 184\}.
$$

На восьмой оболочке $k = |\triangle(3)| = 8$ полином высшей ветви совпадает с удвоенной мощностью третьей координационной сферы кубооктаэдра $S_3(3) = 92$ ([07b](07b-cuboctahedron-spheres-and-surface.md)) и с разностью удвоенного трёхсферного шара без центра $S_1(3) + S_2(3) + S_3(3) = 12 + 42 + 92 = 146$ и двух внутренних сфер $S_1(3) + S_2(3) = 54$:

$$
N_{\mathrm{island}}(3) = M_{\mathrm{magic}}^{(\mathrm{high})}(8) = \frac{8(8^2 + 5)}{3} = 184 = 2\,S_3(3) = 2(146) - 2(54).
$$
