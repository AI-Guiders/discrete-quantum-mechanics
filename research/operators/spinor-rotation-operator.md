---
type: Operator
title: "Спинорный оператор поворота U(θ)"
description: "Унитарный спинорный оператор поворота на угол θ: U(2π) = −I₂, U(4π) = +I₂ — двухзначность спинора при полном обороте."
status: stable
tags: [operator, spinor, rotation, su2, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Operator
signature: "Spinor -> Spinor"
entity: "entities/spinor.md"
language: ru-RU
depends_on:
  - definitions/spinor-m.md
file: "book/sources/glossary/formulas/f01_carrier_and_catalan.tex"
generated:
  by: opencode/mimo-v2.6-flash-free
  at: "2026-12-22T07:03:00Z"
---

# Спинорный оператор поворота $U(\theta)$

**Спинорный оператор поворота** $U(\theta)$ — унитарный оператор поворота на угол $\theta$ в спинорном пространстве. Двузначность спинора при поворотах:

$$
U(2\pi) = -I_2, \qquad U(4\pi) = +I_2 .
$$

Полный оборот ($2\pi$) меняет знак спинора, двойной оборот ($4\pi$) возвращает исходное состояние. Спинор в сорте $M$ — [определение](../definitions/spinor-m.md); дискретный поворот на четверть периода — [ротатор на $\mathbb{Z}/4Q\mathbb{Z}$](../definitions/polar-rotator-zq.md).
