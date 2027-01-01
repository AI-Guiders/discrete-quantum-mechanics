---
type: Claim
title: "Замок делимости Гейзенберга на d = 3"
description: "При 2 <= d <= 7 делимость (N_ring(d) + N_phi(d) + |triangle(d)|) на N_phi(d) эквивалентна d = 3 с точным частным Delta_phi_disc = 41."
status: stable
tags: [claim, theorem, foundations, catalan, heisenberg-lock, deadband-41, d3, dqm]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/03-catalan-equation.md
  - claims/11c-a8-heisenberg-deadband-41.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:55:00Z"
---

Для $d \in \{2,\dots,7\}$ с $N_{\mathrm{ring}}(d) = 2^{1 + 2^d}$, $N_\varphi(d) = 1 + 2d(d-1)$ и $|\triangle(d)| = 2^d$ (`lean/MtCarrier/Spec.lean:101,325`):

$$
N_\varphi(d) \mid \bigl(N_{\mathrm{ring}}(d) + N_\varphi(d) + |\triangle(d)|\bigr) \quad\Longleftrightarrow\quad d = 3,
$$

причём при $d = 3$ частное равно порогу дискретности $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
