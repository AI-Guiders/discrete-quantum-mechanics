---
type: Claim
title: "28b. Целочисленная теорема Мейсона–Стотерса: калибровочно-инвариантный кубический вронскиан"
description: "Кубический вронскиан W*(t) калибровочно-сдвинутого семейства не зависит от параметра t и удовлетворяет тождествам W*(t) = d_Bez X^2 Y^2 Z^2 и -det W_MS."
status: stable
tags: [claim, theorem, mason-stothers, cubic-wronskian, abc, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/28a-planetary-frame-f3-and-hankel-vandermonde.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для весов $w_x = \widetilde{A}X$, $w_y = \widetilde{B}Y$, $w_z = \widetilde{C}Z$, полного радикал-скелета $R_{\mathrm{full}} = (\widetilde{A}\widetilde{B}\widetilde{C})(X Y Z)$, формы Безу $d_{\mathrm{Bez}} = w_x v_0 - w_y u_0$ и калибровочно-сдвинутого семейства $\alpha(t) = u_0 Z^2 + t w_x$, $\beta(t) = v_0 Z^2 + t w_y$, $A^*(t) = \alpha(t) X^2$, $B^*(t) = \beta(t) Y^2$:

$$
w_x\,\beta(t) - w_y\,\alpha(t) \equiv d_{\mathrm{Bez}}\,Z^2, \qquad
W^*(t) := A\,B^*(t) - B\,A^*(t) \equiv d_{\mathrm{Bez}}\,(X^2 Y^2 Z^2),
$$

$$
d_{\mathrm{Bez}}\,(A B C) \equiv R_{\mathrm{full}}\,W^*(t), \qquad
-\det\mathcal{W}_{\mathrm{MS}} \equiv d_{\mathrm{Bez}}\,(X^4 + Y^4 + Z^4) + (Y^2 u_0 - X^2 v_0)\,S_3.
$$
