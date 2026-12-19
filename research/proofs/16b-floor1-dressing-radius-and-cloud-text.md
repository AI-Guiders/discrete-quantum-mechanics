---
type: Proof
title: "Текстовое доказательство минимального радиуса одевания R_dress = dx"
description: "Неравенство 2pi / 12 > 1/2 удерживает всю первую звезду O_2(3) выше гейзенберговского порога фазы."
status: stable
tags: [proof, text-proof, dressing-radius, heisenberg, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/16b-floor1-dressing-radius-and-cloud.md"
file: "book/sources/chapters/11-floor1.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T04:00:00Z"
---

1. Полный оборот $2\pi$ вокруг ядра распределяется по $z = 12$ связям кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)), что даёт угловой шаг на соседа $\Delta\varphi_{\mathrm{ring}} = 2\pi / 12 = \pi/6 \approx 0{,}5236$ рад.
2. По порогу дискретности [16a](../claims/16a-floor0-energy-ladder-ne.md) минимальный ненулевой шаг фазы равен $\Delta\varphi_{\min} = 1/2 = 0{,}5$ рад. Поскольку

    $$
    \frac{2\pi}{12} > \frac{1}{2},
    $$

    вся первая координационная сфера соседей лежит строго выше гейзенберговского порога и входит в пороговое облако $\rho_\Theta(x) = 1$: «голый» точечный заряд без $12$-узлового одевающего ореола невозможен.
3. По локальности $A_1$ ([08a](../claims/08a-a1-causality.md)) возмущение за один такт не выходит за первую звезду $O_2(3)$, что фиксирует минимальный радиус одевания $R_{\mathrm{dress}} = \Delta x$ и формирует вокруг центрального ядра $13$-узловой одетый кластер $\mathcal{C}_{13}$.
