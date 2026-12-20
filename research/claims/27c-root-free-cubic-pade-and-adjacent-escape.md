---
type: Claim
title: "27c. Бескорневое кубическое сжатие Паде и закон ухода на соседний этаж"
description: "На любом этаже башни Паде множитель X^3 точно сокращается в тождестве кубического сжатия, а линейные формы двух соседних этажей не могут обнулиться одновременно при ненулевой правой части."
status: stable
tags: [claim, theorem, cubic-pade, adjacent-escape, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/27b-pade-tower-monoid-and-hadamard-diagonalization.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для двух пар кубов $(U, V) = (\widetilde{A}X^3, \widetilde{B}Y^3)$, $(U', V') = (\widetilde{A}X'^3, \widetilde{B}Y'^3)$, $a = Y'X$, $b = X'Y$, линейной формы $I_{\mathcal{R}} = a P_{\mathcal{R}} - b Q_{\mathcal{R}}$ и формы $\Phi_3(u, v) = u^2 + uv + v^2$:

1. На каждом этаже башни выполняется тождество бескорневого кубического сжатия с точным сокращением куба $X^3 \ge 1$:

$$
\widetilde{A}\,I_{\mathcal{R}}\,\Phi_3(a P_{\mathcal{R}}, b Q_{\mathcal{R}}) \equiv Y'^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) - C'\,Y^3\,Q_{\mathcal{R}}^3.
$$

2. При переходе на соседний этаж $\mathcal{R}'$ с матрицей сдвига $k_{\mathrm{shift}}$ линейная форма удовлетворяет разностному закону:

$$
I_{\mathcal{R}'} - (k_{\mathrm{shift}} + 1)\,I_{\mathcal{R}} \equiv -k_{\mathrm{shift}}\,(a + b)\,\Pi_-(\mathcal{R})\,C,
$$

вследствие чего при ненулевой правой части формы $I_{\mathcal{R}}$ и $I_{\mathcal{R}'}$ не могут обратиться в нуль одновременно.
