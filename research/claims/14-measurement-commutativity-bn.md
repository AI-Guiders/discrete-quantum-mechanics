---
type: Claim
title: "14. Точная коммутативность оператора измерения B_N при конечном N >= 1"
description: "Оператор макроприбора B_N при любом конечном разрешении N >= 1 точно коммутирует с d_0, d_1, d_2 и Delta_t, сохраняя закон Гаусса, закон Фарадея и положительность D >= 8192."
status: stable
tags: [claim, theorem, measurement, commutativity, gauss-law, faraday-law, dqm]
domain: model-theory
sort: M->T
osn_kind: Theorem
depends_on:
  - operators/measurement-operator-bn.md
  - operators/coboundary-operators.md
  - claims/12a-a10-flux-quantization.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:10:00Z"
---

# 14. Точная коммутативность $\mathcal{B}_N$ при конечном разрешении $N \ge 1$

## Утверждение

При **любом конечном разрешении прибора $N \ge 1$** (ещё до континуального предела $N \to \infty$) оператор макроизмерения $\mathcal{B}_N$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)) точно коммутирует с кограничными операторами $d_0, d_1, d_2$ ([операторы $d_k$](../operators/coboundary-operators.md)) и временной разностью $\Delta_t$, сохраняя законы поля в наблюдаемом сорте $\mathcal{T}$ с нулевой погрешностью:

$$
\operatorname{div}_{\mathrm{cube}} B^{(N)}(x,t) \equiv 0, \qquad \Delta_t B_f^{(N)}(x,t) + \bigl(d_1 E^{(N)}\bigr)_f(x,t) \equiv 0.
$$

## Доказательство (`TextProof`)

1. Оператор $\mathcal{B}_N[F]\,(x) = \sum_{y \in \Lambda_{\mathrm{FCC}}} W_N(x-y)\,F(y)$ является линейной конечной свёрткой с постоянными рациональными коэффициентами $W_N(z) = 12^{-2N} w_z$ ($w_z \in \mathbb{Z}_{\ge 0}$), не зависящими ни от $x$, ни от $t$.
2. Поскольку кограницы $d_0, d_1, d_2$ и шаг $\Delta_t$ также линейны и трансляционно-инвариантны на $\Lambda_{\mathrm{FCC}}$, конечная сумма по $y$ точно перестановочна с ними: $\mathcal{B}_N \circ d_k = d_k \circ \mathcal{B}_N$ и $\mathcal{B}_N \circ \Delta_t = \Delta_t \circ \mathcal{B}_N$.
3. Применение $\mathcal{B}_N$ к целочисленным тождествам [12a](12a-a10-flux-quantization.md) (`instrument_convolution_plaquette_flux_exact`, `instrument_convolution_gauss_monopole_free_exact`, `instrument_convolution_faraday_law_exact`) даёт точное сохранение монопольной свободы и закона Фарадея при любом $N \ge 1$, а положительность весов $W_N \ge 0$ ($\sum W_N = 1$) сохраняет строгую положительность знаменателя $D \ge 8192 > 0$ (`gravity_denominator_strictly_positive_floor_8192`).
