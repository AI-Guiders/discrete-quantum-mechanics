---
type: Proof
title: "Текстовое доказательство коммутативности макроизмерения B_N"
description: "Линейность и трансляционная инвариантность конечной свёртки B_N с положительными весами W_N >= 0."
status: stable
tags: [proof, text-proof, measurement, commutativity, dqm]
domain: model-theory
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/14-measurement-commutativity-bn.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T03:30:00Z"
---

1. Оператор $\mathcal{B}_N[F]\,(x) = \sum_{y \in \Lambda_{\mathrm{FCC}}} W_N(x-y)\,F(y)$ является линейной конечной свёрткой с постоянными рациональными коэффициентами $W_N(z) = 12^{-2N} w_z$ ($w_z \in \mathbb{Z}_{\ge 0}$), не зависящими ни от $x$, ни от $t$.
2. Поскольку кограницы $d_0, d_1, d_2$ и шаг $\Delta_t$ также линейны и трансляционно-инвариантны на $\Lambda_{\mathrm{FCC}}$, конечная сумма по $y$ точно перестановочна с ними: $\mathcal{B}_N \circ d_k = d_k \circ \mathcal{B}_N$ и $\mathcal{B}_N \circ \Delta_t = \Delta_t \circ \mathcal{B}_N$.
3. Применение $\mathcal{B}_N$ к целочисленным тождествам [12a](../claims/12a-a10-flux-quantization.md) даёт точное сохранение монопольной свободы и закона Фарадея при любом $N \ge 1$, а положительность весов $W_N \ge 0$ ($\sum W_N = 1$) сохраняет строгую положительность знаменателя $D \ge 8192 > 0$.
