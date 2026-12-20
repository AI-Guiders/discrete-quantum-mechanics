---
type: Claim
title: "Двудольный перенос голономии между квадратными и треугольными гранями кубооктаэдра O_2(3) и точный потолок |Q_top| <= 6"
description: "На 14-гранной оболочке кубооктаэдра O_2(3) = 6 square U 8 triangle каждое из 24 рёбер разделяет ровно один калибровочный квадрат и один барионный треугольник K_3 с противоположными внешними ориентациями, поэтому для любого поля фаз phi в Z^12 сумма чисел намотки удовлетворяет sum_{6 square} n_r(phi) + sum_{8 triangle} n_t(phi) = 0, а полный топологический перенос ограничен точным потолком |Q_top(phi)| <= |square(3)| = 6."
tags:
  - claim
  - theorem
  - holonomy
  - cuboctahedron
  - bipartite-transfer
  - k3-clique
  - pauli-ceiling
  - dqm
status: stable
domain: electrodynamics
sort: M
osn_kind: Theorem
language: ru-RU
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/04a-z512-phase-ring.md
  - claims/12a-a10-flux-quantization.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - operators/holonomy-branch-split-operator.md
---

На $12$-вершинной оболочке кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) с $24$ поверхностными рёбрами, $6$ попарно не смежными по рёбрам квадратными гранями ($6\square$) и $8$ попарно не смежными по рёбрам треугольными гранями $K_3$ ($8\triangle$, [17a](17a-c13-clique-atlas-k4-k5.md)) при канонической антисимметричной ориентации рёберных частных $k_{-e} = -k_e$ ([оператор расщепления голономии](../operators/holonomy-branch-split-operator.md), $N_{\mathrm{ring}} = 512$, $\Phi_{\mathrm{Pauli}} = 256$) для **любого** целочисленного поля фаз $\varphi \in \mathbb{Z}^{12}$ выполняются тождество двудольного переноса и точная оценка потолка:

$$
\sum_{r=1}^{6} n_{\square_r}(\varphi) + \sum_{t=1}^{8} n_{\triangle_t}(\varphi) = 0, \qquad
Q_{\mathrm{top}}(\varphi) := \sum_{r=1}^{6} n_{\square_r}(\varphi) = -\sum_{t=1}^{8} n_{\triangle_t}(\varphi) \in \{-6, -5, \dots, +5, +6\},
$$

причём обе экстремальные границы $\pm |\square(3)| = \pm 6$ достигаются на $\mathbb{Z}_{512}^{12}$, а всякий элементарный скачок ветви $\Delta_t k_e = \pm 1$ на ребре $e = \square(e) \cap \triangle(e)$ одновременно перебрасывает противоположные целочисленные кванты между квадратным и треугольным секторами ($\Delta_t n_{\square(e)} = -\Delta_t n_{\triangle(e)} = \mp 1$).
