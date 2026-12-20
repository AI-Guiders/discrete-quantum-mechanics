---
type: Claim
title: "Двухщелевая интерференция в пороговом и дифракционном режимах"
description: "Волновой остаток r(delta) интерферирует через две щели, давая в пороговом режиме I_1,2 = 0, I_12 = 2116, в дифракционном I_1 = 1849, I_12^(0) = 4096, I_12^(pi) = 0, а подпороговый пробник (<41) сохраняет полосы."
status: stable
tags: [claim, theorem, quantum-dynamics, double-slit, interference, wave-particle-duality, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/wave-particle-duality-quotient-remainder.md
  - claims/threshold-born-rule.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:00:00Z"
---

В двухщелевой конфигурации на решётке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ волновой остаток $r(\delta)$ ([корпускулярно-волновой дуализм](wave-particle-duality-quotient-remainder.md)) свободно интерферирует по двум путям, а пороговый затвор $|\Phi| \ge 41$ ([правило Борна](threshold-born-rule.md)) порождает два режима отклика детектора:

1. **Пороговый режим:** каждая щель по отдельности лежит ниже порога срабатывания ($I_1^{\mathrm{th}} = I_2^{\mathrm{th}} = 0$), тогда как их синфазная суперпозиция пересекает порог ($I_{12}^{\mathrm{th}} = 2116 > 0$).
2. **Надпороговый дифракционный режим:** одиночная щель даёт $I_1^{\mathrm{diff}} = 1849$, синфазный максимум — $I_{12}^{(0)} = 4096 = K_P^2$, а противофазный минимум — $I_{12}^{(\pi)} = 0$.
3. **Информация о пути:** подпороговый пробник с импульсом $< 41$ тик сохраняет интерференционные полосы, а надпороговый детектор пути гасит интерференционный пик.
