---
type: Claim
title: "20. Лемма: запрет объёмного сжатия на безмассовом волновом фронте (Tr h = 0)"
description: "След тензора деформации на звезде O_2(3) равен 6 * bar(epsilon) = 6 * delta rho / rho_vac; унитарная несжимаемость A_3 и жёсткость K_P (A_7) запрещают безмассовое распространение объёмного сжатия, фиксируя Tr(h^wave) = 0."
status: stable
tags: [claim, lemma, gravity, incompressibility, traceless, gravitational-waves, dqm]
domain: gravity
sort: M->T
osn_kind: Lemma
depends_on:
  - claims/09b-a3-unitarity.md
  - claims/11a-a7-density-ceiling.md
  - claims/20a-gravity-elastic-regge-einstein.md
  - definitions/cuboctahedron-o2-3.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T08:05:00Z"
---

# 20. Лемма: запрет объёмного сжатия на безмассовом волновом фронте

## Утверждение

В линейной теории упругой деформации кубооктаэдрического океана ([20a](20a-gravity-elastic-regge-einstein.md)) след пространственного тензора деформации равен шестикратному среднему по звезде $O_2(3)$ относительному изменению плотности:

$$
\operatorname{Tr}(h) = 6\,\bar{\varepsilon} = 6\,\frac{\delta\rho}{\rho_{\mathrm{vac}}}.
$$

В силу унитарного сохранения нормы ($A_3$, [09b](09b-a3-unitarity.md)) и потолка жёсткости $K_P = 64$ ($A_7$, [11a](11a-a7-density-ceiling.md)) свободное распространение однородного объёмного сжатия ($\delta\rho \ne 0$) на безмассовом волновом фронте запрещено, что накладывает точное условие бесследовости:

$$
\operatorname{Tr}\bigl(h^{\mathrm{wave}}\bigr) = 0.
$$
