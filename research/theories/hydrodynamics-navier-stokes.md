---
type: Theory
title: "Гидродинамика (уравнения Навье–Стокса и Эйлера)"
description: "Длинноволновый гидродинамический предел DQM в сорте T при подавлении квантового давления Бома O(eta * chi)."
status: stable
tags: [theory, hydrodynamics, navier-stokes, continuum, hoare-triple, dqm]
domain: quantum-dynamics
sort: T
osn_kind: Theory
wikidata: "Q216320"
hoare_pre: "Длинноволновый режим chi = (dx / lambda)^2 << 1, макроскопическое осреднение B_N (N >> 1), отсутствие вихревого сжатия до шага решетки"
hoare_post: "Классические уравнения Эйлера и Навье–Стокса с эффективной вязкостью nu_CA и локальным балансом импульса"
depends_on:
  - claims/19-bohm-pressure-lemma.md
  - claims/navier-stokes-hydrodynamic-limit.md
  - claims/vortex-singularity-regularization.md
  - claims/21b-conservation-of-momentum.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:30:00Z"
---

Классическая гидродинамика Навье–Стокса является длинноволновым пределом [DQM](dqm.md) в сорте $\mathcal{T}$, когда квантовое давление Бома подавлено как $O(\eta\chi)$:

- **Где работает:** при $\chi = (\Delta x/\lambda)^2 \ll 1$ ведущим описанием становятся уравнения Эйлера / Навье–Стокса с эффективной вязкостью $\nu_{\mathrm{CA}}$ от неинъективного осреднения $\mathcal{B}_N$.
- **Где ломается (границы $\mathcal{M}$):** при сжатии вихря к шагу решётки ($\chi \to 1$) асимптотика нарушается, и четыре барьера сорта $\mathcal{M}$ останавливают сингулярность $|\mathbf{v}| \to \infty$ на радиусе $R_{\min} \ge \Delta x$.
