---
type: Claim
title: "Распределение Бозе–Эйнштейна, закон Стефана–Больцмана и снятие УФ-катастрофы"
description: "Квантование поперечных мод излучения в зоне Бриллюэна O_2(3) устраняет УФ-катастрофу и воспроизводит распределение Бозе–Эйнштейна и закон Стефана–Больцмана с фактором pi^2 / (d * d_out(E)) = pi^2 / 15."
status: stable
tags: [claim, theorem, quantum-dynamics, uv-catastrophe, bose-einstein, stefan-boltzmann, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/brillouin-dispersion-o2-3-stability.md
  - claims/energy-operator-spectrum-0-to-6-squares.md
  - claims/18b-planck-si-bridge.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:00:00Z"
---

В силу ограниченности волновых векторов первой зоной Бриллюэна $\Lambda_{\mathrm{FCC}}$ и дискретности квантов энергии излучения на ячейке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ ультрафиолетовая катастрофа отсутствует, а в тепловом равновесии на слое $\mathcal{T}$ воспроизводятся распределение Бозе–Эйнштейна и закон Стефана–Больцмана со знаменателем $d \cdot d_{\mathrm{out}}(E) = 3 \cdot 5 = 15$:

$$
\langle n(\omega) \rangle = \frac{1}{e^{\hbar\omega / (k_{\mathrm{B}}T)} - 1}, \qquad
u_{\mathrm{rad}}(T) = \frac{\pi^2}{d\cdot d_{\mathrm{out}}(E)}\,\frac{(k_{\mathrm{B}}T)^4}{(\hbar c)^3} = \frac{\pi^2}{15}\,\frac{(k_{\mathrm{B}}T)^4}{(\hbar c)^3}.
$$
