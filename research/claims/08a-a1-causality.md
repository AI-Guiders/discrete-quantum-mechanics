---
type: Claim
title: "08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)"
description: "Скорость распространения сигнала на решётке O_2(3) x Z_512 ограничена одним ребром оболочки O_2(3) за такт (A1)."
status: stable
tags: [claim, theorem, a1, causality, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/02c-reversible-two-step-evolution.md
  - claims/05-nearest-edge-step.md
  - definitions/cuboctahedron-o2-3.md
  - definitions/light-cone-m.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 08a. Теорема $A_1$: каузальность одношаговой эволюции на $O_2(3)$

## Утверждение

В дискретной модели $O_2(3) \times \mathbb{Z}_{512}$ сигнал за один такт эволюции распространяется не дальше одного ребра координационной оболочки $O_2(3)$ ($A_1$).

## Доказательство (`TextProof`)

1. По [02](02c-reversible-two-step-evolution.md) у системы нет внешней памяти или глобального буфера, способного передавать состояние между удалёнными узлами в обход решётки.
2. По [05](05-nearest-edge-step.md) и [06](../definitions/cuboctahedron-o2-3.md) любой элементарный перенос за один такт $\Delta t = 1$ соединяет узел $x$ только с $12$ ближайшими двухосевыми соседями $\mathbf{e} \in O_2(3)$. Следовательно, локальный оператор эволюции в узле $x$ является функцией исключительно $13$-узлового ядра $B_1(x) = \{x\} \cup (x + O_2(3))$:

    $$
    s_{t+1}(x) = g_{\mathrm{loc}}\bigl(s_t|_{B_1(x)}\bigr).
    $$

3. Если $y$ лежит вне единичного шара в метрике ГЦК-решётки $d_{\mathrm{FCC}}(x, y) = \max\bigl(\|x - y\|_\infty,\; \tfrac{1}{2}\|x - y\|_1\bigr) > 1$, то $y \notin B_1(x)$, поэтому значение $s_t(y)$ не входит в область аргументов $g_{\mathrm{loc}}$ и любое его изменение даёт тождественно нулевой вклад в $s_{t+1}(x)$.
4. По индукции по числу тактов $t \ge 0$ возмущение из $y$ может достичь $x$ лишь за $t \ge d_{\mathrm{FCC}}(x, y)$ шагов. Это исключает мгновенное дальнодействие и задаёт конечный [световой конус](../definitions/light-cone-m.md) $d_{\mathrm{FCC}}(x, y) \le t$ с предельной скоростью фронта $c_0 = 1\text{ ребро/такт}$.
