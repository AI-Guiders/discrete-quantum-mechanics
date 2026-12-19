---
type: Claim
title: "13. Сохранение информации, периодичность и возврат Пуанкаре"
description: "Биективность оператора g на конечном пространстве конфигураций C гарантирует сохранение информации без метрики, строгую периодичность орбит (<= |C|) и возврат Пуанкаре."
status: stable
tags: [claim, theorem, bijection, poincare-recurrence, heat-death, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
wikidata: "Q226014"
depends_on:
  - operators/evolution-law-g.md
  - definitions/world-line-m.md
  - claims/10-symplectic-verlet-a13.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:10:00Z"
---

# 13. Сохранение информации, периодичность и возврат Пуанкаре

## Утверждение

Для конечного пространства конфигураций $\mathcal{C}$ и биективного оператора эволюции $g : \mathcal{C} \to \mathcal{C}$ ([оператор $g$](../operators/evolution-law-g.md)):

1. Информация о начальном состоянии сохраняется точно: $\Psi^t$ однозначно восстанавливается из $\Psi^{t+1}$.
2. Каждая [мировая линия](../definitions/world-line-m.md) $\Psi^t = g^t(\Psi^0)$ строго периодична с периодом $T(\Psi^0) \le |\mathcal{C}|$ (возврат Пуанкаре без тепловой смерти).
3. У произвольной биекции на конечном $\mathcal{C}$ нет универсальных аддитивных первых интегралов вида $\sum_x f(z(x))$ без дополнительной динамической структуры.

## Доказательство (`TextProof`)

1. Существование обратного оператора $g^{-1}$ ([10](10-symplectic-verlet-a13.md)) означает, что $g$ — биекция на $\mathcal{C}$, поэтому $\Psi^t = g^{-1}(\Psi^{t+1})$ определено однозначно.
2. Поскольку множество $\mathcal{C}$ конечно, орбита $\{g^t(\Psi^0)\}_{t \ge 0} \subseteq \mathcal{C}$ не может состоять более чем из $|\mathcal{C}|$ различных элементов. По принципу Дирихле найдутся $0 \le t_1 < t_2 \le |\mathcal{C}|$ с $g^{t_1}(\Psi^0) = g^{t_2}(\Psi^0)$; применяя $g^{-t_1}$, получаем $\Psi^0 = g^{t_2 - t_1}(\Psi^0)$, то есть строгий период $\le |\mathcal{C}|$ и отсутствие необратимого распада (тепловой смерти).
3. Контрпример для суммарных интегралов: сдвиг на ненулевую константу или умножение на неединичный элемент в $\mathbb{Z}_{512}[i]$ биективны, но меняют $\sum |z|^2$.
