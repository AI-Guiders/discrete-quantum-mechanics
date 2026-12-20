---
type: Claim
title: "Киральный фазовый храповик целочисленного округления и контраст просветления барьера (25, 587, 833)"
description: "Для некратного потока u mod D != 0 целочисленное деление с округлением вниз даёт направленный сдвиг floor(+u/D) + floor(-u/D) = -1 на цикл знакопеременной накачки, а отношение теплового и максимального импедансов к вакуумному полу 8192 равно 25 (при mu = 13), 587 и 833 (при mu = 64)."
status: stable
tags: [claim, theorem, condensed-matter, phase-ratchet, floor-division, impedance-collapse, domain-wall, dqm]
domain: condensed-matter
sort: M
osn_kind: Theorem
wikidata: "Q1777915"
formula_id: "g10-025"
depends_on:
  - claims/11a-a7-density-ceiling.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/22e-coherent-barrier-collapse-139.md
  - claims/12a-a10-flux-quantization.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:35:00Z"
---

1. **Киральный фазовый храповик на доменной стенке:** для любого положительного знаменателя импеданса $D > 0$ и некратного нечётного привода $u \not\equiv 0 \pmod D$ асимметрия целочисленного деления с округлением вниз порождает одношаговый направленный дрейф за симметричный знакопеременный полупериод $(+u, -u)$:

$$
\left\lfloor \frac{+u}{D} \right\rfloor + \left\lfloor \frac{-u}{D} \right\rfloor = q + (-q - 1) = -1,
$$

накапливающий макроскопический топологический поток плакетов $B_f = (d_1 A)_f = 512\,n_f$ ([квантование потока](12a-a10-flux-quantization.md)).

2. **Контраст параметрического просветления барьера на $O_2(3)$:** между некогерентным тепловым режимом на пороге $41$ ($D_{\mathrm{thermal}}(\mu) = 1172\,\mu^2 + 8192$), синфазным стазисом ($D_{\max}(\mu) = 1664\,\mu^2 + 8192$) и когерентным противофазным сбросом до пола $\varepsilon(3) = 8192$ ([схлопывание на 139](22e-coherent-barrier-collapse-139.md)) коэффициенты ослабления импеданса равны:

$$
\left\lfloor \frac{D_{\mathrm{thermal}}(13)}{\varepsilon(3)} \right\rfloor = \left\lfloor \frac{206\,260}{8192} \right\rfloor = 25, \qquad
\frac{D_{\mathrm{thermal}}(64)}{\varepsilon(3)} = \frac{4\,808\,704}{8192} = 587, \qquad
\frac{D_{\max}(64)}{\varepsilon(3)} = \frac{6\,823\,936}{8192} = 833.
$$
