---
type: Operator
title: "Полярно-проективный оператор Вейерштрасса (M, phi) <-> [X : Y : R]"
description: "Алгебраический оператор биекции между целочисленными полярными координатами (M, phi) на L^1-ромбе S_{L^1}(Q), декартовыми координатами (X, Y) и рациональной окружностью S^1(Q) без квадратных корней и рядов Тейлора."
status: stable
tags: [operator, weierstrass, polar-coordinates, projective-circle, book5, dqm]
domain: foundations
sort: M
osn_kind: Operator
signature: "Z x Z_{4Q} <-> Z^2 -> P^2(Q)"
depends_on:
  - definitions/polar-rotator-zq.md
  - claims/26a-constant-wronskian-and-newton-leibniz.md
file:
  - "lean/Constructive/InverseTrigHyperbolic.lean"
  - "lean/MtCarrier/FaceAlgebra.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Полярно-проективный оператор Вейерштрасса

**Полярно-проективный оператор Вейерштрасса** связывает целочисленные полярные координаты $(M, \varphi) \in \mathbb{Z}_{\ge 0} \times \mathbb{Z}/4Q\mathbb{Z}$ на $L^1$-окружности $S_{L^1}(Q)$ ([определение ротатора](../definitions/polar-rotator-zq.md)) с декартовым вектором $\mathbf{x} = (X, Y)^{\mathsf{T}}$ и однородными точками евклидовой окружности $S^1(\mathbb{Q}) \subset \mathbb{P}^2(\mathbb{Q})$ без радикалов и трансцендентных рядов.

## Прямое, обратное и стереографическое отображения

1. **Полярно-декартова биекция на $S_{L^1}(Q)$ (`polarToCartQ` / `cartToPolarQ`, `atan2L1RingQ`):** для $\mathbf{x} = M\,\mathbf{u}_Q(\varphi)$ с нормой $\|\mathbf{x}\|_1 = |X| + |Y| = M Q$ (в первом квадранте $X, Y \ge 0$):

    $$
    \mathcal{P}_Q(M, \varphi) := \bigl(M\,\mathcal{C}_Q(\varphi),\; M\,\mathcal{S}_Q(\varphi)\bigr), \qquad
    \mathcal{P}_Q^{-1}(X, Y) := \left(\frac{|X| + |Y|}{Q},\; \frac{Q Y}{|X| + |Y|}\right).
    $$

2. **Стереографический подъём Вейерштрасса на $S^1(\mathbb{Q})$ (`weierstrassX/Y/R`):** отображает состояние ротатора $(c, s) = (\mathcal{C}_Q(\varphi), \mathcal{S}_Q(\varphi))$ в пифагорову тройку без делителей нуля:

    $$
    \mathcal{W}_Q(\varphi) := \bigl[c^2 - s^2 \;:\; 2 c s \;:\; c^2 + s^2\bigr] \in \mathbb{P}^2(\mathbb{Q}), \qquad
    (c^2 - s^2)^2 + (2 c s)^2 \equiv (c^2 + s^2)^2.
    $$

3. **Гиперболический двойник Минковского (`hypCoshQ`, `hypSinhQ`):** перестановка знака квадратов $\mathcal{H}_Q(\varphi) := [c^2 + s^2 : 2 c s : c^2 - s^2]$ переводит ту же пару $(c, s)$ на единичную гиперболу $\mathcal{Ch}_Q^2 - \mathcal{Sh}_Q^2 \equiv D_{\mathrm{hyp}}^2$ с линейным обращением без логарифмов.
