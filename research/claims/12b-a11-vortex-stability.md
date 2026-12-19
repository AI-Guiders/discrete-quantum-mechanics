---
type: Claim
title: "12b. Теорема A11: топологическая устойчивость вихрей"
description: "Целочисленное число намотки n_f в Z не может размазываться непрерывно и сохраняется при локальной эволюции (A11)."
status: stable
tags: [claim, theorem, a11, vortex, holonomy, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/12a-a10-flux-quantization.md
  - definitions/vortex-m.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 12b. Теорема $A_{11}$: топологическая устойчивость вихрей

## Утверждение

Вихревые трубки с ненулевым числом намотки $n_f \in \mathbb{Z}$ топологически устойчивы и не могут «размазываться» непрерывной деформацией ($A_{11}$).

## Доказательство (`TextProof`)

1. По [12a](12a-a10-flux-quantization.md) число намотки $n_f$ принимает строго целые значения $\mathbb{Z}$ (`HolonomyMaxwell.lean`).
2. Целочисленный инвариант не способен изменяться малыми подпороговыми сдвигами внутри ячейки: изменение суммарного заряда области возможно исключительно при пересечении её границы вихревой линией.
