---
type: Claim
title: "Целочисленная биекция полярных координат и обращение гиперболических функций"
description: "На L^1-окружности S_{L^1}(Q) полярные координаты (M, phi) восстанавливаются без корней, а проективная гиперболическая тройка (Ch_Q, Sh_Q, D_hyp) обращается одним делением на 2Q без логарифмов."
status: stable
tags: [claim, theorem, polar-bijection, hyperbolic, minkowski, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/26b-weierstrass-circle-and-division-free-fields.md
  - operators/weierstrass-polar-projective-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для декартова вектора $\mathbf{x} = (X, Y)^{\mathsf{T}} = M\,\mathbf{u}_Q(\varphi)$ в первом квадранте $L^1$-окружности $S_{L^1}(Q)$ ($\|\mathbf{x}\|_1 = |X| + |Y| = M Q$):

1. Полярный радиус и угол восстанавливаются точно без корней и рядов:

$$
M = \frac{\|\mathbf{x}\|_1}{Q}, \qquad
\operatorname{atan}_{L^1}(Y, X) := \frac{Q Y}{\|\mathbf{x}\|_1} \equiv \varphi, \qquad
\operatorname{acot}_{L^1}(X, Y) := \frac{Q X}{\|\mathbf{x}\|_1} \equiv Q - \varphi.
$$

2. Проективная гиперболическая тройка $(\mathcal{Ch}_Q, \mathcal{Sh}_Q, D_{\mathrm{hyp}}) := (\mathcal{C}_Q^2 + \mathcal{S}_Q^2,\; 2\mathcal{C}_Q\mathcal{S}_Q,\; \mathcal{C}_Q^2 - \mathcal{S}_Q^2)$ лежит на гиперболе Минковского $\mathcal{Ch}_Q^2 - \mathcal{Sh}_Q^2 \equiv D_{\mathrm{hyp}}^2$, сохраняет сумму светового конуса $\mathcal{Ch}_Q + |\mathcal{Sh}_Q| \equiv Q^2$ и точно обращается без логарифмов:

$$
\operatorname{invHyp}_Q(\mathcal{Ch}_Q, \mathcal{Sh}_Q, D_{\mathrm{hyp}}) := \frac{\mathcal{Ch}_Q + \mathcal{Sh}_Q - D_{\mathrm{hyp}}}{2 Q} \equiv \varphi.
$$
