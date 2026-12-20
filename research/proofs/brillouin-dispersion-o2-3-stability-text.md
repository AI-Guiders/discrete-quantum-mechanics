---
type: Proof
title: "Вывод структурного фактора O_2(3) и устойчивой дисперсии в зоне Бриллюэна"
description: "Суммирование по 12 векторам O_2(3) и доказательство нижней границы S_{O_2}(q) >= -1/3 из неотрицательности квадрата суммы косинусов."
status: stable
tags: [proof, text-proof, quantum-dynamics, brillouin-zone, dispersion, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/brillouin-dispersion-o2-3-stability.md"
file: "docs/ru/books/book1-monograph/ch03.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:02:00Z"
---

1. Суммирование $e^{i\mathbf{q}\cdot\mathbf{e}}$ по $12$ векторам $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) даёт $4(\cos q_x\cos q_y + \cos q_y\cos q_z + \cos q_z\cos q_x)/12 = S_{O_2}(\mathbf{q})$.
2. Из неотрицательности $(\cos q_x + \cos q_y + \cos q_z)^2 \ge 0$ следует $2(\cos q_x\cos q_y + \cos q_y\cos q_z + \cos q_z\cos q_x) \ge -(\cos^2 q_x + \cos^2 q_y + \cos^2 q_z) \ge -3$, откуда $S_{O_2}(\mathbf{q}) \ge -1/3$ и $\frac{3}{4}(1 - S_{O_2}(\mathbf{q})) \in [0, 1]$ во всей зоне Бриллюэна.
3. При $|\mathbf{q}| \ll 1$ разложение даёт $S_{O_2}(\mathbf{q}) = 1 - \frac{1}{6}|\mathbf{q}|^2 + O(|\mathbf{q}|^4)$, откуда $\omega(\mathbf{q})\,dt \simeq |\mathbf{q}|/\sqrt{2} = \kappa\,|\mathbf{q}| \implies \omega = c\,|\mathbf{k}|$.
