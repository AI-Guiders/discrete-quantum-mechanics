---
type: Claim
title: "12d. Теорема A12: макроизотропия дискретного лапласиана"
description: "Из изотропии второго момента O_2(3) следует макроизотропия дискретного лапласиана без кубической анизотропии (A12)."
status: stable
tags: [claim, theorem, a12, isotropy, laplacian, dqm]
domain: electrodynamics
sort: M|T
osn_kind: Theorem
depends_on:
  - claims/07-cuboctahedron-laplacian-isotropy.md
  - claims/12c-a9-discrete-cauchy-riemann.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 12d. Теорема $A_{12}$: макроизотропия дискретного лапласиана

## Утверждение

Дискретный лапласиан $\Delta_{O_2}$ на координационной оболочке $O_2(3)$ изотропен в макропределе и свободен от кубической анизотропии ($A_{12}$).

## Доказательство (`TextProof`)

1. По [07](07-cuboctahedron-laplacian-isotropy.md) тензор второго момента оболочки $O_2(3)$ пропорционален единичной матрице $I_3$, а смешанный четвёртый момент обеспечивает согласованное сцепление осей.
2. Следовательно, разностный оператор $\Delta_{O_2}$ точен на всех квадратичных формах без выделенных координатных направлений.
