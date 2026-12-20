---
type: Claim
title: Трёхсферный шар кубооктаэдра B_3(3) = 147 и диофантово несовпадение с оболочками 10k^2 + 2
description: "Кумулятивная мощность трёхсферного шара кубооктаэдра равна B_3(3) = 1 + 12 + 42 + 92 = 147 = 3 * 7^2 и не совпадает ни с одной оболочкой 10k^2 + 2 ни при каком натуральном k."
tags:
  - claim
  - theorem
  - lattice-geometry
  - cuboctahedron
  - coordination-ball
  - diophantine
  - dqm
status: stable
domain: lattice-geometry
sort: M
osn_kind: Theorem
depends_on:
  - claims/03-catalan-equation.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
language: ru-RU
---

1. На решётке кубооктаэдра $O_2(3)$ со сферами $S_k(3) = 10k^2 + 2$ ([07b](07b-cuboctahedron-spheres-and-surface.md)) кумулятивная мощность трёхсферного шара с центральным узлом при замке Каталана $d = 3$ ([03](03-catalan-equation.md)) равна:

    $$
    B_3(3) = \mu_{\mathrm{vac}}(3) + S_1(3) + S_2(3) + S_3(3) = 1 + 12 + 42 + 92 = 147 = d\bigl(|\triangle(d)| - 1\bigr)^2\big|_{d=3} = 3 \cdot 7^2.
    $$

2. Для любого $k \in \mathbb{N}$ мощность оболочки $S_k(3) = 10k^2 + 2$ сравнима с $2$ по модулю $10$, тогда как $B_3(3) = 147 \equiv 7 \pmod{10}$, откуда следует строгое диофантово несовпадение:

    $$
    10k^2 + 2 \ne 147 \qquad \forall\,k \in \mathbb{N}.
    $$
