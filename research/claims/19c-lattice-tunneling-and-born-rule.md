---
type: Claim
title: "19c. Туннелирование на решётке и пороговое происхождение правила Борна"
description: "Решёточная дисперсия cosh(kappa_tun * h_L) - 1 = u воспроизводит интеграл ВКБ при u << 1 и устраняет градиентную сингулярность при u >> 1, а правило Борна |Psi|^2 возникает из порогового срабатывания (|Phi| >= 41) по 13 фазовым классам вакуума."
status: stable
tags: [claim, theorem, tunneling, wkb, born-rule, measurement, macro-limit, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/16a-floor0-energy-ladder-ne.md
  - operators/measurement-operator-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T23:35:00Z"
---

# 19c. Туннелирование на решётке и происхождение правила Борна

## Утверждение

1. **Регулярное туннелирование:** внутри классически запрещённой области ($V > E$) решёточное соотношение дисперсии при мнимом волновом числе $k = i\kappa_{\mathrm{tun}}$ даёт

    $$
    \cosh\bigl(\kappa_{\mathrm{tun}}\,h_L\bigr) - 1 = u := \frac{m\,(V - E)\,h_L^2}{\hbar^2},
    $$

    что при $u \ll 1$ переходит в квазиклассический интеграл ВКБ $\tau^N \simeq \exp\!\bigl(-\frac{1}{\hbar}\int\sqrt{2m(V-E)}\,\mathrm{d}x\bigr)$, а при $u \gg 1$ ограничивает декремент на шаг значением $\kappa_{\mathrm{tun}} h_L \simeq \ln(2u)$ и даёт степенное подавление $(2u)^{-2N}$.
2. **Правило Борна $|\Psi(x)|^2$:** одиночный отсчёт детектора и квадратичная статистика $|\Psi|^2$ возникают из детерминированного преодоления порога дискретности $|\Phi| \ge 41$ ([11c](11c-a8-heisenberg-deadband-41.md)) на фоне $N_\varphi = 13$ фазовых классов вакуума с последующей волной разрядки со скоростью $c_0$.
