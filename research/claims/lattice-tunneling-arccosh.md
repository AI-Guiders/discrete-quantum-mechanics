---
type: Claim
title: "Регулярное решёточное туннелирование cosh(kappa_tun * h_L) - 1 = u"
description: "Решёточная дисперсия cosh(kappa_tun h_L) - 1 = u воспроизводит интеграл ВКБ при u << 1 и даёт логарифмический декремент ln(2u) при u >> 1."
status: stable
tags: [claim, theorem, quantum-dynamics, tunneling, wkb, macro-limit, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - operators/measurement-operator-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:50:00Z"
---

Внутри классически запрещённой области ($V > E$) решёточное соотношение дисперсии при мнимом волновом числе $k = i\kappa_{\mathrm{tun}}$ имеет вид:

$$
\cosh\bigl(\kappa_{\mathrm{tun}}\,h_L\bigr) - 1 = u := \frac{m\,(V - E)\,h_L^2}{\hbar^2},
$$

что при $u \ll 1$ переходит в интеграл ВКБ $\tau^N \simeq \exp\!\bigl(-\frac{1}{\hbar}\int\sqrt{2m(V-E)}\,\mathrm{d}x\bigr)$, а при $u \gg 1$ ограничивает декремент на шаг значением $\kappa_{\mathrm{tun}} h_L \simeq \ln(2u)$ со степенным подавлением $(2u)^{-2N}$.
