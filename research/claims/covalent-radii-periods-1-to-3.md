---
type: Claim
title: "Ковалентные радиусы первых трёх периодов и кратных связей"
description: "Ковалентные радиусы водорода, элементов 2–3 периодов и кратных связей b ∈ {1, 3/2, 2, 3} выражаются через боровский радиус a_0, kappa = 1/sqrt(2) и kappa_hex = sqrt(3)/2."
status: stable
tags: [claim, theorem, chemistry, covalent-radius, dqm]
domain: chemistry
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - claims/17a-c13-clique-atlas-k4-k5.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:00:00Z"
---

При боровском радиусе $a_0$, $\kappa = 1/\sqrt{2}$ и $\kappa_{\mathrm{hex}} = \sqrt{3}/2$ ковалентные радиусы водорода, элементов $2$-го и $3$-го периодов для кратности $b \in \{1, \tfrac{3}{2}, 2, 3\}$ равны:

$$
r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0, \qquad R_e(\mathrm{H}_2) = \frac{a_0}{\kappa} = \sqrt{2}\,a_0,
$$

$$
r_{\mathrm{cov}}^{(1)}(Z) = \frac{39 - 2Z}{13}\,\kappa\,a_0 \quad (Z \in \{4,\dots,9\}), \qquad r_{\mathrm{cov}}^{(n=3)}(Z_3) = r_{\mathrm{cov}}^{(1)}(Z_3 - 8) + \frac{12}{13}\,\kappa\,a_0 \quad (Z_3 \in \{14,15,16\}),
$$

$$
r_{\mathrm{cov}}^{(b)}(Z) = \kappa_{\mathrm{hex}}^{\,b-1}\,r_{\mathrm{cov}}^{(1)}(Z).
$$
