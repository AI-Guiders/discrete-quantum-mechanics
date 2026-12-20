---
type: Claim
title: "19. Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах"
description: "На гладкой модуляции плотности rho(x) = rho_0(1 + eta cos(2pi x / lambda)) при chi = (dx / lambda)^2 << 1 квантовое давление Бома удовлетворяет |Q_Bohm| <= (hbar^2 / m_eff) * eta * chi * pi^2 (1 + O(eta + chi))."
status: stable
tags: [claim, lemma, bohm-pressure, macro-limit, hydrodynamics, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Lemma
depends_on:
  - definitions/natural-coordinates.md
  - operators/measurement-operator-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T07:15:00Z"
---

# 19. Лемма: подавление квантового давления Бома при длинных волнах

## Утверждение

Пусть на масштабе $\lambda \gg \Delta x$ ($\chi := (\Delta x / \lambda)^2 \ll 1$) плотность макрополя имеет гладкую модуляцию $\rho(x) = \rho_0\bigl(1 + \eta\cos(2\pi x/\lambda)\bigr)$ с $0 \le \eta < 1$, а квантовое давление Бома определяется как $Q_{\mathrm{Bohm}}(x) := -\frac{\hbar^2}{2m_{\mathrm{eff}}}\,\frac{\partial_x^2 \sqrt{\rho}}{\sqrt{\rho}}$ (в единицах решётки $\Delta x = 1$). Тогда при $\chi \ll 1$:

$$
\sup_x |Q_{\mathrm{Bohm}}(x)| \le \frac{\hbar^2}{m_{\mathrm{eff}}}\,\eta\,\chi\,\pi^2\,\bigl(1 + O(\eta + \chi)\bigr), \qquad
\sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O\!\left(\frac{\chi}{\lambda}\right).
$$
