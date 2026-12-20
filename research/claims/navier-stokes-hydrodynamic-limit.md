---
type: Claim
title: "Гидродинамический предел Навье–Стокса в сорте T"
description: "При chi = (dx/lambda)^2 << 1 градиент квантового давления Бома убывает как O(chi/lambda), поэтому ведущим описанием в сорте T становятся уравнения гидродинамики Эйлера / Навье–Стокса."
status: stable
tags: [claim, theorem, quantum-dynamics, navier-stokes, hydrodynamics, macro-limit, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/19-bohm-pressure-lemma.md
  - claims/21b-conservation-of-momentum.md
  - operators/measurement-operator-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:50:00Z"
---

В длинноволновом режиме ($\chi = (\Delta x/\lambda)^2 \ll 1$) в разложении Маделунга медленного макрополя $\Phi = \mathcal{B}_N z = \sqrt{\rho}\,e^{iS/\hbar}$ градиент квантового давления Бома убывает как:

$$
\sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O\!\left(\frac{\chi}{\lambda}\right),
$$

поэтому при $\chi \to 0$ ведущим описанием в сорте $\mathcal{T}$ становятся классические уравнения гидродинамики Эйлера / Навье–Стокса.
