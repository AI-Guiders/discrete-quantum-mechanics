---
type: Definition
title: "Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)"
description: "Внешние координаты элементарных приращений (dh, dt) = (dx, dt_tick) (в безразмерном счёте 1) и внутренние целочисленные координаты регистра (mu, k_phi, phi_f) в Z_64 x Z_512."
status: stable
tags: [definition, natural-coordinates, dh-dt, register, sort-m, dqm]
domain: foundations
sort: M
osn_kind: Definition
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/11c-a8-heisenberg-deadband-41.md
book_ref: "book/sources/chapters/00-descent/sec-coords-dh-dt.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T22:20:00Z"
---

# Естественные координаты дискретного сорта $\mathcal{M}$

В дискретном сорте $\mathcal{M}$ различают две группы естественных координат:

1. **Внешние координаты:** пара элементарных приращений шага решётки и такта времени

    $$
    dh := \Delta x, \qquad dt := \Delta t,
    $$

    отношение которых задаёт тактовую скорость переноса по связи $c_0 = dh/dt$ (в безразмерном счёте автомата полагают $dh = dt = 1$).

2. **Внутренние координаты регистра ячейки:** тройка целых чисел $(\mu, k_\varphi, \varphi_{\mathrm{f}})$ — эквивалентно пара $(\mu, \varphi_{\mathrm{disc}}) \in \mathbb{Z}_{64} \times \mathbb{Z}_{512}$ — для каждой спинорной компоненты ([04a](../claims/04a-z512-phase-ring.md)). Невозбуждённому фону вакуума отвечает нулевой подпороговый остаток $\varphi_{\mathrm{f}} = 0$ и сетка секторов $\varphi_{\mathrm{disc}} = 41\,k_\varphi$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md)).
