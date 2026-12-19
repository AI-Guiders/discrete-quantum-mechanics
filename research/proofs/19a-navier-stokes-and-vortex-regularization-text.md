---
type: Proof
title: "Текстовое доказательство предела Навье–Стокса и снятия вихревой сингулярности"
description: "Подавление градиента давления Бома O(chi / lambda) при chi -> 0 и четыре барьера сорта M при сжатии вихря к шагу решётки."
status: stable
tags: [proof, text-proof, navier-stokes, hydrodynamics, vortex-regularization, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/19a-navier-stokes-and-vortex-regularization.md"
file: "book/sources/chapters/04-macro.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T05:00:00Z"
---

1. Для гладкой модуляции плотности $\rho(x) = \rho_0(1 + \eta\cos(2\pi x/\lambda))$ с $0 \le \eta < 1$ и $u = \sqrt{\rho/\rho_0}$ разложение по $\eta$ даёт $|\partial_x^2 u / u| \le 2\pi^2\eta\chi + O(\eta^2\chi)$, откуда $|Q_{\mathrm{Bohm}}| = O(\eta\chi)$ и $|\partial_x Q_{\mathrm{Bohm}}| = O(\chi/\lambda)$. На масштабах $\lambda \gg \Delta x$ инерционный и вязкий члены $\rho v\partial_x v$ и $\nu\partial_x^2 v$ доминируют над $-\partial_x Q_{\mathrm{Bohm}}$.
2. В континуальной модели ($\Delta x = 0, c_0 = \infty$) ничто не ограничивает утончение вихревой трубки ($\lambda_\perp \to 0$). На дискретной решётке вступают в силу четыре барьера сорта $\mathcal{M}$: возвращающая сила $-\nabla Q_{\mathrm{Bohm}} \propto \chi/\lambda_\perp$, минимальный радиус одевания $R_{\mathrm{dress}} = \Delta x$ ([16b](../claims/16b-floor1-dressing-radius-and-cloud.md)), каузальный предел скорости $|v| \le c_0$ ([08a](../claims/08a-a1-causality.md)) и потолок плотности $\rho_q \le 4096$ ([11a](../claims/11a-a7-density-ceiling.md)), запрещающие сингулярность.
