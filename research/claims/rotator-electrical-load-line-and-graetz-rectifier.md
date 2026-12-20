---
type: Claim
title: "Нагрузочная прямая, реактивная ортогональность, выпрямитель Гретца и диагонализация 12 катушек на Z/512Z"
description: "На первом квадранте ротатора V(k) + I(k) = 128 с максимумом мощности P(k) <= 64^2 = 4096 на биссектрисе k = 64, на полном кольце реактивная мощность ортогональна (sum C_3 S_3 = 0), мост Гретца выдаёт среднее K_P = 64 (сумма 32768 = 2 * 128^2), а взаимная индуктивность 12 катушек на O_2(3) диагонализуется (4(+M_1 I) + 2*0 + 4(-M_1 I) = 0)."
status: stable
tags: [claim, theorem, electrodynamics, electrical-engineering, mppt, graetz-bridge, mutual-inductance, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
wikidata: "Q1146554"
formula_id: "g10-015"
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/04c-square-face-l1-identity.md
  - claims/11a-a7-density-ceiling.md
  - definitions/cuboctahedron-o2-3.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:34:00Z"
---

В теоретической электротехнике фазовой эстафеты на $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ напряжение $V(\varphi) = \mathcal{C}_3(\varphi)$ и ток $I(\varphi) = \mathcal{S}_3(\varphi)$ подчиняются четырём точным законам:

1. **Нагрузочная прямая постоянного тока и согласование мощности (MPPT):** при $0 \le k \le 128$ сумма $V(k) + I(k) = (128 - k) + k \equiv 128 = Q_\square(3)$ ([L1-тождество](04c-square-face-l1-identity.md)), а мощность достигает потолка $K_P(3)^2 = 4096$ ([11a](11a-a7-density-ceiling.md)) на биссектрисе согласования $k = 64$:

$$
P(k) = V(k)\,I(k) = 64^2 - (64 - k)^2 \le 4096.
$$

2. **Ортогональность переменного тока и резонанс $LC$:** $\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\,\mathcal{S}_3(\varphi) = 0$, $\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)^2 = 2\,796\,288$ и противофазное гашение реактивностей $\mathcal{C}_3(\varphi + 128) + \mathcal{C}_3(\varphi + 384) \equiv 0$.
3. **Выпрямители:** за период $512$ сумма однополупериодного выпрямления равна $\sum_{\varphi=0}^{511}\max(0, \mathcal{S}_3(\varphi)) = 16\,384 = 128^2$ ($\bar{I}_{1/2} = 32$), а двухполупериодного моста Гретца — $\sum_{\varphi=0}^{511}|\mathcal{S}_3(\varphi)| = 32\,768 = 2 \cdot 128^2$ ($\bar{I}_{\mathrm{Graetz}} = 64 = K_P$).
4. **Диагонализация взаимной индуктивности на $O_2(3)$:** для любой катушки на вершине $v_0 \in O_2(3)$ сумма наводок от $10$ внеосевых катушек ($4$ под $+60^\circ$, $2$ ортогональные под $90^\circ$ и $4$ под $120^\circ$) тождественно зануляется: $4(+M_1 I) + 2 \cdot 0 + 4(-M_1 I) \equiv 0$.
