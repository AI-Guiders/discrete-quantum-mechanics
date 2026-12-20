---
type: Claim
title: "Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))"
description: "Однородный вектор Вейерштрасса тождественно лежит на S^1(Q) без делителей нуля, а поля Q(i), Q(sqrt(m)) и Q(i, sqrt(2)) допускают регулярное матричное представление и обращение через adj(L_z)."
status: stable
tags: [claim, theorem, weierstrass, division-free, algebraic-fields, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/26a-constant-wronskian-and-newton-leibniz.md
  - operators/weierstrass-polar-projective-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для любого $Q \in \mathbb{N}_+$ однородный вектор Вейерштрасса $(X_T, Y_T, R_T)^{\mathsf{T}} = (\mathcal{C}_Q^2 - \mathcal{S}_Q^2,\, 2\mathcal{C}_Q\mathcal{S}_Q,\, \|\mathbf{u}_Q\|_2^2)^{\mathsf{T}}$ тождественно лежит на рациональной окружности $S^1(\mathbb{Q})$ и не имеет делителей нуля на $L^1$-окружности $S_{L^1}(Q)$:

$$
X_T^2 + Y_T^2 \equiv R_T^2, \qquad
2 R_T = (\mathcal{C}_Q + \mathcal{S}_Q)^2 + (\mathcal{C}_Q - \mathcal{S}_Q)^2 \ge Q^2 \ge 1.
$$

Каждый однородный элемент полей $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{m})$ и $\mathbb{Q}(i,\sqrt{2})$ представляется регулярной матрицей умножения $L_z \in M_n(\mathbb{Z})$ ($n = 2, 4$) с обращением без деления через присоединённую матрицу $\operatorname{adj}(L_z)$ и определитель:

$$
[L_z : D]^{-1} = \bigl[D\,\operatorname{adj}(L_z) : \det(L_z)\bigr], \qquad
\zeta_8 = \frac{1 + i}{\sqrt{2}} \in \mathbb{Q}(i,\sqrt{2}), \qquad \zeta_8^2 = i, \quad \zeta_8^8 = 1.
$$
