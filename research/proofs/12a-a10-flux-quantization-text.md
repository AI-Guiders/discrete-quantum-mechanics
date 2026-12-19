---
type: Proof
title: "Текстовое доказательство квантования потока и закона Гаусса A10"
description: "Расщепление кограницы фазы (d_0 phi)_e = 512 k_e + A_e и нильпотентность D_2 D_1 = 0."
status: stable
tags: [proof, text-proof, a10, quantization, maxwell, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/12a-a10-flux-quantization.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T03:15:00Z"
---

1. Целочисленное деление с остатком на $512$ расщепляет кограницу фазы на [связность](../definitions/gauge-connection-m.md) $A_e \in \mathbb{Z}_{512}$ и целое [число намотки](../definitions/winding-number-m.md) $k_e, n_f \in \mathbb{Z}$:

    $$
    (d_0 \varphi)_e = 512\,k_e + A_e, \qquad (d_1 A)_f = 512\,n_f, \qquad \operatorname{div}_{\mathrm{cube}} n_f = 0.
    $$

2. В силу нильпотентности $D_2 D_1 = 0$ ([01](../claims/01-no-external-observer.md)) дивергенция $n_f$ тождественно равна нулю, фиксируя квантование и сохранение топологического заряда.
