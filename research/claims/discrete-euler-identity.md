---
type: Claim
title: "Дискретная экспонента Эйлера и тождество e^{i pi} + 1 = 0 на L^1-окружности"
description: "На L^1-окружности S_{L^1}(Q) четвертьоборот Q действует как умножение на i (i^2 = -1), а полуоборот 2Q инвертирует вектор, давая дискретное тождество Эйлера e_Q(phi + 2Q) + e_Q(phi) = 0."
status: stable
tags: [claim, theorem, math, euler-identity, imaginary-unit, rotator, book5]
domain: math
sort: M
osn_kind: Theorem
depends_on:
  - definitions/polar-rotator-zq.md
  - claims/26b-weierstrass-circle-and-division-free-fields.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T01:30:00Z"
---

Для дискретной экспоненты Эйлера $e_Q(\varphi) := \bigl(C_Q(\varphi),\, S_Q(\varphi)\bigr) \in S_{L^1}(Q)$ на циклическом носителе $\mathbb{Z}/4Q\mathbb{Z}$:

1. сдвиг на четверть периода $\varphi \mapsto \varphi + Q$ реализует оператор мнимой единицы $J$ ($J^2 = -I$):

$$
e_Q(\varphi + Q) = \bigl(-S_Q(\varphi),\, C_Q(\varphi)\bigr) = i\,e_Q(\varphi);
$$

2. сдвиг на полуоборот $\varphi \mapsto \varphi + 2Q$ удовлетворяет дискретному тождеству Эйлера:

$$
e_Q(\varphi + 2Q) + e_Q(\varphi) = (0, 0), \qquad e_Q(2Q) + (Q, 0) = (0, 0).
$$
