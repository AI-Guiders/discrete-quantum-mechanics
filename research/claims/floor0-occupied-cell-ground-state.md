---
type: Claim
title: "Основное состояние занятой ячейки (n_E = 0 при b = 1 и |n| = 1)"
description: "После релаксации элементарного вихря с n = +-1 на узле реализуется устойчивое основное состояние занятой ячейки: b = 1, |Delta_phi|_core < 41, n_E = 0 и устойчивый вектор Блоха SU(2)."
status: stable
tags: [claim, proposition, quantum-dynamics, floor0, occupied-cell, ground-state, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proposition
depends_on:
  - claims/16a-floor0-energy-ladder-ne.md
  - claims/09c-a4-spinor-coherence.md
  - claims/12b-a11-vortex-stability.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T08:00:00Z"
---

После релаксации устойчивого элементарного вихря с топологическим зарядом $n = \pm 1$ на одном узле реализуется основное состояние занятой ячейки (нулевой уровень внутреннего энергетического регистра при ненулевом топологическом заряде):

$$
b = 1, \qquad
|\Delta\varphi|_{\mathrm{core}} < \Delta\varphi_{\mathrm{disc}} = 41, \qquad
n_E = \left\lfloor \frac{|\Phi|}{41} \right\rfloor = 0,
$$

с устойчивым вектором Блоха внутренней оси $SU(2)$ под повторным действием оператора $g$.
