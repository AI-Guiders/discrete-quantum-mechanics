---
type: Proof
title: "Текстовое доказательство сохранения вихревого заряда"
description: "Вывод d_0^dagger(d_1^dagger B) = 0 двойственностью к нильпотентности d_1 d_0 = 0 на индикаторах узлов."
status: stable
tags: [proof, text-proof, maxwell, charge-conservation, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/12g-discrete-charge-conservation.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T07:50:00Z"
---

1. На дискретном комплексе коцепей $C^0 \xrightarrow{d_0} C^1 \xrightarrow{d_1} C^2$ со стандартным скалярным произведением $\langle \cdot, \cdot \rangle_k$ сопряжённые операторы $d_0^\dagger : C^1 \to C^0$ и $d_1^\dagger : C^2 \to C^1$ по определению удовлетворяют для любых финитных коцепей $\psi \in C^0$, $u \in C^1$, $v \in C^2$:

    $$
    \langle d_0^\dagger u,\; \psi \rangle_0 = \langle u,\; d_0 \psi \rangle_1, \qquad
    \langle d_1^\dagger v,\; u \rangle_1 = \langle v,\; d_1 u \rangle_2.
    $$

2. Для произвольного узла $x \in \Lambda_{\mathrm{FCC}}$ возьмём в качестве пробной $0$-коцепи его индикатор $\psi = \mathbf{1}_x$ (локально финитный носитель) и применим двойственность дважды к $B = 512\,n$:

    $$
    \bigl(d_0^\dagger(d_1^\dagger B)\bigr)_x = \bigl\langle d_0^\dagger(d_1^\dagger B),\; \mathbf{1}_x \bigr\rangle_0 = \bigl\langle d_1^\dagger B,\; d_0 \mathbf{1}_x \bigr\rangle_1 = \bigl\langle B,\; d_1(d_0 \mathbf{1}_x) \bigr\rangle_2.
    $$

3. В силу нильпотентности $d_1 \circ d_0 = 0$ ([12a](../claims/12a-a10-flux-quantization.md), телескопическая сумма $(d_1 d_0 \mathbf{1}_x)_f = 0$ на каждом плакете $f$) имеем $d_1(d_0 \mathbf{1}_x) \equiv 0$, откуда в каждом узле $x$ тождественно выполняется:

    $$
    \bigl(d_0^\dagger(d_1^\dagger B)\bigr)_x = 512\,\bigl(d_0^\dagger d_1^\dagger n\bigr)_x \equiv 0.
    $$
