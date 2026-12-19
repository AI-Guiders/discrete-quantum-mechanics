---
type: Proof
title: "Текстовое доказательство дискретного закона Фарадея"
description: "Перестановочность линейной кограницы d_1 и временной разности Delta_t."
status: stable
tags: [proof, text-proof, maxwell, faraday, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/12e-discrete-faraday-law.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T03:30:00Z"
---

1. Кограничный оператор $d_1 : C^1 \to C^2$ ([оператор](../operators/coboundary-operators.md)) линеен и не зависит от дискретного времени $t \in \mathbb{Z}$, поэтому он перестановочен с конечной разностью $\Delta_t$: $\Delta_t (d_1 A)_f = (d_1\,\Delta_t A)_f$.
2. Подставляя $B_f = (d_1 A)_f$ и $E_e = -\Delta_t A_e$, получаем $\Delta_t B_f + (d_1 E)_f = \Delta_t(d_1 A)_f - (d_1\,\Delta_t A)_f \equiv 0$ (в терминах чисел намотки и электрической циркуляции: $\Delta_t n_f = -(d_1 E)_f / 512$).
