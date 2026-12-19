---
type: Proof
title: "Текстовое доказательство сохранения вихревого заряда"
description: "Следствие двойственной нильпотентности d_0^dagger o d_1^dagger = (d_1 o d_0)^dagger = 0."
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
  at: "2026-12-20T03:30:00Z"
---

1. По свойству [кограничных операторов](../operators/coboundary-operators.md) комплекс де Рама точен на рёбрах и гранях: $d_1 \circ d_0 = 0$.
2. Переход к сопряжённым операторам даёт $d_0^\dagger \circ d_1^\dagger = (d_1 \circ d_0)^\dagger \equiv 0$. Применяя это тождество к $B_f = 512\,n_f$ из [12f](../claims/12f-discrete-ampere-gauss-electric.md), получаем $d_0^\dagger(d_1^\dagger B) \equiv 0$.
