---
type: Operator
title: "Дискретный оператор Лапласа Delta_{O_2}"
description: "Изотропный разностный оператор второго порядка на 12-лучевой оболочке O_2(3), переходящий в классический лапласиан nabla^2 в сорте T."
status: stable
tags: [operator, laplacian, isotropy, o2-3, dqm]
domain: lattice-geometry
osn_kind: Operator
signature: "F(Lambda_FCC) -> F(Lambda_FCC)"
wikidata: "Q451881"
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/07-cuboctahedron-laplacian-isotropy.md
  - operators/coboundary-operators.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:10:00Z"
---

# Дискретный оператор Лапласа $\Delta_{O_2}$

**Дискретный оператор Лапласа $\Delta_{O_2}$** — линейный самосопряжённый разностный оператор второго порядка на функциях $f : \Lambda_{\mathrm{FCC}} \to \mathbb{Z}$, усредняющий приращения по всем $12$ направлениям координационной оболочки $O_2(3)$:

$$
(\Delta_{O_2} f)(x) = \frac{1}{|O_2(3)|} \sum_{\mathbf{e} \in O_2(3)} \bigl(f(x + \mathbf{e}) - f(x)\bigr) = \frac{1}{12} \sum_{\mathbf{e} \in O_2(3)} (d_0 f)_{x,\,x+\mathbf{e}}.
$$

В силу изотропии второго момента оболочки $O_2(3)$ ([07](../claims/07-cuboctahedron-laplacian-isotropy.md)) в сорте макроприбора $\mathcal{T}$ оператор $\Delta_{O_2}$ переходит в изотропный оператор Лапласа $\nabla^2 = \partial_x^2 + \partial_y^2 + \partial_z^2$ без кубической анизотропии.
