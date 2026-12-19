---
type: Claim
title: "12e. Дискретный закон Фарадея на гранях решётки"
description: "Для дискретного электрического поля E_e = -Delta_t A_e и магнитного потока B_f = (d_1 A)_f тождественно выполняется закон Фарадея Delta_t B_f + (d_1 E)_f = 0."
status: stable
tags: [claim, theorem, maxwell, faraday, electrodynamics, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/12a-a10-flux-quantization.md
  - definitions/gauge-connection-m.md
  - definitions/holonomy-m.md
  - operators/coboundary-operators.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T23:15:00Z"
---

# 12e. Дискретный закон Фарадея на гранях решётки

## Утверждение

Для $1$-коцепи [калибровочной связности ($\mathcal{M}$)](../definitions/gauge-connection-m.md) $A_e \in (-256, +256]$, дискретного электрического поля на ребре $E_e := -\Delta_t A_e$ и [плакетной голономии ($\mathcal{M}$)](../definitions/holonomy-m.md) $B_f := (d_1 A)_f = 512\,n_f$ на каждой грани $f \in 8\triangle \cup 6\square$ выполняется точный дискретный закон Фарадея:

$$
\Delta_t B_f + (d_1 E)_f \equiv 0.
$$

## Доказательство (`TextProof`)

1. Кограничный оператор $d_1 : C^1 \to C^2$ ([оператор](../operators/coboundary-operators.md)) линеен и не зависит от дискретного времени $t \in \mathbb{Z}$, поэтому он перестановочен с конечной разностью $\Delta_t$: $\Delta_t (d_1 A)_f = (d_1\,\Delta_t A)_f$.
2. Подставляя $B_f = (d_1 A)_f$ и $E_e = -\Delta_t A_e$, получаем $\Delta_t B_f + (d_1 E)_f = \Delta_t(d_1 A)_f - (d_1\,\Delta_t A)_f \equiv 0$ (в терминах чисел намотки и электрической циркуляции: $\Delta_t n_f = -(d_1 E)_f / 512$).
