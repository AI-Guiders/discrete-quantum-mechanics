---
type: Claim
title: "Высшие разностные производные частного без полюсов"
description: "Однородная рекуррентная формула высших разностных производных частного на Z удовлетворяет точному шаговому тождеству и не имеет полюсов на L^1-окружности S_{L^1}(Q) во всех порядках."
status: stable
tags: [claim, theorem, derivative-tower, c-infinity, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/26b-weierstrass-circle-and-division-free-fields.md
  - operators/quotient-derivative-tower-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:30:00Z"
---

Для целочисленных функций $f, g : \mathbb{Z} \to \mathbb{Z}$ с разностным оператором $(Df)(x) = f(x+1) - f(x)$ и однородными числителями и знаменателями высших разностных производных частного:

$$
N_0(x) := f(x), \qquad
N_{n+1}(x) := N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1), \qquad
G_n(x) := \prod_{j=0}^n g(x+j),
$$

выполняется точное шаговое тождество во всех порядках $n \ge 0$:

$$
\bigl(N_n(x+1)\,G_n(x) - N_n(x)\,G_n(x+1)\bigr)\,g(x) \equiv N_{n+1}(x)\,G_n(x),
$$

причём для однородного знаменателя Вейерштрасса $g(\varphi) = \|\mathbf{u}_Q(\varphi)\|_2^2 \ge Q^2/2 > 0$ знаменатель $G_n$ остаётся строго положительным во всех порядках.
