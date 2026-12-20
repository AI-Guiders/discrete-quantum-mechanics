---
type: Claim
title: Оболочечные зарядовые замыкания сверхпроводников и сплавов
description: "Совпадение суммарных атомных зарядов сверхпроводников и сплавов с инвариантами O_2(3): TiNi = 50, MgB_2 = 22, CuO_2 = 45, CaCuO_2 = 65, FeS = 42 (требует вывода устойчивости из динамики g)."
tags:
  - claim
  - hypothesis
  - condensed-matter
  - superconductivity
  - alloys
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:35:00Z"
status: draft
domain: condensed-matter
sort: "M->T"
osn_kind: Hypothesis
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/04d-cell-register-bitwidth.md
  - claims/11a-a7-density-ceiling.md
language: ru-RU
---

Суммарные заряды формульных единиц функциональных сплавов и сверхпроводников совпадают с инвариантами оболочек $O_2(3)$ и $9$-битного регистра:

$$
Z(\mathrm{TiNi}) = 50, \qquad
Z(\mathrm{MgB}_2) = 22 = Z(\mathrm{Ti}), \qquad
Z(\mathrm{CuO}_2) = 45 = m \cdot d_{\mathrm{out}}(E), \qquad
Z(\mathrm{CaCuO}_2) = 65 = K_P + \mu_{\mathrm{vac}}, \qquad
Z(\mathrm{FeS}) = 42 = N_{\mathrm{shell}}(2).
$$

*Открытый шаг:* в формализации проверена только арифметика суммарных зарядов `clusterChargeSumOp`; динамический отбор этих стехиометрий из минимума импеданса $D(x)$ или устойчивости автомата $g$ пока не выведен.
