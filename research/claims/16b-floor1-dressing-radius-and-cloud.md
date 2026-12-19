---
type: Claim
title: "16b. Этаж 1: три слоя плотности и минимальный радиус одевания ореола R_dress = dx"
description: "Поскольку 2pi / 12 > 1/2, фазовый хвост заряда Q = ±1 не может сжаться в одну ячейку и неизбежно покрывает всю 12-вершинную звезду O_2(3) (R_dress = dx) в виде порогового облака rho_Theta."
status: stable
tags: [claim, theorem, floor1, dressing-radius, density-cloud, heisenberg, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/16a-floor0-energy-ladder-ne.md
  - definitions/cuboctahedron-o2-3.md
  - claims/08a-a1-causality.md
book_ref: "book/sources/chapters/11-floor1.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T21:15:00Z"
---

# 16b. Этаж 1: три слоя плотности и минимальный радиус одевания $R_{\mathrm{dress}} = \Delta x$

## Утверждение

На Этаже $1$ вокруг ядра планкона различаются три поля — фон среды $|z|^2$, жёсткий бинарный скелет $b(x) \in \{0, 1\}$ и фазовое облако $\rho_\Theta(x) = \mathbf{1}\bigl[|\Delta\varphi_N(x)| \ge \Delta\varphi_{\min}\bigr]$ — причём у легчайшего заряженного состояния $Q = \pm 1$ минимальный радиус одевающего ореола $\rho_\Theta$ равен одному шагу решётки и покрывает всю $12$-соседнюю звезду $O_2(3)$:

$$
R_{\mathrm{dress}} = R_{\min} = \Delta x, \qquad N_{\mathrm{star}} = 12.
$$

## Доказательство (`TextProof`)

1. Полный оборот $2\pi$ вокруг ядра распределяется по $z = 12$ связям кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)), что даёт угловой шаг на соседа $\Delta\varphi_{\mathrm{ring}} = 2\pi / 12 = \pi/6 \approx 0{,}5236$ рад.
2. По порогу дискретности [16a](16a-floor0-energy-ladder-ne.md) минимальный ненулевой шаг фазы равен $\Delta\varphi_{\min} = 1/2 = 0{,}5$ рад. Поскольку

    $$
    \frac{2\pi}{12} > \frac{1}{2},
    $$

    вся первая координационная сфера соседей лежит строго выше гейзенберговского порога и входит в пороговое облако $\rho_\Theta(x) = 1$: «голый» точечный заряд без $12$-узлового одевающего ореола невозможен.
3. По локальности $A_1$ ([08a](08a-a1-causality.md)) возмущение за один такт не выходит за первую звезду $O_2(3)$, что фиксирует минимальный радиус одевания $R_{\mathrm{dress}} = \Delta x$ (превращая одиночный планкон Этажа $0$ в $13$-узловой одетый кластер Этажа $2$).
