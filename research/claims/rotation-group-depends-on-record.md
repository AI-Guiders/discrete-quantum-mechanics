---
type: Claim
title: "Точная группа поворотов зависит от записи регистра"
description: "В декартовой записи Z = U + iV in Z_512[i] модуль сохраняют только единицы +-1, +-i — точная группа Z_4, произвольный поворот лишь приближённый; в полярной записи (mu, phi) поворот есть сложение фаз по модулю 512 и точен для всех 512 значений — точная группа Z_512."
status: stable
tags: [claim, proposition, rotation-group, dqm]
domain: foundations
sort: M
osn_kind: Proposition
language: ru-RU
depends_on:
  - definitions/polar-rotator-zq.md
file: "book/sources/chapters/08-invariant.tex"
generated:
  by: opencode/mimo-v2.6-flash-free
  at: "2026-12-22T08:45:00Z"
---

# Точная группа поворотов зависит от записи регистра

## Утверждение

1. **Декартова запись $Z = U + iV \in \mathbb{Z}_{512}[i]$.** Модуль $|z|^2 = U^2 + V^2$ сохраняют только умножения на единицы $\pm 1, \pm i$. Для любого другого множителя $\alpha$ существует $z$ с $|\alpha z|^2 \ne |z|^2$, поэтому там точная группа — $\mathbb{Z}_4$, а произвольный поворот реализуется лишь приближённо.
2. **Полярная запись $(\mu, \varphi) \in \mathbb{Z}_{256} \times \mathbb{Z}_{512}$** (внутренние координаты регистра, [ротатор на $\mathbb{Z}/4Q\mathbb{Z}$](../definitions/polar-rotator-zq.md)): поворот есть сложение фаз по модулю $512$ и точен для всех $512$ значений — точная группа $\mathbb{Z}_{512}$.
