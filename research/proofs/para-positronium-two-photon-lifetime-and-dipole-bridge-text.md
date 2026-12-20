---
type: Proof
title: "Вывод масштабного отношения tau_M / tau(1S0) ~ 10^-33 и строгой цепочки лестницы масс без смешения входов"
description: "Масштабирование плотности волновой функции |psi(0)|^2 ~ (2 a_0)^-3 и правило переноса неопределённости GUM для m_e и alpha_fs."
status: stable
tags: [proof, text-proof, quantum-dynamics, positronium, annihilation, ce-a, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/para-positronium-two-photon-lifetime-and-dipole-bridge.md"
file: "docs/ru/making-of/vol2-floors/ch07.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:44:00Z"
---

1. В связанном состоянии $^1S_0$ электрон-позитронной пары приведённая масса равна $m_e / 2$, боровский радиус удвоен ($R_{\mathrm{Ps}} = 2a_0 = 2N_{a0}\ell_P$), откуда ведущая ширина двухфотонного распада равна $\Gamma_{^1S_0} = \frac{1}{2}\alpha_{\mathrm{fs}}^5 m_e c^2 / \hbar$ и $\tau_{^1S_0} = 1/\Gamma_{^1S_0} = \frac{2\hbar}{m_e c^2 \alpha_{\mathrm{fs}}^5}$.
2. Отношение времени прямого решёточного контакта $\tau_M = n_{\mathrm{ticks}}\Delta t$ к $\tau_{^1S_0}$ пропорционально $\frac{m_e}{m_P}\alpha_{\mathrm{fs}}^5 \sim 10^{-33}$, что разделяет микроскопические часы столкновения в $\mathcal{M}$ и распад инфракрасного связанного состояния в $\mathcal{T}$.
3. По протоколу GUM подстановка модельных $m_e$ и $\alpha_{\mathrm{fs}}$ из единой лестницы этажей сохраняет согласованную неопределённость $\frac{u(\tau)}{\tau} \approx \frac{u(m_e)}{m_e} + 5\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}$, тогда как подстановка внешнего эталона CODATA-$m_e$ внутрь ведущего порядка без петлевых поправок некорректно смешивает входы (`vol2-floors/ch07.md`, `CE-A-02`–`CE-A-03`).
