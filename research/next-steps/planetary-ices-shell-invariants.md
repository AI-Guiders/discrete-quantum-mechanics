---
type: Claim
title: Зарядовые инварианты планетарных льдов
description: "Суммарные атомные заряды сверхкритических льдов ледяных гигантов (CH_4, NH_3, H_2O) равны Ne = 10, а криогенных льдов (N_2, CO) равны Si = 14."
tags:
  - claim
  - hypothesis
  - cosmology
  - planetogenesis
  - ices
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:35:00Z"
status: draft
domain: cosmology
sort: "M->T"
osn_kind: Hypothesis
depends_on:
  - definitions/cuboctahedron-o2-3.md
language: ru-RU
---

Суммарные атомные заряды основных планетарных льдов совпадают с зарядами замкнутых оболочек неона и кремния:

$$
Z(\mathrm{CH}_4) = Z(\mathrm{NH}_3) = Z(\mathrm{H}_2\mathrm{O}) = Z(\mathrm{Ne}) = 10, \qquad
Z(\mathrm{N}_2) = Z(\mathrm{CO}) = Z(\mathrm{Si}) = 14.
$$

*Открытый шаг:* проверена только зарядовая арифметика `clusterChargeSumOp`; динамический вывод устойчивости этих фаз из $g$ и $D(x)$ отсутствует.
