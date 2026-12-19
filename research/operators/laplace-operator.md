---
type: Operator
title: "Оператор Лапласа (Delta_{O_2} / nabla^2)"
description: "Единый линейный изотропный оператор второго порядка (дивергенция градиента), записываемый в сорте M как среднее по O_2(3), а в сорте T — как nabla^2."
status: stable
tags: [operator, laplacian, isotropy, o2-3, maltsev-model, dqm]
domain: lattice-geometry
sort: M|T
osn_kind: Operator
signature: "F -> F"
wikidata: "Q203484"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - definitions/cuboctahedron-o2-3.md
  - claims/07-cuboctahedron-laplacian-isotropy.md
  - operators/coboundary-operators.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:30:00Z"
---

# Оператор Лапласа ($\Delta_{O_2} / \nabla^2$)

**Оператор Лапласа** — линейный самосопряжённый изотропный оператор второго порядка (дивергенция градиента $\operatorname{div}\operatorname{grad}$), измеряющий отклонение значения скалярного поля в точке от его среднего по малой изотропной окрестности.

В двусортной математической модели $\langle \mathcal{M}, \mathcal{T} \rangle$ ([определение](../definitions/two-sorted-maltsev-model.md)) это один и тот же оператор, имеющий две формы записи в зависимости от сорта:

## 1. В дискретном сорте $\mathcal{M}$

На ГЦК-решётке $\Lambda_{\mathrm{FCC}}$ по $12$ направлениям координационной оболочки $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)):

$$
(\Delta_{O_2} f)(x) = \frac{1}{|O_2(3)|} \sum_{\mathbf{e} \in O_2(3)} \bigl(f(x + \mathbf{e}) - f(x)\bigr) = \frac{1}{12} \sum_{\mathbf{e} \in O_2(3)} (d_0 f)_{x,\,x+\mathbf{e}}.
$$

## 2. В сорте макроприбора $\mathcal{T}$

В силу изотропии второго момента оболочки $O_2(3)$ ([07](../claims/07-cuboctahedron-laplacian-isotropy.md)) при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ оператор принимает стандартную континуальную форму записи без кубической анизотропии:

$$
\nabla^2 f(\mathbf{x}) = \Delta f(\mathbf{x}) = \frac{\partial^2 f}{\partial x_1^2} + \frac{\partial^2 f}{\partial x_2^2} + \frac{\partial^2 f}{\partial x_3^2}.
$$
