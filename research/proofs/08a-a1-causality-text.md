---
type: Proof
title: "Текстовое доказательство каузальности A1 на O_2(3)"
description: "Ограниченность области зависимости 13-узловым ядром B_1(x) и индукция по числу тактов t >= d_FCC(x, y)."
status: stable
tags: [proof, text-proof, a1, causality, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
proof_kind: TextProof
proves: "claims/08a-a1-causality.md"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:30:00Z"
---

# Текстовое доказательство каузальности $A_1$ на $O_2(3)$

1. По [02c](../claims/02c-reversible-two-step-evolution.md) у системы нет внешней памяти или глобального буфера, способного передавать состояние между удалёнными узлами в обход решётки.
2. По [05](../claims/05-nearest-edge-step.md) и [определению $O_2(3)$](../definitions/cuboctahedron-o2-3.md) любой элементарный перенос за один такт $\Delta t = 1$ соединяет узел $x$ только с $12$ ближайшими двухосевыми соседями $\mathbf{e} \in O_2(3)$. Следовательно, локальный оператор эволюции в узле $x$ является функцией исключительно $13$-узлового ядра $B_1(x) = \{x\} \cup (x + O_2(3))$:

    $$
    s_{t+1}(x) = g_{\mathrm{loc}}\bigl(s_t|_{B_1(x)}\bigr).
    $$

3. Если $y$ лежит вне единичного шара в метрике ГЦК-решётки $d_{\mathrm{FCC}}(x, y) = \max\bigl(\|x - y\|_\infty,\; \tfrac{1}{2}\|x - y\|_1\bigr) > 1$, то $y \notin B_1(x)$, поэтому значение $s_t(y)$ не входит в область аргументов $g_{\mathrm{loc}}$ и любое его изменение даёт тождественно нулевой вклад в $s_{t+1}(x)$.
4. По индукции по числу тактов $t \ge 0$ возмущение из $y$ может достичь $x$ лишь за $t \ge d_{\mathrm{FCC}}(x, y)$ шагов. Это исключает мгновенное дальнодействие и задаёт конечный [световой конус](../definitions/light-cone-m.md) $d_{\mathrm{FCC}}(x, y) \le t$ с предельной скоростью фронта $c_0 = 1\text{ ребро/такт}$.
