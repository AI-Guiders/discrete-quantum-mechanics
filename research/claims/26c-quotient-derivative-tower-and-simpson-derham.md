---
type: Claim
title: "26c. Башня производных частного C^infty, кубатура Симпсона на O_2(d) и комплекс де Рама"
description: "Однородная башня производных частного не имеет полюсов на алмазе Вейерштрасса, оболочка O_2(d) воспроизводит веса Симпсона 2(d-1)(1,4,1), а граничные матрицы D_0, D_1, D_2 образуют нильпотентный комплекс де Рама."
status: stable
tags: [claim, theorem, derivative-tower, simpson, de-rham, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/26b-weierstrass-circle-and-division-free-fields.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для целочисленных функций на $\mathbb{Z}$ с разностным оператором $(Df)(x) = f(x+1) - f(x)$:

1. Рекуррентная башня однородных производных отношения $N_0(x) := f(x)$, $N_{n+1}(x) := N_n(x+1)g(x) - N_n(x)g(x+n+1)$ и знаменателей $G_n(x) := \prod_{j=0}^n g(x+j)$ удовлетворяет тождеству $(N_n(x+1)G_n(x) - N_n(x)G_n(x+1))g(x) \equiv N_{n+1}(x)G_n(x)$ и остаётся без полюсов для знаменателя Вейерштрасса во всех порядках.
2. Лучи оболочки $O_2^d$ имеют граммиан $E^{\mathsf{T}}E = 4(d-1)I_d$, а сечения вдоль любой оси дают параболические веса кубатуры Симпсона:

$$
\bigl(|Z_{-1}(d)|,\; |Z_0(d)| + w_0(d),\; |Z_{+1}(d)|\bigr) \equiv 2(d - 1)(1,\; 4,\; 1).
$$

3. Граничные матрицы инцидентности образуют комплекс де Рама и допускают обращение унипотентных возмущений без деления:

$$
D_1 D_0 = 0, \qquad D_2 D_1 = 0, \qquad
(I_n + N_{\mathrm{nil}})^{-1} = I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2 \quad (N_{\mathrm{nil}}^3 = 0).
$$
