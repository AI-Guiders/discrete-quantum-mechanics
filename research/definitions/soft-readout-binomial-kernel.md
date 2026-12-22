---
type: Definition
title: "Осреднение с биномиальным ядром"
description: "Ядро мягкого чтения Φ = (1/4[1,2,1])^{⊗2R} * z на ортогональном срезе — эквивалентно проходу 3×3 с ядром [1,2,1; 2,4,2; 1,2,1]/16; R ≥ 1 — число проходов (ширина прибора), не планковский предел."
status: stable
tags: [definition, readout, binomial, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Definition
language: ru-RU
depends_on:
  - operators/measurement-operator-bn.md
file: "book/sources/chapters/04-macro.tex"
generated:
  by: opencode/mimo-v2.6-flash-free
  at: "2026-12-22T07:00:00Z"
---

# Осреднение с биномиальным ядром

На ортогональном срезе произведения осей

$$
\Phi(X, t) = \bigl(\tfrac{1}{4}[1, 2, 1]\bigr)^{\otimes 2R} * z(x, t).
$$

Эквивалентно одному проходу свёртки $3 \times 3$ с ядром $[1, 2, 1;\ 2, 4, 2;\ 1, 2, 1]/16$. Параметр $R \ge 1$ — число проходов (ширина прибора), не планковский предел.

Ядро входит в постановку [оператора измерения $\mathcal{B}_N$](../operators/measurement-operator-bn.md) как окно осреднения прибора; при $R \ge 1$ осреднение $\mathcal{B}$ неинъективно (разные микросостояния дают одно макросреднее — используется в [теореме о невозможности тепловой смерти](../claims/heat-death-impossible-m-layer.md)). Радиус $R$ этого окна задаёт [континуальный предел прибора T-CR/T-CL](../claims/continuum-limit-t-cr-t-cl.md).
