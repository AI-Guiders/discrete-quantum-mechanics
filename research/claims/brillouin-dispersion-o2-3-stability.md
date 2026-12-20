---
type: Claim
title: "Структурный фактор O_2(3) и устойчивый закон дисперсии в зоне Бриллюэна"
description: "Структурный фактор S_{O_2}(q) кубооктаэдра лежит в [-1/3, 1], даёт изотропный предел w = c |k| и исключает гиперболические неустойчивости во всей первой зоне Бриллюэна."
status: stable
tags: [claim, theorem, quantum-dynamics, brillouin-zone, dispersion, structure-factor, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/10-symplectic-verlet-a13.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:00:00Z"
---

Для двенадцати связей кубооктаэдра $O_2(3)$ структурный фактор в первой зоне Бриллюэна:

$$
S_{O_2}(\mathbf{q}) := \frac{1}{|O_2(3)|}\sum_{\mathbf{e}\in O_2(3)} e^{i\mathbf{q}\cdot\mathbf{e}} = \frac{1}{3}\bigl(\cos q_x\cos q_y + \cos q_y\cos q_z + \cos q_z\cos q_x\bigr)
$$

удовлетворяет $-\frac{1}{3} \le S_{O_2}(\mathbf{q}) \le 1$, а точный закон дисперсии двухшагового шага Верле:

$$
\sin^2\!\left(\frac{\omega(\mathbf{q})\,dt}{2}\right) = \frac{d}{2(d-1)}\bigl(1 - S_{O_2}(\mathbf{q})\bigr) = \frac{3}{4}\bigl(1 - S_{O_2}(\mathbf{q})\bigr) \in [0, 1]
$$

переходит при $|\mathbf{q}| \ll 1$ в изотропный световой конус $\omega(\mathbf{q}) = \kappa\,c_0\,|\mathbf{k}| = c\,|\mathbf{k}|$ и исключает экспоненциально растущие гиперболические моды во всей зоне Бриллюэна.
