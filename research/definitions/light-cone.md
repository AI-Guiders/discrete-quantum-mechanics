---
type: Definition
title: "Световой конус"
description: "Причинная область влияния события в едином мире: дискретный графовый конус в сорте M и гладкий конус макроприбора в сорте T."
status: stable
tags: [definition, light-cone, causality, maltsev-model, dqm]
domain: quantum-dynamics
osn_kind: Definition
wikidata: "Q1137903"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - definitions/cuboctahedron-o2-3.md
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:15:00Z"
---

# Световой конус

Физический объект один — область причинного влияния события $(x, t_0)$ на остальные события. В двусортной математической модели $\mathfrak{A} = \langle \mathcal{M},\ \mathcal{T};\ \pi_{\mathcal{M}\to\mathcal{T}},\ \iota_{\mathcal{T}\to\mathcal{M}} \rangle$ ([02a](../definitions/two-sorted-maltsev-model.md)) он представляется в двух сортах:

## 1. В дискретном сорте $\mathcal{M}$

Для шага эволюции по координационной оболочке $O_2(3)$ ([06](../definitions/cuboctahedron-o2-3.md)) за $t \ge 0$ тактов множество узлов $y$, достижимых из $x$, задаётся графовой метрикой $d_{\mathrm{FCC}}$:

$$
\mathcal{C}_{\mathcal{M}}(x, t) = \bigl\{\, y \in \Lambda_{\mathrm{FCC}} \;\big|\; d_{\mathrm{FCC}}(x, y) \le t \,\bigr\}.
$$

Здесь $d_{\mathrm{FCC}}(x, y)$ — минимальное число двухосевых рёбер $\mathbf{e} \in O_2(3)$ между $x$ и $y$; фронт распространяется со скоростью $1\text{ ребро/такт}$.

## 2. В сорте макроприбора $\mathcal{T}$

При рациональной проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ на шкалу макроприбора с характерной скоростью сигнала $c_0 = \Delta x / \Delta t$ дискретная оболочка переходит в классический световой конус:

$$
\mathcal{C}_{\mathcal{T}}(\mathbf{x}, t) = \bigl\{\, \mathbf{y} \in \mathcal{T} \;\big|\; \|\mathbf{y} - \mathbf{x}\|_2 \le c_0\, t \,\bigr\}.
$$

Различие между $d_{\mathrm{FCC}}(x, y) \le t$ и $\|\mathbf{y} - \mathbf{x}\|_2 \le c_0 t$ — не два разных физических явления, а микро- и макроописание одного и того же причинного конуса в $\langle \mathcal{M}, \mathcal{T} \rangle$.
