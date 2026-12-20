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
  - claims/19-bohm-pressure-lemma.md
  - claims/21b-conservation-of-momentum.md
  - definitions/vortex-m.md
  - operators/measurement-operator-bn.md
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
