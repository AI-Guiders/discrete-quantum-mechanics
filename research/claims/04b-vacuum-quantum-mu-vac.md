---
type: Claim
title: "04b. Вакуумный квант сдвига mu_vac = 1"
description: "Разность Каталана d^2 - 2^d = 9 - 8 = 1 задаёт минимальную ненулевую единицу дискретного кольца Z_512."
status: stable
tags: [claim, theorem, vacuum-quantum, catalan, dqm]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/03-catalan-equation.md
  - claims/04a-z512-phase-ring.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# 04b. Вакуумный квант сдвига $\mu_{\mathrm{vac}} = 1$

## Утверждение

Арифметическая единица $9$-битного фазового кольца $\mathbb{Z}_{512}$ — минимальный ненулевой квант сдвига — равна $\mu_{\mathrm{vac}} = 1$.

## Доказательство (`TextProof`)

1. В [03](03-catalan-equation.md) уравнение Каталана $1 + 2^d = d^2$ при $d = 3$ связывает $8$-битный октантный регистр $2^3$ с полным $9$-битным словом $3^2$ ([04a](04a-z512-phase-ring.md)).
2. Разность между числом бит полного слова и числом бит октантных ячеек задаёт неделимый вакуумный квант:

    $$
    \mu_{\mathrm{vac}} = d^2 - 2^d = 9 - 8 = 1.
    $$
