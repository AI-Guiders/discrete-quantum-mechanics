---
type: Claim
title: Операторное замыкание 21 смыслового класса кода Румера на второй сфере S_2(3) = 42
description: "При замке Каталана 1 + 2^d = d^2 (единственное решение d = 3) пространство триплетов совпадает с мантиссой 4^3 = K_P(3) = 64, сумма октетов Румера равна |triangle(3)| + N_phi(3) = 8 + 13 = 21, а её удвоение замыкает вторую координационную сферу 2 * 21 = S_2(3) = 42 и делитель 2 * N_HB(3) = 3 * S_2(3) = 126."
tags:
  - claim
  - theorem
  - genetics
  - rumer
  - genetic-code
  - catalan
  - second-shell
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:04:00Z"
status: stable
domain: genetics
sort: M
osn_kind: Theorem
wikidata: Q180618
formula_id: g06-013
depends_on:
  - claims/03-catalan-equation.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - definitions/z4-base-register-and-rumer-octets.md
  - claims/codon-stem-hbond-stability-and-rumer-threshold.md
language: ru-RU
---

При выполнении замка Каталана $1 + 2^d = d^2$, имеющего единственное решение $d = 3$ ([уравнение Каталана](03-catalan-equation.md)), операторы кодонного пространства, разбиения Румера, делителя водородной связи и второй координационной сферы кубооктаэдра ([07b](07b-cuboctahedron-spheres-and-surface.md)) связаны точными операторными тождествами:

1. На двухбитном регистре оснований $\mathbb{Z}_4$ ([регистр $\mathbb{Z}_4$ и октеты Румера](../definitions/z4-base-register-and-rumer-octets.md)) мощность пространства триплетов совпадает с мантиссой амплитуды ячейки:

    $$
    \Omega_{\mathrm{codon}}(3) = d_{\mathrm{in}}(\square)^3 = 4^3 = 64 = K_P(3).
    $$

2. В каноническом генетическом коде (NCBI-1) разбиение Румера ([порог устойчивости стебля](codon-stem-hbond-stability-and-rumer-threshold.md)) выделяет $|\triangle(3)| = 8$ нерасщеплённых четырёхкодонных семейных классов Октета I и $N_\varphi(3) = |O_2(3)| + 1 = 13$ расщеплённых классов Октета II ($12$ специализированных аминокислот и $1$ терминальный класс `Stop`), давая в сумме $21$ смысловой класс:

    $$
    |\triangle(3)| + N_\varphi(3) = 8 + 13 = 21.
    $$

3. Удвоенное число смысловых классов $(c_0/c)^2\bigl(|\triangle(d)| + N_\varphi(d)\bigr)$ при $d = 3$ тождественно равно мощности второй координационной сферы кубооктаэдра $S_2(3) = 42$ и связано с делителем водородной связи $N_{\mathrm{HB}}(3) = K_P(3) - 1 = 63$:

    $$
    2\bigl(|\triangle(3)| + N_\varphi(3)\bigr) = 2 \cdot 21 = 42 = S_2(3), \qquad 2\,N_{\mathrm{HB}}(3) = 3\,S_2(3) = 126.
    $$
