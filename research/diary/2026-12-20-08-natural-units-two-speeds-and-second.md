---
type: Note
title: "2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия"
description: "Сведение механики к паре (dh, dt) и кванту действия hbar/2, геометрическое разделение тактовой и изотропной скоростей света и комбинаторный эталон секунды."
status: stable
tags: [diary, research-diary, natural-units, two-speeds, si-bridge, second, dqm]
osn_kind: Observation
depends_on:
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - claims/18a-natural-units-ladder.md
  - claims/18b-planck-si-bridge.md
  - claims/18c-two-speeds-c0-and-c.md
  - claims/rydberg-clock-ticks-without-g.md
file:
  - "book/sources/chapters/00-descent/sec-coords-dh-dt.tex"
  - "lean/MtCarrier/ContinuumPhysics.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T19:00:00Z"
---

# Естественные единицы, две скорости $c_0 / c = \sqrt{2}$ и секунда без цезия

При сшивке дискретного автомата с физикой СИ удалось избавиться от трёх независимых базовых размерностей $(\mathrm{L}, \mathrm{T}, \mathrm{M})$: как только заданы шаг решётки $dh$, такт $dt$ и минимальный фазовый сдвиг $\Delta\phi_{\min} = 1/2$ рад с квантом действия $\mathcal{A}_0 = \hbar/2$, все кванты импульса, энергии, силы и массы образуют единую алгебраическую лестницу ([18a](../claims/18a-natural-units-ladder.md)).

Ключевым геометрическим моментом стала разница между описанной сферой $R_{\mathrm{out}} = \sqrt{2}$ (куда сигнал доходит по рёбрам за один такт со скоростью $c_0$) и вписанной изотропной сферой $R_{\mathrm{in}} = 1$ (где макроприбор $\mathcal{B}_N$ видит сферический световой фронт со скоростью $c = \kappa\,c_0$, $\kappa = 1/\sqrt{2}$, [07b](../claims/07b-cuboctahedron-spheres-and-surface.md), [18b](../claims/18b-planck-si-bridge.md)). При этом $c_0 > c$ не даёт сверхсветовой сигнализации в $\mathcal{T}$, так как макронаблюдатель не адресует одиночное ребро в $\mathcal{M}$ ([18c](../claims/18c-two-speeds-c0-and-c.md)). А привязка такта $\Delta t$ к периоду ридберговской частоты водорода $N_{\mathrm{Ry}} \propto \alpha_{\mathrm{fs}}^{-12}$ задаёт атомный эталон времени без $G$ и цезия-$133$ ([водородный эталон времени](../claims/rydberg-clock-ticks-without-g.md)).
