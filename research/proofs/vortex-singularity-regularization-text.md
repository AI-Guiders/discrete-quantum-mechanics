---
type: Proof
title: "Вывод снятия вихревой сингулярности на решётке O_2(3)"
description: "Четыре барьера дискретного носителя M (каузальность, радиус одевания, потолок плотности и целочисленный поток) ограничивают скорость вихря."
status: stable
tags: [proof, text-proof, quantum-dynamics, vortex-regularization, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/vortex-singularity-regularization.md"
file: "docs/ru/making-of/vol2-floors/ch01.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:52:00Z"
---

При сжатии вихря к шагу решётки $\Delta x$ действуют четыре ограничения сорта $\mathcal{M}$:
1. минимальный радиус одевания ядра $R_{\mathrm{dress}} = \Delta x$ ([16b](../claims/16b-floor1-dressing-radius-and-cloud.md));
2. каузальный предел скорости $|\mathbf{v}| < c_0$ ([08a](../claims/08a-a1-causality.md));
3. потолок плотности $\rho_q \le 4096$ ([11a](../claims/11a-a7-density-ceiling.md));
4. дискретность вихревой трубки $n \in \mathbb{Z}$ ([определение](../definitions/vortex-m.md)), что исключает сингулярность $|\mathbf{v}| \to \infty$.
