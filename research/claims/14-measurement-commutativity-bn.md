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
