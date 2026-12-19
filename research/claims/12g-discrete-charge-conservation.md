---
type: Claim
title: "12g. Тождественное сохранение вихревого заряда без внешних источников"
description: "Дивергенция дискретного вихревого тока d_0^dagger(d_1^dagger B) тождественно равна нулю на любой конфигурации как двойственное следствие нильпотентности d_1 d_0 = 0."
status: stable
tags: [claim, theorem, maxwell, charge-conservation, continuity, electrodynamics, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/12f-discrete-ampere-gauss-electric.md
  - operators/coboundary-operators.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T23:15:00Z"
---

# 12g. Тождественное сохранение вихревого заряда

## Утверждение

На любой конфигурации поля $\varphi : \Lambda_{\mathrm{FCC}} \to \mathbb{Z}$ дивергенция вихревого тока $d_1^\dagger B$ тождественно обращается в нуль без привлечения внешних источников или граничных условий:

$$
d_0^\dagger(d_1^\dagger B) = 512\,(d_0^\dagger d_1^\dagger n) \equiv 0.
$$

## Доказательство (`TextProof`)

1. По свойству [кограничных операторов](../operators/coboundary-operators.md) комплекс де Рама точен на рёбрах и гранях: $d_1 \circ d_0 = 0$.
2. Переход к сопряжённым операторам даёт $d_0^\dagger \circ d_1^\dagger = (d_1 \circ d_0)^\dagger \equiv 0$. Применяя это тождество к $B_f = 512\,n_f$ из [12f](12f-discrete-ampere-gauss-electric.md), получаем $d_0^\dagger(d_1^\dagger B) \equiv 0$.
