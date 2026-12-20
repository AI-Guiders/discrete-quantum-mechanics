---
type: Claim
title: "22a. Подоболочки (s, p, d, f) и благородные газы из инвариантов O_2(3)"
description: "Ёмкости подоболочек (2, 6, 10, 14) и атомные номера шести благородных газов (2, 10, 18, 36, 54, 86) и оганесона (118) выражаются через инварианты кубооктаэдра O_2(3) и 9-битного регистра."
status: stable
tags: [claim, theorem, chemistry, periodic-table, noble-gases, cuboctahedron, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/04d-cell-register-bitwidth.md
  - claims/17a-c13-clique-atlas-k4-k5.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T16:00:00Z"
---

# 22a. Подоболочки $(s, p, d, f)$ и благородные газы из инвариантов $O_2(3)$

## Утверждение

На решётке кубооктаэдра $O_2(3) \times \mathbb{Z}_{512}$:

1. ёмкости атомных подоболочек $(s, p, d, f) = 2(2\ell + 1)$ ($\ell = 0, 1, 2, 3$) совпадают с геометрическими инвариантами:

    $$
    s = \left(\frac{c_0}{c}\right)^2 = 2, \qquad
    p = |\square| = 6, \qquad
    d = |O_2(3)| - 2 = 10, \qquad
    f = 2\bigl(|\triangle| - 1\bigr) = 14;
    $$

2. атомные номера благородных газов периодов $1$–$7$ выражаются замкнутыми комбинациями граней, вершин и разрядности регистра:

    $$
    \mathrm{He} = 2, \quad
    \mathrm{Ne} = 10, \quad
    \mathrm{Ar} = |O_2(3)| + |\square| = 18, \quad
    \mathrm{Kr} = |\square|^2 = 36, \quad
    \mathrm{Xe} = |\square|\cdot m = 54, \quad
    \mathrm{Rn} = |\square|\,N_\varphi + |\triangle| = 86, \quad
    \mathrm{Og} = 118.
    $$
