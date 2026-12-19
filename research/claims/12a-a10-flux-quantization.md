---
type: Claim
title: "12a. Теорема A10: целочисленное квантование потока и заряда"
description: "Деление с остатком на 512 расщепляет голономию ребра и фиксирует целочисленное квантование заряда с дискретным законом Гаусса (A10)."
status: stable
tags: [claim, theorem, a10, quantization, charge, maxwell, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/01-no-external-observer.md
  - claims/04a-z512-phase-ring.md
  - definitions/gauge-connection-m.md
  - definitions/winding-number-m.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 12a. Теорема $A_{10}$: целочисленное квантование потока и заряда

## Утверждение

Деление с остатком на $N_{\mathrm{ring}} = 512$ квантует поток через грань и задаёт дискретный закон Гаусса сохранения целочисленного заряда ($A_{10}$).

## Доказательство (`TextProof`)

1. Целочисленное деление с остатком на $512$ расщепляет кограницу фазы на связность $A_e \in \mathbb{Z}_{512}$ и целое число намотки $k_e, n_f \in \mathbb{Z}$ (`HolonomyMaxwell.lean`):

    $$
    (d_0 \varphi)_e = 512\,k_e + A_e, \qquad (d_1 A)_f = 512\,n_f, \qquad \operatorname{div}_{\mathrm{cube}} n_f = 0.
    $$

2. В силу нильпотентности $D_2 D_1 = 0$ ([01](01-no-external-observer.md)) дивергенция $n_f$ тождественно равна нулю, фиксируя квантование и сохранение топологического заряда.
