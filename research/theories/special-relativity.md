---
type: Theory
title: "Специальная теория относительности (СТО)"
description: "Изотропный релятивистский предел DQM в сорте T с предельным световым конусом c = kappa * c_0 = c_0 / sqrt(2) и запретом кинематического доступа к тактовой скорости c_0."
status: stable
tags: [theory, special-relativity, light-cone, continuum, hoare-triple, dqm]
domain: quantum-dynamics
sort: T
osn_kind: Theory
wikidata: "Q11455"
hoare_pre: "Плоский однородный фон без гравитационной деформации (|eps_e| << 1), макроосреднение B_N (N >> 1), запрет адресации одиночного ребра O_2(3)"
hoare_post: "Изотропный световой конус со скоростью света c = c_0 / sqrt(2), лоренц-инвариантность на длинных волнах и гиперболическая геометрия Минковского"
depends_on:
  - claims/08a-a1-causality.md
  - claims/18c-two-speeds-c0-and-c.md
  - claims/brillouin-dispersion-o2-3-stability.md
  - claims/26d-integer-polar-bijection-and-hyperbolic-inversion.md
  - definitions/light-cone-t.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T11:00:00Z"
---

Специальная теория относительности (СТО) в матрёшке теорий возникает как плоский изотропный предел [DQM](dqm.md) в сорте $\mathcal{T}$ при макроскопическом осреднении $\mathcal{B}_N$:

- **Где работает:** однотактная каузальность по рёбрам кубооктаэдра ($08a$) с вписанной сферой $\kappa = 1/\sqrt{2}$ даёт на длинных волнах изотропный световой конус $\omega = c|\mathbf{k}|$ со скоростью $c = c_0 / \sqrt{2}$, причём макронаблюдатель в $\mathcal{T}$ не может адресовать одиночное ребро со скоростью $c_0$ ($18c$).
- **Где ломается (границы $\mathcal{M}$):** на планковском шаге $\Delta x = \ell_P$ предельная скорость переноса вдоль рёбер $O_2(3)$ равна $c_0 = \sqrt{2}\,c$, а дискретная решётка имеет выделенную зону Бриллюэна (исчезающую только в длинноволновом пределе $|\mathbf{q}| \ll 1$).
