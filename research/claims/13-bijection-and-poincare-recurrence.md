---
type: Claim
title: "Сохранение информации, периодичность и возврат Пуанкаре"
description: "Биективность оператора g на конечном пространстве конфигураций C гарантирует сохранение информации без метрики, строгую периодичность орбит (<= |C|) и возврат Пуанкаре."
status: stable
tags: [claim, proposition, bijection, poincare-recurrence, heat-death, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proposition
wikidata: "Q226014"
depends_on:
  - operators/evolution-law-g.md
  - definitions/world-line-m.md
  - claims/10-symplectic-verlet-a13.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:10:00Z"
---

# Сохранение информации, периодичность и возврат Пуанкаре

## Утверждение

Для конечного пространства конфигураций $\mathcal{C}$ и биективного оператора эволюции $g : \mathcal{C} \to \mathcal{C}$ ([оператор $g$](../operators/evolution-law-g.md)):

1. Информация о начальном состоянии сохраняется точно: $\Psi^t$ однозначно восстанавливается из $\Psi^{t+1}$.
2. Каждая [мировая линия](../definitions/world-line-m.md) $\Psi^t = g^t(\Psi^0)$ строго периодична с периодом $T(\Psi^0) \le |\mathcal{C}|$ (возврат Пуанкаре без тепловой смерти).
3. У произвольной биекции на конечном $\mathcal{C}$ нет универсальных аддитивных первых интегралов вида $\sum_x f(z(x))$ без дополнительной динамической структуры.
