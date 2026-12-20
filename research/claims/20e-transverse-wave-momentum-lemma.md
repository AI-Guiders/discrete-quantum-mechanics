---
type: Claim
title: "20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса"
description: "При распространении плоской упругой волны в однородном океане без внешних источников закон сохранения импульса div pi = 0 накладывает d = 3 независимых условия поперечности k_j A_ij = 0."
status: stable
tags: [claim, lemma, gravity, momentum-conservation, transverse, gravitational-waves, dqm]
domain: gravity
sort: M->T
osn_kind: Lemma
depends_on:
  - claims/20a-gravity-elastic-regge-einstein.md
  - claims/19a-navier-stokes-and-vortex-regularization.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T09:00:00Z"
---

# 20e. Лемма: поперечность упругой волны $k_j A_{ij} = 0$ из сохранения импульса

## Утверждение

Если на однородном фоне кубооктаэдрического океана ([20a](20a-gravity-elastic-regge-einstein.md)) без внешних источников распространяется плоская линейная волна деформации $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ с ненулевым волновым вектором $\mathbf{k} \ne 0$, то из макроскопического закона сохранения импульса ([19a](19a-navier-stokes-and-vortex-regularization.md)) следует $d = 3$ независимых условия поперечности:

$$
k_j A_{ij} = 0 \qquad (i = 1, 2, 3),
$$

которые исключают все $d = 3$ продольные компоненты тензора амплитуд (в системе координат с $\mathbf{k} = (0, 0, k)$ это $A_{13} = A_{23} = A_{33} = 0$).
