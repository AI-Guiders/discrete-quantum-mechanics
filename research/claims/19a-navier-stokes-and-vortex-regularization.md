---
type: Claim
title: "19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности"
description: "При chi = (dx/lambda)^2 << 1 квантовое давление Бома подавлено как O(chi/lambda) и доминирует гидродинамика Навье–Стокса, а при сжатии вихря к шагу решётки (chi -> 1) четыре барьера сорта M предотвращают сингулярность |v| -> inf."
status: stable
tags: [claim, theorem, navier-stokes, hydrodynamics, vortex-regularization, macro-limit, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/08a-a1-causality.md
  - claims/11a-a7-density-ceiling.md
  - claims/16b-floor1-dressing-radius-and-cloud.md
  - definitions/vortex-m.md
  - operators/measurement-operator-bn.md
book_ref: "book/sources/chapters/04-macro.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T23:35:00Z"
---

# 19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности

## Утверждение

1. **Длинноволновая асимптотика ($\chi = (\Delta x/\lambda)^2 \ll 1$):** в разложении Маделунга медленного макрополя $\Phi = \mathcal{B}_N z = \sqrt{\rho}\,e^{iS/\hbar}$ градиент квантового давления Бома убывает как

    $$
    \sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O\!\left(\frac{\chi}{\lambda}\right),
    $$

    поэтому при $\chi \to 0$ ведущим описанием в сорте $\mathcal{T}$ становятся классические уравнения гидродинамики Эйлера / Навье–Стокса.
2. **Снятие вихревой сингулярности:** при сжатии трёхмерного вихревого шнура к шагу решётки ($\lambda_\perp \to \Delta x$, $\chi \to 1$) асимптотика $\chi \ll 1$ нарушается, и вихрь стабилизируется на радиусе $R_{\min} \ge \Delta x$ в виде квантованной вихревой нити с целым числом намотки $n \in \mathbb{Z}$ без ухода скорости в бесконечность.

## Доказательство (`TextProof`)

1. Для гладкой модуляции плотности $\rho(x) = \rho_0(1 + \eta\cos(2\pi x/\lambda))$ с $0 \le \eta < 1$ и $u = \sqrt{\rho/\rho_0}$ разложение по $\eta$ даёт $|\partial_x^2 u / u| \le 2\pi^2\eta\chi + O(\eta^2\chi)$, откуда $|Q_{\mathrm{Bohm}}| = O(\eta\chi)$ и $|\partial_x Q_{\mathrm{Bohm}}| = O(\chi/\lambda)$. На масштабах $\lambda \gg \Delta x$ инерционный и вязкий члены $\rho v\partial_x v$ и $\nu\partial_x^2 v$ доминируют над $-\partial_x Q_{\mathrm{Bohm}}$.
2. В континуальной модели ($\Delta x = 0, c_0 = \infty$) ничто не ограничивает утончение вихревой трубки ($\lambda_\perp \to 0$). На дискретной решётке вступают в силу четыре барьера сорта $\mathcal{M}$: возвращающая сила $-\nabla Q_{\mathrm{Bohm}} \propto \chi/\lambda_\perp$, минимальный радиус одевания $R_{\mathrm{dress}} = \Delta x$ ([16b](16b-floor1-dressing-radius-and-cloud.md)), каузальный предел скорости $|v| \le c_0$ ([08a](08a-a1-causality.md)) и потолок плотности $\rho_q \le 4096$ ([11a](11a-a7-density-ceiling.md)), запрещающие сингулярность.
