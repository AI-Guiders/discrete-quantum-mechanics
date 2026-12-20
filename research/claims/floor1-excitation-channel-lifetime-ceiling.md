---
type: Claim
title: "Канальный потолок времени удержания возбуждений на Этаже 1"
description: "Одноузловое возбуждение с полуоборотом Паули 256 на сферах k >= 2 отдаёт избыток через долю связей d_out / 12, задавая потолок удержания n_ticks^max ∈ {11, 15, 19, 25}."
status: stable
tags: [claim, theorem, quantum-dynamics, floor1, relaxation, lifetime, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/fcc-four-channels-and-selection-rules.md
  - claims/11b-a6-pauli-ceiling-mixing.md
  - claims/11c-a8-heisenberg-deadband-41.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T08:00:00Z"
---

На заполненной решётке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ одноузловое возбуждение на координационной сфере $k \ge 2$ с полуоборотом Паули $\Phi_{\mathrm{Pauli}} = 256$ и порогом $\Delta\varphi_{\mathrm{disc}} = 41$ сбрасывает избыток во внешнюю ванну через долю связей $d_{\mathrm{out}} / 12$, что даёт канальный потолок удержания:

$$
n_{\mathrm{ticks}}^{\max}(d_{\mathrm{out}})
= \left\lceil \frac{12}{d_{\mathrm{out}}} \cdot \frac{256}{41} \right\rceil
= \begin{cases}
11, & V\ (d_{\mathrm{out}} = 7), \\
15, & E\ (d_{\mathrm{out}} = 5), \\
19, & \square\ (d_{\mathrm{out}} = 4), \\
25, & \triangle\ (d_{\mathrm{out}} = 3).
\end{cases}
$$
