---
type: Proof
title: "Вывод билинейности операторов окружения и масштабной инвариантности"
description: "Линейность ζ_real и ζ_imag по списку окружения и алгебраическое сокращение K^2 в уравнении ворот."
status: stable
tags: [proof, text-proof, chemistry, multibody, holonomy, scale-invariance, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/multibody-holonomy-bilinear-operators.md"
file: "lean/MtCarrier/MendeleevPeriodicTable.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:05:00Z"
---

1. Операторы $\zeta_{\mathrm{real}}(\mu_x, \mathrm{env})$ и $\zeta_{\mathrm{imag}}(\mu_x, \mathrm{env})$ определены как конечные суммы по элементам списка $\mathrm{env}$, откуда следует строгая линейность по суперпозиции $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$.
2. При масштабировании $(\mu_x, \mu_e) \mapsto (K\mu_x, K\mu_e)$ все слагаемые в $\zeta_{\mathrm{real}}, \zeta_{\mathrm{imag}}, Q_\square\mu_x\Sigma\mu, Q_\square\mu_x^2$ и $K^2\varepsilon(3)$ умножаются на $K^2$, откуда $z_{\mathrm{drive}}^{(K)} = K^2 z_{\mathrm{drive}}^{(1)}$ и $D^{(K)} = K^2 D^{(1)}$, следовательно $z_{\mathrm{drive}}^{(K)} D^{(1)} \equiv z_{\mathrm{drive}}^{(1)} D^{(K)}$.
