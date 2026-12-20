---
type: Claim
title: "Эквивалентность Каталана для замыкания 21 смыслового класса Румера на второй сфере S_2(3) = 42"
description: "Пространство триплетов совпадает с мантиссой 4^3 = K_P(3) = 64, а удвоенное число смысловых классов Румера 2(|triangle(d)| + N_phi(d)) равно мощности второй координационной сферы S_2(d) (2 * (8 + 13) = 42) тогда и только тогда, когда выполняется уравнение Каталана 1 + 2^d = d^2 (d = 3)."
status: stable
tags: [claim, theorem, genetics, rumer, genetic-code, catalan, second-shell, dqm]
domain: genetics
sort: M
osn_kind: Theorem
wikidata: "Q180618"
formula_id: "g06-013"
depends_on:
  - claims/03-catalan-equation.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - definitions/z4-base-register-and-rumer-octets.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:04:00Z"
---

1. На двухбитном регистре оснований $\mathbb{Z}_4$ пространство кодонных триплетов длины $d = 3$ совпадает с мантиссой амплитуды ячейки: $\Omega_{\mathrm{codon}}(3) = d_{\mathrm{in}}(\square)^3 = 4^3 = 64 = K_P(3)$.
2. Разбиение Румера расщепляет код на $|\triangle(3)| = 8$ четырёхкратно вырожденных семейных аминокислот (Октет I) и $N_\varphi(3) = |O_2(3)| + 1 = 13$ классов одетого ядра (Октет II: $12$ специализированных аминокислот и $1$ класс обрыва цепи `Stop`), давая в сумме $21$ смысловой класс:

$$
|\triangle(3)| + N_\varphi(3) = 8 + 13 = 21 = \frac{S_2(3)}{2} = \frac{N_{\mathrm{HB}}(3)}{d}.
$$

3. Условие замыкания спиновых пар этих классов на второй координационной сфере $(c_0/c)^2\,(|\triangle(d)| + N_\varphi(d)) = S_2(d)$ выполняется тогда и только тогда, когда выполняется замок Каталана $1 + 2^d = d^2$ ($d = 3$).
