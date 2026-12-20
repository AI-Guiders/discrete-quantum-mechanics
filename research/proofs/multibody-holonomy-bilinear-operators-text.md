---
type: Proof
title: "Вывод билинейности операторов окружения"
description: "Линейность ζ_real и ζ_imag по суперпозиции списков окружения."
status: stable
tags: [proof, text-proof, chemistry, multibody, holonomy, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/multibody-holonomy-bilinear-operators.md"
file: "lean/MtCarrier/MendeleevPeriodicTable.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:00:00Z"
---

Операторы $\zeta_{\mathrm{real}}(\mu_x, \mathrm{env})$ и $\zeta_{\mathrm{imag}}(\mu_x, \mathrm{env})$ определены как конечные суммы по элементам списка $\mathrm{env}$, откуда следует строгая линейность по суперпозиции $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$.
